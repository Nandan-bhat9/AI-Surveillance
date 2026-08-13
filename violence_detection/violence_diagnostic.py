"""
KAVACH — Stage 1 Violence Detection Diagnostic Tester

Comprehensive standalone diagnostic for the X3D-M violence detection model.

Outputs per-window analysis with:
  - timestamps
  - violence probability
  - prediction
  - inference latency

Video-level statistics:
  - average / P50 / P95 latency
  - model inference FPS
  - max / average violence score
  - percentage of violent windows

Saves results to violence_detection/results/ as JSON and CSV.
Extracts key frames from highest-violence windows for inspection.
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
# 16 frames uniformly sampled from this duration.
WINDOW_SPAN_SECONDS = 2.0

# Stride between windows in seconds.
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
# MODEL CREATION AND LOADING
# ============================================================

def create_model():
    """
    Create X3D-M with the exact architecture matching the checkpoint.

    The checkpoint stores weights with a backbone. prefix and uses
    nn.Sequential(Identity, Linear(2048, 2)) for the projection.

    The default X3D-M blocks[5] has:
      - pool (ProjectedPool)
      - dropout (Dropout p=0.5)
      - proj (Linear 2048 -> 400)
      - activation (Softmax dim=1)
      - output_pool (AdaptiveAvgPool3d)

    We replace only proj. The Softmax activation remains, so the
    model outputs probabilities that sum to 1.0.
    """

    model = x3d_m(pretrained=False)

    model.blocks[5].proj = nn.Sequential(
        nn.Identity(),
        nn.Linear(2048, 2)
    )

    return model


def load_model():
    """Load the checkpoint with strict key matching."""

    print("=" * 70)
    print("KAVACH — VIOLENCE DETECTION DIAGNOSTIC")
    print("=" * 70)
    print(f"Timestamp  : {datetime.datetime.now().isoformat()}")
    print(f"Device     : {DEVICE}")

    if DEVICE.type == "cuda":
        print(
            f"GPU        : "
            f"{torch.cuda.get_device_name(0)}"
        )

    print(f"Model      : {MODEL_PATH}")
    print(f"Threshold  : {THRESHOLD}")
    print(f"Frames     : {NUM_FRAMES}")
    print(f"Window     : {WINDOW_SPAN_SECONDS}s span")
    print(f"Stride     : {WINDOW_STRIDE_SECONDS}s")
    print(f"Frame size : {FRAME_SIZE}")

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

    # Remove backbone. prefix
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

    if result.missing_keys or result.unexpected_keys:
        print("WARNING: Key mismatch detected!")
        if result.missing_keys:
            for k in result.missing_keys:
                print(f"  Missing: {k}")
        if result.unexpected_keys:
            for k in result.unexpected_keys:
                print(f"  Unexpected: {k}")

    model = model.to(DEVICE)
    model.eval()

    print("✓ Checkpoint loaded successfully.")

    # Print architecture verification
    print("\n--- Head architecture ---")
    print(f"  proj       : {model.blocks[5].proj}")
    print(f"  activation : {model.blocks[5].activation}")
    print(f"  dropout    : {model.blocks[5].dropout}")

    return model, checkpoint


# ============================================================
# VIDEO INFORMATION
# ============================================================

def get_video_info(video_path):
    """Read video metadata."""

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
        "duration": duration,
        "aspect_ratio": f"{width}:{height}",
        "orientation": (
            "landscape" if width >= height
            else "portrait"
        )
    }


# ============================================================
# READ ALL FRAMES
# ============================================================

def read_video(video_path):
    """Read all frames as RGB numpy arrays."""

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

        # BGR -> RGB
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
    """
    Preprocess a clip of 16 frames for X3D-M inference.

    Steps:
      1. Resize each frame to 224x224
      2. Convert to float tensor [0, 1]
      3. Permute to C x H x W
      4. Stack into C x T x H x W
      5. Normalize with Kinetics mean/std
      6. Add batch dimension -> B x C x T x H x W
    """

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

        tensor = tensor.permute(2, 0, 1)

        processed.append(tensor)

    # C x T x H x W
    video = torch.stack(processed, dim=1)

    # Normalize
    video = (video - MEAN) / STD

    # B x C x T x H x W
    video = video.unsqueeze(0)

    return video


# ============================================================
# PREDICT ONE WINDOW
# ============================================================

def predict_window(model, frames):
    """Run inference on a single 16-frame window."""

    video_tensor = preprocess_frames(frames)

    video_tensor = video_tensor.to(
        DEVICE,
        non_blocking=True
    )

    if DEVICE.type == "cuda":
        torch.cuda.synchronize()

    start = time.perf_counter()

    with torch.inference_mode():
        output = model(video_tensor)

    if DEVICE.type == "cuda":
        torch.cuda.synchronize()

    elapsed = (
        time.perf_counter() - start
    ) * 1000

    # Model has Softmax in architecture
    # Output is probabilities [non_violence, violence]
    probabilities = output[0]

    non_violence = probabilities[0].item()
    violence = probabilities[1].item()

    prediction = (
        "VIOLENCE"
        if violence >= THRESHOLD
        else "NON-VIOLENCE"
    )

    return {
        "prediction": prediction,
        "violence_prob": violence,
        "non_violence_prob": non_violence,
        "latency_ms": elapsed,
        "raw_output": [non_violence, violence]
    }


# ============================================================
# PERCENTILE CALCULATION
# ============================================================

def percentile(values, p):
    """Calculate the p-th percentile of a list of values."""
    sorted_values = sorted(values)
    k = (len(sorted_values) - 1) * (p / 100.0)
    f = int(k)
    c = f + 1

    if c >= len(sorted_values):
        return sorted_values[f]

    return (
        sorted_values[f] * (c - k)
        + sorted_values[c] * (k - f)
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
    """

    end_frame = min(
        start_frame + span_frames,
        len(all_frames)
    )

    actual_span = end_frame - start_frame

    if actual_span < num_samples:
        clip = list(all_frames[start_frame:end_frame])
        while len(clip) < num_samples:
            clip.append(clip[-1])
        return clip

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
# EXTRACT KEY FRAMES
# ============================================================

def save_key_frames(
    frames,
    window_results,
    video_name,
    video_fps,
    top_n=5
):
    """
    Save frames from the top-N highest violence-scoring windows.
    Saves the middle frame of each window for visual inspection.
    """

    frames_dir = os.path.join(
        RESULTS_DIR,
        f"{video_name}_keyframes"
    )

    os.makedirs(frames_dir, exist_ok=True)

    # Sort windows by violence score descending
    sorted_windows = sorted(
        window_results,
        key=lambda x: x["violence_prob"],
        reverse=True
    )

    saved = []

    for i, w in enumerate(sorted_windows[:top_n]):

        start_frame = w["start_frame"]
        span_frames = int(
            WINDOW_SPAN_SECONDS * video_fps
        )
        mid_frame_idx = start_frame + span_frames // 2

        if mid_frame_idx >= len(frames):
            mid_frame_idx = len(frames) - 1

        # Get the RGB frame and convert to BGR for saving
        frame = frames[mid_frame_idx]
        frame_bgr = cv2.cvtColor(
            frame, cv2.COLOR_RGB2BGR
        )

        filename = (
            f"rank{i+1:02d}_"
            f"win{w['window']:03d}_"
            f"t{w['timestamp']:.1f}s_"
            f"v{w['violence_prob']*100:.1f}pct.jpg"
        )

        path = os.path.join(
            frames_dir, filename
        )

        cv2.imwrite(path, frame_bgr)

        saved.append({
            "rank": i + 1,
            "window": w["window"],
            "timestamp": w["timestamp"],
            "violence_prob": w["violence_prob"],
            "frame_index": mid_frame_idx,
            "file": filename
        })

    print(
        f"\n  Saved {len(saved)} key frames to: "
        f"{frames_dir}"
    )

    return saved


# ============================================================
# ANALYZE ONE VIDEO
# ============================================================

def analyze_video(model, video_path):
    """
    Run full diagnostic analysis on a single video.

    Returns a dict with all results for JSON/CSV export.
    """

    video_name = os.path.splitext(
        os.path.basename(video_path)
    )[0]

    info = get_video_info(video_path)

    print("\n" + "=" * 70)
    print(f"VIDEO: {os.path.basename(video_path)}")
    print("=" * 70)

    # Convert time-based config to frame counts
    span_frames = int(
        WINDOW_SPAN_SECONDS * info["fps"]
    )
    stride_frames = int(
        WINDOW_STRIDE_SECONDS * info["fps"]
    )

    print(f"  Resolution   : {info['width']}x{info['height']}")
    print(f"  Orientation  : {info['orientation']}")
    print(f"  FPS          : {info['fps']:.2f}")
    print(f"  Frames       : {info['frames']}")
    print(f"  Duration     : {info['duration']:.2f} sec")
    print(f"  Sampling     : {NUM_FRAMES} frames uniform from "
          f"{WINDOW_SPAN_SECONDS:.1f}s ({span_frames} frames)")
    print(f"  Stride       : {WINDOW_STRIDE_SECONDS:.1f}s "
          f"({stride_frames} frames)")

    print("\n  Reading video...")

    frames = read_video(video_path)

    actual_frames = len(frames)

    print(f"  Read {actual_frames} frames")

    if actual_frames != info["frames"]:
        print(
            f"  WARNING: Expected {info['frames']} "
            f"but read {actual_frames}"
        )

    if actual_frames < NUM_FRAMES:
        print(
            f"\n  ERROR: Video has only "
            f"{actual_frames} frames, "
            f"need {NUM_FRAMES}"
        )
        return None

    total_windows = max(
        1,
        1 + (actual_frames - span_frames)
        // stride_frames
    )

    print(f"  Temporal windows: {total_windows}")
    print("\n  Running inference...\n")

    # Header
    print(
        f"  {'Win':>5} | "
        f"{'Start':>8} | "
        f"{'End':>8} | "
        f"{'Prediction':<13} | "
        f"{'Violence':>9} | "
        f"{'NonViol':>9} | "
        f"{'Latency':>9}"
    )
    print("  " + "-" * 75)

    window_results = []
    window_number = 0

    for start in range(
        0,
        max(1, actual_frames - span_frames + 1),
        stride_frames
    ):

        window_number += 1
        end = min(start + span_frames, actual_frames)

        # Uniform temporal sampling
        clip = sample_uniform_frames(
            frames, start, span_frames, NUM_FRAMES
        )

        result = predict_window(model, clip)

        timestamp_start = start / info["fps"]
        timestamp_end = end / info["fps"]

        window_data = {
            "window": window_number,
            "start_frame": start,
            "end_frame": end,
            "timestamp": round(timestamp_start, 3),
            "timestamp_end": round(timestamp_end, 3),
            "prediction": result["prediction"],
            "violence_prob": round(
                result["violence_prob"], 6
            ),
            "non_violence_prob": round(
                result["non_violence_prob"], 6
            ),
            "latency_ms": round(
                result["latency_ms"], 3
            )
        }

        window_results.append(window_data)

        print(
            f"  {window_number:5d} | "
            f"{timestamp_start:7.2f}s | "
            f"{timestamp_end:7.2f}s | "
            f"{result['prediction']:<13} | "
            f"{result['violence_prob']*100:8.4f}% | "
            f"{result['non_violence_prob']*100:8.4f}% | "
            f"{result['latency_ms']:7.2f} ms"
        )

    # --------------------------------------------------------
    # COMPUTE STATISTICS
    # --------------------------------------------------------

    violence_scores = [
        w["violence_prob"]
        for w in window_results
    ]

    latencies = [
        w["latency_ms"]
        for w in window_results
    ]

    violence_windows = sum(
        w["prediction"] == "VIOLENCE"
        for w in window_results
    )

    max_violence = max(violence_scores)
    min_violence = min(violence_scores)
    avg_violence = (
        sum(violence_scores)
        / len(violence_scores)
    )

    avg_latency = (
        sum(latencies) / len(latencies)
    )

    p50_latency = percentile(latencies, 50)
    p95_latency = percentile(latencies, 95)
    min_latency = min(latencies)
    max_latency = max(latencies)

    model_fps = 1000.0 / avg_latency

    pct_violent = (
        violence_windows / len(window_results)
    ) * 100

    # Final video-level classification
    final_prediction = (
        "VIOLENCE"
        if max_violence >= THRESHOLD
        else "NON-VIOLENCE"
    )

    # --------------------------------------------------------
    # PRINT STATISTICS
    # --------------------------------------------------------

    print("\n  " + "-" * 75)
    print("  STATISTICS")
    print("  " + "-" * 75)

    print(
        f"  Final prediction     : "
        f"{final_prediction}"
    )
    print(
        f"  Max violence prob    : "
        f"{max_violence * 100:.4f}%"
    )
    print(
        f"  Min violence prob    : "
        f"{min_violence * 100:.4f}%"
    )
    print(
        f"  Avg violence prob    : "
        f"{avg_violence * 100:.4f}%"
    )
    print(
        f"  Violent windows      : "
        f"{violence_windows}/{len(window_results)} "
        f"({pct_violent:.1f}%)"
    )

    print()

    print(
        f"  Avg latency          : "
        f"{avg_latency:.2f} ms"
    )
    print(
        f"  P50 latency          : "
        f"{p50_latency:.2f} ms"
    )
    print(
        f"  P95 latency          : "
        f"{p95_latency:.2f} ms"
    )
    print(
        f"  Min latency          : "
        f"{min_latency:.2f} ms"
    )
    print(
        f"  Max latency          : "
        f"{max_latency:.2f} ms"
    )
    print(
        f"  Model throughput     : "
        f"{model_fps:.2f} FPS "
        f"(inference only)"
    )

    # --------------------------------------------------------
    # SAVE KEY FRAMES
    # --------------------------------------------------------

    key_frames = save_key_frames(
        frames,
        window_results,
        video_name,
        info["fps"],
        top_n=5
    )

    # --------------------------------------------------------
    # BUILD RESULT DICT
    # --------------------------------------------------------

    video_result = {
        "video": os.path.basename(video_path),
        "video_name": video_name,
        "info": {
            "width": info["width"],
            "height": info["height"],
            "fps": info["fps"],
            "frames": actual_frames,
            "duration": round(info["duration"], 3),
            "orientation": info["orientation"]
        },
        "config": {
            "num_frames": NUM_FRAMES,
            "frame_size": FRAME_SIZE,
            "window_span_seconds": WINDOW_SPAN_SECONDS,
            "window_stride_seconds": WINDOW_STRIDE_SECONDS,
            "sampling": "uniform",
            "threshold": THRESHOLD,
            "mean": [0.45, 0.45, 0.45],
            "std": [0.225, 0.225, 0.225]
        },
        "summary": {
            "prediction": final_prediction,
            "max_violence": round(max_violence, 6),
            "min_violence": round(min_violence, 6),
            "avg_violence": round(avg_violence, 6),
            "violent_windows": violence_windows,
            "total_windows": len(window_results),
            "pct_violent": round(pct_violent, 2),
            "avg_latency_ms": round(avg_latency, 3),
            "p50_latency_ms": round(p50_latency, 3),
            "p95_latency_ms": round(p95_latency, 3),
            "min_latency_ms": round(min_latency, 3),
            "max_latency_ms": round(max_latency, 3),
            "model_fps": round(model_fps, 2)
        },
        "windows": window_results,
        "key_frames": key_frames
    }

    return video_result


# ============================================================
# SAVE RESULTS
# ============================================================

def save_results(all_results):
    """Save results as JSON and per-video CSV files."""

    os.makedirs(RESULTS_DIR, exist_ok=True)

    timestamp = datetime.datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    # Save combined JSON
    json_path = os.path.join(
        RESULTS_DIR,
        f"diagnostic_{timestamp}.json"
    )

    with open(json_path, "w") as f:
        json.dump(
            {
                "timestamp": datetime.datetime.now().isoformat(),
                "device": str(DEVICE),
                "gpu": (
                    torch.cuda.get_device_name(0)
                    if DEVICE.type == "cuda"
                    else "N/A"
                ),
                "model_path": MODEL_PATH,
                "videos": all_results
            },
            f,
            indent=2
        )

    print(f"\n  JSON saved: {json_path}")

    # Save per-video CSV with per-window data
    for result in all_results:

        csv_path = os.path.join(
            RESULTS_DIR,
            f"{result['video_name']}_"
            f"{timestamp}.csv"
        )

        with open(csv_path, "w", newline="") as f:

            writer = csv.writer(f)

            writer.writerow([
                "window",
                "start_frame",
                "end_frame",
                "timestamp_start",
                "timestamp_end",
                "prediction",
                "violence_prob",
                "non_violence_prob",
                "latency_ms"
            ])

            for w in result["windows"]:
                writer.writerow([
                    w["window"],
                    w["start_frame"],
                    w["end_frame"],
                    w["timestamp"],
                    w["timestamp_end"],
                    w["prediction"],
                    w["violence_prob"],
                    w["non_violence_prob"],
                    w["latency_ms"]
                ])

        print(f"  CSV saved: {csv_path}")


# ============================================================
# PROJECTION LAYER ANALYSIS
# ============================================================

def analyze_projection_layer(model):
    """
    Analyze the final projection layer weights and bias.

    This tells us what the model has learned about
    discriminating between violence and non-violence.
    """

    print("\n" + "=" * 70)
    print("PROJECTION LAYER ANALYSIS")
    print("=" * 70)

    proj_layer = model.blocks[5].proj[1]

    weight = proj_layer.weight.data.cpu()
    bias = proj_layer.bias.data.cpu()

    print(f"\n  Weight shape: {tuple(weight.shape)}")
    print(f"  Bias shape  : {tuple(bias.shape)}")

    print(f"\n  Bias values:")
    print(f"    Class 0 (NON-VIOLENCE): {bias[0].item():.6f}")
    print(f"    Class 1 (VIOLENCE)    : {bias[1].item():.6f}")
    print(f"    Bias difference (0-1) : {(bias[0] - bias[1]).item():.6f}")

    # Weight statistics per class
    for cls_idx, cls_name in CLASS_NAMES.items():
        w = weight[cls_idx]
        print(f"\n  Weight stats for {cls_name} (class {cls_idx}):")
        print(f"    Mean   : {w.mean().item():.6f}")
        print(f"    Std    : {w.std().item():.6f}")
        print(f"    Min    : {w.min().item():.6f}")
        print(f"    Max    : {w.max().item():.6f}")
        print(f"    L2 norm: {w.norm().item():.6f}")

    # Weight difference between classes
    diff = weight[0] - weight[1]
    print(f"\n  Weight difference (NON-VIOLENCE - VIOLENCE):")
    print(f"    Mean   : {diff.mean().item():.6f}")
    print(f"    Std    : {diff.std().item():.6f}")
    print(f"    L2 norm: {diff.norm().item():.6f}")

    # Cosine similarity between class weight vectors
    cos_sim = torch.nn.functional.cosine_similarity(
        weight[0].unsqueeze(0),
        weight[1].unsqueeze(0)
    ).item()

    print(f"    Cosine similarity: {cos_sim:.6f}")

    # Check for bias toward non-violence
    # If bias[0] >> bias[1], the model is biased toward non-violence
    if bias[0] > bias[1] + 1.0:
        print(
            "\n  ⚠ STRONG BIAS toward NON-VIOLENCE "
            f"(bias diff = {(bias[0] - bias[1]).item():.4f})"
        )
    elif bias[0] > bias[1] + 0.3:
        print(
            "\n  ⚠ Moderate bias toward NON-VIOLENCE "
            f"(bias diff = {(bias[0] - bias[1]).item():.4f})"
        )
    else:
        print(
            "\n  Bias is roughly balanced "
            f"(diff = {(bias[0] - bias[1]).item():.4f})"
        )


# ============================================================
# FIND VIDEOS
# ============================================================

def get_videos():
    """Find all video files in the videos directory."""

    extensions = (
        ".mp4",
        ".avi",
        ".mov",
        ".mkv",
        ".webm"
    )

    videos = []

    if not os.path.isdir(VIDEO_DIR):
        return videos

    for filename in sorted(
        os.listdir(VIDEO_DIR)
    ):
        if filename.lower().endswith(extensions):
            videos.append(
                os.path.join(
                    VIDEO_DIR,
                    filename
                )
            )

    return videos


# ============================================================
# MAIN
# ============================================================

def main():

    model, checkpoint = load_model()

    # Analyze projection layer
    analyze_projection_layer(model)

    # Find videos
    videos = get_videos()

    if not videos:
        print(
            f"\nNo videos found in: {VIDEO_DIR}"
        )
        print(
            "Place fight and normal videos "
            "there and run again."
        )
        return

    print(f"\nFound {len(videos)} video(s):")
    for v in videos:
        print(f"  {os.path.basename(v)}")

    # Analyze each video
    all_results = []

    for video_path in videos:

        result = analyze_video(
            model,
            video_path
        )

        if result:
            all_results.append(result)

    # Save results
    if all_results:
        save_results(all_results)

    # ========================================================
    # FINAL SUMMARY
    # ========================================================

    print("\n\n")
    print("=" * 70)
    print("KAVACH — DIAGNOSTIC SUMMARY")
    print("=" * 70)

    print(
        f"\n  {'Video':<20} "
        f"{'Prediction':<15} "
        f"{'MaxViol':>10} "
        f"{'AvgViol':>10} "
        f"{'ViolWin':>10} "
        f"{'AvgLat':>10} "
        f"{'P50Lat':>10} "
        f"{'P95Lat':>10}"
    )
    print("  " + "-" * 95)

    for r in all_results:
        s = r["summary"]
        print(
            f"  {r['video']:<20} "
            f"{s['prediction']:<15} "
            f"{s['max_violence']*100:9.4f}% "
            f"{s['avg_violence']*100:9.4f}% "
            f"{s['violent_windows']}/{s['total_windows']:>6} "
            f"{s['avg_latency_ms']:8.2f}ms "
            f"{s['p50_latency_ms']:8.2f}ms "
            f"{s['p95_latency_ms']:8.2f}ms"
        )

    print("  " + "-" * 95)

    # ========================================================
    # DIAGNOSTIC OBSERVATIONS
    # ========================================================

    print("\n  OBSERVATIONS:")

    for r in all_results:
        name = r["video_name"]
        s = r["summary"]

        if s["max_violence"] < 0.05:
            print(
                f"\n  ⚠ {name}: Maximum violence "
                f"probability is only "
                f"{s['max_violence']*100:.4f}%."
            )

            if "fight" in name.lower():
                print(
                    f"    This is a FIGHT video "
                    f"but the model detects NO violence."
                )
                print(
                    f"    This is a FALSE NEGATIVE."
                )

    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
