"""
KAVACH — Stage 1 Violence Detection Standalone Prototype

Updated violence_test.py with UNIFORM TEMPORAL SAMPLING.

KEY FINDING: The X3D-M model was trained on uniformly-sampled frames
across longer clips, NOT consecutive frames. When using consecutive
16 frames at 30fps (only 0.53 seconds), the model cannot see enough
temporal context to detect violence. When frames are uniformly sampled
across a window of ~2-5 seconds, the model correctly detects violence
with >94% confidence.

Temporal Sampling Strategy:
  - For each analysis window, define a time span (e.g., 2.0 seconds)
  - Uniformly sample 16 frames across that span
  - This gives the model temporal context across the full action

This is the standard approach for video classification models like
X3D, SlowFast, etc., which are trained with uniform temporal sampling
from Kinetics-style datasets.
"""

import os
import sys
import json
import csv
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
    BASE_DIR,
    "models",
    "final",
    "final_x3d_realtime.pt"
)

VIDEO_DIR = os.path.join(
    BASE_DIR,
    "videos"
)

RESULTS_DIR = os.path.join(
    BASE_DIR,
    "results"
)

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

NUM_FRAMES = 16
FRAME_SIZE = 224

# Model checkpoint configuration
THRESHOLD = 0.40

# Temporal window span in seconds.
# The model needs to see the action across this duration.
# 16 frames uniformly sampled from this span.
WINDOW_SPAN_SECONDS = 2.0

# Stride between windows in seconds.
# Controls how much the analysis windows overlap.
WINDOW_STRIDE_SECONDS = 1.0

# Kinetics-400 preprocessing (standard for X3D)
MEAN = torch.tensor(
    [0.45, 0.45, 0.45]
).view(3, 1, 1, 1)

STD = torch.tensor(
    [0.225, 0.225, 0.225]
).view(3, 1, 1, 1)

CLASS_NAMES = {
    0: "NON-VIOLENCE",
    1: "VIOLENCE"
}


# ============================================================
# MODEL CREATION
# ============================================================

def create_model():
    """
    Create X3D-M with the exact architecture matching the checkpoint.

    The checkpoint stores weights with a backbone. prefix and uses
    nn.Sequential(Identity, Linear(2048, 2)) for the projection.
    The Softmax activation is part of the X3D-M architecture.
    """

    model = x3d_m(pretrained=False)

    model.blocks[5].proj = nn.Sequential(
        nn.Identity(),
        nn.Linear(2048, 2)
    )

    return model


# ============================================================
# MODEL LOADING
# ============================================================

def load_model():

    print("=" * 70)
    print("KAVACH - VIOLENCE VIDEO DETECTION")
    print("=" * 70)

    print(f"Device  : {DEVICE}")

    if DEVICE.type == "cuda":
        print(
            f"GPU     : "
            f"{torch.cuda.get_device_name(0)}"
        )

    print(f"Model   : {MODEL_PATH}")

    if not os.path.isfile(MODEL_PATH):
        raise FileNotFoundError(
            f"Model not found:\n{MODEL_PATH}"
        )

    print("\nCreating X3D-M architecture...")

    model = create_model()

    checkpoint = torch.load(
        MODEL_PATH,
        map_location="cpu",
        weights_only=False
    )

    state_dict = checkpoint["model"]

    clean_state_dict = OrderedDict()

    for key, value in state_dict.items():

        if key.startswith("backbone."):
            key = key[len("backbone."):]

        clean_state_dict[key] = value

    result = model.load_state_dict(
        clean_state_dict,
        strict=True
    )

    print(f"Missing keys   : {len(result.missing_keys)}")
    print(f"Unexpected keys: {len(result.unexpected_keys)}")

    model = model.to(DEVICE)
    model.eval()

    print("[OK] Checkpoint loaded successfully.")

    return model


# ============================================================
# VIDEO INFORMATION
# ============================================================

def get_video_info(video_path):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise RuntimeError(
            f"Could not open video:\n{video_path}"
        )

    fps = cap.get(cv2.CAP_PROP_FPS)

    frame_count = int(
        cap.get(cv2.CAP_PROP_FRAME_COUNT)
    )

    width = int(
        cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    )

    height = int(
        cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    )

    cap.release()

    if fps <= 0:
        fps = 30.0

    duration = frame_count / fps

    return {
        "fps": fps,
        "frames": frame_count,
        "width": width,
        "height": height,
        "duration": duration
    }


# ============================================================
# READ ALL FRAMES
# ============================================================

def read_video(video_path):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise RuntimeError(
            f"Could not open video:\n{video_path}"
        )

    frames = []

    while True:

        success, frame = cap.read()

        if not success:
            break

        # OpenCV gives BGR.
        # Convert to RGB because the model expects RGB.
        frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        frames.append(frame)

    cap.release()

    return frames


# ============================================================
# PREPROCESS 16 FRAMES
# ============================================================

def preprocess_frames(frames):

    processed = []

    for frame in frames:

        frame = cv2.resize(
            frame,
            (FRAME_SIZE, FRAME_SIZE),
            interpolation=cv2.INTER_LINEAR
        )

        tensor = torch.from_numpy(
            frame
        ).float()

        tensor = tensor / 255.0

        tensor = tensor.permute(
            2,
            0,
            1
        )

        processed.append(
            tensor
        )

    # C x T x H x W
    video = torch.stack(
        processed,
        dim=1
    )

    # Normalize
    video = (
        video - MEAN
    ) / STD

    # B x C x T x H x W
    video = video.unsqueeze(0)

    return video


# ============================================================
# RUN ONE WINDOW
# ============================================================

def predict_window(
    model,
    frames
):

    video_tensor = preprocess_frames(
        frames
    )

    video_tensor = video_tensor.to(
        DEVICE,
        non_blocking=True
    )

    if DEVICE.type == "cuda":
        torch.cuda.synchronize()

    start = time.perf_counter()

    with torch.inference_mode():

        output = model(
            video_tensor
        )

    if DEVICE.type == "cuda":
        torch.cuda.synchronize()

    elapsed = (
        time.perf_counter() - start
    ) * 1000

    # Model output is probabilities
    # (Softmax is part of X3D-M architecture)
    probabilities = output[0]

    non_violence = (
        probabilities[0].item()
    )

    violence = (
        probabilities[1].item()
    )

    prediction = (
        "VIOLENCE"
        if violence >= THRESHOLD
        else "NON-VIOLENCE"
    )

    return {
        "prediction": prediction,
        "violence": violence,
        "non_violence": non_violence,
        "latency_ms": elapsed
    }


# ============================================================
# PERCENTILE CALCULATION
# ============================================================

def percentile(values, p):
    """Calculate the p-th percentile."""
    sorted_vals = sorted(values)
    k = (len(sorted_vals) - 1) * (p / 100.0)
    f = int(k)
    c = f + 1
    if c >= len(sorted_vals):
        return sorted_vals[f]
    return (
        sorted_vals[f] * (c - k)
        + sorted_vals[c] * (k - f)
    )


# ============================================================
# UNIFORM TEMPORAL SAMPLING
# ============================================================

def sample_uniform_frames(
    all_frames,
    start_frame,
    span_frames,
    num_samples=16
):
    """
    Uniformly sample num_samples frames from a span.

    This is the standard temporal sampling strategy for
    video classification models (X3D, SlowFast, etc.).

    Instead of taking 16 consecutive frames (0.53s at 30fps),
    we sample 16 frames uniformly from a longer span (e.g., 2s).
    This gives the model temporal context across the full action.

    Args:
        all_frames: List of all video frames.
        start_frame: Starting frame index.
        span_frames: Number of frames in the span.
        num_samples: Number of frames to sample (default 16).

    Returns:
        List of num_samples uniformly sampled frames.
    """

    end_frame = min(
        start_frame + span_frames,
        len(all_frames)
    )

    actual_span = end_frame - start_frame

    if actual_span < num_samples:
        # Not enough frames, use all available
        # and pad by repeating the last frame
        clip = list(all_frames[start_frame:end_frame])
        while len(clip) < num_samples:
            clip.append(clip[-1])
        return clip

    # Uniformly sample indices within the span
    indices = np.linspace(
        0, actual_span - 1,
        num_samples,
        dtype=int
    )

    return [
        all_frames[start_frame + i]
        for i in indices
    ]


# ============================================================
# ANALYZE VIDEO
# ============================================================

def analyze_video(
    model,
    video_path
):

    info = get_video_info(
        video_path
    )

    print("\n" + "=" * 70)
    print(
        f"VIDEO: "
        f"{os.path.basename(video_path)}"
    )
    print("=" * 70)

    print(
        f"Resolution : "
        f"{info['width']}x{info['height']}"
    )

    print(
        f"FPS        : "
        f"{info['fps']:.2f}"
    )

    print(
        f"Frames     : "
        f"{info['frames']}"
    )

    print(
        f"Duration   : "
        f"{info['duration']:.2f} sec"
    )

    # Convert time-based config to frame counts
    span_frames = int(
        WINDOW_SPAN_SECONDS * info["fps"]
    )

    stride_frames = int(
        WINDOW_STRIDE_SECONDS * info["fps"]
    )

    print(
        f"Sampling   : "
        f"{NUM_FRAMES} frames uniformly from "
        f"{WINDOW_SPAN_SECONDS:.1f}s "
        f"({span_frames} frames)"
    )

    print(
        f"Stride     : "
        f"{WINDOW_STRIDE_SECONDS:.1f}s "
        f"({stride_frames} frames)"
    )

    print(
        f"Threshold  : "
        f"{THRESHOLD}"
    )

    print("\nReading video...")

    frames = read_video(
        video_path
    )

    if len(frames) < NUM_FRAMES:

        print(
            f"\nERROR: Video contains only "
            f"{len(frames)} frames."
        )

        return None

    # Calculate windows based on time-based stride
    total_windows = max(
        1,
        1 + (len(frames) - span_frames) // stride_frames
    )

    print(
        f"Temporal windows: "
        f"{total_windows}"
    )

    print("\nRunning inference...\n")

    # Header
    print(
        f"  {'Win':>5} | "
        f"{'Start':>8} | "
        f"{'End':>8} | "
        f"{'Prediction':<13} | "
        f"{'Violence':>9} | "
        f"{'Latency':>9}"
    )
    print("  " + "-" * 68)

    results = []

    window_number = 0

    for start in range(
        0,
        max(1, len(frames) - span_frames + 1),
        stride_frames
    ):

        window_number += 1

        # Uniform temporal sampling
        clip = sample_uniform_frames(
            frames,
            start,
            span_frames,
            NUM_FRAMES
        )

        result = predict_window(
            model,
            clip
        )

        timestamp_start = start / info["fps"]
        timestamp_end = min(
            (start + span_frames) / info["fps"],
            info["duration"]
        )

        results.append(result)

        print(
            f"  {window_number:5d} | "
            f"{timestamp_start:7.2f}s | "
            f"{timestamp_end:7.2f}s | "
            f"{result['prediction']:<13} | "
            f"{result['violence'] * 100:8.4f}% | "
            f"{result['latency_ms']:7.2f} ms"
        )

    # --------------------------------------------------------
    # VIDEO LEVEL STATISTICS
    # --------------------------------------------------------

    violence_scores = [
        r["violence"]
        for r in results
    ]

    latencies = [
        r["latency_ms"]
        for r in results
    ]

    violence_windows = sum(
        r["prediction"] == "VIOLENCE"
        for r in results
    )

    max_violence = max(
        violence_scores
    )

    average_violence = (
        sum(violence_scores)
        / len(violence_scores)
    )

    average_latency = (
        sum(latencies)
        / len(latencies)
    )

    p50_latency = percentile(latencies, 50)
    p95_latency = percentile(latencies, 95)

    model_fps = 1000.0 / average_latency

    pct_violent = (
        violence_windows / len(results)
    ) * 100

    # --------------------------------------------------------
    # Final classification
    #
    # Use maximum violence confidence.
    # This makes it easier to detect a fight that
    # occurs only during part of a longer video.
    # --------------------------------------------------------

    final_prediction = (
        "VIOLENCE"
        if max_violence >= THRESHOLD
        else "NON-VIOLENCE"
    )

    print("\n" + "-" * 70)
    print("FINAL RESULT")
    print("-" * 70)

    print(
        f"Prediction          : "
        f"{final_prediction}"
    )

    print(
        f"Maximum violence    : "
        f"{max_violence * 100:.2f}%"
    )

    print(
        f"Average violence    : "
        f"{average_violence * 100:.2f}%"
    )

    print(
        f"Violence windows    : "
        f"{violence_windows}/"
        f"{len(results)} "
        f"({pct_violent:.1f}%)"
    )

    print(
        f"Average latency     : "
        f"{average_latency:.2f} ms"
    )

    print(
        f"P50 latency         : "
        f"{p50_latency:.2f} ms"
    )

    print(
        f"P95 latency         : "
        f"{p95_latency:.2f} ms"
    )

    print(
        f"Model throughput    : "
        f"{model_fps:.2f} FPS "
        f"(inference only)"
    )

    print("=" * 70)

    return {
        "video": os.path.basename(
            video_path
        ),
        "prediction": final_prediction,
        "max_violence": max_violence,
        "average_violence": average_violence,
        "violence_windows": violence_windows,
        "total_windows": len(results),
        "pct_violent": pct_violent,
        "average_latency_ms": average_latency,
        "p50_latency_ms": p50_latency,
        "p95_latency_ms": p95_latency,
        "model_fps": model_fps
    }


# ============================================================
# FIND VIDEOS
# ============================================================

def get_videos():

    extensions = (
        ".mp4",
        ".avi",
        ".mov",
        ".mkv",
        ".webm"
    )

    videos = []

    for filename in sorted(
        os.listdir(VIDEO_DIR)
    ):

        if filename.lower().endswith(
            extensions
        ):

            videos.append(
                os.path.join(
                    VIDEO_DIR,
                    filename
                )
            )

    return videos


# ============================================================
# SAVE RESULTS
# ============================================================

def save_results(all_results):
    """Save results to JSON in the results directory."""

    os.makedirs(RESULTS_DIR, exist_ok=True)

    timestamp = datetime.datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    json_path = os.path.join(
        RESULTS_DIR,
        f"test_results_{timestamp}.json"
    )

    output = {
        "timestamp": datetime.datetime.now().isoformat(),
        "device": str(DEVICE),
        "config": {
            "num_frames": NUM_FRAMES,
            "frame_size": FRAME_SIZE,
            "threshold": THRESHOLD,
            "window_span_seconds": WINDOW_SPAN_SECONDS,
            "window_stride_seconds": WINDOW_STRIDE_SECONDS,
            "sampling": "uniform",
            "mean": [0.45, 0.45, 0.45],
            "std": [0.225, 0.225, 0.225]
        },
        "results": all_results
    }

    with open(json_path, "w") as f:
        json.dump(output, f, indent=2)

    print(f"\nResults saved: {json_path}")


# ============================================================
# MAIN
# ============================================================

def main():

    model = load_model()

    videos = get_videos()

    if not videos:

        print(
            "\nNo videos found in:"
        )

        print(
            VIDEO_DIR
        )

        print(
            "\nPlace your fight and normal "
            "videos there and run again."
        )

        return

    print(
        f"\nFound {len(videos)} video(s)."
    )

    all_results = []

    for video_path in videos:

        result = analyze_video(
            model,
            video_path
        )

        if result:
            all_results.append(
                result
            )

    # Save results
    save_results(all_results)

    # ========================================================
    # SUMMARY
    # ========================================================

    print("\n\n")
    print("=" * 70)
    print("KAVACH - VIDEO TEST SUMMARY")
    print("=" * 70)

    print(
        f"\n  {'Video':<20} "
        f"{'Prediction':<15} "
        f"{'MaxViol':>10} "
        f"{'AvgViol':>10} "
        f"{'ViolWin':>10} "
        f"{'AvgLat':>10}"
    )
    print("  " + "-" * 75)

    for result in all_results:

        print(
            f"  {result['video']:<20} "
            f"{result['prediction']:<15} "
            f"{result['max_violence']*100:9.2f}% "
            f"{result['average_violence']*100:9.2f}% "
            f"{result['violence_windows']}"
            f"/{result['total_windows']:>6} "
            f"{result['average_latency_ms']:8.2f}ms"
        )

    print("  " + "-" * 75)

    print(
        f"\n  Sampling: {NUM_FRAMES} frames "
        f"uniform from {WINDOW_SPAN_SECONDS:.1f}s window, "
        f"stride {WINDOW_STRIDE_SECONDS:.1f}s"
    )

    print("=" * 70)


if __name__ == "__main__":
    main()