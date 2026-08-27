"""
KAVACH — Batch Validation on CCTV Fights Dataset
(shreyj1729/cctv-fights-dataset from Kaggle)

Dataset structure:
  CCTV_DATA/   {training, testing, validation}   — real CCTV fight videos
  NON_CCTV_DATA/{training, testing, validation}  — non-CCTV fight videos

All videos in this dataset are VIOLENCE (fights).
This script tests our model's True Positive Rate / False Negative Rate.

Key design: uses SEEK-BASED frame decoding (CAP_PROP_POS_FRAMES) so
only the 16 frames per inference window are decoded. This avoids
loading entire long videos (up to 371s) into RAM and runs ~50x faster.
"""

import os
import sys
import json
import time
import datetime
import traceback

import cv2
import numpy as np
import torch
import torch.nn as nn
from collections import OrderedDict, defaultdict
from pytorchvideo.models.hub import x3d_m


# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "final",
    "final_x3d_realtime.pt"
)

DATASET_ROOT = r"C:\Users\Lenovo\Documents\dataset"

RESULTS_DIR = os.path.join(BASE_DIR, "results")

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

NUM_FRAMES    = 16
FRAME_SIZE    = 224
THRESHOLD     = 0.30   # Tuned 2026-08-22 — see results/threshold_sweep/
WINDOW_SPAN   = 2.0    # seconds — span from which 16 frames are sampled
MIN_VIDEO_BYTES = 50_000

MEAN = torch.tensor([0.45, 0.45, 0.45]).view(3, 1, 1, 1)
STD  = torch.tensor([0.225, 0.225, 0.225]).view(3, 1, 1, 1)


# ============================================================
# WHICH SPLITS TO EVALUATE
# ============================================================

SPLITS_TO_RUN  = ["testing", "validation"]
FOLDERS_TO_RUN = ["CCTV_DATA", "NON_CCTV_DATA"]
MAX_PER_SPLIT  = None    # None = all videos


# ============================================================
# MODEL
# ============================================================

def load_model():
    model = x3d_m(pretrained=False)
    model.blocks[5].proj = nn.Sequential(
        nn.Identity(),
        nn.Linear(2048, 2)
    )
    checkpoint = torch.load(
        MODEL_PATH, map_location="cpu",
        weights_only=False
    )
    clean = OrderedDict()
    for k, v in checkpoint["model"].items():
        if k.startswith("backbone."):
            k = k[len("backbone."):]
        clean[k] = v
    model.load_state_dict(clean, strict=True)
    model.to(DEVICE).eval()
    return model


# ============================================================
# SEEK-BASED VIDEO INFERENCE
# (decodes only the frames we actually need — no full video load)
# ============================================================

def get_video_meta(path):
    """Return (fps, total_frames) without decoding any frames."""
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        cap.release()
        return None, None
    fps         = cap.get(cv2.CAP_PROP_FPS) or 25.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cap.release()
    return fps, total_frames


def seek_read_frames(cap, frame_indices):
    """
    Seek to each index in frame_indices and decode that single frame.
    Returns list of RGB numpy arrays (len == len(frame_indices)).
    Falls back to sequential read if seek fails.
    """
    frames = []
    prev_idx = -1

    for idx in frame_indices:
        if idx != prev_idx + 1:
            cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ret, frame = cap.read()
        if not ret:
            # If seek failed use last good frame or black
            frames.append(
                frames[-1] if frames
                else np.zeros((224, 224, 3), dtype=np.uint8)
            )
        else:
            frames.append(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        prev_idx = idx

    return frames


def preprocess(frames):
    tensors = []
    for f in frames:
        t = torch.from_numpy(
            cv2.resize(f, (FRAME_SIZE, FRAME_SIZE))
        ).float().permute(2, 0, 1) / 255.0
        tensors.append(t)
    video = torch.stack(tensors, dim=1)   # C x T x H x W
    return ((video - MEAN) / STD).unsqueeze(0)


@torch.inference_mode()
def predict_frames(model, frames):
    return model(preprocess(frames).to(DEVICE))[0][1].item()


def run_video(model, path):
    """
    Scan the ENTIRE video using direct frame-seek.
    Only 16 frames per window are decoded — no full video loaded into RAM.
    Uses adaptive stride: wider for longer videos to keep window count sane.
    """
    sz = os.path.getsize(path)
    if sz < MIN_VIDEO_BYTES:
        return None

    fps, total_frames = get_video_meta(path)
    if fps is None or total_frames < NUM_FRAMES:
        return None

    duration_s = total_frames / fps
    span_f     = max(NUM_FRAMES, int(WINDOW_SPAN * fps))

    # Adaptive stride — keeps windows per video at ~20-50
    if duration_s <= 30:
        stride_s = 1.0
    elif duration_s <= 120:
        stride_s = 3.0
    else:
        stride_s = 5.0
    stride_f = max(1, int(stride_s * fps))

    # Build window start positions
    window_starts = list(range(
        0,
        max(1, total_frames - span_f + 1),
        stride_f
    ))

    cap    = cv2.VideoCapture(path)
    scores = []
    t0     = time.perf_counter()

    for start in window_starts:
        end    = min(start + span_f, total_frames)
        actual = end - start

        if actual < NUM_FRAMES:
            indices = list(range(start, end))
            while len(indices) < NUM_FRAMES:
                indices.append(indices[-1])
        else:
            indices = [
                start + int(i)
                for i in np.linspace(0, actual - 1, NUM_FRAMES)
            ]

        frames = seek_read_frames(cap, indices)
        scores.append(predict_frames(model, frames))

    cap.release()
    elapsed = (time.perf_counter() - t0) * 1000

    if not scores:
        return None

    max_v = max(scores)
    avg_v = sum(scores) / len(scores)

    return {
        "max_violence": round(max_v, 6),
        "avg_violence": round(avg_v, 6),
        "predicted":    "VIOLENCE" if max_v >= THRESHOLD else "NON-VIOLENCE",
        "correct":      max_v >= THRESHOLD,
        "windows":      len(scores),
        "duration_s":   round(duration_s, 1),
        "latency_ms":   round(elapsed, 1),
        "size_bytes":   sz,
    }


# ============================================================
# MAIN
# ============================================================

def main():
    print("=" * 70)
    print("KAVACH — CCTV FIGHTS DATASET BATCH VALIDATION")
    print("=" * 70)
    print(f"Timestamp : {datetime.datetime.now().isoformat()}")
    print(f"Device    : {DEVICE}")
    if DEVICE.type == "cuda":
        print(f"GPU       : {torch.cuda.get_device_name(0)}")
    print(f"Threshold : {THRESHOLD}")
    print(f"Window    : {WINDOW_SPAN}s uniform, adaptive stride")
    print(f"Dataset   : {DATASET_ROOT}")

    model = load_model()
    print("[OK] Model loaded\n")

    # ----------------------------------------------------------
    # Collect video paths
    # ----------------------------------------------------------
    all_videos = []

    for folder in sorted(os.listdir(DATASET_ROOT)):
        if FOLDERS_TO_RUN and folder not in FOLDERS_TO_RUN:
            continue
        folder_path = os.path.join(DATASET_ROOT, folder)
        if not os.path.isdir(folder_path):
            continue

        for split in sorted(os.listdir(folder_path)):
            if SPLITS_TO_RUN and split not in SPLITS_TO_RUN:
                continue
            split_path = os.path.join(folder_path, split)
            if not os.path.isdir(split_path):
                continue

            vids = sorted([
                os.path.join(split_path, f)
                for f in os.listdir(split_path)
                if f.lower().endswith((".mpeg", ".mp4", ".avi", ".mov"))
            ])
            if MAX_PER_SPLIT:
                vids = vids[:MAX_PER_SPLIT]

            for v in vids:
                all_videos.append((folder, split, v))

    total = len(all_videos)
    print(f"Videos to evaluate: {total}")

    group_counts = defaultdict(int)
    for folder, split, _ in all_videos:
        group_counts[f"{folder}/{split}"] += 1
    for g, c in sorted(group_counts.items()):
        print(f"  {g}: {c}")
    print()

    # ----------------------------------------------------------
    # Run inference
    # ----------------------------------------------------------
    results    = []
    by_group   = defaultdict(list)

    for i, (folder, split, path) in enumerate(all_videos, 1):
        fname = os.path.basename(path)
        sys.stdout.write(
            f"\r  [{i:4d}/{total}] {folder}/{split}/{fname:<35}"
        )
        sys.stdout.flush()

        try:
            r = run_video(model, path)
        except Exception:
            r = None

        if r is None:
            r = {
                "max_violence": None,
                "avg_violence": None,
                "predicted":    "ERROR",
                "correct":      False,
                "windows":      0,
                "duration_s":   0,
                "latency_ms":   0,
                "size_bytes":   os.path.getsize(path) if os.path.exists(path) else 0,
            }

        r["folder"] = folder
        r["split"]  = split
        r["file"]   = fname
        results.append(r)
        by_group[f"{folder}/{split}"].append(r)

    print("\n")

    # ----------------------------------------------------------
    # Per-group summary
    # ----------------------------------------------------------
    print("=" * 70)
    print("RESULTS BY GROUP  (all ground-truth = VIOLENCE)")
    print("=" * 70)
    print(
        f"\n  {'Group':<35} {'Total':>6} {'TP':>5} {'FN':>5} "
        f"{'TPR':>7} {'AvgMaxV':>9} {'Errors':>7}"
    )
    print("  " + "-" * 72)

    grand_tp = grand_fn = grand_err = 0
    group_summaries = {}

    for group, group_results in sorted(by_group.items()):
        valid  = [r for r in group_results if r["predicted"] != "ERROR"]
        errors = len(group_results) - len(valid)
        tp     = sum(1 for r in valid if r["correct"])
        fn     = len(valid) - tp
        tpr    = tp / len(valid) * 100 if valid else 0
        avg_max = (
            sum(r["max_violence"] for r in valid) / len(valid)
            if valid else 0
        )
        grand_tp  += tp
        grand_fn  += fn
        grand_err += errors

        group_summaries[group] = {
            "total": len(group_results),
            "tp": tp, "fn": fn, "errors": errors,
            "tpr": round(tpr, 2),
            "avg_max_violence": round(avg_max, 4)
        }

        print(
            f"  {group:<35} {len(group_results):6d} {tp:5d} {fn:5d} "
            f"{tpr:6.1f}%  {avg_max*100:8.2f}%  {errors:6d}"
        )

    print("  " + "-" * 72)
    grand_total = grand_tp + grand_fn + grand_err
    grand_tpr   = grand_tp / (grand_tp + grand_fn) * 100 if (grand_tp + grand_fn) > 0 else 0
    grand_fnr   = 100 - grand_tpr
    print(
        f"  {'TOTAL':<35} {grand_total:6d} {grand_tp:5d} {grand_fn:5d} "
        f"{grand_tpr:6.1f}%"
    )

    # ----------------------------------------------------------
    # False negative breakdown
    # ----------------------------------------------------------
    all_valid  = [r for r in results if r["predicted"] != "ERROR" and r["max_violence"] is not None]
    false_negs = [r for r in all_valid if not r["correct"]]
    true_pos   = [r for r in all_valid if r["correct"]]

    if false_negs:
        fn_scores = sorted([r["max_violence"] for r in false_negs])
        print(f"\n  False Negatives ({len(false_negs)}):")
        print(f"    Score range: {min(fn_scores)*100:.1f}% – {max(fn_scores)*100:.1f}%  "
              f"avg={sum(fn_scores)/len(fn_scores)*100:.1f}%")
        for lo, hi in [(0,5),(5,10),(10,20),(20,30),(30,40)]:
            c = sum(1 for s in fn_scores if lo/100 <= s < hi/100)
            if c: print(f"    {lo:2d}–{hi:2d}%: {c} videos")

    if true_pos:
        tp_scores = [r["max_violence"] for r in true_pos]
        print(f"\n  True Positives ({len(true_pos)}):")
        print(f"    Score range: {min(tp_scores)*100:.1f}% – {max(tp_scores)*100:.1f}%  "
              f"avg={sum(tp_scores)/len(tp_scores)*100:.1f}%")
        for lo, hi in [(40,50),(50,60),(60,70),(70,80),(80,90),(90,101)]:
            c = sum(1 for s in tp_scores if lo/100 <= s < hi/100)
            if c: print(f"    {lo:2d}–{hi:2d}%: {c} videos")

    # Latency
    latencies = [r["latency_ms"] for r in all_valid]
    if latencies:
        latencies.sort()
        n = len(latencies)
        print(f"\n  Latency (per video, all windows):")
        print(f"    avg={sum(latencies)/n:.0f}ms  "
              f"P50={latencies[n//2]:.0f}ms  "
              f"P95={latencies[int(n*0.95)]:.0f}ms")

    # ----------------------------------------------------------
    # Save JSON
    # ----------------------------------------------------------
    os.makedirs(RESULTS_DIR, exist_ok=True)
    ts       = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = os.path.join(RESULTS_DIR, f"cctv_dataset_eval_{ts}.json")

    output = {
        "timestamp": datetime.datetime.now().isoformat(),
        "config": {
            "threshold": THRESHOLD,
            "window_span_s": WINDOW_SPAN,
            "num_frames": NUM_FRAMES,
            "frame_size": FRAME_SIZE,
            "sampling": "uniform_seek",
            "splits": SPLITS_TO_RUN,
            "folders": FOLDERS_TO_RUN,
        },
        "grand_summary": {
            "total": grand_total,
            "tp": grand_tp,
            "fn": grand_fn,
            "errors": grand_err,
            "tpr_pct": round(grand_tpr, 2),
            "fnr_pct": round(grand_fnr, 2),
        },
        "by_group": group_summaries,
        "per_video": results,
    }

    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    print(f"\n  Results saved: {out_path}")
    print("=" * 70)
    print(f"  OVERALL TPR : {grand_tpr:.1f}%   FNR : {grand_fnr:.1f}%   (threshold = {THRESHOLD})")
    print("=" * 70)


if __name__ == "__main__":
    main()
