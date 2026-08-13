"""
KAVACH — Validation Pipeline

Tests the X3D-M violence detection model on all available
videos (original + validation set) and reports:

  - Per-video classification correctness
  - False positive rate (FPR) on known non-violent videos
  - Detection confidence distribution
  - Threshold sensitivity analysis

This establishes baseline performance metrics before
KAVACH integration.
"""

import os
import sys
import json
import time
import datetime

import cv2
import numpy as np
import torch
import torch.nn as nn
from collections import OrderedDict
from pytorchvideo.models.hub import x3d_m


# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "final",
    "final_x3d_realtime.pt"
)

RESULTS_DIR = os.path.join(BASE_DIR, "results")

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

NUM_FRAMES = 16
FRAME_SIZE = 224
THRESHOLD = 0.40
WINDOW_SPAN_SECONDS = 2.0
WINDOW_STRIDE_SECONDS = 1.0

MEAN = torch.tensor([0.45, 0.45, 0.45]).view(3, 1, 1, 1)
STD = torch.tensor([0.225, 0.225, 0.225]).view(3, 1, 1, 1)


# ============================================================
# VIDEO DEFINITIONS
# ============================================================

# Define test videos with their ground truth labels
# True = violence expected, False = non-violence expected

TEST_VIDEOS = [
    # Original test videos
    {
        "path": os.path.join(BASE_DIR, "videos", "fight.mp4"),
        "label": True,
        "category": "violence",
        "description": "Street fight (portrait, 478x854, 30fps)"
    },
    {
        "path": os.path.join(BASE_DIR, "videos", "normal.mp4"),
        "label": False,
        "category": "normal",
        "description": "People walking in public space (1280x720, 25fps)"
    },

    # Validation - normal activity
    {
        "path": os.path.join(
            BASE_DIR, "videos", "validation",
            "normal_street_walk.mp4"
        ),
        "label": False,
        "category": "normal",
        "description": "People walking on street (1920x1080, 24fps)"
    },
    {
        "path": os.path.join(
            BASE_DIR, "videos", "validation",
            "normal_crowd.mp4"
        ),
        "label": False,
        "category": "normal",
        "description": "Crowd scene (2560x1440, 25fps)"
    },
    {
        "path": os.path.join(
            BASE_DIR, "videos", "validation",
            "normal_office.mp4"
        ),
        "label": False,
        "category": "normal",
        "description": "Office environment"
    },
    {
        "path": os.path.join(
            BASE_DIR, "videos", "validation",
            "normal_park.mp4"
        ),
        "label": False,
        "category": "normal",
        "description": "Park scene"
    },
    {
        "path": os.path.join(
            BASE_DIR, "videos", "validation",
            "normal_traffic.mp4"
        ),
        "label": False,
        "category": "normal",
        "description": "Traffic / street scene"
    },
    {
        "path": os.path.join(
            BASE_DIR, "videos", "validation",
            "normal_mall.mp4"
        ),
        "label": False,
        "category": "normal",
        "description": "Mall / indoor retail"
    },

    # Edge cases - fast movement but NOT violence
    # These are critical for false positive testing
    {
        "path": os.path.join(
            BASE_DIR, "videos", "validation",
            "edge_sport_boxing_training.mp4"
        ),
        "label": False,
        "category": "edge_case",
        "description": "Boxing training (fast, combative-looking, but training)"
    },
    {
        "path": os.path.join(
            BASE_DIR, "videos", "validation",
            "edge_kids_playing.mp4"
        ),
        "label": False,
        "category": "edge_case",
        "description": "Kids playing actively"
    },
    {
        "path": os.path.join(
            BASE_DIR, "videos", "validation",
            "edge_concert_crowd.mp4"
        ),
        "label": False,
        "category": "edge_case",
        "description": "Concert crowd with intense movement"
    },
    {
        "path": os.path.join(
            BASE_DIR, "videos", "validation",
            "edge_martial_arts.mp4"
        ),
        "label": False,
        "category": "edge_case",
        "description": "Martial arts practice/demo"
    },
]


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
    for key, value in checkpoint["model"].items():
        if key.startswith("backbone."):
            key = key[len("backbone."):]
        clean[key] = value

    model.load_state_dict(clean, strict=True)
    model = model.to(DEVICE)
    model.eval()
    return model


# ============================================================
# VIDEO PROCESSING
# ============================================================

def read_video(path):
    cap = cv2.VideoCapture(path)
    frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(
            cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        )
    cap.release()
    return frames


def get_video_info(path):
    cap = cv2.VideoCapture(path)
    info = {
        "fps": cap.get(cv2.CAP_PROP_FPS),
        "frames": int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
        "width": int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        "height": int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
    }
    cap.release()
    if info["fps"] <= 0:
        info["fps"] = 30.0
    info["duration"] = info["frames"] / info["fps"]
    return info


def sample_uniform_frames(all_frames, start, span, n=16):
    end = min(start + span, len(all_frames))
    actual = end - start
    if actual < n:
        clip = list(all_frames[start:end])
        while len(clip) < n:
            clip.append(clip[-1])
        return clip
    indices = np.linspace(0, actual - 1, n, dtype=int)
    return [all_frames[start + i] for i in indices]


def preprocess(frames):
    processed = []
    for f in frames:
        f = cv2.resize(f, (FRAME_SIZE, FRAME_SIZE))
        t = torch.from_numpy(f).float() / 255.0
        t = t.permute(2, 0, 1)
        processed.append(t)
    video = torch.stack(processed, dim=1)
    video = (video - MEAN) / STD
    return video.unsqueeze(0)


def predict(model, frames):
    tensor = preprocess(frames).to(DEVICE)
    with torch.inference_mode():
        out = model(tensor)
    return {
        "violence": out[0][1].item(),
        "non_violence": out[0][0].item()
    }


# ============================================================
# ANALYZE VIDEO
# ============================================================

def analyze_video(model, video_def):
    path = video_def["path"]
    expected_violence = video_def["label"]

    if not os.path.exists(path):
        return None

    info = get_video_info(path)
    frames = read_video(path)

    if len(frames) < NUM_FRAMES:
        return None

    span_frames = int(WINDOW_SPAN_SECONDS * info["fps"])
    stride_frames = int(WINDOW_STRIDE_SECONDS * info["fps"])

    window_scores = []

    for start in range(
        0,
        max(1, len(frames) - span_frames + 1),
        stride_frames
    ):
        clip = sample_uniform_frames(
            frames, start, span_frames, NUM_FRAMES
        )
        result = predict(model, clip)
        window_scores.append(result["violence"])

    max_violence = max(window_scores)
    avg_violence = sum(window_scores) / len(window_scores)
    predicted_violence = max_violence >= THRESHOLD

    violent_windows = sum(
        s >= THRESHOLD for s in window_scores
    )

    correct = predicted_violence == expected_violence

    return {
        "video": os.path.basename(path),
        "description": video_def["description"],
        "expected": "VIOLENCE" if expected_violence else "NON-VIOLENCE",
        "predicted": "VIOLENCE" if predicted_violence else "NON-VIOLENCE",
        "correct": correct,
        "max_violence": round(max_violence, 6),
        "avg_violence": round(avg_violence, 6),
        "violent_windows": violent_windows,
        "total_windows": len(window_scores),
        "resolution": f"{info['width']}x{info['height']}",
        "fps": info["fps"],
        "duration": round(info["duration"], 2),
        "all_scores": [round(s, 6) for s in window_scores]
    }


# ============================================================
# THRESHOLD ANALYSIS
# ============================================================

def threshold_analysis(all_results):
    """
    Test how different thresholds affect classification.
    """

    print("\n" + "=" * 70)
    print("THRESHOLD SENSITIVITY ANALYSIS")
    print("=" * 70)

    thresholds = [
        0.10, 0.20, 0.30, 0.35,
        0.40, 0.45, 0.50, 0.60,
        0.70, 0.80, 0.90
    ]

    print(
        f"\n  {'Thresh':>8} | "
        f"{'TP':>4} | "
        f"{'TN':>4} | "
        f"{'FP':>4} | "
        f"{'FN':>4} | "
        f"{'Acc':>7} | "
        f"{'Prec':>7} | "
        f"{'Recall':>7} | "
        f"{'F1':>7}"
    )
    print("  " + "-" * 72)

    best_f1 = 0
    best_threshold = 0.40

    for t in thresholds:
        tp = 0
        tn = 0
        fp = 0
        fn = 0

        for r in all_results:
            expected = r["expected"] == "VIOLENCE"
            predicted = r["max_violence"] >= t

            if expected and predicted:
                tp += 1
            elif not expected and not predicted:
                tn += 1
            elif not expected and predicted:
                fp += 1
            elif expected and not predicted:
                fn += 1

        total = tp + tn + fp + fn
        acc = (tp + tn) / total if total > 0 else 0
        prec = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0
        f1 = (
            2 * prec * recall / (prec + recall)
            if (prec + recall) > 0 else 0
        )

        marker = " <-- current" if abs(t - THRESHOLD) < 0.001 else ""
        if f1 > best_f1:
            best_f1 = f1
            best_threshold = t

        print(
            f"  {t:8.2f} | "
            f"{tp:4d} | "
            f"{tn:4d} | "
            f"{fp:4d} | "
            f"{fn:4d} | "
            f"{acc*100:6.1f}% | "
            f"{prec*100:6.1f}% | "
            f"{recall*100:6.1f}% | "
            f"{f1*100:6.1f}%"
            f"{marker}"
        )

    print(
        f"\n  Best threshold: {best_threshold:.2f} "
        f"(F1 = {best_f1*100:.1f}%)"
    )
    print(
        f"  Note: This is based on only "
        f"{len(all_results)} videos. "
        f"More data needed for reliable calibration."
    )


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("KAVACH - VALIDATION PIPELINE")
    print("=" * 70)
    print(f"Timestamp: {datetime.datetime.now().isoformat()}")
    print(f"Device   : {DEVICE}")
    if DEVICE.type == "cuda":
        print(f"GPU      : {torch.cuda.get_device_name(0)}")
    print(f"Threshold: {THRESHOLD}")
    print(f"Window   : {WINDOW_SPAN_SECONDS}s, stride {WINDOW_STRIDE_SECONDS}s")
    print(f"Sampling : {NUM_FRAMES} frames uniform")

    model = load_model()
    print("[OK] Model loaded\n")

    # Find available test videos
    available = []
    for v in TEST_VIDEOS:
        if os.path.exists(v["path"]):
            available.append(v)
            print(f"  [FOUND] {os.path.basename(v['path'])}")
        else:
            print(f"  [MISS]  {os.path.basename(v['path'])}")

    if not available:
        print("\nNo test videos found!")
        return

    print(f"\n{len(available)} videos available for testing\n")

    # Run analysis
    all_results = []
    for v in available:
        print(f"Testing: {os.path.basename(v['path'])}...")
        result = analyze_video(model, v)
        if result:
            all_results.append(result)

    # ========================================================
    # RESULTS TABLE
    # ========================================================

    print("\n" + "=" * 70)
    print("CLASSIFICATION RESULTS")
    print("=" * 70)

    print(
        f"\n  {'Video':<30} "
        f"{'Expected':<15} "
        f"{'Predicted':<15} "
        f"{'MaxViol':>10} "
        f"{'Result':>8}"
    )
    print("  " + "-" * 78)

    correct = 0
    total = len(all_results)

    for r in all_results:
        status = "OK" if r["correct"] else "WRONG"
        icon = "[+]" if r["correct"] else "[X]"

        print(
            f"  {r['video']:<30} "
            f"{r['expected']:<15} "
            f"{r['predicted']:<15} "
            f"{r['max_violence']*100:9.2f}% "
            f"  {icon}"
        )

        if r["correct"]:
            correct += 1

    print("  " + "-" * 78)

    accuracy = (correct / total) * 100 if total > 0 else 0

    print(
        f"\n  Accuracy: {correct}/{total} "
        f"({accuracy:.1f}%)"
    )

    # ========================================================
    # FPR / FNR
    # ========================================================

    true_violence = [
        r for r in all_results
        if r["expected"] == "VIOLENCE"
    ]

    true_normal = [
        r for r in all_results
        if r["expected"] == "NON-VIOLENCE"
    ]

    tp = sum(
        r["predicted"] == "VIOLENCE"
        for r in true_violence
    )
    fn = sum(
        r["predicted"] == "NON-VIOLENCE"
        for r in true_violence
    )
    tn = sum(
        r["predicted"] == "NON-VIOLENCE"
        for r in true_normal
    )
    fp = sum(
        r["predicted"] == "VIOLENCE"
        for r in true_normal
    )

    print(f"\n  Violence videos : {len(true_violence)}")
    print(f"  Normal videos   : {len(true_normal)}")
    print(f"\n  TP: {tp}  FN: {fn}")
    print(f"  FP: {fp}  TN: {tn}")

    tpr = tp / (tp + fn) if (tp + fn) > 0 else 0
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0
    fnr = fn / (tp + fn) if (tp + fn) > 0 else 0

    print(f"\n  True Positive Rate  : {tpr*100:.1f}%")
    print(f"  False Positive Rate : {fpr*100:.1f}%")
    print(f"  False Negative Rate : {fnr*100:.1f}%")

    # ========================================================
    # THRESHOLD ANALYSIS
    # ========================================================

    threshold_analysis(all_results)

    # ========================================================
    # SAVE RESULTS
    # ========================================================

    os.makedirs(RESULTS_DIR, exist_ok=True)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

    output = {
        "timestamp": datetime.datetime.now().isoformat(),
        "config": {
            "threshold": THRESHOLD,
            "window_span_s": WINDOW_SPAN_SECONDS,
            "stride_s": WINDOW_STRIDE_SECONDS,
            "num_frames": NUM_FRAMES,
            "frame_size": FRAME_SIZE,
            "sampling": "uniform"
        },
        "summary": {
            "total_videos": total,
            "correct": correct,
            "accuracy": accuracy,
            "tp": tp, "tn": tn, "fp": fp, "fn": fn,
            "tpr": round(tpr, 4),
            "fpr": round(fpr, 4),
            "fnr": round(fnr, 4)
        },
        "per_video": all_results
    }

    path = os.path.join(
        RESULTS_DIR,
        f"validation_{timestamp}.json"
    )

    with open(path, "w") as f:
        json.dump(output, f, indent=2)

    print(f"\n  Results saved: {path}")

    print("\n" + "=" * 70)
    print(
        "  NOTE: These metrics are based on a very small "
        "test set."
    )
    print(
        "  More videos are needed for statistically "
        "reliable FPR/FNR estimates."
    )
    print("=" * 70)


if __name__ == "__main__":
    main()
