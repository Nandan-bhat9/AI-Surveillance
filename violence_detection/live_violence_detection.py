"""
KAVACH — Live Real-Time Violence Detection

Runs the fine-tuned X3D-M model live on a Webcam, RTSP IP Camera stream,
or live video file with a real-time HUD overlay.

Features:
  - Real-time sliding window (2.0s rolling buffer, 16 uniformly sampled frames)
  - Ultra-fast GPU inference (~12-15ms per window)
  - Live HUD banner (Green = Normal, Flashing Red = Violence Alert)
  - Real-time FPS, latency, and confidence score meter
  - Press 'q' to quit

Usage:
  python live_violence_detection.py                  # Default: Webcam (device 0)
  python live_violence_detection.py --source 0       # Webcam 0
  python live_violence_detection.py --source 1       # Webcam 1
  python live_violence_detection.py --source rtsp://admin:pass@192.168.1.100:554/stream1
  python live_violence_detection.py --source videos/fight.mp4
"""

import os
import sys
import time
import argparse
from collections import deque, OrderedDict

import cv2
import numpy as np
import torch
import torch.nn as nn
from pytorchvideo.models.hub import x3d_m


# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "final", "final_x3d_realtime.pt"
)

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

NUM_FRAMES = 16
FRAME_SIZE = 224
THRESHOLD = 0.75

# Temporal window span in seconds (buffer duration)
WINDOW_SPAN_SECONDS = 2.0

# Preprocessing constants (Kinetics-400)
MEAN = torch.tensor([0.45, 0.45, 0.45]).view(3, 1, 1, 1)
STD  = torch.tensor([0.225, 0.225, 0.225]).view(3, 1, 1, 1)


# ============================================================
# MODEL LOADING
# ============================================================

def create_model():
    model = x3d_m(pretrained=False)
    model.blocks[5].proj = nn.Sequential(
        nn.Identity(),
        nn.Linear(2048, 2)
    )
    return model


def load_model():
    if not os.path.isfile(MODEL_PATH):
        raise FileNotFoundError(f"Model checkpoint not found at:\n{MODEL_PATH}")

    model = create_model()
    checkpoint = torch.load(MODEL_PATH, map_location="cpu", weights_only=False)

    state_dict = checkpoint["model"]
    clean_state_dict = OrderedDict()

    for key, value in state_dict.items():
        if key.startswith("backbone."):
            key = key[len("backbone."):]
        clean_state_dict[key] = value

    model.load_state_dict(clean_state_dict, strict=True)
    model = model.to(DEVICE)
    model.eval()
    return model


# ============================================================
# PREPROCESSING & INFERENCE
# ============================================================

def preprocess_clip(frames):
    """
    Preprocess a list of 16 RGB numpy frames into tensor [1, 3, 16, 224, 224].
    """
    processed = []
    for frame in frames:
        resized = cv2.resize(frame, (FRAME_SIZE, FRAME_SIZE), interpolation=cv2.INTER_LINEAR)
        tensor = torch.from_numpy(resized).float() / 255.0
        tensor = tensor.permute(2, 0, 1)
        processed.append(tensor)

    # 3 x T x H x W
    video = torch.stack(processed, dim=1)

    # Normalize
    video = (video - MEAN) / STD
    return video.unsqueeze(0)


@torch.inference_mode()
def predict_live_window(model, frames_clip):
    """Run inference on 16 frames clip."""
    video_tensor = preprocess_clip(frames_clip).to(DEVICE, non_blocking=True)

    if DEVICE.type == "cuda":
        torch.cuda.synchronize()
    start_time = time.perf_counter()

    output = model(video_tensor)

    if DEVICE.type == "cuda":
        torch.cuda.synchronize()
    latency_ms = (time.perf_counter() - start_time) * 1000.0

    probs = output[0]
    non_violence = probs[0].item()
    violence = probs[1].item()

    return violence, non_violence, latency_ms


# ============================================================
# HUD / OVERLAY DRAWING
# ============================================================

def draw_hud(frame, violence_prob, is_alert, latency_ms, fps, buffer_fill):
    """Draw real-time status banner and score gauge on the frame."""
    h, w = frame.shape[:2]

    # Dynamic status bar color
    if is_alert:
        # Flashing red header
        banner_color = (0, 0, 220) if int(time.time() * 4) % 2 == 0 else (0, 0, 160)
        status_text = "ALERT: VIOLENCE DETECTED!"
        text_color = (255, 255, 255)
    elif buffer_fill < 1.0:
        banner_color = (50, 50, 50)
        status_text = f"BUFFERING... ({int(buffer_fill * 100)}%)"
        text_color = (200, 200, 200)
    else:
        banner_color = (30, 140, 30)
        status_text = "NORMAL — SECURE"
        text_color = (255, 255, 255)

    # Top Banner
    banner_height = int(h * 0.11)
    cv2.rectangle(frame, (0, 0), (w, banner_height), banner_color, -1)

    # Header title
    cv2.putText(
        frame,
        f"KAVACH REAL-TIME SURVEILLANCE | {status_text}",
        (15, int(banner_height * 0.6)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        text_color,
        2,
        cv2.LINE_AA
    )

    # Score Bar (bottom left)
    gauge_x, gauge_y, gauge_w, gauge_h = 20, h - 50, 240, 20
    cv2.rectangle(frame, (gauge_x - 5, gauge_y - 25), (gauge_x + gauge_w + 5, gauge_y + gauge_h + 20), (0, 0, 0), -1)

    # Score bar fill
    fill_w = int(gauge_w * min(1.0, violence_prob))
    bar_col = (0, 0, 255) if violence_prob >= THRESHOLD else (0, 220, 0)
    cv2.rectangle(frame, (gauge_x, gauge_y), (gauge_x + fill_w, gauge_y + gauge_h), bar_col, -1)
    cv2.rectangle(frame, (gauge_x, gauge_y), (gauge_x + gauge_w, gauge_y + gauge_h), (255, 255, 255), 1)

    # Threshold line
    thresh_x = gauge_x + int(gauge_w * THRESHOLD)
    cv2.line(frame, (thresh_x, gauge_y - 3), (thresh_x, gauge_y + gauge_h + 3), (255, 255, 0), 2)

    # Score text
    cv2.putText(
        frame,
        f"Violence Confidence: {violence_prob * 100:.1f}%",
        (gauge_x, gauge_y - 8),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        (255, 255, 255),
        1,
        cv2.LINE_AA
    )

    # Performance Stats (bottom right)
    stats_str = f"FPS: {fps:.1f} | Latency: {latency_ms:.1f}ms | Device: {DEVICE.type.upper()}"
    cv2.putText(
        frame,
        stats_str,
        (w - 360, h - 15),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        (220, 220, 220),
        1,
        cv2.LINE_AA
    )

    return frame


# ============================================================
# MAIN LIVE LOOP
# ============================================================

def run_live(source=0):
    print("=" * 70)
    print("KAVACH — LIVE REAL-TIME VIOLENCE DETECTION")
    print("=" * 70)
    print(f"Device    : {DEVICE}")
    if DEVICE.type == "cuda":
        print(f"GPU       : {torch.cuda.get_device_name(0)}")

    print(f"Source    : {source}")
    print(f"Threshold : {THRESHOLD}")
    print(f"Window    : {WINDOW_SPAN_SECONDS}s rolling buffer ({NUM_FRAMES} uniform samples)")
    print("-" * 70)

    # Load model
    print("\nLoading model checkpoint...")
    model = load_model()
    print("[OK] Model loaded successfully.")

    # Open video source
    print(f"\nOpening video feed: {source} ...")

    # Handle numeric device index vs file/RTSP URL
    source_arg = int(source) if str(source).isdigit() else source
    cap = cv2.VideoCapture(source_arg)

    if not cap.isOpened():
        print(f"\n[ERROR] Could not open video source: {source}")
        print("If using webcam, verify camera connection or index (0, 1).")
        print("If using RTSP/file, verify the URL/path.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0 or np.isnan(fps):
        fps = 30.0

    buffer_size = int(WINDOW_SPAN_SECONDS * fps)
    frame_buffer = deque(maxlen=buffer_size)

    print(f"[OK] Stream opened. Video FPS: {fps:.1f}, Buffer size: {buffer_size} frames.")
    print("Press 'q' in the window to quit.\n")

    current_violence_prob = 0.0
    current_latency_ms = 0.0
    is_alert = False

    frame_count = 0
    start_time = time.time()
    display_fps = 0.0

    # How often to run inference (e.g. every 15 frames = ~0.5s at 30fps)
    inference_stride = max(1, int(fps * 0.5))

    while True:
        ret, frame = cap.read()
        if not ret:
            # If reading from file, loop back to start; if live stream, stop
            if isinstance(source_arg, str) and os.path.isfile(source_arg):
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                continue
            else:
                print("\n[INFO] End of stream or connection lost.")
                break

        frame_count += 1

        # Store frame in RGB format for processing
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_buffer.append(frame_rgb)

        buffer_fill = len(frame_buffer) / buffer_size

        # Run inference whenever we have enough buffer & hit stride
        if len(frame_buffer) >= NUM_FRAMES and (frame_count % inference_stride == 0):
            # Uniformly sample 16 frames from current buffer
            buffer_list = list(frame_buffer)
            indices = np.linspace(0, len(buffer_list) - 1, NUM_FRAMES, dtype=int)
            clip_frames = [buffer_list[i] for i in indices]

            # Model inference
            current_violence_prob, _, current_latency_ms = predict_live_window(model, clip_frames)
            is_alert = current_violence_prob >= THRESHOLD

        # Calculate FPS
        if frame_count % 15 == 0:
            elapsed = time.time() - start_time
            display_fps = 15.0 / elapsed if elapsed > 0 else fps
            start_time = time.time()

        # Render HUD overlay on display frame
        display_frame = draw_hud(
            frame,
            current_violence_prob,
            is_alert,
            current_latency_ms,
            display_fps,
            buffer_fill
        )

        # Show live frame
        cv2.imshow("KAVACH — Live Real-Time Violence Surveillance", display_frame)

        # Keyboard quit
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == 27:
            print("\n[INFO] User requested exit.")
            break

    cap.release()
    cv2.destroyAllWindows()
    print("[OK] Live session closed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="KAVACH Live Real-Time Violence Detection")
    parser.add_argument(
        "--source",
        type=str,
        default="0",
        help="Video source: 0 for webcam, RTSP URL, or video file path (default: 0)"
    )
    args = parser.parse_args()

    run_live(args.source)
