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
