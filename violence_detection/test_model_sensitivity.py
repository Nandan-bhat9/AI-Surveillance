"""
KAVACH — Model Sensitivity Tester

Tests the X3D-M violence model with:
  1. Uniform temporal sampling (evenly spaced frames)
  2. Different stride values
  3. Reversed temporal order
  4. Raw logit analysis (bypass softmax)
  5. Per-channel input sensitivity
"""

import os
import time
import json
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

VIDEO_DIR = os.path.join(BASE_DIR, "videos")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

NUM_FRAMES = 16
FRAME_SIZE = 224

MEAN = torch.tensor(
    [0.45, 0.45, 0.45]
).view(3, 1, 1, 1)

STD = torch.tensor(
    [0.225, 0.225, 0.225]
).view(3, 1, 1, 1)


# ============================================================
# MODEL LOADING
# ============================================================

def load_model():
    """Load model and return both the full model and a logits-only version."""

    model = x3d_m(pretrained=False)

    model.blocks[5].proj = nn.Sequential(
        nn.Identity(),
        nn.Linear(2048, 2)
    )

    checkpoint = torch.load(
        MODEL_PATH,
        map_location="cpu",
        weights_only=False
    )

    state_dict = checkpoint["model"]

    clean = OrderedDict()
    for key, value in state_dict.items():
        if key.startswith("backbone."):
            key = key[len("backbone."):]
        clean[key] = value

    model.load_state_dict(clean, strict=True)
    model = model.to(DEVICE)
    model.eval()

    # Create a logits-only version (remove softmax)
    model_logits = x3d_m(pretrained=False)
    model_logits.blocks[5].proj = nn.Sequential(
        nn.Identity(),
        nn.Linear(2048, 2)
    )
    # Replace softmax with identity to get raw logits
    model_logits.blocks[5].activation = nn.Identity()
    model_logits.load_state_dict(clean, strict=True)
    model_logits = model_logits.to(DEVICE)
    model_logits.eval()

    print("✓ Models loaded (softmax + logits)")

    return model, model_logits


# ============================================================
# PREPROCESSING
# ============================================================

def preprocess(frames):
    """Standard preprocessing."""
    processed = []
    for frame in frames:
        frame = cv2.resize(
            frame, (FRAME_SIZE, FRAME_SIZE),
            interpolation=cv2.INTER_LINEAR
        )
        tensor = torch.from_numpy(frame).float() / 255.0
        tensor = tensor.permute(2, 0, 1)
        processed.append(tensor)

    video = torch.stack(processed, dim=1)
    video = (video - MEAN) / STD
    return video.unsqueeze(0)


def read_video(path):
    """Read all frames as RGB."""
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


def infer(model, frames):
    """Run inference and return raw output."""
    tensor = preprocess(frames).to(DEVICE)
    with torch.inference_mode():
        out = model(tensor)
    return out[0].cpu().numpy()


# ============================================================
# TEST 1: UNIFORM TEMPORAL SAMPLING
# ============================================================

def test_uniform_sampling(model, model_logits, frames, video_name):
    """
    Instead of consecutive 16 frames, sample 16 frames
    uniformly spaced across a segment of the video.

    This captures more temporal context per window.
    """

    print("\n" + "=" * 70)
    print(f"TEST 1: UNIFORM TEMPORAL SAMPLING — {video_name}")
    print("=" * 70)

    total = len(frames)

    # Test different segment lengths
    segments = [
        ("Full video", 0, total),
        ("First half", 0, total // 2),
        ("Second half", total // 2, total),
        ("First third", 0, total // 3),
        ("Middle third", total // 3, 2 * total // 3),
        ("Last third", 2 * total // 3, total),
    ]

    results = []

    for name, start, end in segments:
        segment_frames = frames[start:end]

        if len(segment_frames) < NUM_FRAMES:
            continue

        # Uniformly sample 16 frames
        indices = np.linspace(
            0, len(segment_frames) - 1,
            NUM_FRAMES, dtype=int
        )
        sampled = [segment_frames[i] for i in indices]

        prob = infer(model, sampled)
        logits = infer(model_logits, sampled)

        result = {
            "segment": name,
            "range": f"{start}-{end}",
            "prob_nonviolence": float(prob[0]),
            "prob_violence": float(prob[1]),
            "logit_nonviolence": float(logits[0]),
            "logit_violence": float(logits[1]),
        }
        results.append(result)

        print(
            f"  {name:<20} "
            f"frames[{start}:{end}] "
            f"| prob=[{prob[0]:.4f}, {prob[1]:.4f}] "
            f"| logits=[{logits[0]:.4f}, {logits[1]:.4f}]"
        )

    return results


# ============================================================
# TEST 2: STRIDE VARIATIONS
# ============================================================

def test_stride_variations(model, frames, video_name):
    """
    Test different stride values to see if stride
    affects which windows score highest.
    """

    print("\n" + "=" * 70)
    print(f"TEST 2: STRIDE VARIATIONS — {video_name}")
    print("=" * 70)

    strides = [1, 2, 4, 8, 16]
    total = len(frames)

    results = {}

    for stride in strides:

        max_violence = 0.0
        max_window = -1
        max_timestamp = 0.0
        n_windows = 0

        scores = []

        for start in range(
            0, total - NUM_FRAMES + 1, stride
        ):
            clip = frames[start:start + NUM_FRAMES]
            prob = infer(model, clip)
            violence = float(prob[1])
            scores.append(violence)

            if violence > max_violence:
                max_violence = violence
                max_window = n_windows + 1
                max_timestamp = start / 30.0  # approx

            n_windows += 1

        avg_violence = (
            sum(scores) / len(scores)
            if scores else 0.0
        )

        results[stride] = {
            "stride": stride,
            "n_windows": n_windows,
            "max_violence": max_violence,
            "max_window": max_window,
            "avg_violence": avg_violence
        }

        print(
            f"  stride={stride:2d} | "
            f"windows={n_windows:4d} | "
            f"max_violence={max_violence*100:7.4f}% | "
            f"avg_violence={avg_violence*100:7.4f}% | "
            f"peak_at_win={max_window}"
        )

    return results


# ============================================================
# TEST 3: REVERSED TEMPORAL ORDER
# ============================================================

def test_reversed_temporal(model, frames, video_name):
    """
    Test if reversing the temporal order changes predictions.

    If the model is truly analyzing motion/action patterns,
    reversed video should produce different results.
    """

    print("\n" + "=" * 70)
    print(f"TEST 3: REVERSED TEMPORAL ORDER — {video_name}")
    print("=" * 70)

    total = len(frames)
    stride = 8

    forward_scores = []
    reverse_scores = []

    for start in range(
        0, total - NUM_FRAMES + 1, stride
    ):
        clip = frames[start:start + NUM_FRAMES]

        # Forward
        prob_f = infer(model, clip)
        forward_scores.append(float(prob_f[1]))

        # Reversed
        clip_rev = clip[::-1]
        prob_r = infer(model, clip_rev)
        reverse_scores.append(float(prob_r[1]))

    print(f"  Windows tested: {len(forward_scores)}")
    print(
        f"  Forward  — "
        f"max={max(forward_scores)*100:.4f}%  "
        f"avg={sum(forward_scores)/len(forward_scores)*100:.4f}%"
    )
    print(
        f"  Reversed — "
        f"max={max(reverse_scores)*100:.4f}%  "
        f"avg={sum(reverse_scores)/len(reverse_scores)*100:.4f}%"
    )

    # Check per-window difference
    diffs = [
        abs(f - r)
        for f, r in zip(forward_scores, reverse_scores)
    ]
    avg_diff = sum(diffs) / len(diffs)
    max_diff = max(diffs)

    print(
        f"  Avg |forward-reverse| = "
        f"{avg_diff*100:.4f}%"
    )
    print(
        f"  Max |forward-reverse| = "
        f"{max_diff*100:.4f}%"
    )

    if avg_diff < 0.001:
        print(
            "  ⚠ Very small difference — model may "
            "not be using temporal information"
        )

    return {
        "forward_max": max(forward_scores),
        "forward_avg": sum(forward_scores) / len(forward_scores),
        "reverse_max": max(reverse_scores),
        "reverse_avg": sum(reverse_scores) / len(reverse_scores),
        "avg_diff": avg_diff,
        "max_diff": max_diff
    }


# ============================================================
# TEST 4: RAW LOGIT ANALYSIS
# ============================================================

def test_logit_analysis(model_logits, frames, video_name):
    """
    Bypass softmax and examine raw logits.

    If logits are very close together, softmax will produce
    probabilities close to 50%. If logit[0] >> logit[1],
    the model strongly favors non-violence.
    """

    print("\n" + "=" * 70)
    print(f"TEST 4: RAW LOGIT ANALYSIS — {video_name}")
    print("=" * 70)

    stride = 8
    total = len(frames)

    logit_0_values = []
    logit_1_values = []

    for start in range(
        0, total - NUM_FRAMES + 1, stride
    ):
        clip = frames[start:start + NUM_FRAMES]
        logits = infer(model_logits, clip)
        logit_0_values.append(float(logits[0]))
        logit_1_values.append(float(logits[1]))

    print(f"  Windows: {len(logit_0_values)}")

    print(f"\n  Logit 0 (NON-VIOLENCE):")
    print(f"    Mean: {np.mean(logit_0_values):.4f}")
    print(f"    Std : {np.std(logit_0_values):.4f}")
    print(f"    Min : {np.min(logit_0_values):.4f}")
    print(f"    Max : {np.max(logit_0_values):.4f}")

    print(f"\n  Logit 1 (VIOLENCE):")
    print(f"    Mean: {np.mean(logit_1_values):.4f}")
    print(f"    Std : {np.std(logit_1_values):.4f}")
    print(f"    Min : {np.min(logit_1_values):.4f}")
    print(f"    Max : {np.max(logit_1_values):.4f}")

    # Logit differences
    diffs = [
        l0 - l1
        for l0, l1 in zip(logit_0_values, logit_1_values)
    ]

    print(f"\n  Logit difference (L0 - L1):")
    print(f"    Mean: {np.mean(diffs):.4f}")
    print(f"    Std : {np.std(diffs):.4f}")
    print(f"    Min : {np.min(diffs):.4f}")
    print(f"    Max : {np.max(diffs):.4f}")

    if np.mean(diffs) > 3.0:
        print(
            "\n  ⚠ Large logit gap — model has strong "
            "built-in bias toward NON-VIOLENCE"
        )
    elif np.mean(diffs) > 1.0:
        print(
            "\n  ⚠ Moderate logit gap — model leans "
            "toward NON-VIOLENCE"
        )

    return {
        "logit_0_mean": float(np.mean(logit_0_values)),
        "logit_0_std": float(np.std(logit_0_values)),
        "logit_1_mean": float(np.mean(logit_1_values)),
        "logit_1_std": float(np.std(logit_1_values)),
        "diff_mean": float(np.mean(diffs)),
        "diff_min": float(np.min(diffs)),
        "diff_max": float(np.max(diffs)),
    }


# ============================================================
# TEST 5: SINGLE-FRAME REPEATED
# ============================================================

def test_single_frame_repeated(model, frames, video_name):
    """
    Repeat a single frame 16 times to create a static clip.

    This tests whether the model needs temporal variation
    (motion) or can detect violence from appearance alone.
    """

    print("\n" + "=" * 70)
    print(f"TEST 5: SINGLE FRAME REPEATED — {video_name}")
    print("=" * 70)

    total = len(frames)

    # Test every 10th frame
    step = max(1, total // 20)
    max_violence = 0.0
    max_idx = 0

    results = []

    for idx in range(0, total, step):
        # Repeat single frame 16 times
        clip = [frames[idx]] * NUM_FRAMES
        prob = infer(model, clip)
        violence = float(prob[1])

        if violence > max_violence:
            max_violence = violence
            max_idx = idx

        results.append({
            "frame_idx": idx,
            "violence": violence
        })

        print(
            f"  frame[{idx:4d}] → "
            f"violence={violence*100:7.4f}%"
        )

    print(
        f"\n  Peak single-frame violence: "
        f"{max_violence*100:.4f}% "
        f"at frame {max_idx}"
    )

    return {
        "max_violence": max_violence,
        "max_frame_idx": max_idx,
        "results": results
    }


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("KAVACH — MODEL SENSITIVITY TESTER")
    print("=" * 70)
    print(f"Timestamp: {datetime.datetime.now().isoformat()}")
    print(f"Device   : {DEVICE}")

    model, model_logits = load_model()

    # Find videos
    extensions = (".mp4", ".avi", ".mov", ".mkv")
    videos = []

    for f in sorted(os.listdir(VIDEO_DIR)):
        if f.lower().endswith(extensions):
            videos.append(
                os.path.join(VIDEO_DIR, f)
            )

    if not videos:
        print(f"No videos in {VIDEO_DIR}")
        return

    print(f"Found {len(videos)} videos")

    all_results = {}

    for video_path in videos:

        video_name = os.path.splitext(
            os.path.basename(video_path)
        )[0]

        print(
            f"\n\n{'#' * 70}"
            f"\n# Processing: {video_name}"
            f"\n{'#' * 70}"
        )

        frames = read_video(video_path)
        print(f"Read {len(frames)} frames")

        if len(frames) < NUM_FRAMES:
            print("Not enough frames, skipping")
            continue

        video_results = {}

        # Test 1: Uniform sampling
        video_results["uniform_sampling"] = (
            test_uniform_sampling(
                model, model_logits,
                frames, video_name
            )
        )

        # Test 2: Stride variations
        video_results["stride_variations"] = (
            test_stride_variations(
                model, frames, video_name
            )
        )

        # Test 3: Reversed temporal
        video_results["reversed_temporal"] = (
            test_reversed_temporal(
                model, frames, video_name
            )
        )

        # Test 4: Raw logits
        video_results["logit_analysis"] = (
            test_logit_analysis(
                model_logits, frames, video_name
            )
        )

        # Test 5: Single frame repeated
        video_results["single_frame"] = (
            test_single_frame_repeated(
                model, frames, video_name
            )
        )

        all_results[video_name] = video_results

    # Save results
    os.makedirs(RESULTS_DIR, exist_ok=True)

    timestamp = datetime.datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    out_path = os.path.join(
        RESULTS_DIR,
        f"sensitivity_{timestamp}.json"
    )

    # Clean numpy types for JSON
    def clean(obj):
        if isinstance(obj, (np.integer,)):
            return int(obj)
        if isinstance(obj, (np.floating,)):
            return float(obj)
        if isinstance(obj, np.ndarray):
            return obj.tolist()
        if isinstance(obj, dict):
            return {k: clean(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [clean(v) for v in obj]
        return obj

    with open(out_path, "w") as f:
        json.dump(clean(all_results), f, indent=2)

    print(f"\n\nResults saved: {out_path}")

    # ========================================================
    # SUMMARY
    # ========================================================

    print("\n\n" + "=" * 70)
    print("SENSITIVITY TEST SUMMARY")
    print("=" * 70)

    for video_name, vr in all_results.items():
        print(f"\n  {video_name}:")

        # Logit analysis
        la = vr.get("logit_analysis", {})
        if la:
            print(
                f"    Logit gap (L0-L1): "
                f"mean={la['diff_mean']:.2f} "
                f"min={la['diff_min']:.2f} "
                f"max={la['diff_max']:.2f}"
            )

        # Reversed temporal
        rt = vr.get("reversed_temporal", {})
        if rt:
            print(
                f"    Temporal sensitivity: "
                f"avg_diff={rt['avg_diff']*100:.4f}%"
            )

        # Stride
        sv = vr.get("stride_variations", {})
        if sv:
            best_stride = max(
                sv.values(),
                key=lambda x: x["max_violence"]
            )
            print(
                f"    Best stride: {best_stride['stride']} "
                f"(max_violence="
                f"{best_stride['max_violence']*100:.4f}%)"
            )

    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
