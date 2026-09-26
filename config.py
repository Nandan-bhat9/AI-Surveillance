"""
Global Configuration Settings for AI Surveillance Platform
"""

import os
import torch

# ==========================
# CAMERA SETTINGS
# ==========================
# 0 = Webcam
# "video.mp4" = Video file
# "rtsp://..." = RTSP stream
VIDEO_SOURCE = 0

# ==========================
# STREAM PERFORMANCE SETTINGS
# ==========================
# Maximum frames per second the capture thread processes.
# Lower = less CPU.  15 is a good balance for RTSP surveillance streams.
# Set to 0 to disable the cap (full source rate).
STREAM_TARGET_FPS: float = 15.0

# Scale factor applied to each frame before AI inference and JPEG encode.
# 1.0 = no resize, 0.75 = 75% size (halves pixel count relative to full res).
# Reduces CPU usage significantly for high-res (1080p+) RTSP streams.
STREAM_SCALE: float = 1.0

# JPEG quality for the MJPEG stream sent to the browser (1-100).
# 70 gives good visual quality at ~60% the size of quality=100.
STREAM_JPEG_QUALITY: int = 70


# ==========================
# MODEL SETTINGS
# ==========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "weapon.pt")
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# ==========================
# DETECTION SETTINGS
# ==========================
CONFIDENCE_THRESHOLD = 0.60

# ==========================
# STORAGE SETTINGS
# ==========================
SNAPSHOT_FOLDER = os.path.join(BASE_DIR, "storage", "snapshots")
if not os.path.isdir(SNAPSHOT_FOLDER):
    os.makedirs(SNAPSHOT_FOLDER, exist_ok=True)

# ==========================
# DISPLAY SETTINGS
# ==========================
WINDOW_NAME = "AI Surveillance Platform"
SHOW_FPS = True

# ==========================
# DATABASE SETTINGS
# ==========================
DATABASE_NAME = os.path.join(BASE_DIR, "events.db")

# ==========================
# COLOR & UI STYLING
# ==========================
BOX_COLOR = (0, 255, 0)
TEXT_COLOR = (255, 255, 255)
BOX_THICKNESS = 2
FONT_SCALE = 0.7
FONT_THICKNESS = 2
