# KAVACH AI-Surveillance Codebase Export

> **Note:** This document contains the full project structure and source code of the repository, excluding snapshot images, binary files, build artifacts, and dependency packages.

## 📂 File Directory Structure

```text
AI-Surveillance/
├── .gitignore
├── PRD.md
├── README.md
├── app.py
├── app_multicamera.py
├── config.py
├── requirements.txt
├── test_camera.py
├── test_model.py
├── backend/
    ├── __init__.py
    ├── app.py
    ├── logs/
        ├── errors.log
        ├── surveillance.log
    ├── routes/
        ├── __init__.py
        ├── api.py
        ├── pages.py
    ├── services/
        ├── camera_service.py
        ├── database_service.py
        ├── monitoring_service.py
        ├── notification_service.py
        ├── settings_service.py
        ├── system_service.py
    ├── static/
        ├── images
        ├── css/
            ├── style.css
        ├── js/
            ├── dashboard.js
    ├── templates/
        ├── index.html
├── camera/
    ├── __init__.py
    ├── camera_manager.py
    ├── stream.py
├── database/
    ├── __init__.py
    ├── db.py
├── detection/
    ├── __init__.py
    ├── base_detector.py
    ├── detection.py
    ├── detection_manager.py
    ├── fire_detector.py
    ├── weapon_detector.py
├── event_manager/
    ├── __init__.py
    ├── event_manager.py
├── frontend/
    ├── .gitignore
    ├── eslint.config.js
    ├── index.html
    ├── package.json
    ├── vite.config.js
    ├── public/
        ├── favicon.svg
        ├── icons.svg
    ├── src/
        ├── App.jsx
        ├── index.css
        ├── main.jsx
        ├── api/
            ├── api.js
        ├── components/
            ├── AIPerformancePanel.jsx
            ├── ActivityFeed.jsx
            ├── CameraCard.jsx
            ├── CameraDialog.jsx
            ├── DeleteConfirmDialog.jsx
            ├── EventTable.jsx
            ├── GlobalSearch.jsx
            ├── Navbar.jsx
            ├── NotificationCenter.jsx
            ├── Sidebar.jsx
            ├── StatCard.jsx
            ├── SystemStatusPanel.jsx
            ├── ThreatBadge.jsx
            ├── ToastProvider.jsx
            ├── ui/
                ├── accordion.tsx
                ├── alert-dialog.tsx
                ├── alert.tsx
                ├── aspect-ratio.tsx
                ├── avatar.tsx
                ├── badge.tsx
                ├── breadcrumb.tsx
                ├── button-group.tsx
                ├── button.tsx
                ├── calendar.tsx
                ├── card.tsx
                ├── carousel.tsx
                ├── chart.tsx
                ├── checkbox.tsx
                ├── collapsible.tsx
                ├── command.tsx
                ├── context-menu.tsx
                ├── dialog.tsx
                ├── drawer.tsx
                ├── dropdown-menu.tsx
                ├── empty.tsx
                ├── field.tsx
                ├── form.tsx
                ├── hover-card.tsx
                ├── input-group.tsx
                ├── input-otp.tsx
                ├── input.tsx
                ├── item.tsx
                ├── kbd.tsx
                ├── label.tsx
                ├── menubar.tsx
                ├── navigation-menu.tsx
                ├── pagination.tsx
                ├── popover.tsx
                ├── progress.tsx
                ├── radio-group.tsx
                ├── resizable.tsx
                ├── scroll-area.tsx
                ├── select.tsx
                ├── separator.tsx
                ├── sheet.tsx
                ├── sidebar.tsx
                ├── skeleton.tsx
                ├── slider.tsx
                ├── sonner.tsx
                ├── spinner.tsx
                ├── switch.tsx
                ├── table.tsx
                ├── tabs.tsx
                ├── textarea.tsx
                ├── toast.tsx
                ├── toaster.tsx
                ├── toggle-group.tsx
                ├── toggle.tsx
                ├── tooltip.tsx
        ├── hooks/
            ├── use-mobile.tsx
            ├── use-toast.ts
        ├── lib/
            ├── utils.ts
        ├── pages/
            ├── Analytics.jsx
            ├── Cameras.jsx
            ├── Dashboard.jsx
            ├── Events.jsx
            ├── Settings.jsx
            ├── Snapshots.jsx
├── logs/
    ├── errors.log
    ├── surveillance.log
├── models/
├── renderer/
    ├── __init__.py
    ├── renderer.py
├── storage/
    ├── __init__.py
    ├── snapshot_manager.py
├── threat_engine/
    ├── __init__.py
    ├── engine.py
├── utils/
    ├── __init__.py
    ├── fps.py
    ├── logger.py
```

---

## 📄 Project Source Files

### `.gitignore`

```
venv/
.venv/
__pycache__/
*.pyc

runs/
logs/

*.pth
*.onnx

.env

.idea/
.vscode/

*.mp4
*.avi
*.jpg
*.png
```

---

### `PRD.md`

```markdown
# AI Surveillance Platform

# Phase 6 -- Dashboard & Operations Enhancement (PRD)

**Version:** 1.0

## Goal

Transform the existing dashboard into a professional surveillance
control center by improving monitoring, event management, snapshot
handling, usability, and operational features.

------------------------------------------------------------------------

# Objectives

The platform should provide:

-   Better system monitoring
-   Better camera monitoring
-   Better event management
-   Better snapshot management
-   Better user experience
-   Better operational workflow
-   Better analytics visibility

------------------------------------------------------------------------

# 1. Dashboard Enhancement

## Current

Dashboard displays: - Statistics - Events - Cameras - Threat level

## New Features

### 1.1 System Status Panel

Display:

-   AI Model Status
-   GPU Status
-   CPU Usage
-   RAM Usage
-   Disk Usage
-   Database Status
-   Backend Status
-   Frontend Status
-   API Status

Refresh every 2 seconds.

### 1.2 AI Performance Panel

Display:

-   Detection Latency
-   Average Inference Time
-   Current FPS
-   Average FPS
-   Dropped Frames
-   Frames Processed
-   Detections Today
-   Detection Accuracy (if available)

### 1.3 Camera Health Panel

Each camera should display:

-   Online / Offline
-   FPS
-   Resolution
-   Current Stream
-   Last Detection
-   Connection Time
-   Reconnect Count
-   Signal Strength (if available)

### 1.4 Interactive Dashboard Cards

Cards become clickable.

Examples:

-   Critical Alerts → Events page filtered to Critical
-   Camera Count → Cameras page
-   Snapshots → Snapshot Gallery

### 1.5 Recent Activity Feed

Example:

-   Weapon detected
-   Smoke detected
-   Camera disconnected

Each entry should include: - Time - Camera - Threat Level

### 1.6 Notification Center

Display:

-   New detections
-   Camera offline
-   Snapshot saved
-   Backend restarted
-   Settings changed

Unread notification count should be shown.

------------------------------------------------------------------------

# 2. Event Management

## Required Features

### Event Status Workflow

NEW → ACKNOWLEDGED → CLOSED

### Features

-   Acknowledge Event
-   Close Event
-   Delete Event
-   Bulk Delete
-   Confirmation Dialog

### Event Details Modal

Display:

-   Snapshot
-   Timestamp
-   Camera
-   Confidence
-   Threat Level
-   Bounding Box
-   Notes
-   Status
-   Available Actions

### Event Notes

Allow security operators to save notes for each event.

### Export

Support:

-   CSV
-   PDF
-   JSON

Support export by date range.

### Filters

-   Camera
-   Threat
-   Confidence
-   Date
-   Status
-   Object Class

### Sorting

-   Newest
-   Oldest
-   Highest Confidence
-   Lowest Confidence
-   Threat Level

### Pagination

Support:

-   10
-   25
-   50
-   100

Events per page.

------------------------------------------------------------------------

# 3. Snapshot Management

## Required Features

-   Full Screen Preview
-   Zoom
-   Download
-   Delete
-   Multi Delete

### Search

Search by:

-   Camera
-   Threat
-   Filename
-   Date

### Filters

-   Today
-   Yesterday
-   This Week
-   This Month
-   Critical
-   Weapon
-   Smoke
-   Fire

### Pagination

Support:

-   12
-   24
-   48

Snapshots per page.

### Storage Information

Display:

-   Total Snapshots
-   Storage Used
-   Remaining Storage

### Auto Cleanup

Delete snapshots older than:

-   7 Days
-   30 Days
-   90 Days

Configurable from settings.

------------------------------------------------------------------------

# 4. Camera Operations

Implement:

-   Camera Preview
-   Reconnect
-   Restart Stream
-   Enable
-   Disable
-   Connection Status
-   Last Frame Time
-   Camera Uptime
-   Frame Rate

### Camera Diagnostics

Display:

-   Connected
-   Latency
-   Dropped Frames
-   Reconnect Count
-   Resolution
-   Codec

------------------------------------------------------------------------

# 5. Global Search

Search across:

-   Events
-   Snapshots
-   Cameras
-   Threats
-   Object Classes

------------------------------------------------------------------------

# 6. Real-Time Notifications

Trigger notifications for:

-   Weapon Detection
-   Fire Detection
-   Smoke Detection
-   Camera Offline

Notification methods:

-   Browser Notification
-   Sound Alert
-   Dashboard Popup
-   Notification History

------------------------------------------------------------------------

# 7. Performance Monitoring

Display live:

-   CPU %
-   GPU %
-   RAM %
-   VRAM %
-   Disk Usage
-   Database Size
-   Snapshot Count
-   Network Status
-   FPS

------------------------------------------------------------------------

# 8. UI Improvements

Implement:

-   Improved Dark Mode
-   Skeleton Loading
-   Better Loading Animations
-   Error Banners
-   Retry Buttons
-   Toast Notifications
-   Responsive Tables
-   Keyboard Shortcuts

------------------------------------------------------------------------

# 9. User Experience

Implement:

-   Loading Indicators
-   Refresh Animation
-   Last Updated Timestamp
-   Connection Indicator
-   Offline Mode
-   Automatic Retry

------------------------------------------------------------------------

# 10. Backend APIs

Implement:

-   GET /system/status
-   GET /performance
-   GET /notifications
-   POST /events/{id}/acknowledge
-   POST /events/{id}/close
-   DELETE /events/{id}
-   DELETE /snapshots/{id}
-   GET /storage
-   GET /camera/{id}/diagnostics
-   POST /camera/{id}/restart

------------------------------------------------------------------------

# 11. Database Changes

## Events

Add:

-   status
-   notes
-   reviewed_by
-   reviewed_at

## Snapshots

Add:

-   deleted
-   file_size
-   resolution

## Notifications

Create table:

-   id
-   title
-   message
-   type
-   timestamp
-   read

------------------------------------------------------------------------

# 12. Acceptance Criteria

Phase 6 is complete when:

-   Dashboard updates live.
-   Performance metrics are accurate.
-   Camera health is visible.
-   Events can be acknowledged, closed, deleted, filtered, sorted, and
    exported.
-   Snapshots support preview, download, deletion, search, filters, and
    pagination.
-   Notifications work correctly.
-   Storage usage is displayed.
-   APIs are stable.
-   UI remains responsive with multiple cameras.

------------------------------------------------------------------------

# Deliverables

## Frontend

-   Enhanced Dashboard
-   Notification Center
-   Performance Panel
-   Improved Camera Management
-   Advanced Events Page
-   Advanced Snapshot Gallery
-   Global Search
-   Responsive UI

## Backend

-   Monitoring APIs
-   Event Management APIs
-   Snapshot APIs
-   Notification Service
-   Camera Diagnostics
-   Performance Service

## Database

-   Extended Event Schema
-   Notification Table
-   Camera Health Metadata
-   Storage Metadata

------------------------------------------------------------------------

# Final Goal

Deliver a polished surveillance operations dashboard that feels like a
commercial security platform while maintaining clean architecture,
production-quality code, and seamless integration with the existing AI
detection pipeline.

```

---

### `README.md`

```markdown
# KAVACH - AI Surveillance Platform 🛡️

**KAVACH** is an advanced, real-time AI-powered surveillance platform designed to identify security threats, track events, and log snapshots. It uses an end-to-end computer vision pipeline powered by YOLO to detect weapons (Handguns, Heavy Weapons), fire, and smoke from live camera feeds (Webcam, RTSP stream, or video files).

---

## 🚀 Key Features

*   **Real-Time AI Pipeline:** Multi-threaded frame processing using Ultralytics YOLO models for highly accurate object detection.
*   **Dynamic Threat Engine:** Real-time analysis classifying system threats into levels: `CRITICAL` (handguns, weapons, fire), `HIGH` (smoke), `LOW`, or `SAFE`.
*   **Live Camera Cards:** Interactive, responsive surveillance grid tracking statuses (Online, Warning, Offline) and signal strengths.
*   **Interactive Event Log & Timeline:** Time-series visualization of recent detection logs today.
*   **Snapshots Library:** High-resolution security captures saved directly on threat events with an interactive lightbox viewer and immediate download capability.
*   **Database Integration:** Persistent event and detection logging using SQLite.

---

## 🛠️ Technology Stack

### Backend
*   **Language:** Python 3.8 - 3.11
*   **Framework:** Flask & Flask-CORS
*   **Computer Vision & AI:** OpenCV, PyTorch, Torchvision, Ultralytics YOLO
*   **Database:** SQLite3

### Frontend
*   **Framework:** React 19 (TypeScript/JS) & Vite
*   **Styling:** Tailwind CSS & Vanilla CSS (custom tokens)
*   **Animations:** Framer Motion
*   **Routing:** Wouter
*   **HTTP Client:** Axios
*   **Icons:** Lucide React

---

## 📂 Project Structure

` ` `text
AI-Surveillance/
├── backend/                  # Flask backend server & routes
│   ├── routes/               # Blueprint API endpoints (/status, /events, /snapshots, /video-feed)
│   └── app.py                # Backend server entry point (port: 5000)
├── frontend/                 # React frontend application
│   ├── src/
│   │   ├── components/       # Reusable UI components (Sidebar, CameraCard, ThreatBadge)
│   │   ├── pages/            # Page layouts (Dashboard, Events, Snapshots, Settings)
│   │   └── api/              # Axios API bindings
│   └── package.json          # Node dependencies & Vite scripts
├── camera/                   # Stream manager for Webcam/RTSP/Video
├── database/                 # SQLite database handlers & schemas
├── detection/                # YOLO model interface and inference wrapper
├── event_manager/            # Trigger rules for database events and snapshots
├── renderer/                 # Visual utility to draw bounding boxes and indicators
├── storage/                  # Local folder snapshot handlers
├── threat_engine/            # Threat evaluation rules
├── config.py                 # Central system configurations
├── requirements.txt          # Python dependencies & run guide
└── README.md                 # Project overview and documentation
` ` `

---

## ⚙️ System Configuration (`config.py`)

You can customize the platform's execution inside `config.py`:

` ` `python
# Video Input Source: 0 for Webcam, or a path string "video.mp4", or "rtsp://..."
VIDEO_SOURCE = 0

# Inference Device: "cuda" (if GPU is available) or "cpu"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# Confidence threshold for saving detection events
CONFIDENCE_THRESHOLD = 0.60
` ` `

---

## 🚦 Getting Started

Follow these steps to run both the Python AI Backend and Vite React Frontend.

### Step 1: Run the Backend Server
1. Navigate to the project root directory.
2. (Optional) Create and activate a python virtual environment:
   ` ` `bash
   python -m venv venv
   # Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # macOS / Linux:
   source venv/bin/activate
   ` ` `
3. Install dependencies:
   ` ` `bash
   pip install -r requirements.txt
   ` ` `
4. Start the backend:
   ` ` `bash
   cd backend
   python app.py
   ` ` `
   *The backend runs locally on `http://127.0.0.1:5000`.*

### Step 2: Run the Frontend Application
1. Open a new terminal and navigate to the frontend directory:
   ` ` `bash
   cd frontend
   ` ` `
2. Install npm packages:
   ` ` `bash
   npm install
   ` ` `
3. Run the development server:
   ` ` `bash
   npm run dev
   ` ` `
   *The client web app will load on `http://localhost:5173/`.*

---

## 🗺️ Working Schema & Architectural Workflow

This section outlines how the backend files interact, the roles of specific modules, the APIs exposed by the Flask server, and the sequential execution pipeline.

` ` `mermaid
graph TD
    A[Camera Stream / Webcam / RTSP] -->|Raw Video Frames| B(Video Camera Stream Thread)
    B -->|Frames| C{Detection Pipeline}
    C -->|Ultralytics YOLO| D[Weapon & Fire Detectors]
    D -->|Detections List| E{Threat Engine}
    E -->|Assess Severity| F[Threat Level Level/Score]
    C -->|Frame + Detections| G[Event Manager]
    G -->|Throttle & Match Rules| H{Snapshot Manager}
    H -->|Save JPEG Image| I[Local Disk Storage]
    G -->|Store Event Metadata| J[(SQLite database)]
    
    K[Flask API Blueprints] -.->|Reads| J
    K -.->|Reads| I
    K -.->|Serves| L[Vite React Frontend / KAVACH Web Dashboard]
` ` `

### 🗃️ File Directory & Component Map

| Path | Component / Class | Role & Core Responsibility |
| :--- | :--- | :--- |
| [`config.py`](file:///c:/AI-Surveillance/config.py) | Config Module | Central repository configurations, confidence thresholds, folders, and model filepaths. |
| [`database/db.py`](file:///c:/AI-Surveillance/database/db.py) | `DatabaseManager` | Initializes SQLite Database (`events.db`), handles table schema generation (`detections`), updates threat logs, and fetches snapshots. |
| [`detection/detection_manager.py`](file:///c:/AI-Surveillance/detection/detection_manager.py) | `DetectionManager` | Orchestrator combining multiple YOLO detection models (`WeaponDetector` and `FireDetector`). |
| [`threat_engine/engine.py`](file:///c:/AI-Surveillance/threat_engine/engine.py) | `ThreatEngine` | Analyzes class names to determine threat level metrics: `CRITICAL` (score: 100), `HIGH` (score: 80), `LOW` (score: 20), or `SAFE`. |
| [`event_manager/event_manager.py`](file:///c:/AI-Surveillance/event_manager/event_manager.py) | `EventManager` | Filters detections based on thresholds, rate-limits duplicates, stores entries in SQLite, and invokes snapshot saves. |
| [`storage/snapshot_manager.py`](file:///c:/AI-Surveillance/storage/snapshot_manager.py) | `SnapshotManager` | Saves matching threat frames as JPEG images into the configured local snapshot folder (`/storage/snapshots`). |
| [`renderer/renderer.py`](file:///c:/AI-Surveillance/renderer/renderer.py) | `Renderer` | Modifies raw video frames using OpenCV to overlay bounding boxes, labels, FPS counts, and alert overlays. |
| [`backend/routes/api.py`](file:///c:/AI-Surveillance/backend/routes/api.py) | API Blueprints | Maps Flask routes, runs the asynchronous frame-grabber loop, and pushes video frames as an MJPEG multipart response. |
| [`backend/app.py`](file:///c:/AI-Surveillance/backend/app.py) | App Server | Puts the Flask API components together and launches the web application server on port 5000. |

---

## 📡 API Endpoints

All APIs are prefixed with `/api` and are hosted on the backend server (`http://127.0.0.1:5000`).

| Route | HTTP Method | Response Format | Description |
| :--- | :--- | :--- | :--- |
| `/api/status` | `GET` | JSON | Returns the current operational state of the surveillance pipeline. |
| `/api/cameras` | `GET` | JSON | Lists configured cameras with status (`online`, `warning`, `offline`), types, and IDs. |
| `/api/events` | `GET` | JSON | Fetches a historical list of recent threat events (object type, raw timestamp, image path). |
| `/api/statistics` | `GET` | JSON | Returns aggregate statistics of critical, high, medium, and low severity events. |
| `/api/latest-threat` | `GET` | JSON | Fetches the most recent active threat details (level, class object, confidence, timestamp). |
| `/api/snapshots` | `GET` | JSON | Returns a list of captured snapshot objects with timestamp, class name, and image path. |
| `/api/snapshots/<filename>` | `GET` | Image File | Serves saved JPEG snapshots directly from disk. |
| `/api/video-feed` | `GET` | Multipart Stream | Streams the live camera feed with real-time bounding box annotations (MJPEG format). |

---

## 🔄 Step-by-Step Processing Pipeline

When the system runs, it proceeds through the following sequential pipeline:

1. **Camera Input Capture:** The `CameraStream` captures raw frames from the target camera (configured source `0` or RTSP).
2. **YOLO Detection Running:** Frames are passed to `DetectionManager`. The `WeaponDetector` and `FireDetector` pass frames through YOLOpt models to extract coordinates, confidence scores, and class labels.
3. **Threat Assessment:** The `ThreatEngine` matches detected classes with predefined rules (e.g. `Handgun` -> `CRITICAL`).
4. **Overlay Rendering:** The `Renderer` draws bounding boxes and system status labels onto the frame in real time.
5. **Event Logging (Throttled):**
   * If a threat is detected and exceeds the `CONFIDENCE_THRESHOLD`:
   * The `EventManager` checks if it's a new unique timestamp event.
   * If valid, it triggers the `SnapshotManager` to write the frame to a JPG image on disk.
   * An entry is added to SQLite `detections` table with threat details and snapshot path.
6. **Web API updates:** The backend Flask server processes frontend polling requests (every 2 seconds) by reading from SQLite and serving live image routes.
7. **Frontend State Updates:** The **KAVACH** Web Dashboard receives updates and dynamically visualizes status badges, live feeds, active alarms, and the timeline chart.
```

---

### `app.py`

```python
"""
Standalone CLI Runner for AI Surveillance Platform (Single Camera)
"""

import cv2

import config
from camera.stream import CameraStream
from database.db import DatabaseManager
from detection.detection_manager import DetectionManager
from event_manager.event_manager import EventManager
from renderer.renderer import Renderer
from storage.snapshot_manager import SnapshotManager
from threat_engine.engine import ThreatEngine
from utils.fps import FPSCounter
from utils.logger import logger


def main():
    logger.info("=" * 60)
    logger.info("AI SURVEILLANCE PLATFORM")
    logger.info("=" * 60)

    logger.info(f"Device : {config.DEVICE.upper()}")
    logger.info(f"Model  : {config.MODEL_PATH}")

    camera = CameraStream(config.VIDEO_SOURCE)
    detection_manager = DetectionManager()
    renderer = Renderer()
    database = DatabaseManager()
    snapshot_manager = SnapshotManager()
    event_manager = EventManager(database, snapshot_manager)
    threat_engine = ThreatEngine()
    fps_counter = FPSCounter()

    while True:
        try:
            frame = camera.read()
        except Exception as e:
            logger.exception(f"Camera read failed: {e}")
            continue

        if frame is None:
            logger.warning("No frame received from camera.")
            continue

        detections = detection_manager.detect(frame)
        threat = threat_engine.evaluate(detections)
        fps = fps_counter.update()

        for detection in detections:
            renderer.draw_detection(frame, detection)
            logger.info(
                f"{detection.class_name} | "
                f"{detection.confidence:.2f} | "
                f"{detection.inference_time:.1f} ms"
            )

        event_manager.process(frame, detections)

        renderer.draw_fps(frame, fps)
        renderer.draw_device(frame)
        renderer.draw_camera_name(frame, "Camera 1")
        renderer.draw_threat(frame, threat)

        renderer.show(frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    database.close()
    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
```

---

### `app_multicamera.py`

```python
"""
Standalone CLI Runner for AI Surveillance Platform (Multi-Camera)
"""

import cv2

import config
from camera.camera_manager import CameraManager
from database.db import DatabaseManager
from detection.detection_manager import DetectionManager
from event_manager.event_manager import EventManager
from renderer.renderer import Renderer
from storage.snapshot_manager import SnapshotManager
from threat_engine.engine import ThreatEngine
from utils.fps import FPSCounter
from utils.logger import logger


def main():
    logger.info("=" * 60)
    logger.info("AI SURVEILLANCE PLATFORM (MULTI-CAMERA)")
    logger.info("=" * 60)

    logger.info(f"Device : {config.DEVICE.upper()}")
    logger.info(f"Model  : {config.MODEL_PATH}")

    camera_manager = CameraManager()
    camera_manager.add_camera("Camera 1", config.VIDEO_SOURCE)

    detection_manager = DetectionManager()
    renderer = Renderer()
    database = DatabaseManager()
    snapshot_manager = SnapshotManager()
    event_manager = EventManager(database, snapshot_manager)
    threat_engine = ThreatEngine()
    fps_counter = FPSCounter()

    while True:
        try:
            frames = camera_manager.read_all()
            if len(frames) == 0:
                continue
            camera_name, frame = frames[0]
        except Exception as e:
            logger.exception(f"Camera read failed: {e}")
            continue

        detections = detection_manager.detect(frame)
        threat = threat_engine.evaluate(detections)
        fps = fps_counter.update()

        for detection in detections:
            renderer.draw_detection(frame, detection)
            logger.info(
                f"{detection.class_name} | "
                f"{detection.confidence:.2f} | "
                f"{detection.inference_time:.1f} ms"
            )

        event_manager.process(frame, detections)

        renderer.draw_fps(frame, fps)
        renderer.draw_device(frame)
        renderer.draw_camera_name(frame, camera_name)
        renderer.draw_threat(frame, threat)

        renderer.show(frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    database.close()
    camera_manager.release_all()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
```

---

### `config.py`

```python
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

```

---

### `requirements.txt`

```text
# ==============================================================================
# AI SURVEILLANCE PLATFORM - DEPENDENCY & RUN GUIDE
# ==============================================================================
#
# This file lists all core Python requirements to run the backend and AI inference,
# and also provides a step-by-step guide to installing and running the frontend.
#
# ------------------------------------------------------------------------------
# SECTION 1: PYTHON BACKEND DEPENDENCIES
# ------------------------------------------------------------------------------
# Install these using: pip install -r requirements.txt
#
# Core AI & Computer Vision
ultralytics>=8.3.0
opencv-python>=4.10.0
torch>=2.5.0
torchvision>=0.20.0
numpy>=2.0.0
Pillow>=11.0.0

# Backend Server & API
flask>=3.0.0
flask-cors>=5.0.0

# System monitoring (Phase 6)
psutil>=5.9.0

# ------------------------------------------------------------------------------
# SECTION 2: FRONTEND DEPENDENCIES (Node.js & npm)
# ------------------------------------------------------------------------------
# The frontend is built with React, Vite, Tailwind CSS, and Lucide React.
# These are defined in frontend/package.json.
# Key dependencies include:
# - react / react-dom >= 19.1.1
# - vite >= 7.1.5
# - tailwindcss >= 4.3.2
# - wouter >= 3.10.0 (routing)
# - framer-motion >= 12.42.2 (animations)
# - axios >= 1.18.1 (API calls)
# - lucide-react >= 1.24.0 (icons)

# ------------------------------------------------------------------------------
# SECTION 3: SYSTEM REQUIREMENTS
# ------------------------------------------------------------------------------
# 1. Python: Version 3.8 to 3.11 is recommended.
# 2. Node.js: Version 18.x or 20.x (LTS) is recommended.
# 3. Hardware (Optional): NVIDIA GPU with CUDA support for faster AI inference.

# ------------------------------------------------------------------------------
# SECTION 4: STEP-BY-STEP GETTING STARTED GUIDE
# ------------------------------------------------------------------------------
#
# STEP 1: Set up the Python Backend
#   1. Open a terminal in the project root directory.
#   2. (Optional but recommended) Create a virtual environment:
#      python -m venv venv
#   3. Activate the virtual environment:
#      - Windows (CMD): venv\Scripts\activate.bat
#      - Windows (PowerShell): .\venv\Scripts\Activate.ps1
#      - macOS/Linux: source venv/bin/activate
#   4. Install the Python dependencies:
#      pip install -r requirements.txt
#   5. Run the flask backend app:
#      cd backend
#      python app.py
#
# STEP 2: Set up the React Frontend
#   1. Open a separate terminal in the project root directory.
#   2. Navigate to the frontend directory:
#      cd frontend
#   3. Install the npm packages:
#      npm install
#   4. Start the frontend development server:
#      npm run dev
#   5. Open http://localhost:5173/ in your browser.
#
# ==============================================================================
```

---

### `test_camera.py`

```python
import cv2

from camera.stream import CameraStream

camera = CameraStream(0)

while True:

    frame = camera.read()

    if frame is None:
        continue

    cv2.imshow("Camera Test", frame)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

camera.release()

cv2.destroyAllWindows()
```

---

### `test_model.py`

```python
from ultralytics import YOLO

model = YOLO("models/fire.pt")

print(model.names)
```

---

### `backend/__init__.py`

```python

```

---

### `backend/app.py`

```python
import os
import sys

# Ensure project root is on sys.path so all modules resolve correctly
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from flask import Flask
from flask_cors import CORS
from routes.api import api
from routes.pages import pages

app = Flask(__name__)
CORS(app)

app.register_blueprint(api)
app.register_blueprint(pages)


@app.before_request
def _boot_registry():
    """Load camera streams from DB on the first request (lazy bootstrap)."""
    global _registry_loaded
    if not _registry_loaded:
        _registry_loaded = True
        try:
            from camera.camera_manager import registry
            registry.load_cameras()
        except Exception as exc:
            app.logger.error(f"Camera registry bootstrap failed: {exc}")


_registry_loaded = False


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,  # use False so the reloader doesn't double-init streams
        threaded=True,
    )

```

---

### `backend/logs/errors.log`

```

```

---

### `backend/logs/surveillance.log`

```
2026-07-12 15:33:28,307 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-12 15:33:33,447 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-07-12 15:33:47,480 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-12 15:33:49,704 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-12 15:33:50,492 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-07-12 15:33:55,180 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-12 15:33:58,593 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.78 | Camera=Camera 1
2026-07-12 15:33:59,095 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-12 15:34:00,156 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-12 15:34:01,039 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-12 15:34:02,066 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.82 | Camera=Camera 1
2026-07-12 15:34:03,072 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-12 15:34:04,137 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-12 15:34:05,044 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.83 | Camera=Camera 1
2026-07-12 15:34:06,103 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-12 15:34:07,029 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-12 15:34:08,052 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.82 | Camera=Camera 1
2026-07-12 15:34:09,103 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-12 15:34:10,099 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.82 | Camera=Camera 1
2026-07-12 15:34:11,104 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.80 | Camera=Camera 1
2026-07-12 15:34:12,106 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-12 15:34:13,020 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.80 | Camera=Camera 1
2026-07-12 15:34:14,083 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.76 | Camera=Camera 1
2026-07-12 15:34:15,104 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.82 | Camera=Camera 1
2026-07-12 15:34:16,011 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.79 | Camera=Camera 1
2026-07-12 15:34:17,140 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.80 | Camera=Camera 1
2026-07-12 15:34:18,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.75 | Camera=Camera 1
2026-07-12 15:34:19,095 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-12 15:34:20,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.79 | Camera=Camera 1
2026-07-12 15:34:21,127 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.79 | Camera=Camera 1
2026-07-12 15:34:22,106 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.78 | Camera=Camera 1
2026-07-12 15:34:23,055 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.79 | Camera=Camera 1
2026-07-12 15:34:26,014 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.76 | Camera=Camera 1
2026-07-12 15:34:26,123 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-12 15:34:27,088 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.72 | Camera=Camera 1
2026-07-12 16:02:55,853 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-12 16:02:56,110 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:05:56,648 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:08:02,651 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:08:59,564 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:09:04,463 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:10:21,241 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-12 16:10:22,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-12 16:17:28,554 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-12 16:18:29,942 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:18:30,074 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-12 16:18:31,120 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-12 16:18:32,410 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:18:46,797 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:18:47,179 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:18:49,437 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:18:50,245 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:18:51,130 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:18:52,095 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:18:53,175 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-12 16:18:54,119 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-12 16:18:59,308 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:19:01,130 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:19:05,497 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:19:06,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-12 16:19:12,736 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:19:15,782 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:19:16,072 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-12 16:19:18,196 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-12 16:19:38,797 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:20:11,252 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:20:12,095 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:20:21,293 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:20:23,400 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-12 16:20:26,116 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.76 | Camera=Camera 1
2026-07-12 16:20:27,079 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.70 | Camera=Camera 1
2026-07-12 16:20:30,513 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.72 | Camera=Camera 1
2026-07-12 16:20:34,994 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:20:36,016 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:32:56,143 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.76 | Camera=Camera 1
2026-07-12 16:32:57,691 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:32:58,127 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.81 | Camera=Camera 1
2026-07-12 16:32:59,152 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.80 | Camera=Camera 1
2026-07-12 16:33:00,271 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-12 16:33:02,005 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-12 16:33:02,382 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:33:03,129 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.75 | Camera=Camera 1
2026-07-12 16:33:04,042 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-12 16:33:05,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.73 | Camera=Camera 1
2026-07-12 16:33:06,542 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:33:07,103 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:33:08,601 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:33:09,029 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-12 16:33:10,094 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.70 | Camera=Camera 1
2026-07-12 16:33:11,410 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:33:12,041 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:33:13,050 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.70 | Camera=Camera 1
2026-07-12 16:33:14,183 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:33:15,752 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:33:16,160 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:33:17,243 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:33:18,142 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:33:19,491 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-12 16:33:20,042 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-12 16:33:21,133 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-12 16:33:22,027 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:33:23,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-12 16:33:24,071 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-12 16:33:25,104 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-12 16:33:27,942 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-12 16:33:28,079 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:33:29,162 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:33:31,581 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:33:35,905 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:33:36,936 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-12 16:33:37,061 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-12 16:33:38,451 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-12 16:33:39,066 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-12 16:33:40,113 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-12 16:33:41,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.74 | Camera=Camera 1
2026-07-12 16:33:42,025 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:33:43,054 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:33:44,112 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-12 16:33:45,866 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-12 16:33:47,811 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-12 16:33:48,651 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-12 16:33:49,351 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:33:51,323 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-12 16:54:09,802 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-12 16:54:10,055 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:54:11,060 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:54:12,074 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:54:13,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-12 16:54:14,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:54:15,105 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-12 16:54:16,091 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-12 16:54:17,087 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:54:18,134 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:54:19,091 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:54:20,075 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.76 | Camera=Camera 1
2026-07-12 16:54:21,067 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.74 | Camera=Camera 1
2026-07-12 16:54:22,051 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.78 | Camera=Camera 1
2026-07-12 16:54:23,106 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:54:28,949 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:54:30,497 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-12 16:54:31,151 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-12 16:54:37,206 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-12 16:54:55,353 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.66 | Camera=Camera 1
2026-07-12 16:54:57,063 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.60 | Camera=Camera 1
2026-07-12 16:58:51,497 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-12 16:58:52,068 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-13 08:50:32,204 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-13 08:50:46,429 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-13 08:50:47,189 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-07-13 09:20:07,962 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-13 09:20:29,861 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-13 09:20:30,091 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-13 09:21:00,916 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.74 | Camera=Camera 1
2026-07-13 09:21:01,064 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.85 | Camera=Camera 1
2026-07-13 09:21:02,103 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.80 | Camera=Camera 1
2026-07-13 09:21:03,085 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.75 | Camera=Camera 1
2026-07-13 09:22:01,077 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.62 | Camera=Camera 1
2026-07-13 09:22:11,574 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.60 | Camera=Camera 1
2026-07-13 09:22:45,962 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-13 09:22:46,087 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-07-13 09:34:44,596 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-07-13 09:34:45,105 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-13 09:38:53,772 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-07-13 09:39:03,207 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-13 09:39:04,103 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-13 09:39:05,117 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-13 09:39:07,539 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-13 09:39:08,182 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-13 09:39:09,187 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:01:28,952 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:01:29,093 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:01:32,236 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:01:59,974 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.74 | Camera=Camera 1
2026-07-13 10:02:45,926 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-13 10:02:46,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-13 10:02:47,130 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-13 10:02:48,113 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.73 | Camera=Camera 1
2026-07-13 10:02:49,056 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-13 10:02:50,575 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-13 10:02:52,207 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-13 10:02:54,353 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:02:56,979 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:02:57,110 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-13 10:02:59,319 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.64 | Camera=Camera 1
2026-07-13 10:03:06,205 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:03:07,209 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.70 | Camera=Camera 1
2026-07-13 10:03:08,081 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.76 | Camera=Camera 1
2026-07-13 10:03:09,170 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:03:10,052 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.70 | Camera=Camera 1
2026-07-13 10:03:11,161 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.83 | Camera=Camera 1
2026-07-13 10:03:12,060 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.83 | Camera=Camera 1
2026-07-13 10:03:13,062 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-13 10:03:14,050 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-13 10:03:15,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.80 | Camera=Camera 1
2026-07-13 10:03:16,094 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.78 | Camera=Camera 1
2026-07-13 10:03:17,051 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.63 | Camera=Camera 1
2026-07-13 10:03:18,100 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.74 | Camera=Camera 1
2026-07-13 10:03:26,398 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.60 | Camera=Camera 1
2026-07-13 10:03:28,085 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.60 | Camera=Camera 1
2026-07-13 10:03:29,103 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:03:30,044 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:03:32,323 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-13 10:03:34,326 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:03:40,546 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.79 | Camera=Camera 1
2026-07-13 10:04:03,852 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:04:04,066 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-13 10:04:07,010 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.72 | Camera=Camera 1
2026-07-13 10:22:37,185 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.65 | Camera=Camera 1
2026-07-13 10:22:44,090 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:25:38,883 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-13 10:25:39,046 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-13 10:25:40,015 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:25:41,050 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:26:11,649 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:28:51,804 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-13 10:28:52,157 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-13 10:29:05,907 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.70 | Camera=Camera 1
2026-07-13 10:29:06,047 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:29:29,402 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-13 10:29:37,347 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-13 10:31:07,203 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-07-13 10:31:08,475 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-13 10:31:09,785 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-13 10:31:18,637 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-07-13 10:31:19,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-13 10:31:20,114 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:31:21,073 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-13 10:32:05,258 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-13 10:33:01,712 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:39:25,977 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-13 10:39:26,113 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:39:27,045 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.74 | Camera=Camera 1
2026-07-13 10:39:28,214 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-13 10:39:29,067 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-07-13 10:39:30,077 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.81 | Camera=Camera 1
2026-07-13 10:39:31,073 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-13 10:39:34,520 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-13 10:39:35,071 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-13 10:39:36,297 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-13 10:39:37,336 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-13 10:39:38,694 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-13 10:39:39,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-07-13 10:39:40,077 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:39:41,067 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:39:42,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:39:43,067 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:39:44,063 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:39:45,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:39:46,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-13 10:39:47,062 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-13 10:39:48,068 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-13 10:39:49,056 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-13 10:45:58,349 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-07-13 10:45:59,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:46:00,059 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-13 10:46:01,069 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-13 10:46:02,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-13 10:46:03,465 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-13 10:46:06,487 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:46:32,853 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:46:33,573 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-13 10:46:34,229 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-13 10:46:35,027 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.73 | Camera=Camera 1
2026-07-13 10:46:36,393 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.74 | Camera=Camera 1
2026-07-13 10:46:37,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-07-13 10:46:38,021 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.85 | Camera=Camera 1
2026-07-13 10:46:39,111 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.73 | Camera=Camera 1
2026-07-13 10:46:59,074 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:00,041 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:01,078 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:02,075 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:03,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:04,064 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:05,062 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:06,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:07,069 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:08,061 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:09,030 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:10,062 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:11,063 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:12,042 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:13,025 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:14,079 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:15,020 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:16,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:17,018 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:18,007 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:19,052 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:20,062 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:21,033 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:22,076 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:23,006 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:24,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:25,086 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:26,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:27,043 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:28,046 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:29,039 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:30,038 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:31,067 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:32,089 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:33,030 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:34,042 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:35,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:36,026 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:37,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:38,066 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:39,068 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:40,033 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:41,022 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:42,052 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:43,067 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:44,085 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:45,061 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:46,052 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:47,062 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:48,022 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:49,034 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:50,026 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:51,045 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:52,042 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:53,025 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:54,041 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:55,011 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:56,032 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:57,042 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:58,044 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:47:59,055 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:00,054 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:01,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:02,023 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:03,018 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:04,026 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:05,057 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:06,011 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:07,065 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:08,022 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:09,064 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:10,016 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:11,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:12,059 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:13,042 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:14,061 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:15,046 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:16,025 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:17,024 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:18,054 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:19,063 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:20,019 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:21,052 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:22,044 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:23,014 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:24,022 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:25,041 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:26,052 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:27,030 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:28,058 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:29,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:30,064 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:31,026 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:32,073 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:33,022 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:34,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:35,038 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:36,010 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:37,025 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:38,023 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:39,056 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:40,021 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:41,024 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:42,021 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:43,021 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:44,050 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:45,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:46,088 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:47,079 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:48,053 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:49,069 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:50,038 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:51,019 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:52,033 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:53,090 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:54,054 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:55,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:56,007 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:57,019 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:58,027 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:48:59,027 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:49:00,057 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:49:01,051 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:49:02,017 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:49:03,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:49:04,054 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 10:49:05,040 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-13 12:01:13,542 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.60 | Camera=Camera 1
2026-07-13 12:01:14,162 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.61 | Camera=Camera 1
2026-07-13 12:01:15,103 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-07-13 12:01:16,262 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-13 12:01:20,116 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-13 12:01:21,108 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-13 12:01:22,251 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-13 12:01:23,798 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-13 12:01:24,012 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-13 12:01:25,033 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-13 12:01:26,013 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.80 | Camera=Camera 1
2026-07-13 12:01:27,049 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.74 | Camera=Camera 1
2026-07-13 12:01:28,038 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-19 17:34:09,714 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-19 17:35:15,486 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-19 17:35:56,003 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-19 17:35:56,236 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-21 20:17:15,885 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-21 20:17:16,864 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:33:31,554 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:33:35,511 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-22 11:33:38,006 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:33:41,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-22 11:33:48,724 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-22 11:33:50,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-22 11:33:50,514 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:33:52,116 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:33:53,311 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-07-22 11:33:54,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:33:55,344 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-22 11:33:56,358 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-07-22 11:33:57,682 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-22 11:33:58,506 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-22 11:33:59,345 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:34:00,251 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:34:01,234 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-22 11:34:02,072 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:34:03,366 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:34:04,121 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:34:05,109 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-22 11:34:06,383 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:34:07,236 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:34:08,689 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-22 11:34:09,079 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-22 11:34:10,074 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-22 11:34:11,230 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:34:13,205 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-22 11:34:14,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-07-22 11:34:15,142 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-22 11:34:16,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-07-22 11:34:17,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-07-22 11:34:18,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-07-22 11:34:19,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-22 11:34:20,182 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.84 | Camera=Camera 1
2026-07-22 11:34:21,083 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-22 11:34:23,281 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:34:24,120 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-22 11:34:25,094 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-22 11:34:26,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-07-22 11:34:40,585 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:34:46,350 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-22 11:34:47,231 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-22 11:34:48,089 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-07-22 11:34:49,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-07-22 11:35:13,274 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-22 11:35:14,682 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-07-22 11:35:15,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-22 11:35:16,179 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-22 11:35:17,475 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-22 11:35:18,301 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:35:19,075 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-22 11:35:20,073 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-07-22 11:35:21,094 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-22 11:35:22,111 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:35:25,327 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-07-22 11:35:29,569 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-22 11:35:30,092 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-22 11:35:31,089 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-07-22 11:35:32,097 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-22 11:35:33,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-07-22 11:35:34,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-07-22 11:35:35,108 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-22 11:35:36,068 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-22 11:35:37,126 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-22 11:35:38,117 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-22 11:35:39,062 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-22 11:35:40,099 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-22 11:35:41,243 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:35:42,062 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:35:43,097 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:35:44,116 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-22 11:35:45,151 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-22 11:35:46,364 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-22 11:35:47,065 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-07-22 11:35:48,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-22 11:35:49,100 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-22 11:35:50,082 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-07-22 11:35:51,288 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-22 11:35:52,005 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-22 11:35:53,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:35:54,265 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-22 11:35:55,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-22 11:35:56,090 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-22 11:35:57,071 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-22 11:36:01,061 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-22 11:36:02,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:36:03,056 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-22 11:36:10,181 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:36:11,015 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-22 11:36:13,709 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-22 11:36:14,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-22 11:36:15,153 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-22 11:36:16,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-22 11:36:17,298 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:36:27,190 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-22 11:36:30,391 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-22 11:36:31,464 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:36:35,812 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:36:36,439 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-22 11:36:37,073 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-22 11:36:42,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-22 11:36:43,157 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-22 11:36:44,056 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-22 11:36:45,067 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-22 11:36:46,066 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-22 11:36:47,710 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-22 11:36:48,059 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-07-22 11:36:49,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-22 11:36:50,169 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-22 11:36:53,004 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-22 11:36:54,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-22 11:36:54,074 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-22 23:00:19,320 | INFO | [CameraRegistry] Initialized.
2026-07-22 23:00:31,962 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-22 23:00:31,966 | INFO | [Camera 1] Stream thread started � source: 0
2026-07-22 23:00:31,966 | INFO | [CameraRegistry] Loaded 1 camera(s) from DB.
2026-07-22 23:00:32,644 | INFO | [Camera 1] Connected � 640x480
2026-07-22 23:01:42,712 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-22 23:01:56,256 | INFO | [Camera 2] Stream thread started � source: 0
2026-07-22 23:01:56,379 | INFO | [Camera 2] Connected � 640x480
2026-07-22 23:02:06,731 | WARNING | [Camera 1] Timeout � no frame for 10.0s. Reconnecting�
2026-07-22 23:02:06,810 | INFO | [Camera 1] Connected � 640x480
2026-07-22 23:02:16,852 | WARNING | [Camera 2] Timeout � no frame for 10.0s. Reconnecting�
2026-07-22 23:02:16,909 | INFO | [Camera 2] Connected � 640x480
2026-07-22 23:02:27,025 | WARNING | [Camera 1] Timeout � no frame for 10.0s. Reconnecting�
2026-07-22 23:02:27,081 | INFO | [Camera 1] Connected � 640x480
2026-07-22 23:02:37,270 | WARNING | [Camera 2] Timeout � no frame for 10.0s. Reconnecting�
2026-07-22 23:02:37,326 | INFO | [Camera 2] Connected � 640x480
2026-07-22 23:02:47,543 | WARNING | [Camera 1] Timeout � no frame for 10.0s. Reconnecting�
2026-07-22 23:02:47,597 | INFO | [Camera 1] Connected � 640x480
2026-07-22 23:02:57,074 | INFO | [Camera 2] Stream stopped.
2026-07-22 23:03:18,578 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-22 23:03:22,192 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-22 23:03:25,223 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-22 23:03:27,790 | INFO | [Camera 2] Stream thread started � source: 0
2026-07-22 23:03:27,841 | INFO | [Camera 2] Connected � 640x480
2026-07-22 23:03:34,923 | INFO | [Camera 2] Stream stopped.
2026-07-22 23:03:34,925 | INFO | [Camera 2] Stream thread started � source: 0
2026-07-22 23:03:34,983 | INFO | [Camera 2] Connected � 640x480
2026-07-22 23:03:38,175 | WARNING | [Camera 1] Timeout � no frame for 10.0s. Reconnecting�
2026-07-22 23:03:38,232 | INFO | [Camera 1] Connected � 640x480
2026-07-22 23:03:41,284 | INFO | [Camera 2] Stream stopped.
2026-07-22 23:03:59,093 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-25 16:27:58,367 | INFO | [CameraRegistry] Initialized.
2026-07-25 16:28:18,833 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-25 16:28:18,835 | INFO | [Camera 1] Stream thread started � source: 0
2026-07-25 16:28:18,835 | INFO | [CameraRegistry] Loaded 2 camera(s) from DB.
2026-07-25 16:28:19,542 | INFO | [Camera 1] Connected � 640x480
2026-07-25 16:28:35,729 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 16:28:49,805 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 16:28:50,399 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 16:28:51,076 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-07-25 16:29:27,708 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-25 16:29:28,088 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-25 16:29:55,308 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-25 16:30:02,842 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 19:32:42,826 | INFO | [CameraRegistry] Initialized.
2026-07-25 19:33:15,690 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-25 19:33:15,692 | INFO | [Camera 1] Stream thread started � source: 0
2026-07-25 19:33:15,693 | INFO | [CameraRegistry] Loaded 2 camera(s) from DB.
2026-07-25 19:33:16,388 | INFO | [Camera 1] Connected � 640x480
2026-07-25 19:34:36,752 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-25 19:36:29,828 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 19:36:39,974 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 19:37:57,445 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 19:38:26,898 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-25 19:38:27,063 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-25 19:38:28,245 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-25 19:38:29,645 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-25 19:39:33,299 | INFO | [Camera 2] Stream thread started � source: 0
2026-07-25 19:39:33,438 | INFO | [Camera 2] Connected � 640x480
2026-07-25 19:39:37,611 | INFO | [Camera 2] Stream stopped.
2026-07-25 19:39:43,672 | WARNING | [Camera 1] Timeout � no frame for 10.0s. Reconnecting�
2026-07-25 19:39:45,076 | INFO | [Camera 1] Connected � 640x480
2026-07-25 19:41:14,378 | INFO | [CameraRegistry] Initialized.
2026-07-25 19:42:07,776 | INFO | [Camera 2] Stream thread started � source: 0
2026-07-25 19:42:07,897 | INFO | [Camera 2] Connected � 640x480
2026-07-25 19:42:17,935 | WARNING | [Camera 1] Timeout � no frame for 10.0s. Reconnecting�
2026-07-25 19:42:18,013 | INFO | [Camera 1] Connected � 640x480
2026-07-25 19:42:18,416 | INFO | [Camera 2] Stream stopped.
2026-07-25 19:42:39,574 | INFO | [Camera 1] Stream stopped.
2026-07-25 19:43:19,117 | INFO | [Camera 1] Stream thread started � source: 0
2026-07-25 19:43:19,669 | INFO | [Camera 1] Connected � 640x480
2026-07-25 19:43:54,479 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-25 19:46:53,226 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-25 19:46:53,228 | INFO | [Camera 1] Stream thread started � source: 0
2026-07-25 19:46:53,228 | INFO | [CameraRegistry] Loaded 2 camera(s) from DB.
2026-07-25 19:46:53,772 | INFO | [Camera 1] Connected � 640x480
2026-07-25 19:50:09,946 | INFO | [Camera 2] Stream thread started � source: 0
2026-07-25 19:50:10,017 | INFO | [Camera 2] Connected � 640x480
2026-07-25 19:50:19,122 | INFO | [Camera 2] Stream stopped.
2026-07-25 19:50:19,124 | INFO | [Camera 2] Stream thread started � source: 0
2026-07-25 19:50:19,190 | INFO | [Camera 2] Connected � 640x480
2026-07-25 19:50:20,235 | WARNING | [Camera 1] Timeout � no frame for 10.0s. Reconnecting�
2026-07-25 19:50:20,306 | INFO | [Camera 1] Connected � 640x480
2026-07-25 19:50:27,131 | INFO | [Camera 2] Stream stopped.
2026-07-25 19:50:44,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-25 19:50:45,469 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-25 19:50:46,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-25 19:50:54,182 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-25 19:51:21,599 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 19:51:22,060 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-25 19:51:23,059 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-25 19:51:24,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-25 19:51:25,060 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-25 19:51:26,064 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-25 19:51:27,111 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-25 19:51:28,494 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-25 19:51:29,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-25 19:51:30,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 19:51:31,427 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-25 19:51:35,286 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-25 19:51:37,213 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-25 19:51:38,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-07-25 19:51:39,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-25 19:51:40,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-25 19:51:41,064 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-07-25 19:51:42,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-25 19:51:45,091 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 19:51:46,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-25 19:51:47,194 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-25 19:51:48,819 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 19:53:38,209 | INFO | [CameraRegistry] Initialized.
2026-07-25 19:53:53,112 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-25 19:53:53,114 | INFO | [Camera 1] Stream thread started � source: 0
2026-07-25 19:53:53,115 | INFO | [CameraRegistry] Loaded 2 camera(s) from DB.
2026-07-25 19:53:53,688 | INFO | [Camera 1] Connected � 640x480
2026-07-25 19:55:09,542 | INFO | [Camera 3] Stream thread started � source: 2
2026-07-25 19:55:10,296 | INFO | [Camera 3] Connected � 640x480
2026-07-25 19:55:27,445 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 19:55:30,100 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-07-25 19:55:57,002 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-25 19:57:21,966 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-25 19:57:35,405 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-25 19:58:44,250 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.80 | Camera=Camera 1
2026-07-25 19:58:45,022 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 19:58:46,074 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 19:58:47,058 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 19:58:48,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 19:58:49,056 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 19:58:50,044 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 19:58:51,032 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 19:58:52,029 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 19:58:54,422 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 19:58:55,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 20:00:04,427 | INFO | [Camera 1] Stream stopped.
2026-07-25 20:00:04,431 | INFO | [Camera 1] Stream thread started � source: 2
2026-07-25 20:00:04,576 | INFO | [Camera 1] Connected � 640x480
2026-07-25 20:00:23,631 | INFO | [Camera 3] Stream stopped.
2026-07-25 20:00:23,633 | INFO | [Camera 3] Stream thread started � source: 0
2026-07-25 20:00:24,145 | INFO | [Camera 3] Connected � 640x480
2026-07-25 20:00:33,598 | WARNING | [Camera 1] Timeout � no frame for 10.0s. Reconnecting�
2026-07-25 20:00:34,225 | INFO | [Camera 1] Connected � 640x480
2026-07-25 20:00:46,363 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.62 | Camera=Camera 1
2026-07-25 20:00:48,124 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-25 20:00:49,172 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-25 20:00:50,807 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.66 | Camera=Camera 1
2026-07-25 20:00:52,551 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.61 | Camera=Camera 1
2026-07-25 20:00:53,158 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:00:55,426 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-25 20:00:56,070 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:00:58,238 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.66 | Camera=Camera 1
2026-07-25 20:00:59,793 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.62 | Camera=Camera 1
2026-07-25 20:01:00,545 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:01:02,811 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-25 20:01:03,057 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-25 20:01:04,128 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:01:05,561 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.66 | Camera=Camera 1
2026-07-25 20:01:07,328 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.61 | Camera=Camera 1
2026-07-25 20:01:08,566 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:01:09,048 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:01:10,624 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:01:11,047 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:01:12,047 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.78 | Camera=Camera 1
2026-07-25 20:01:13,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.78 | Camera=Camera 1
2026-07-25 20:01:14,028 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:01:15,042 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.84 | Camera=Camera 1
2026-07-25 20:01:16,056 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.84 | Camera=Camera 1
2026-07-25 20:01:17,039 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.84 | Camera=Camera 1
2026-07-25 20:01:18,033 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.85 | Camera=Camera 1
2026-07-25 20:01:19,009 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.85 | Camera=Camera 1
2026-07-25 20:01:20,486 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 20:01:21,074 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:01:22,620 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-25 20:01:23,025 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-25 20:01:28,174 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-25 20:01:36,546 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:01:37,078 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-25 20:01:38,013 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-25 20:01:52,902 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-25 20:01:53,032 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.75 | Camera=Camera 1
2026-07-25 20:01:55,352 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-25 20:01:56,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.76 | Camera=Camera 1
2026-07-25 20:01:57,064 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.76 | Camera=Camera 1
2026-07-25 20:01:58,011 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-25 20:01:59,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-25 20:02:00,057 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-25 20:02:01,079 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:02,067 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:03,030 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:04,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:05,055 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:06,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:07,071 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:08,050 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:09,016 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:10,071 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:11,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:12,079 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:13,010 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:14,081 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:15,051 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:16,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:17,054 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:18,033 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:19,046 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:20,050 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:21,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-25 20:02:22,065 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:23,027 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:24,071 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:25,023 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:26,045 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:27,061 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:35,286 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-25 20:02:36,067 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-25 20:02:37,045 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-25 20:02:38,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-07-25 20:02:39,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-07-25 20:02:40,076 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-07-25 20:02:41,193 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-25 20:02:42,009 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:43,051 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:02:44,046 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.85 | Camera=Camera 1
2026-07-25 20:02:49,171 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.91 | Camera=Camera 1
2026-07-25 20:02:50,155 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-25 20:02:51,058 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.80 | Camera=Camera 1
2026-07-25 20:02:52,080 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-25 20:02:53,071 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-25 20:02:54,127 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-25 20:02:55,056 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.84 | Camera=Camera 1
2026-07-25 20:02:56,039 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.84 | Camera=Camera 1
2026-07-25 20:02:57,033 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.80 | Camera=Camera 1
2026-07-25 20:02:58,029 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.81 | Camera=Camera 1
2026-07-25 20:02:59,083 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:03:00,033 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.87 | Camera=Camera 1
2026-07-25 20:03:01,113 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-25 20:03:02,061 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.74 | Camera=Camera 1
2026-07-25 20:03:03,032 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-25 20:03:04,056 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.80 | Camera=Camera 1
2026-07-25 20:03:05,066 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-25 20:03:06,048 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.88 | Camera=Camera 1
2026-07-25 20:03:07,199 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-25 20:03:08,079 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.80 | Camera=Camera 1
2026-07-25 20:03:09,019 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.89 | Camera=Camera 1
2026-07-25 20:03:10,073 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-25 20:03:11,084 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.74 | Camera=Camera 1
2026-07-25 20:03:12,023 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.73 | Camera=Camera 1
2026-07-25 20:03:13,040 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.85 | Camera=Camera 1
2026-07-25 20:03:14,045 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-25 20:03:15,011 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.83 | Camera=Camera 1
2026-07-25 20:03:16,314 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-25 20:03:17,070 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:03:18,061 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.87 | Camera=Camera 1
2026-07-25 20:03:19,057 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-25 20:03:20,025 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-25 20:03:21,059 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.85 | Camera=Camera 1
2026-07-25 20:03:22,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.76 | Camera=Camera 1
2026-07-25 20:03:23,045 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:03:24,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.84 | Camera=Camera 1
2026-07-25 20:03:25,365 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-25 20:03:26,020 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.77 | Camera=Camera 1
2026-07-25 20:03:27,080 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.85 | Camera=Camera 1
2026-07-25 20:03:28,086 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-25 20:03:29,025 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.85 | Camera=Camera 1
2026-07-25 20:03:30,019 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.91 | Camera=Camera 1
2026-07-25 20:03:31,025 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:03:32,041 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:03:33,047 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.83 | Camera=Camera 1
2026-07-25 20:03:33,054 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.83 | Camera=Camera 1
2026-07-25 20:03:34,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.86 | Camera=Camera 1
2026-07-25 20:03:35,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-25 20:03:36,045 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:03:37,063 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.82 | Camera=Camera 1
2026-07-25 20:03:38,046 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.83 | Camera=Camera 1
2026-07-25 20:03:39,033 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.87 | Camera=Camera 1
2026-07-25 20:03:40,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-25 20:03:41,029 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.75 | Camera=Camera 1
2026-07-25 20:03:42,041 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.74 | Camera=Camera 1
2026-07-25 20:03:43,026 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-25 20:03:44,036 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.85 | Camera=Camera 1
2026-07-25 20:03:44,044 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.87 | Camera=Camera 1
2026-07-25 20:03:45,068 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-25 20:03:46,044 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.86 | Camera=Camera 1
2026-07-25 20:03:47,033 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-25 20:03:48,021 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.86 | Camera=Camera 1
2026-07-25 20:03:49,071 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-25 20:03:50,082 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.86 | Camera=Camera 1
2026-07-25 20:03:51,271 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-25 20:03:52,017 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.81 | Camera=Camera 1
2026-07-25 20:04:17,115 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-07-25 20:04:18,727 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-25 20:04:19,253 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-25 20:04:20,534 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-07-25 20:04:22,448 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-25 20:04:23,269 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-27 20:27:12,276 | INFO | [CameraRegistry] Initialized.
2026-07-27 20:27:21,267 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-27 20:27:21,269 | INFO | [Camera 1] Stream thread started � source: 2
2026-07-27 20:27:21,271 | INFO | [Camera 3] Stream thread started � source: 0
2026-07-27 20:27:21,271 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-07-27 20:27:22,016 | INFO | [Camera 3] Connected � 640x480
2026-07-27 20:27:22,052 | INFO | [Camera 1] Connected � 640x480
2026-07-27 20:27:29,468 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-27 20:27:48,381 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-27 20:27:58,215 | INFO | [Camera 2] Stream thread started � source: 1
2026-07-27 20:27:58,331 | INFO | [Camera 2] Connected � 1280x720
2026-07-27 20:27:59,749 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-27 20:28:00,124 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-27 20:28:03,042 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-27 20:28:07,272 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-27 20:29:10,479 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-27 20:29:13,153 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-27 20:29:17,284 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-07-27 20:29:18,088 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.72 | Camera=Camera 1
2026-07-27 20:29:19,049 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-27 20:29:20,643 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-07-27 20:29:21,614 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-27 20:29:22,076 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.74 | Camera=Camera 1
2026-07-27 20:29:23,061 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-27 20:29:24,367 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-27 20:29:25,074 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-27 20:29:26,093 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.77 | Camera=Camera 1
2026-07-27 20:29:27,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-27 20:29:28,064 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-27 20:29:29,075 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-27 20:29:30,337 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-27 20:29:31,068 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-27 22:53:44,739 | INFO | [CameraRegistry] Initialized.
2026-07-27 22:54:08,681 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-27 22:54:08,685 | INFO | [Camera 1] Stream thread started � source: 2
2026-07-27 22:54:08,686 | INFO | [Camera 2] Stream thread started � source: 1
2026-07-27 22:54:08,686 | INFO | [Camera 3] Stream thread started � source: 0
2026-07-27 22:54:08,686 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-07-27 22:54:08,946 | INFO | [Camera 2] Connected � 1280x720
2026-07-27 22:54:09,124 | INFO | [Camera 3] Connected � 640x480
2026-07-27 22:54:09,146 | INFO | [Camera 1] Connected � 640x480
2026-07-27 22:54:10,560 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-27 23:00:56,654 | INFO | [CameraRegistry] Initialized.
2026-07-27 23:01:11,895 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-27 23:01:11,896 | INFO | [Camera 1] Stream thread started � source: 2
2026-07-27 23:01:11,897 | INFO | [Camera 2] Stream thread started � source: 1
2026-07-27 23:01:11,898 | INFO | [Camera 3] Stream thread started � source: 0
2026-07-27 23:01:11,899 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-07-27 23:01:12,114 | INFO | [Camera 2] Connected � 1280x720
2026-07-27 23:01:12,260 | INFO | [Camera 1] Connected � 640x480
2026-07-27 23:01:12,301 | INFO | [Camera 3] Connected � 640x480
2026-07-27 23:01:13,482 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-27 23:01:22,409 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.63 | Camera=Camera 1
2026-07-27 23:04:36,914 | INFO | [CameraRegistry] Initialized.
2026-07-27 23:05:01,827 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-27 23:05:01,829 | INFO | [Camera 1] Stream thread started � source: 2
2026-07-27 23:05:01,830 | INFO | [Camera 2] Stream thread started � source: 1
2026-07-27 23:05:01,831 | INFO | [Camera 3] Stream thread started � source: 0
2026-07-27 23:05:01,832 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-07-27 23:05:02,052 | INFO | [Camera 2] Connected � 1280x720
2026-07-27 23:05:02,170 | INFO | [Camera 1] Connected � 640x480
2026-07-27 23:05:02,219 | INFO | [Camera 3] Connected � 640x480
2026-07-27 23:05:03,491 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-27 23:05:04,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-27 23:05:21,906 | INFO | [Camera 1] Stream stopped.
2026-07-27 23:05:54,849 | INFO | [Camera 4] Stream thread started � source: 2
2026-07-27 23:05:55,150 | INFO | [Camera 4] Connected � 640x480
2026-07-27 23:07:08,451 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-07-27 23:19:47,464 | INFO | [CameraRegistry] Initialized.
2026-07-27 23:20:09,795 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-27 23:20:09,796 | INFO | [Camera 2] Stream thread started � source: 1
2026-07-27 23:20:09,796 | INFO | [Camera 3] Stream thread started � source: 0
2026-07-27 23:20:09,797 | INFO | [Camera 4] Stream thread started � source: 2
2026-07-27 23:20:09,797 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-07-27 23:20:10,054 | INFO | [Camera 2] Connected � 1280x720
2026-07-27 23:20:10,154 | INFO | [Camera 3] Connected � 640x480
2026-07-27 23:20:10,179 | INFO | [Camera 4] Connected � 640x480
2026-07-27 23:20:11,496 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-27 23:20:51,567 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-27 23:21:37,234 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.43 | Camera=Camera 1
2026-07-27 23:21:39,628 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.40 | Camera=Camera 1
2026-07-27 23:21:40,097 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.41 | Camera=Camera 1
2026-07-27 23:21:41,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.37 | Camera=Camera 1
2026-07-27 23:21:42,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.31 | Camera=Camera 1
2026-07-27 23:21:43,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.35 | Camera=Camera 1
2026-07-27 23:21:44,613 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.35 | Camera=Camera 1
2026-07-27 23:21:45,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.38 | Camera=Camera 1
2026-07-27 23:21:46,220 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.37 | Camera=Camera 1
2026-07-27 23:21:47,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.33 | Camera=Camera 1
2026-07-27 23:21:48,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.45 | Camera=Camera 1
2026-07-29 20:48:07,961 | INFO | [CameraRegistry] Initialized.
2026-07-29 20:48:32,843 | INFO | [CameraRegistry] AI pipeline loaded.
2026-07-29 20:48:32,845 | INFO | [Camera 2] Stream thread started � source: 1
2026-07-29 20:48:32,846 | INFO | [Camera 3] Stream thread started � source: 0
2026-07-29 20:48:32,847 | INFO | [Camera 4] Stream thread started � source: 2
2026-07-29 20:48:32,847 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-07-29 20:48:33,436 | INFO | [Camera 2] Connected � 1280x720
2026-07-29 20:48:33,491 | INFO | [Camera 3] Connected � 640x480
2026-07-29 20:48:33,771 | INFO | [Camera 4] Connected � 640x480
2026-07-29 20:48:38,127 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-29 20:49:53,790 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-29 20:51:28,900 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-29 20:51:33,444 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-29 20:53:19,826 | INFO | [Camera 3] Stream stopped.
2026-07-29 20:54:31,160 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.87 | Camera=Camera 1
2026-07-29 20:55:44,581 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.86 | Camera=Camera 1
2026-08-03 11:24:37,345 | INFO | [CameraRegistry] Initialized.
2026-08-03 11:24:53,625 | INFO | [CameraRegistry] AI pipeline loaded.
2026-08-03 11:24:53,627 | INFO | [Camera 2] Stream thread started � source: 1
2026-08-03 11:24:53,628 | INFO | [Camera 4] Stream thread started � source: 2
2026-08-03 11:24:53,628 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-08-03 11:24:54,149 | INFO | [Camera 2] Connected � 1280x720
2026-08-03 11:24:54,331 | INFO | [Camera 4] Connected � 640x480
2026-08-03 11:25:36,594 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.61 | Camera=Camera 1
2026-08-03 11:25:48,734 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.68 | Camera=Camera 1
2026-08-03 11:25:50,239 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.61 | Camera=Camera 1
2026-08-03 11:25:51,136 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.73 | Camera=Camera 1
2026-08-03 11:26:01,681 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.73 | Camera=Camera 1
2026-08-03 11:26:02,043 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.79 | Camera=Camera 1
2026-08-03 11:26:03,122 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.70 | Camera=Camera 1
2026-08-03 11:26:04,717 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.78 | Camera=Camera 1
2026-08-03 11:26:05,716 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.86 | Camera=Camera 1
2026-08-03 11:26:06,056 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.76 | Camera=Camera 1
2026-08-03 11:26:09,241 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.62 | Camera=Camera 1
2026-08-03 11:26:18,244 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.78 | Camera=Camera 1
2026-08-03 11:26:19,218 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-08-03 11:26:20,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-08-03 11:26:21,071 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-08-03 11:26:23,382 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-08-03 11:26:27,558 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 11:26:33,083 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.61 | Camera=Camera 1
2026-08-03 11:27:08,439 | INFO | [Camera 3] Stream thread started � source: 0
2026-08-03 11:27:08,767 | INFO | [Camera 3] Connected � 640x480
2026-08-03 11:27:09,840 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 11:27:10,053 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 11:27:11,222 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 11:27:12,259 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 11:27:13,118 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 11:27:15,922 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 11:27:16,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 11:27:22,345 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.62 | Camera=Camera 1
2026-08-03 11:27:34,145 | INFO | EVENT SAVED | Threat=CRITICAL | Object=heavy-weapon | Confidence=0.68 | Camera=Camera 1
2026-08-03 11:27:35,259 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-08-03 11:27:36,110 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 11:27:38,123 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 11:27:42,563 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 11:27:43,287 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 11:27:44,702 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 11:27:45,156 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 11:27:46,080 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 11:27:47,141 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 11:27:48,080 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 11:27:49,064 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 11:27:50,190 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 11:27:51,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 11:27:52,099 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 11:27:53,085 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 11:27:54,189 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 11:27:55,108 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 11:27:56,614 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 11:27:57,099 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-08-03 11:27:58,069 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 11:27:59,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 11:28:00,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 11:28:01,089 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 11:28:02,252 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 11:28:03,104 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 11:28:03,747 | INFO | [Camera 4] Stream stopped.
2026-08-03 11:28:04,094 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 11:28:05,058 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 11:28:05,719 | INFO | [Camera 3] Stream stopped.
2026-08-03 11:28:08,533 | INFO | [Camera 2] Stream stopped.
2026-08-03 11:33:31,022 | INFO | [Camera 3] Stream thread started � source: 0
2026-08-03 11:33:31,584 | INFO | [Camera 3] Connected � 640x480
2026-08-03 11:33:32,776 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 11:33:33,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 11:33:34,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-08-03 11:33:35,061 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 11:33:36,053 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 11:33:37,401 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 11:33:38,094 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 11:33:39,154 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 11:33:40,267 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 11:33:41,071 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 11:33:42,694 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 11:33:49,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 11:33:54,384 | INFO | [Camera 3] Stream stopped.
2026-08-03 11:42:34,201 | INFO | [CameraRegistry] Initialized.
2026-08-03 11:43:01,014 | INFO | [CameraRegistry] AI pipeline loaded.
2026-08-03 11:43:01,014 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-08-03 11:43:06,420 | INFO | [Camera 3] Stream thread started � source: 0
2026-08-03 11:43:07,100 | INFO | [Camera 3] Connected � 640x480
2026-08-03 11:51:30,274 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 11:51:39,663 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 11:51:40,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 11:51:49,615 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 11:51:50,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 11:52:04,159 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 11:52:16,261 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 11:52:17,921 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 11:52:18,556 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-08-03 11:52:19,303 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.16 | Camera=Camera 1
2026-08-03 11:52:20,093 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.19 | Camera=Camera 1
2026-08-03 11:52:21,083 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.36 | Camera=Camera 1
2026-08-03 11:52:22,093 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.35 | Camera=Camera 1
2026-08-03 11:52:23,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.17 | Camera=Camera 1
2026-08-03 11:52:25,158 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.20 | Camera=Camera 1
2026-08-03 11:52:26,481 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.21 | Camera=Camera 1
2026-08-03 11:52:27,071 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.18 | Camera=Camera 1
2026-08-03 11:52:28,191 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.11 | Camera=Camera 1
2026-08-03 11:52:29,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.18 | Camera=Camera 1
2026-08-03 11:52:30,092 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.10 | Camera=Camera 1
2026-08-03 11:52:31,080 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.25 | Camera=Camera 1
2026-08-03 11:52:32,096 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 11:52:33,037 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.25 | Camera=Camera 1
2026-08-03 11:52:34,067 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 11:52:37,357 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.29 | Camera=Camera 1
2026-08-03 11:52:38,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 11:52:39,685 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.11 | Camera=Camera 1
2026-08-03 11:52:59,326 | INFO | [Camera 2] Stream thread started � source: 1
2026-08-03 11:52:59,440 | INFO | [Camera 2] Connected � 1280x720
2026-08-03 11:53:27,891 | INFO | [Camera 4] Stream thread started � source: 2
2026-08-03 11:53:28,274 | INFO | [Camera 4] Connected � 640x480
2026-08-03 11:53:30,450 | INFO | [Camera 4] Stream stopped.
2026-08-03 11:53:32,575 | INFO | [Camera 3] Stream stopped.
2026-08-03 11:53:33,855 | INFO | [Camera 2] Stream stopped.
2026-08-03 11:57:09,823 | INFO | [Camera 3] Stream thread started � source: 0
2026-08-03 11:57:10,288 | INFO | [Camera 3] Connected � 640x480
2026-08-03 11:57:21,145 | INFO | [Camera 2] Stream thread started � source: 1
2026-08-03 11:57:21,222 | INFO | [Camera 2] Connected � 1280x720
2026-08-03 11:57:32,640 | INFO | [Camera 4] Stream thread started � source: 2
2026-08-03 11:57:32,964 | INFO | [Camera 4] Connected � 640x480
2026-08-03 11:57:37,037 | INFO | [Camera 4] Stream stopped.
2026-08-03 12:02:05,303 | INFO | [CameraRegistry] Initialized.
2026-08-03 12:02:09,008 | INFO | [CameraRegistry] AI pipeline loaded.
2026-08-03 12:02:09,008 | INFO | [Camera 2] Stream thread started � source: 1
2026-08-03 12:02:09,009 | INFO | [Camera 3] Stream thread started � source: 0
2026-08-03 12:02:09,009 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-08-03 12:02:09,367 | INFO | [Camera 2] Connected � 1280x720
2026-08-03 12:02:09,542 | INFO | [Camera 3] Connected � 640x480
2026-08-03 12:02:10,560 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:02:11,067 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:02:13,771 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:02:14,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:03:05,717 | INFO | [Camera 2] Stream stopped.
2026-08-03 12:05:09,589 | INFO | [CameraRegistry] Initialized.
2026-08-03 12:05:14,323 | INFO | [CameraRegistry] AI pipeline loaded.
2026-08-03 12:05:14,324 | INFO | [Camera 3] Stream thread started � source: 0
2026-08-03 12:05:14,324 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-08-03 12:05:15,009 | INFO | [Camera 3] Connected � 640x480
2026-08-03 12:07:46,502 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:07:47,123 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:07:48,422 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:07:50,408 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:07:51,087 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:07:52,884 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:07:55,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:07:56,071 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:07:57,101 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:08:04,287 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:08:07,255 | INFO | [Camera 3] Stream stopped.
2026-08-03 12:12:01,158 | INFO | [Camera 4] Stream thread started � source: 2
2026-08-03 12:12:01,755 | INFO | [Camera 4] Connected � 640x480
2026-08-03 12:12:01,886 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:12:10,284 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:12:11,038 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:12:13,985 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:12:14,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:12:15,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:12:16,015 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:12:17,007 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:12:18,524 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:12:20,903 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:12:21,015 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:12:22,100 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:12:27,009 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:12:35,485 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:12:37,279 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:12:38,563 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:12:39,536 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:12:40,040 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:12:41,348 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:12:42,507 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:12:43,649 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:12:52,486 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:13:00,111 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:13:29,089 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:13:30,060 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:13:31,950 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.59 | Camera=Camera 1
2026-08-03 12:13:32,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:13:33,115 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:13:35,169 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:13:36,045 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:13:37,055 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:13:42,852 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:13:43,144 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:13:44,185 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:13:46,595 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.59 | Camera=Camera 1
2026-08-03 12:13:47,053 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:13:48,031 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:13:49,790 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:13:50,374 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:13:51,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:13:52,038 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:13:57,473 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:13:58,250 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:13:59,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:14:01,258 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.59 | Camera=Camera 1
2026-08-03 12:14:02,064 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:14:04,460 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:14:05,047 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:14:06,054 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:14:12,034 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:14:39,954 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.59 | Camera=Camera 1
2026-08-03 12:14:40,034 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:14:41,024 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:14:42,555 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:14:43,076 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:14:44,038 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:14:45,063 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:14:46,778 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:14:47,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:14:48,252 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:14:50,573 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:14:51,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:14:52,141 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:14:53,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:15:13,319 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:15:19,821 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:15:20,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:15:21,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:15:22,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.90 | Camera=Camera 1
2026-08-03 12:15:23,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:15:24,220 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:15:25,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:15:26,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:15:27,016 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:15:28,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:15:29,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:15:30,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:15:31,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:15:32,031 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:15:33,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:15:34,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:15:35,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:15:36,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:15:37,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:15:38,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:15:41,705 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:15:42,533 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:15:48,690 | INFO | [Camera 4] Stream stopped.
2026-08-03 12:17:35,081 | INFO | [Camera 4] Stream thread started � source: 2
2026-08-03 12:17:35,613 | INFO | [Camera 4] Connected � 640x480
2026-08-03 12:17:35,710 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:17:36,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:17:37,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:17:38,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:17:39,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.84 | Camera=Camera 1
2026-08-03 12:17:40,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:17:41,031 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:17:42,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:17:43,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:17:44,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:17:47,398 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:17:48,173 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:17:49,842 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:17:50,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:17:51,014 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:17:56,667 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:17:57,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:17:58,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:17:59,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:18:00,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:18:01,210 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:18:02,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:18:03,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:18:04,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:18:05,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:18:06,064 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:18:07,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:18:08,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:18:09,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:18:10,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:18:11,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:18:12,053 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:18:13,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:18:14,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:18:15,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:18:16,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:18:18,755 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:18:19,623 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:18:21,297 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:18:22,144 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:18:27,857 | INFO | [Camera 4] Stream stopped.
2026-08-03 12:18:27,858 | INFO | [Camera 4] Stream thread started � source: 2
2026-08-03 12:18:28,383 | INFO | [Camera 4] Connected � 640x480
2026-08-03 12:18:28,496 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:18:29,010 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:18:30,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:18:31,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:18:32,345 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:18:33,133 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:18:34,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:18:35,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:18:36,053 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:18:37,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:18:38,133 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:18:39,016 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:18:40,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:18:41,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:18:42,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:18:43,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:18:44,031 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:18:45,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:18:46,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:18:47,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.59 | Camera=Camera 1
2026-08-03 12:18:50,243 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:18:51,106 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:18:52,740 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:18:53,593 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:18:59,578 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:19:00,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:19:01,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:19:02,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:19:03,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:19:04,103 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:19:05,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:19:06,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:19:07,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:19:08,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:19:09,005 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:19:10,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:19:11,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:19:12,058 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:19:13,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:19:14,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:19:15,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:19:16,031 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:19:17,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:19:18,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:19:21,618 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:19:22,472 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:19:24,154 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:19:25,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:19:30,981 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:19:31,006 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:19:32,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-08-03 12:19:33,004 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.90 | Camera=Camera 1
2026-08-03 12:19:34,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:19:35,185 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:19:36,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:19:37,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:19:38,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:19:39,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:19:40,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:19:41,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:19:42,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:19:43,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:19:44,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:19:45,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:19:46,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:19:47,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:19:48,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:19:49,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:19:50,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:19:53,160 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:19:55,616 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:19:56,524 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:20:02,491 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:20:03,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:20:04,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:20:05,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:20:06,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:20:07,473 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:20:08,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:20:09,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:20:10,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:20:11,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:20:12,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:20:13,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:20:14,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:20:15,015 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:20:16,010 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:20:17,053 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:20:18,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:20:19,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:20:20,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:20:21,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:20:24,630 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:20:27,071 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:20:28,082 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:20:33,905 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:20:34,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:20:35,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:20:36,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.89 | Camera=Camera 1
2026-08-03 12:20:37,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:20:38,259 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:20:39,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:20:40,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:20:41,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:20:42,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:20:43,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:20:44,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:20:45,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:20:46,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:20:47,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:20:48,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:20:49,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:20:50,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:20:51,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:20:52,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:20:53,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:20:55,929 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:20:56,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:20:58,586 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:20:59,360 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:21:05,299 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:21:06,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:21:07,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:21:08,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:21:09,626 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:21:10,326 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:21:11,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:21:12,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:21:13,223 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:21:14,058 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:21:15,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:21:16,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:21:17,060 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:21:18,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:21:19,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:21:20,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:21:21,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:21:22,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:21:23,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:21:24,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:21:27,380 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:21:29,936 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:21:30,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:21:31,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:21:36,784 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:21:37,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:21:38,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:21:39,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:21:40,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-08-03 12:21:41,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:21:42,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:21:43,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:21:44,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:21:45,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:21:46,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:21:47,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:21:48,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:21:49,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:21:50,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:21:51,162 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:21:52,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:21:53,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:21:54,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:21:55,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:21:56,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-08-03 12:21:58,858 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:21:59,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:22:01,405 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:22:02,258 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:22:08,234 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:22:09,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:22:10,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:22:11,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:22:12,435 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:22:13,200 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:22:14,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.59 | Camera=Camera 1
2026-08-03 12:22:15,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:22:16,101 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:22:17,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:22:18,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:22:19,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:22:20,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:22:21,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:22:22,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:22:23,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:22:24,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:22:25,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:22:26,056 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:22:27,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:22:30,263 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:22:31,148 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:22:32,837 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:22:33,756 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:22:34,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:22:39,679 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:22:40,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:22:41,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:22:42,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:22:43,015 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:22:44,665 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:22:45,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:22:46,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:22:47,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:22:48,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:22:49,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:22:50,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:22:51,031 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:22:52,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:22:53,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:22:54,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:22:55,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:22:56,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:22:57,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:22:58,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:22:59,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:23:01,831 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:23:02,631 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:23:04,319 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:23:05,356 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:23:11,148 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:23:12,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:23:13,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:23:14,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:23:15,346 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:23:16,171 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:23:17,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:23:18,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:23:19,065 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:23:20,031 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:23:21,114 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:23:22,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:23:23,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:23:24,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:23:25,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:23:26,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:23:27,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:23:28,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:23:29,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:23:30,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.59 | Camera=Camera 1
2026-08-03 12:23:33,269 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:23:34,069 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:23:35,768 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:23:36,769 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:23:42,566 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:23:43,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:23:44,043 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:23:45,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:23:46,057 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:23:47,092 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:23:48,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:23:49,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:23:50,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:23:51,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:23:52,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:23:53,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:23:54,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:23:55,031 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:23:56,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:23:57,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:23:58,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:23:59,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:24:00,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:24:01,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:24:02,043 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:24:04,752 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:24:05,516 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:24:07,199 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:24:08,199 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:24:14,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:24:15,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-08-03 12:24:16,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:24:17,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-08-03 12:24:18,234 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:24:19,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:24:20,043 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:24:21,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:24:22,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:24:23,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:24:24,072 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:24:25,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:24:26,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:24:27,067 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:24:28,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:24:29,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:24:30,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:24:31,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:24:32,059 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:24:33,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:24:36,090 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:24:38,630 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:24:39,530 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:24:45,491 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:24:46,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:24:47,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:24:48,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:24:49,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:24:50,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:24:51,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:24:52,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:24:53,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:24:54,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:24:55,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:24:56,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:24:57,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:24:58,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:24:59,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:25:00,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:25:01,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:25:02,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:25:03,043 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:25:04,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:25:07,532 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:25:08,410 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:25:10,087 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:25:11,066 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:25:16,896 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:25:17,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:25:18,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:25:19,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.90 | Camera=Camera 1
2026-08-03 12:25:20,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:25:21,116 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:25:22,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:25:23,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:25:24,043 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:25:25,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:25:26,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:25:27,014 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:25:28,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:25:29,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:25:30,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:25:31,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:25:32,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:25:33,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:25:34,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:25:35,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:25:36,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:25:38,977 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:25:39,109 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:25:41,569 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:25:42,437 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:25:48,398 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:25:49,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:25:50,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:25:51,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:25:52,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:25:53,389 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:25:54,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:25:55,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:25:56,280 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:25:57,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:25:58,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:25:59,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:26:00,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:26:01,059 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:26:02,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:26:03,043 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:26:04,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:26:05,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:26:06,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:26:07,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:26:10,571 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:26:11,357 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:26:13,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:26:14,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:26:19,840 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:26:20,015 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:26:21,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:26:22,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.89 | Camera=Camera 1
2026-08-03 12:26:23,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.84 | Camera=Camera 1
2026-08-03 12:26:24,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:26:25,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:26:26,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:26:27,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:26:28,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:26:29,062 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:26:30,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:26:31,060 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:26:32,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:26:33,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:26:34,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:26:35,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:26:36,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:26:37,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:26:38,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:26:39,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:26:41,996 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:26:42,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:26:44,411 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:26:45,280 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:26:51,242 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:26:52,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:26:53,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:26:54,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:26:55,458 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:26:56,241 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:26:57,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:26:58,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:26:59,130 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:27:00,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:27:01,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:27:02,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:27:03,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:27:04,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:27:05,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:27:06,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:27:07,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:27:08,031 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:27:09,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:27:10,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:27:13,346 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:27:14,202 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:27:15,912 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:27:16,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:27:17,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:27:22,742 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:27:23,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:27:24,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:27:25,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:27:26,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:27:27,238 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:27:28,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:27:29,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:27:30,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:27:31,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:27:32,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:27:33,013 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:27:34,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:27:35,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:27:36,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:27:37,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:27:38,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:27:39,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:27:40,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:27:41,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:27:42,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:27:44,925 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:27:45,662 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:27:47,340 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:27:48,193 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:27:54,169 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:27:55,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:27:56,031 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:27:57,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:27:58,339 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:27:59,185 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:28:00,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.59 | Camera=Camera 1
2026-08-03 12:28:01,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:28:02,060 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:28:03,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:28:04,083 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:28:05,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:28:06,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:28:07,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:28:08,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:28:09,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:28:10,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:28:11,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:28:12,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:28:13,058 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:28:16,207 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:28:17,079 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:28:18,754 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:28:19,620 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:28:25,565 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:28:26,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:28:27,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:28:28,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:28:29,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:28:30,113 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:28:31,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:28:32,014 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:28:33,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:28:34,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:28:35,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:28:36,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:28:37,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:28:38,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:28:39,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:28:40,014 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:28:41,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:28:42,015 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:28:43,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:28:44,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:28:45,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:28:47,676 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:28:48,584 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:28:50,240 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:28:51,102 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:28:57,064 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:28:58,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:28:59,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:29:00,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:29:01,261 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:29:02,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:29:03,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:29:04,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:29:05,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:29:06,010 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:29:07,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:29:08,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:29:09,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:29:10,043 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:29:11,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:29:12,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:29:13,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:29:14,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:29:15,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:29:16,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:29:19,126 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:29:21,679 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:29:22,533 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:29:28,512 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:29:29,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:29:30,043 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:29:31,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:29:32,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:29:33,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:29:34,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:29:35,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:29:36,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:29:37,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:29:38,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:29:39,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:29:40,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:29:41,016 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:29:42,014 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:29:43,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:29:44,046 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:29:45,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:29:46,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:29:47,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:29:50,582 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:29:51,475 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:29:53,101 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:29:54,091 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:29:59,900 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:30:00,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-08-03 12:30:01,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:30:02,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.89 | Camera=Camera 1
2026-08-03 12:30:03,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:30:04,112 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:30:05,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:30:06,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:30:07,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:30:08,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:30:09,014 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:30:10,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:30:11,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:30:12,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:30:13,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:30:14,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:30:15,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:30:16,013 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:30:17,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:30:18,015 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:30:19,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:30:21,975 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:30:22,115 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:30:24,577 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:30:25,408 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:30:31,402 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:30:32,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:30:33,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:30:34,056 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:30:35,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:30:36,385 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:30:37,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:30:38,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:30:39,281 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:30:40,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:30:41,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:30:42,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:30:43,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:30:44,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:30:45,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:30:46,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:30:47,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:30:48,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:30:49,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:30:50,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:30:53,418 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:30:54,330 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:30:55,975 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:30:56,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:30:57,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:31:02,803 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:31:03,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:31:04,016 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:31:05,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.89 | Camera=Camera 1
2026-08-03 12:31:06,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:31:07,110 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:31:08,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:31:09,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:31:10,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:31:11,006 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:31:12,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:31:13,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:31:14,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:31:15,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:31:16,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:31:17,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:31:18,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:31:19,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:31:20,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:31:21,004 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:31:22,003 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:31:24,870 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:31:25,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:31:27,406 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:31:28,286 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:31:34,237 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:31:35,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:31:36,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:31:37,016 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:31:38,450 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:31:39,251 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:31:40,005 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:31:41,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:31:42,136 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:31:43,014 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:31:44,014 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:31:45,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:31:46,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:31:47,010 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:31:48,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:31:49,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:31:50,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:31:51,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:31:52,016 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:31:53,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:31:56,303 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:31:57,204 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:31:58,884 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:31:59,072 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:32:00,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:32:05,714 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:32:06,055 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:32:07,053 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:32:08,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:32:09,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:32:10,004 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:32:11,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:32:12,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:32:13,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:32:14,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:32:15,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:32:16,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:32:17,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:32:18,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:32:19,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:32:20,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:32:21,005 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:32:22,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:32:23,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:32:24,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:32:25,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:32:27,774 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:32:28,649 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:32:30,323 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:32:31,175 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:32:37,145 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:32:38,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:32:39,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:32:40,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:32:41,338 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:32:42,150 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:32:43,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:32:44,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:32:45,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:32:46,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:32:47,105 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:32:48,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:32:49,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:32:50,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:32:51,013 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:32:52,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:32:53,056 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:32:54,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:32:55,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:32:56,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:32:59,209 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:33:01,736 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:33:02,621 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:33:08,569 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:33:09,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:33:10,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:33:11,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:33:12,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:33:13,117 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:33:14,005 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:33:15,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:33:16,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:33:17,010 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:33:18,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:33:19,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:33:20,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:33:21,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:33:22,004 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:33:23,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:33:24,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:33:25,004 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:33:26,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:33:27,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:33:28,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:33:30,652 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:33:31,549 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:33:33,203 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:33:34,087 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:33:40,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:33:41,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:33:42,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:33:43,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-08-03 12:33:44,249 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:33:45,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:33:46,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:33:47,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:33:48,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:33:49,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:33:50,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:33:51,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:33:52,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:33:53,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:33:54,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:33:55,010 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:33:56,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:33:57,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:33:58,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:33:59,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:34:02,125 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:34:04,654 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:34:05,542 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:34:11,489 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:34:12,013 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:34:13,004 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:34:14,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:34:15,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:34:16,031 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:34:17,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:34:18,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:34:19,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:34:20,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:34:21,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:34:22,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:34:23,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:34:24,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:34:25,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:34:26,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:34:27,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:34:28,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:34:29,004 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:34:30,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:34:33,537 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:34:34,405 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:34:36,082 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:34:37,082 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:34:42,921 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:34:43,005 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:34:44,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:34:45,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.90 | Camera=Camera 1
2026-08-03 12:34:46,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:34:47,110 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:34:48,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:34:49,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:34:50,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:34:51,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:34:52,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:34:53,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:34:54,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:34:55,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:34:56,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:34:57,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:34:58,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:34:59,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:35:00,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:35:01,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:35:02,020 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:35:05,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:35:07,559 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:35:08,417 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:35:14,382 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:35:15,056 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:35:16,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:35:17,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:35:18,005 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:35:19,385 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:35:20,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:35:21,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:35:22,272 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:35:23,004 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:35:24,006 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:35:25,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:35:26,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:35:27,006 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:35:28,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:35:29,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:35:30,013 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:35:31,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:35:32,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:35:33,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:35:36,449 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:35:37,312 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:35:38,967 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:35:39,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:35:40,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:35:45,842 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:35:46,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:35:47,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:35:48,010 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.89 | Camera=Camera 1
2026-08-03 12:35:49,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.84 | Camera=Camera 1
2026-08-03 12:35:50,053 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:35:51,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:35:52,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:35:53,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:35:54,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:35:55,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:35:56,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:35:57,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:35:58,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:35:59,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:36:00,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:36:01,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:36:02,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:36:03,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:36:04,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:36:05,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:36:07,890 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:36:08,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:36:10,441 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:36:11,344 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:36:17,297 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:36:18,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:36:19,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:36:20,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:36:21,599 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:36:22,288 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:36:23,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:36:24,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:36:25,195 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:36:26,053 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:36:27,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:36:28,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:36:29,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:36:30,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:36:31,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:36:32,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:36:33,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:36:34,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:36:35,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:36:36,043 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:36:39,364 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:36:40,238 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:36:41,914 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:36:42,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-08-03 12:36:43,029 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:36:48,755 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:36:49,010 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:36:50,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:36:51,053 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:36:52,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:36:53,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:36:54,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:36:55,010 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:36:56,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:36:57,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:36:58,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-08-03 12:36:59,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:37:00,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:37:01,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:37:02,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:37:03,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:37:04,010 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:37:05,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:37:06,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:37:07,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:37:08,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:37:10,820 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:37:11,649 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:37:13,324 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:37:14,199 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:37:20,164 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:37:21,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:37:22,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:37:23,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:37:24,334 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:37:25,204 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:37:26,021 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.59 | Camera=Camera 1
2026-08-03 12:37:27,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.82 | Camera=Camera 1
2026-08-03 12:37:28,067 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:37:29,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:37:30,098 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:37:31,022 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:37:32,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:37:33,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-08-03 12:37:34,009 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:37:35,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:37:36,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:37:37,041 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:37:38,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:37:39,035 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:37:42,244 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:37:43,123 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:37:44,784 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:37:45,677 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:37:51,630 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:37:52,055 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:37:53,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.86 | Camera=Camera 1
2026-08-03 12:37:54,028 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:37:55,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:37:56,158 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:37:57,030 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:37:58,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:37:59,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:38:00,036 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:38:01,066 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:38:02,040 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:38:03,008 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:38:04,032 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-08-03 12:38:05,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:38:06,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:38:07,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:38:08,023 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:38:09,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:38:10,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:38:11,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-08-03 12:38:13,684 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:38:14,545 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:38:16,208 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:38:17,088 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:38:23,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:38:24,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.83 | Camera=Camera 1
2026-08-03 12:38:25,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:38:26,055 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.85 | Camera=Camera 1
2026-08-03 12:38:27,248 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.58 | Camera=Camera 1
2026-08-03 12:38:28,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:38:29,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:38:30,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.80 | Camera=Camera 1
2026-08-03 12:38:31,019 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:38:32,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-08-03 12:38:33,004 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:38:34,006 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:38:35,054 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.78 | Camera=Camera 1
2026-08-03 12:38:36,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:38:37,043 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-08-03 12:38:38,057 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:38:39,006 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:38:40,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-08-03 12:38:41,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:38:42,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:38:45,115 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-08-03 12:38:46,047 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.56 | Camera=Camera 1
2026-08-03 12:38:47,650 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:38:48,515 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.55 | Camera=Camera 1
2026-08-03 12:38:54,484 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.57 | Camera=Camera 1
2026-08-03 12:38:55,052 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-08-03 12:38:56,037 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.87 | Camera=Camera 1
2026-08-03 12:38:57,024 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.88 | Camera=Camera 1
2026-08-03 12:38:58,017 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-08-03 12:38:59,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-08-03 12:39:00,018 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-08-03 12:39:01,050 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-03 12:39:02,007 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:39:03,006 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:39:04,011 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.68 | Camera=Camera 1
2026-08-03 12:39:05,049 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-08-03 12:39:06,005 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-08-03 12:39:07,033 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.65 | Camera=Camera 1
2026-08-03 12:39:08,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.81 | Camera=Camera 1
2026-08-03 12:39:09,042 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.76 | Camera=Camera 1
2026-08-05 21:23:57,476 | INFO | [CameraRegistry] Initialized.
2026-08-05 21:24:11,133 | INFO | [CameraRegistry] AI pipeline loaded.
2026-08-05 21:24:11,135 | INFO | [Camera 4] Stream thread started � source: 2
2026-08-05 21:24:11,135 | INFO | [CameraRegistry] Loaded 3 camera(s) from DB.
2026-08-05 21:24:11,904 | INFO | [Camera 4] Connected � 640x480

```

---

### `backend/routes/__init__.py`

```python

```

---

### `backend/routes/api.py`

```python
"""
Backend REST API & MJPEG Stream Routes

Phase 2: Camera CRUD  — GET/POST/PUT/DELETE /api/cameras
Phase 3: RTSP support — handled inside CameraStream / CameraRegistry
Phase 4: MJPEG feeds  — GET /api/video_feed/<camera_id>
Phase 5: Settings     — GET/PUT /api/settings
Phase 6: Monitoring, Event Management, Snapshot Management,
         Notifications, Global Search, Camera Diagnostics
"""

import io
import os
import sys
import time

import cv2
import numpy as np
from flask import Blueprint, Response, jsonify, request, send_from_directory

# Ensure project root is available for imports
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import config
from camera.camera_manager import registry
from services.camera_service import CameraService
from services.database_service import DatabaseService
from services.settings_service import SettingsService
from services.system_service import SystemService
from services.monitoring_service import MonitoringService
from services.notification_service import NotificationService

api = Blueprint("api", __name__, url_prefix="/api")

database = DatabaseService()
system = SystemService()
cameras_svc = CameraService()
settings_svc = SettingsService()
monitoring_svc = MonitoringService()
notif_svc = NotificationService()

# =====================================================
# SYSTEM STATUS (legacy)
# =====================================================
@api.route("/status")
def status():
    return jsonify(system.get_status())


# =====================================================
# SYSTEM STATUS PANEL — Phase 6
# GET /api/system/status
# =====================================================
@api.route("/system/status")
def system_status():
    """Full system status: CPU, RAM, Disk, GPU, DB, AI model, backend."""
    return jsonify(monitoring_svc.get_system_status())


# =====================================================
# PERFORMANCE METRICS — Phase 6
# GET /api/performance
# =====================================================
@api.route("/performance")
def performance():
    """AI performance metrics: FPS, inference time, detections today, etc."""
    return jsonify(monitoring_svc.get_performance_metrics(registry=registry))


# =====================================================
# STORAGE — Phase 6
# GET /api/storage
# =====================================================
@api.route("/storage")
def storage():
    """Snapshot storage info: count, used MB, free MB."""
    snapshot_folder = getattr(config, "SNAPSHOT_FOLDER", None)
    return jsonify(monitoring_svc.get_storage_info(snapshot_folder=snapshot_folder))


# =====================================================
# EVENTS (legacy)
# =====================================================
@api.route("/events", methods=["GET"])
def events():
    """
    GET /api/events
    Supports optional query params for Phase 6 filtering/sorting/pagination:
      camera, threat, confidence_min, confidence_max,
      date_from (YYYY-MM-DD), date_to (YYYY-MM-DD),
      status, class, sort, page, per_page
    Falls back to simple list when no params given.
    """
    args = request.args

    # Check if any filter params are present
    filter_keys = {"camera", "threat", "confidence_min", "confidence_max",
                   "date_from", "date_to", "status", "class", "sort", "page", "per_page"}
    if any(k in args for k in filter_keys):
        rows, total = database.db.get_events_filtered(
            camera=args.get("camera"),
            threat=args.get("threat"),
            confidence_min=args.get("confidence_min"),
            confidence_max=args.get("confidence_max"),
            date_from=args.get("date_from"),
            date_to=args.get("date_to"),
            status=args.get("status"),
            class_name=args.get("class"),
            sort=args.get("sort", "newest"),
            page=int(args.get("page", 1)),
            per_page=int(args.get("per_page", 25)),
        )
        return jsonify({"events": rows, "total": total})

    return jsonify(database.get_latest_events())


# =====================================================
# EVENT MANAGEMENT — Phase 6
# =====================================================

@api.route("/events/<int:event_id>", methods=["GET"])
def get_event(event_id):
    """GET /api/events/<id> — retrieve single event."""
    event = database.db.get_event(event_id)
    if event is None:
        return jsonify({"error": "Event not found"}), 404
    return jsonify(event)


@api.route("/events/<int:event_id>/acknowledge", methods=["POST"])
def acknowledge_event(event_id):
    """POST /api/events/<id>/acknowledge — set status to acknowledged."""
    ok = database.db.acknowledge_event(event_id)
    if not ok:
        return jsonify({"error": "Event not found"}), 404
    return jsonify({"success": True, "id": event_id, "status": "acknowledged"})


@api.route("/events/<int:event_id>/close", methods=["POST"])
def close_event(event_id):
    """POST /api/events/<id>/close — set status to closed."""
    ok = database.db.close_event(event_id)
    if not ok:
        return jsonify({"error": "Event not found"}), 404
    return jsonify({"success": True, "id": event_id, "status": "closed"})


@api.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    """DELETE /api/events/<id> — soft-delete event."""
    ok = database.db.delete_event(event_id)
    if not ok:
        return jsonify({"error": "Event not found"}), 404
    return jsonify({"success": True, "id": event_id})


@api.route("/events/bulk-delete", methods=["DELETE"])
def bulk_delete_events():
    """DELETE /api/events/bulk-delete — soft-delete multiple events.
    Body: {"ids": [1, 2, 3]}
    """
    body = request.get_json(silent=True) or {}
    ids = body.get("ids", [])
    if not ids or not isinstance(ids, list):
        return jsonify({"error": "'ids' list is required"}), 400
    count = database.db.bulk_delete_events([int(i) for i in ids])
    return jsonify({"success": True, "deleted": count})


@api.route("/events/<int:event_id>/notes", methods=["PATCH"])
def update_event_notes(event_id):
    """PATCH /api/events/<id>/notes — save operator notes.
    Body: {"notes": "..."}
    """
    body = request.get_json(silent=True) or {}
    notes = body.get("notes", "")
    ok = database.db.update_event_notes(event_id, notes)
    if not ok:
        return jsonify({"error": "Event not found"}), 404
    return jsonify({"success": True, "id": event_id, "notes": notes})


# =====================================================
# STATISTICS
# =====================================================
@api.route("/statistics")
def statistics():
    from datetime import datetime as _dt
    all_events = database.get_all_events()

    # Initialize 24-hour buckets (one per hour 0-23)
    hourly = {h: 0 for h in range(24)}
    camera_counts = {}

    stats = {
        "total_events": len(all_events),
        "critical": 0,
        "high": 0,
        "medium": 0,
        "low": 0,
        "classes": {},
        "hourly": [],
        "camera_activity": [],
    }

    today_str = _dt.now().strftime("%Y-%m-%d")

    for event in all_events:
        class_name = event.get("class_name") or "unknown"
        timestamp = event.get("timestamp") or ""
        cam_name = event.get("camera_name") or "Unknown"

        # Count each detected class
        stats["classes"][class_name] = stats["classes"].get(class_name, 0) + 1

        # Threat classification
        if class_name in ["Handgun", "heavy-weapon", "fire"]:
            stats["critical"] += 1
        elif class_name == "smoke":
            stats["high"] += 1
        else:
            stats["low"] += 1

        # Hourly bucketing — only count today's events
        if timestamp.startswith(today_str):
            try:
                time_part = timestamp.split(" ")[-1] if " " in timestamp else timestamp.split("T")[-1]
                hour = int(time_part.split(":")[0])
                if 0 <= hour <= 23:
                    hourly[hour] += 1
            except (ValueError, IndexError):
                pass

        # Camera activity counts (all events, not just today)
        camera_counts[cam_name] = camera_counts.get(cam_name, 0) + 1

    # Build hourly list
    stats["hourly"] = [{"hour": h, "count": hourly[h]} for h in range(24)]

    # Build camera activity (percentage of total events)
    total = len(all_events) or 1
    stats["camera_activity"] = sorted(
        [{"name": name, "count": count, "pct": round((count / total) * 100, 1)}
         for name, count in camera_counts.items()],
        key=lambda x: x["count"],
        reverse=True,
    )

    return jsonify(stats)


@api.route("/latest-threat")
def latest_threat():
    detection = database.get_latest_detection()

    if detection is None:
        return jsonify({"status": "No Threat"})

    level = "LOW"
    if detection["class_name"] in ["Handgun", "heavy-weapon", "fire"]:
        level = "CRITICAL"
    elif detection["class_name"] == "smoke":
        level = "HIGH"

    return jsonify(
        {
            "level": level,
            "object": detection["class_name"],
            "confidence": round(detection["confidence"] * 100, 2),
            "camera": "Camera 1",
            "timestamp": detection["timestamp"],
            "snapshot": detection["image_path"],
        }
    )


# =====================================================
# SNAPSHOTS — Phase 6 enhanced
# =====================================================

@api.route("/snapshots", methods=["GET"])
def snapshots():
    """
    GET /api/snapshots
    Optional query params: camera, threat, filename, date_from, date_to, page, per_page
    """
    args = request.args
    filter_keys = {"camera", "threat", "filename", "date_from", "date_to", "page", "per_page"}

    if any(k in args for k in filter_keys):
        rows, total = database.db.get_snapshots_filtered(
            camera=args.get("camera"),
            threat=args.get("threat"),
            filename=args.get("filename"),
            date_from=args.get("date_from"),
            date_to=args.get("date_to"),
            page=int(args.get("page", 1)),
            per_page=int(args.get("per_page", 24)),
        )
        return jsonify({"snapshots": rows, "total": total})

    items = database.get_snapshots(limit=int(args.get("limit", 50)))
    return jsonify(items)


@api.route("/snapshots/<int:snapshot_id>", methods=["DELETE"])
def delete_snapshot(snapshot_id):
    """DELETE /api/snapshots/<id> — soft-delete snapshot."""
    ok = database.db.delete_snapshot(snapshot_id)
    if not ok:
        return jsonify({"error": "Snapshot not found"}), 404
    return jsonify({"success": True, "id": snapshot_id})


@api.route("/snapshots/bulk-delete", methods=["DELETE"])
def bulk_delete_snapshots():
    """DELETE /api/snapshots/bulk-delete — bulk soft-delete.
    Body: {"ids": [1, 2, 3]}
    """
    body = request.get_json(silent=True) or {}
    ids = body.get("ids", [])
    if not ids or not isinstance(ids, list):
        return jsonify({"error": "'ids' list is required"}), 400
    count = database.db.bulk_delete_snapshots([int(i) for i in ids])
    return jsonify({"success": True, "deleted": count})


# =====================================================
# SERVE SNAPSHOT IMAGES
# =====================================================
@api.route("/snapshots/<path:filename>")
def serve_snapshot(filename):
    snapshot_dir = config.SNAPSHOT_FOLDER
    return send_from_directory(snapshot_dir, filename)


# =====================================================
# NOTIFICATIONS — Phase 6
# =====================================================

@api.route("/notifications", methods=["GET"])
def get_notifications():
    """GET /api/notifications — return recent notifications with unread count."""
    limit = int(request.args.get("limit", 50))
    notifs = notif_svc.get_notifications(limit=limit)
    unread = notif_svc.get_unread_count()
    return jsonify({"notifications": notifs, "unread_count": unread})


@api.route("/notifications/read-all", methods=["POST"])
def mark_all_notifications_read():
    """POST /api/notifications/read-all — mark all notifications as read."""
    count = notif_svc.mark_all_read()
    return jsonify({"success": True, "marked": count})


@api.route("/notifications/<int:notif_id>/read", methods=["PATCH"])
def mark_notification_read(notif_id):
    """PATCH /api/notifications/<id>/read — mark single notification read."""
    ok = notif_svc.mark_read(notif_id)
    if not ok:
        return jsonify({"error": "Notification not found"}), 404
    return jsonify({"success": True, "id": notif_id})


# =====================================================
# GLOBAL SEARCH — Phase 6
# GET /api/search?q=<query>
# =====================================================

@api.route("/search")
def global_search():
    """GET /api/search?q=query — search events and cameras."""
    q = request.args.get("q", "").strip()
    if not q or len(q) < 2:
        return jsonify({"events": [], "cameras": [], "snapshots": []})
    results = database.db.global_search(q, limit=15)
    return jsonify(results)


# =====================================================
# SETTINGS — Phase 5
# =====================================================

@api.route("/settings", methods=["GET"])
def get_settings():
    """Return all current settings as a {key: value} JSON object."""
    return jsonify(settings_svc.get_all())


@api.route("/settings", methods=["PUT"])
def update_settings():
    """Bulk-update settings. Body: {key: value, ...}"""
    payload = request.get_json(silent=True) or {}
    if not payload:
        return jsonify({"error": "Empty payload"}), 400

    results = settings_svc.bulk_update(payload)
    unknown = [k for k, ok in results.items() if not ok]
    if unknown:
        return jsonify({"error": f"Unknown settings key(s): {unknown}"}), 400

    # Fire settings notification
    notif_svc.notify_settings_changed(list(results.keys()))

    return jsonify({"success": True, "updated": list(results.keys())})


@api.route("/settings/<string:key>", methods=["GET"])
def get_setting(key):
    """Return a single setting value."""
    value = settings_svc.get(key)
    if value is None:
        return jsonify({"error": f"Unknown setting: {key}"}), 404
    return jsonify({"key": key, "value": value})


@api.route("/settings/<string:key>", methods=["PUT"])
def update_setting(key):
    """Update a single setting. Body: {"value": <new_value>}"""
    body = request.get_json(silent=True) or {}
    if "value" not in body:
        return jsonify({"error": "'value' field is required"}), 400

    ok = settings_svc.update(key, body["value"])
    if not ok:
        return jsonify({"error": f"Unknown setting: {key}"}), 404

    return jsonify({"key": key, "value": settings_svc.get(key)})


@api.route("/settings/reset", methods=["POST"])
def reset_settings():
    """Reset all settings to their factory defaults."""
    settings_svc.reset()
    return jsonify({"success": True, "settings": settings_svc.get_all()})


# =====================================================
# CAMERA MANAGEMENT — Phase 2
# =====================================================

@api.route("/cameras", methods=["GET"])
def get_cameras():
    """List all cameras with live runtime state merged in."""
    return jsonify(cameras_svc.list_cameras())


@api.route("/cameras", methods=["POST"])
def add_camera():
    """Create a new camera and start its stream."""
    body = request.get_json(silent=True) or {}

    name = body.get("name", "").strip()
    source = body.get("source", "").strip()

    if not name:
        return jsonify({"error": "name is required"}), 400
    if source == "":
        return jsonify({"error": "source is required"}), 400

    cam = cameras_svc.add_camera(
        name=name,
        source=source,
        cam_type=body.get("type", "Webcam"),
        fps=int(body.get("fps", 30)),
        resolution=body.get("resolution", "Unknown"),
    )
    return jsonify(cam), 201


@api.route("/cameras/<int:camera_id>", methods=["PUT"])
def update_camera(camera_id):
    """Update camera fields. Restarts stream when source changes."""
    body = request.get_json(silent=True) or {}

    allowed = {"name", "source", "type", "fps", "resolution", "enabled"}
    fields = {k: v for k, v in body.items() if k in allowed}

    if not fields:
        return jsonify({"error": "No updatable fields provided"}), 400

    # Coerce types
    if "fps" in fields:
        fields["fps"] = int(fields["fps"])
    if "enabled" in fields:
        fields["enabled"] = int(bool(fields["enabled"]))

    cam = cameras_svc.update_camera(camera_id, **fields)
    if cam is None:
        return jsonify({"error": "Camera not found"}), 404
    return jsonify(cam)


@api.route("/cameras/<int:camera_id>", methods=["DELETE"])
def delete_camera(camera_id):
    """Stop stream and remove camera from the database."""
    deleted = cameras_svc.delete_camera(camera_id)
    if not deleted:
        return jsonify({"error": "Camera not found"}), 404
    return jsonify({"success": True, "id": camera_id})


@api.route("/cameras/<int:camera_id>/toggle", methods=["PATCH"])
def toggle_camera(camera_id):
    """Flip enabled / disabled state of a camera."""
    cam = cameras_svc.toggle_camera(camera_id)
    if cam is None:
        return jsonify({"error": "Camera not found"}), 404
    return jsonify(cam)


# =====================================================
# CAMERA DIAGNOSTICS — Phase 6
# GET /api/camera/<id>/diagnostics
# =====================================================

@api.route("/camera/<int:camera_id>/diagnostics")
def camera_diagnostics(camera_id):
    """GET /api/camera/<id>/diagnostics — detailed camera health."""
    cam = cameras_svc.get_camera(camera_id)
    if cam is None:
        return jsonify({"error": "Camera not found"}), 404
    diag = monitoring_svc.get_camera_diagnostics(camera_id, registry=registry)
    return jsonify({**cam, "diagnostics": diag})


# =====================================================
# CAMERA RESTART — Phase 6
# POST /api/camera/<id>/restart
# =====================================================

@api.route("/camera/<int:camera_id>/restart", methods=["POST"])
def restart_camera(camera_id):
    """POST /api/camera/<id>/restart — restart camera stream."""
    cam = cameras_svc.get_camera(camera_id)
    if cam is None:
        return jsonify({"error": "Camera not found"}), 404
    try:
        registry.restart_stream(camera_id, cam["source"])
        return jsonify({"success": True, "id": camera_id})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =====================================================
# VIDEO FEEDS — Phase 4 (per-camera MJPEG streaming)
# =====================================================

# Cache the "offline" placeholder JPEG so we don't regenerate it every frame
_OFFLINE_JPEG: bytes | None = None


def _make_offline_frame() -> bytes:
    """Generate a dark 'Signal Lost' placeholder JPEG frame."""
    global _OFFLINE_JPEG
    if _OFFLINE_JPEG is not None:
        return _OFFLINE_JPEG

    img = np.zeros((360, 640, 3), dtype=np.uint8)
    img[:] = (18, 18, 24)  # dark background

    # Draw signal-lost icon area
    cx, cy = 320, 160
    cv2.circle(img, (cx, cy), 40, (60, 60, 70), 2)
    cv2.line(img, (cx - 28, cy - 28), (cx + 28, cy + 28), (80, 80, 90), 2)

    cv2.putText(
        img, "SIGNAL LOST",
        (220, 240),
        cv2.FONT_HERSHEY_DUPLEX, 0.8, (100, 100, 110), 1, cv2.LINE_AA,
    )
    cv2.putText(
        img, "Stream offline — reconnecting...",
        (165, 280),
        cv2.FONT_HERSHEY_PLAIN, 1.0, (60, 60, 70), 1, cv2.LINE_AA,
    )

    _, jpeg = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 75])
    _OFFLINE_JPEG = jpeg.tobytes()
    return _OFFLINE_JPEG


def _generate_mjpeg(camera_id: int):
    """Generator that yields MJPEG boundary frames for a single camera."""
    BOUNDARY = b"--frame\r\nContent-Type: image/jpeg\r\n\r\n"
    TAIL = b"\r\n"

    while True:
        # Re-fetch stream every iteration so newly added cameras are picked up
        stream = registry.get_stream(camera_id)
        frame_bytes = None

        if stream is not None:
            frame_bytes = stream.get_frame()

        if frame_bytes is None:
            frame_bytes = _make_offline_frame()

        yield BOUNDARY + frame_bytes + TAIL
        time.sleep(0.033)  # ~30 fps cap


@api.route("/video_feed/<int:camera_id>")
def video_feed(camera_id):
    """Per-camera MJPEG stream with AI detection overlays."""
    return Response(
        _generate_mjpeg(camera_id),
        mimetype="multipart/x-mixed-replace; boundary=frame",
    )


# Legacy alias: keep /api/video-feed pointing to camera id=1
@api.route("/video-feed")
def video_feed_legacy():
    return Response(
        _generate_mjpeg(1),
        mimetype="multipart/x-mixed-replace; boundary=frame",
    )

```

---

### `backend/routes/pages.py`

```python
"""
Page Blueprint for Server-Side Rendered Templates (if applicable)
"""

from flask import Blueprint, render_template

pages = Blueprint("pages", __name__)


@pages.route("/")
def home():
    return render_template("index.html")
```

---

### `backend/services/camera_service.py`

```python
"""
Camera Service

Thin service layer wrapping CameraRegistry and DatabaseManager for use by
Flask route handlers.  Keeps route files clean and business logic testable.
"""

import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from camera.camera_manager import registry
from database.db import DatabaseManager


class CameraService:

    def __init__(self):
        self.db = DatabaseManager()

    # ------------------------------------------------------------------
    # Query
    # ------------------------------------------------------------------

    def list_cameras(self):
        """Return all cameras from DB, enriched with live runtime state."""
        cameras = self.db.get_all_cameras()
        result = []
        for cam in cameras:
            stream = registry.get_stream(cam["id"])
            # Override status and fps with live values when stream is active
            if stream is not None:
                cam["status"] = "Online" if stream.is_online else "Offline"
                cam["fps"] = stream.fps_actual or cam["fps"]
                if stream.resolution != "Unknown":
                    cam["resolution"] = stream.resolution
            result.append(cam)
        return result

    def get_camera(self, camera_id: int):
        return self.db.get_camera(camera_id)

    # ------------------------------------------------------------------
    # Mutations
    # ------------------------------------------------------------------

    def add_camera(self, name: str, source: str, cam_type: str = "Webcam",
                   fps: int = 30, resolution: str = "Unknown") -> dict:
        """Insert camera into DB and start its stream."""
        camera_id = self.db.add_camera(
            name=name,
            source=source,
            cam_type=cam_type,
            fps=fps,
            resolution=resolution,
        )
        # Start stream only if a source is provided
        if source.strip():
            registry.add_stream(camera_id, source)
        return self.db.get_camera(camera_id)

    def update_camera(self, camera_id: int, **fields) -> dict | None:
        """Update camera fields and restart stream if source changed."""
        cam = self.db.get_camera(camera_id)
        if cam is None:
            return None

        source_changed = "source" in fields and fields["source"] != cam["source"]
        enabled_changed = "enabled" in fields

        self.db.update_camera(camera_id, **fields)

        # Determine new enabled state
        new_enabled = fields.get("enabled", cam["enabled"])
        new_source = fields.get("source", cam["source"])

        if not new_enabled:
            registry.stop_stream(camera_id)
        elif source_changed or (enabled_changed and new_enabled):
            registry.restart_stream(camera_id, new_source)

        return self.db.get_camera(camera_id)

    def delete_camera(self, camera_id: int) -> bool:
        """Stop stream and remove camera from DB."""
        registry.stop_stream(camera_id)
        return self.db.delete_camera(camera_id)

    def toggle_camera(self, camera_id: int) -> dict | None:
        """Flip enabled state and start/stop stream accordingly."""
        cam = self.db.get_camera(camera_id)
        if cam is None:
            return None
        new_enabled = not bool(cam["enabled"])
        return self.update_camera(camera_id, enabled=int(new_enabled))

```

---

### `backend/services/database_service.py`

```python
"""
Database Service Layer for Flask API

Delegates queries to DatabaseManager to ensure unified database access logic.
"""

import os
import sys

# Ensure project root is available on sys.path
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from database.db import DatabaseManager


class DatabaseService:

    def __init__(self):
        self.db = DatabaseManager()

    def get_all_events(self):
        return self.db.get_all_events()

    def get_latest_events(self, limit=20):
        return self.db.get_latest_events(limit=limit)

    def get_latest_detection(self):
        return self.db.get_latest_detection()

    def get_snapshots(self, limit=20):
        return self.db.get_snapshots(limit=limit)

    # Camera passthrough
    def get_all_cameras(self):
        return self.db.get_all_cameras()

    def get_camera(self, camera_id):
        return self.db.get_camera(camera_id)

```

---

### `backend/services/monitoring_service.py`

```python
"""
Monitoring Service — Phase 6

Provides live system metrics (CPU, RAM, Disk, GPU) and AI performance data
for the System Status Panel and Performance Panel on the dashboard.

Requires: psutil
"""

import os
import sys
import time
import sqlite3
from datetime import datetime

try:
    import psutil
    _HAS_PSUTIL = True
except ImportError:
    _HAS_PSUTIL = False

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import config

# ---------------------------------------------------------------------------
# Optional GPU via torch
# ---------------------------------------------------------------------------
try:
    import torch
    _HAS_TORCH = True
except ImportError:
    _HAS_TORCH = False


class MonitoringService:

    def __init__(self):
        self._db_path = os.path.join(ROOT_DIR, "events.db")
        self._start_time = time.time()
        self._cpu_cache = 0.0
        self._gpu_util_cache = 0.0

        # Background thread: sample CPU + GPU every 1 s so endpoints never block
        import threading

        if _HAS_PSUTIL:
            # Prime the CPU counter (first call always returns 0.0)
            psutil.cpu_percent(interval=None)

        def _sampler_loop():
            while True:
                # CPU
                if _HAS_PSUTIL:
                    try:
                        self._cpu_cache = round(psutil.cpu_percent(interval=1.0), 1)
                    except Exception:
                        time.sleep(1)
                else:
                    time.sleep(1)

                # GPU compute utilisation via nvidia-smi
                try:
                    import subprocess
                    result = subprocess.run(
                        ["nvidia-smi",
                         "--query-gpu=utilization.gpu",
                         "--format=csv,noheader,nounits"],
                        capture_output=True, text=True, timeout=2
                    )
                    val = result.stdout.strip().split("\n")[0].strip()
                    self._gpu_util_cache = float(val) if val else 0.0
                except Exception:
                    self._gpu_util_cache = 0.0

        t = threading.Thread(target=_sampler_loop, daemon=True, name="hw-sampler")
        t.start()

    # ------------------------------------------------------------------
    # System Status
    # ------------------------------------------------------------------

    def get_system_status(self):
        """
        Return a comprehensive system status snapshot suitable for the
        System Status Panel (refreshed every 2 s on the dashboard).
        """
        cpu_pct = self._cpu()
        ram = self._ram()
        disk = self._disk()
        gpu = self._gpu()
        db_status = self._db_status()

        return {
            "ai_model":      self._model_status(),
            "gpu_name":      gpu["name"],
            "gpu_pct":       gpu["pct"],         # VRAM usage %
            "gpu_util_pct":  round(self._gpu_util_cache, 1),  # Compute utilisation %
            "gpu_vram_used": gpu["vram_used_mb"],
            "gpu_vram_total":gpu["vram_total_mb"],
            "cpu_pct":       cpu_pct,
            "ram_pct":       ram["pct"],
            "ram_used_gb":   ram["used_gb"],
            "ram_total_gb":  ram["total_gb"],
            "disk_pct":      disk["pct"],
            "disk_used_gb":  disk["used_gb"],
            "disk_total_gb": disk["total_gb"],
            "database":      db_status,
            "backend":       "Online",
            "api":           "Online",
            "uptime_seconds":round(time.time() - self._start_time),
        }

    # ------------------------------------------------------------------
    # Performance Metrics
    # ------------------------------------------------------------------

    def get_performance_metrics(self, registry=None):
        """
        Return AI / camera performance metrics.
        registry: the CameraRegistry instance (optional, for FPS data).
        """
        fps_data = self._collect_fps(registry)
        detections_today = self._detections_today()

        return {
            "detection_latency_ms":  self._avg_inference_ms(),
            "avg_inference_time_ms": self._avg_inference_ms(),
            "current_fps":           fps_data["current"],
            "avg_fps":               fps_data["average"],
            "dropped_frames":        fps_data["dropped"],
            "frames_processed":      fps_data["total"],
            "detections_today":      detections_today,
            "detection_accuracy":    None,   # placeholder — model doesn't expose this yet
        }

    # ------------------------------------------------------------------
    # Storage Info
    # ------------------------------------------------------------------

    def get_storage_info(self, snapshot_folder=None):
        """Return snapshot storage statistics."""
        folder = snapshot_folder or getattr(config, "SNAPSHOT_FOLDER", "storage/snapshots")

        total_bytes = 0
        count = 0
        if os.path.isdir(folder):
            for fname in os.listdir(folder):
                fpath = os.path.join(folder, fname)
                if os.path.isfile(fpath):
                    total_bytes += os.path.getsize(fpath)
                    count += 1

        disk = self._disk()
        free_bytes = (disk["total_gb"] - disk["used_gb"]) * 1024 ** 3

        return {
            "snapshot_count":   count,
            "used_bytes":       total_bytes,
            "used_mb":          round(total_bytes / (1024 ** 2), 2),
            "free_bytes":       int(free_bytes),
            "free_mb":          round(free_bytes / (1024 ** 2), 2),
            "disk_total_gb":    disk["total_gb"],
            "disk_used_gb":     disk["used_gb"],
            "disk_free_gb":     round(disk["total_gb"] - disk["used_gb"], 2),
        }

    # ------------------------------------------------------------------
    # Camera Diagnostics
    # ------------------------------------------------------------------

    def get_camera_diagnostics(self, camera_id, registry=None):
        """Return diagnostic data for a single camera stream."""
        connected = False
        latency_ms = None
        dropped = 0
        reconnect_count = 0
        resolution = "Unknown"
        fps = 0
        codec = "Unknown"

        if registry is not None:
            stream = registry.get_stream(camera_id)
            if stream is not None:
                connected = stream.is_online
                fps = getattr(stream, "fps_actual", 0) or 0
                resolution = getattr(stream, "resolution", "Unknown")
                reconnect_count = getattr(stream, "reconnect_count", 0)
                dropped = getattr(stream, "dropped_frames", 0)
                codec = getattr(stream, "codec", "MJPEG")

        return {
            "connected":       connected,
            "latency_ms":      latency_ms,
            "fps":             fps,
            "dropped_frames":  dropped,
            "reconnect_count": reconnect_count,
            "resolution":      resolution,
            "codec":           codec,
        }

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _cpu(self):
        return self._cpu_cache

    def _ram(self):
        if _HAS_PSUTIL:
            vm = psutil.virtual_memory()
            return {
                "pct":      round(vm.percent, 1),
                "used_gb":  round(vm.used / (1024 ** 3), 2),
                "total_gb": round(vm.total / (1024 ** 3), 2),
            }
        return {"pct": 0.0, "used_gb": 0.0, "total_gb": 0.0}

    def _disk(self):
        if _HAS_PSUTIL:
            du = psutil.disk_usage(ROOT_DIR)
            return {
                "pct":      round(du.percent, 1),
                "used_gb":  round(du.used / (1024 ** 3), 2),
                "total_gb": round(du.total / (1024 ** 3), 2),
            }
        return {"pct": 0.0, "used_gb": 0.0, "total_gb": 0.0}

    def _gpu(self):
        if _HAS_TORCH and torch.cuda.is_available():
            try:
                name = torch.cuda.get_device_name(0)
                props = torch.cuda.get_device_properties(0)
                vram_total = round(props.total_memory / (1024 ** 2))
                vram_used  = round(torch.cuda.memory_allocated(0) / (1024 ** 2))
                # Rough utilisation estimate from memory usage
                pct = round((vram_used / vram_total) * 100, 1) if vram_total else 0
                return {"name": name, "pct": pct, "vram_used_mb": vram_used, "vram_total_mb": vram_total}
            except Exception:
                pass
        return {"name": "CPU (no GPU)", "pct": 0.0, "vram_used_mb": 0, "vram_total_mb": 0}

    def _db_status(self):
        try:
            conn = sqlite3.connect(self._db_path, timeout=1)
            conn.close()
            return "Connected"
        except Exception:
            return "Disconnected"

    def _model_status(self):
        """Heuristic: if torch + CUDA available, model is on GPU."""
        if _HAS_TORCH:
            device = getattr(config, "DEVICE", "cpu")
            return f"Loaded ({device.upper()})"
        return "Loaded (CPU)"

    def _avg_inference_ms(self):
        """Read average processing_time_ms from recent detections."""
        try:
            conn = sqlite3.connect(self._db_path, timeout=1)
            conn.row_factory = sqlite3.Row
            cur = conn.cursor()
            cur.execute(
                "SELECT AVG(processing_time_ms) as avg FROM detections WHERE deleted = 0 ORDER BY id DESC LIMIT 100"
            )
            row = cur.fetchone()
            conn.close()
            val = row["avg"] if row and row["avg"] else 0
            return round(float(val), 2)
        except Exception:
            return 0.0

    def _detections_today(self):
        today = datetime.now().strftime("%Y-%m-%d")
        try:
            conn = sqlite3.connect(self._db_path, timeout=1)
            cur = conn.cursor()
            cur.execute(
                "SELECT COUNT(*) FROM detections WHERE timestamp LIKE ? AND deleted = 0",
                (f"{today}%",),
            )
            count = cur.fetchone()[0]
            conn.close()
            return count
        except Exception:
            return 0

    def _collect_fps(self, registry):
        if registry is None:
            return {"current": 0, "average": 0, "dropped": 0, "total": 0}
        streams = []
        try:
            # registry may expose a dict or list
            if hasattr(registry, "_streams"):
                streams = list(registry._streams.values())
            elif hasattr(registry, "streams"):
                streams = list(registry.streams.values())
        except Exception:
            pass

        current_list = [getattr(s, "fps_actual", 0) or 0 for s in streams]
        dropped = sum(getattr(s, "dropped_frames", 0) for s in streams)
        total = sum(getattr(s, "frames_processed", 0) for s in streams)
        current = round(sum(current_list) / len(current_list), 1) if current_list else 0
        return {"current": current, "average": current, "dropped": dropped, "total": total}

```

---

### `backend/services/notification_service.py`

```python
"""
Notification Service — Phase 6

Thin service layer wrapping DatabaseManager notification methods,
with convenience helpers for creating typed notifications.
"""

import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from database.db import DatabaseManager


NOTIF_TYPES = {"detection", "camera_offline", "snapshot", "backend", "settings", "info", "warning"}


class NotificationService:

    def __init__(self):
        self.db = DatabaseManager()

    def get_notifications(self, limit=50):
        """Return list of recent notifications."""
        return self.db.get_notifications(limit=limit)

    def get_unread_count(self):
        """Return unread notification count (for badge)."""
        return self.db.get_unread_count()

    def create(self, title, message="", notif_type="info"):
        """Create a notification with the given type."""
        if notif_type not in NOTIF_TYPES:
            notif_type = "info"
        return self.db.add_notification(title=title, message=message, notif_type=notif_type)

    # Typed convenience creators
    def notify_detection(self, class_name, camera, confidence):
        return self.create(
            title=f"{class_name} Detected",
            message=f"{class_name} detected on {camera} with {confidence:.0%} confidence.",
            notif_type="detection",
        )

    def notify_camera_offline(self, camera_name):
        return self.create(
            title=f"Camera Offline: {camera_name}",
            message=f"{camera_name} has gone offline.",
            notif_type="camera_offline",
        )

    def notify_snapshot_saved(self, path):
        return self.create(
            title="Snapshot Saved",
            message=f"Snapshot saved to {path}",
            notif_type="snapshot",
        )

    def notify_backend_restart(self):
        return self.create(
            title="Backend Restarted",
            message="The AI surveillance backend was restarted.",
            notif_type="backend",
        )

    def notify_settings_changed(self, changed_keys):
        keys_str = ", ".join(changed_keys) if changed_keys else "unknown"
        return self.create(
            title="Settings Updated",
            message=f"Settings changed: {keys_str}",
            notif_type="settings",
        )

    def mark_read(self, notif_id):
        return self.db.mark_notification_read(notif_id)

    def mark_all_read(self):
        return self.db.mark_all_notifications_read()

```

---

### `backend/services/settings_service.py`

```python
"""
Settings Service — Phase 5

Wraps DatabaseManager settings CRUD and applies live mutations to the
running `config` module so that detectors pick up changes immediately
without a backend restart.
"""

import logging
import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import config
from database.db import DatabaseManager, DEFAULT_SETTINGS

# Mapping from setting key → the config attribute it controls (if any)
_CONFIG_MAP = {
    "confidence_threshold":  "CONFIDENCE_THRESHOLD",
    "compute_mode":          "DEVICE",
    "logging_level":         None,   # handled specially
}

# Keys whose values must be cast before writing to config
_FLOAT_KEYS  = {"confidence_threshold"}
_INT_KEYS    = {"auto_refresh_interval", "camera_reconnect_delay",
                "max_snapshot_storage", "data_retention_days"}
_BOOL_KEYS   = {"snapshot_enabled", "notifications_enabled"}


def _cast(key: str, raw: str):
    """Cast a raw string setting value to its native Python type."""
    if key in _FLOAT_KEYS:
        return float(raw)
    if key in _INT_KEYS:
        return int(raw)
    if key in _BOOL_KEYS:
        return raw.lower() in ("true", "1", "yes")
    return raw  # str for everything else


class SettingsService:

    def __init__(self):
        self.db = DatabaseManager()

    # ------------------------------------------------------------------
    # Read
    # ------------------------------------------------------------------

    def get_all(self) -> dict:
        """Return all settings as a typed {key: native_value} dict."""
        raw = self.db.get_all_settings()
        return {k: _cast(k, v) for k, v in raw.items()}

    def get(self, key: str):
        """Return a single setting value (typed), or None."""
        raw = self.db.get_setting(key)
        if raw is None:
            return None
        return _cast(key, raw)

    # ------------------------------------------------------------------
    # Write
    # ------------------------------------------------------------------

    def update(self, key: str, value) -> bool:
        """
        Persist a setting and apply it live where possible.
        Returns False if the key is unknown.
        """
        if key not in DEFAULT_SETTINGS:
            return False

        ok = self.db.set_setting(key, value)
        if ok:
            self._apply_live(key, value)
        return ok

    def bulk_update(self, payload: dict) -> dict:
        """
        Update multiple settings at once.
        Returns {key: bool} indicating success per key.
        """
        results = {}
        for key, value in payload.items():
            results[key] = self.update(key, value)
        return results

    def reset(self):
        """Reset all settings to defaults and re-apply live."""
        self.db.reset_settings()
        # Re-apply all defaults to config
        for key, raw_value in DEFAULT_SETTINGS.items():
            self._apply_live(key, raw_value)

    # ------------------------------------------------------------------
    # Live application (no restart needed)
    # ------------------------------------------------------------------

    def _apply_live(self, key: str, raw_value):
        """Mutate the running config module / logging level in-process."""
        try:
            value = _cast(key, str(raw_value))

            if key == "confidence_threshold":
                config.CONFIDENCE_THRESHOLD = float(value)

            elif key == "compute_mode":
                # Only update if it's a concrete override (not "auto")
                if str(value).lower() == "cpu":
                    config.DEVICE = "cpu"
                elif str(value).lower() == "cuda":
                    import torch
                    config.DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
                # "auto" — leave existing config.DEVICE as-is

            elif key == "logging_level":
                level_str = str(value).upper()
                level = getattr(logging, level_str, logging.INFO)
                logging.getLogger().setLevel(level)

        except Exception as exc:
            logging.warning("settings_service: could not apply '%s' live: %s", key, exc)

```

---

### `backend/services/system_service.py`

```python
import os
import sys
import sqlite3
import torch

# Add project root to Python path
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import config


class SystemService:

    def __init__(self):

        self.database = os.path.join(ROOT_DIR, "events.db")

    def get_status(self):

        database_status = "Disconnected"

        try:

            conn = sqlite3.connect(self.database)

            conn.close()

            database_status = "Connected"

        except:

            pass

        gpu_name = "CPU"

        if torch.cuda.is_available():

            gpu_name = torch.cuda.get_device_name(0)

        return {

            "status": "online",

            "device": config.DEVICE,

            "gpu": gpu_name,

            "database": database_status,

            "camera_count": 1,

            "models": [

                "Weapon Detector",

                "Fire Detector"

            ]

        }
```

---

### `backend/static/images`

```

```

---

### `backend/static/css/style.css`

```css
body{
    background:#f5f5f5;
}

.video-placeholder{

    height:500px;

    display:flex;

    align-items:center;

    justify-content:center;

    background:#111;

    color:white;

    font-size:24px;

}

.card{

    border-radius:12px;

}
```

---

### `backend/static/js/dashboard.js`

```javascript
async function loadStatistics(){

    const response = await fetch("/api/statistics");

    const stats = await response.json();

    document.getElementById("totalEvents").innerText =
        stats.total_events;

}

async function loadEvents(){

    const response =
        await fetch("/api/events");

    const data =
        await response.json();

    const table =
        document.getElementById("eventsTable");

    table.innerHTML="";

    data.forEach(event=>{

        table.innerHTML+=`

        <tr>

            <td>${event.id}</td>

            <td>${event.timestamp}</td>

            <td>${event.class_name}</td>

            <td>${(event.confidence*100).toFixed(1)}%</td>

        </tr>

        `;

    });

}

loadStatistics();

loadEvents();

setInterval(loadStatistics,3000);

setInterval(loadEvents,3000);
```

---

### `backend/templates/index.html`

```html
<!DOCTYPE html>
<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1">

    <title>AI Surveillance Platform</title>

    <link
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
        rel="stylesheet">

    <link
        rel="stylesheet"
        href="{{ url_for('static', filename='css/style.css') }}">

</head>

<body>

<div class="container-fluid p-4">

    <h2 class="mb-4">

        AI Video Surveillance Platform

    </h2>

    <div class="row">

        <div class="col-lg-8">

            <div class="card shadow">

                <div class="card-header">

                    Live Camera

                </div>

                <div class="card-body">

                    <div class="video-placeholder">

                        Live Stream Coming Soon

                    </div>

                </div>

            </div>

        </div>

        <div class="col-lg-4">

            <div class="card shadow mb-3">

                <div class="card-header">

                    System Status

                </div>

                <div class="card-body">

                    <p><strong>Device:</strong> CUDA</p>

                    <p><strong>Status:</strong> Online</p>

                    <p><strong>Threat:</strong>

                        <span class="badge bg-danger">

                            Critical

                        </span>

                    </p>

                </div>

            </div>

            <div class="card shadow">

                <div class="card-header">

                    Statistics

                </div>

                <div class="card-body">

                    <h3 id="totalEvents">

                        0

                    </h3>

                    Total Events

                </div>

            </div>

        </div>

    </div>

    <div class="card shadow mt-4">

        <div class="card-header">

            Recent Events

        </div>

        <div class="card-body">

            <table class="table table-striped">

                <thead>

                <tr>

                    <th>ID</th>

                    <th>Time</th>

                    <th>Object</th>

                    <th>Confidence</th>

                </tr>

                </thead>

                <tbody id="eventsTable">

                </tbody>

            </table>

        </div>

    </div>

</div>

<script src="{{ url_for('static', filename='js/dashboard.js') }}"></script>

</body>

</html>
```

---

### `camera/__init__.py`

```python

```

---

### `camera/camera_manager.py`

```python
"""
Camera Registry

Singleton that owns all active CameraStream instances and keeps the SQLite
cameras table in sync with runtime health state.

Responsibilities:
  - Load all enabled cameras from the DB on startup and start their streams.
  - Provide get_stream(camera_id) for the MJPEG video-feed route.
  - Run a background health-check thread that updates status / last_seen.
  - Wire the AI detection pipeline into each stream so every frame carries
    bounding boxes and threat overlays before being served to the frontend.
  - Thread-safe CRUD operations so Flask routes can add/update/delete cameras
    while streams are running.
"""

import threading
import time
import os
import sys

# Ensure project root on path when this module is imported from backend/
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from utils.logger import logger
from camera.stream import CameraStream


class CameraRegistry:
    """Singleton registry managing all camera streams."""

    _instance = None
    _init_lock = threading.Lock()

    def __new__(cls):
        with cls._init_lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False
            return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True

        self._streams: dict[int, CameraStream] = {}
        self._lock = threading.Lock()

        # Lazy imports to avoid circular dependencies at module load time
        self._db = None
        self._pipeline = None

        self._start_health_check_thread()
        logger.info("[CameraRegistry] Initialized.")

    # ------------------------------------------------------------------
    # Lazy initializers (called once on first use from Flask context)
    # ------------------------------------------------------------------

    def _get_db(self):
        if self._db is None:
            from database.db import DatabaseManager
            self._db = DatabaseManager()
        return self._db

    def _get_pipeline(self):
        """Build and cache the AI detection pipeline callable."""
        if self._pipeline is None:
            try:
                from detection.detection_manager import DetectionManager
                from renderer.renderer import Renderer
                from threat_engine.engine import ThreatEngine
                from event_manager.event_manager import EventManager
                from storage.snapshot_manager import SnapshotManager

                detection_manager = DetectionManager()
                renderer = Renderer()
                threat_engine = ThreatEngine()
                snapshot_manager = SnapshotManager()
                event_manager = EventManager(self._get_db(), snapshot_manager)

                def pipeline(frame):
                    detections = detection_manager.detect(frame)
                    threat = threat_engine.evaluate(detections)
                    for det in detections:
                        renderer.draw_detection(frame, det)
                    renderer.draw_threat(frame, threat)
                    event_manager.process(frame, detections)
                    return frame

                self._pipeline = pipeline
                logger.info("[CameraRegistry] AI pipeline loaded.")
            except Exception as exc:
                logger.error(f"[CameraRegistry] Pipeline load failed: {exc}")
                self._pipeline = None  # run without AI if model unavailable
        return self._pipeline

    # ------------------------------------------------------------------
    # Startup — load cameras from DB
    # ------------------------------------------------------------------

    def load_cameras(self):
        """Load all enabled cameras from DB and start their streams.
        Call this once after the Flask app context is ready."""
        cameras = self._get_db().get_all_cameras()
        pipeline = self._get_pipeline()
        for cam in cameras:
            if cam["enabled"]:
                self._start_stream(cam["id"], cam["source"], pipeline)
        logger.info(f"[CameraRegistry] Loaded {len(cameras)} camera(s) from DB.")

    # ------------------------------------------------------------------
    # Stream lifecycle
    # ------------------------------------------------------------------

    def _start_stream(self, camera_id: int, source: str, pipeline=None):
        """Internal — create and register a CameraStream."""
        with self._lock:
            # Stop existing stream if present
            if camera_id in self._streams:
                self._streams[camera_id].stop()
            stream = CameraStream(
                camera_id=camera_id,
                source=source,
                detection_pipeline=pipeline,
            )
            self._streams[camera_id] = stream

    def add_stream(self, camera_id: int, source: str):
        """Start a stream for a newly added camera."""
        # Warn if another stream already owns this webcam index
        normalized = self._normalize_source_for_check(source)
        with self._lock:
            for existing_id, existing_stream in self._streams.items():
                if existing_id != camera_id and existing_stream.source == normalized:
                    logger.warning(
                        f"[CameraRegistry] Source '{source}' is already in use by "
                        f"camera {existing_id}. Camera {camera_id} may fail to open."
                    )
                    break
        pipeline = self._get_pipeline()
        self._start_stream(camera_id, source, pipeline)

    def stop_stream(self, camera_id: int):
        """Stop and remove a camera stream."""
        with self._lock:
            stream = self._streams.pop(camera_id, None)
        if stream:
            stream.stop()

    def restart_stream(self, camera_id: int, source: str):
        """Stop existing stream and start a fresh one (used after edit)."""
        self.stop_stream(camera_id)
        pipeline = self._get_pipeline()
        self._start_stream(camera_id, source, pipeline)

    # ------------------------------------------------------------------
    # Frame access (used by MJPEG route)
    # ------------------------------------------------------------------

    def get_stream(self, camera_id: int) -> CameraStream | None:
        with self._lock:
            return self._streams.get(camera_id)

    def get_frame(self, camera_id: int) -> bytes | None:
        stream = self.get_stream(camera_id)
        if stream is None:
            return None
        return stream.get_frame()

    # ------------------------------------------------------------------
    # Health-check background thread
    # ------------------------------------------------------------------

    def _start_health_check_thread(self):
        t = threading.Thread(
            target=self._health_check_loop,
            daemon=True,
            name="cam-health",
        )
        t.start()

    def _health_check_loop(self):
        """Every 5 s — sync stream online state into the cameras DB table."""
        while True:
            time.sleep(5)
            try:
                self._run_health_check()
            except Exception as exc:
                logger.error(f"[HealthCheck] Error: {exc}")

    def _run_health_check(self):
        with self._lock:
            streams_snapshot = dict(self._streams)

        db = self._get_db()
        for camera_id, stream in streams_snapshot.items():
            status = "Online" if stream.is_online else "Offline"
            resolution = stream.resolution if stream.resolution != "Unknown" else None
            db.set_camera_status(camera_id, status, resolution=resolution)

    @staticmethod
    def _normalize_source_for_check(source: str):
        """Normalize source the same way CameraStream does for comparison."""
        s = source.strip()
        if s.isdigit():
            return int(s)
        return s


# Module-level singleton accessor
registry = CameraRegistry()
```

---

### `camera/stream.py`

```python
"""
Camera Stream Module

Handles video capture from:
  - Webcam (integer index, e.g. 0)
  - Local video file (e.g. "video.mp4")
  - IP Camera / RTSP stream (e.g. "rtsp://user:pass@192.168.1.100/stream1")
  - NVR / DVR RTSP feeds

Features:
  - Non-blocking threaded capture loop
  - Automatic reconnect with exponential back-off
  - Configurable connection timeout
  - Frame skipping when consumer is slow (always serves latest frame)
  - Resolution and real-time FPS tracking
  - Online/offline status exposed for health checks
"""

import threading
import time
from collections import deque

import cv2

from utils.logger import logger


# RTSP-optimised OpenCV back-end flags
_RTSP_FLAGS = cv2.CAP_FFMPEG


class CameraStream:
    """
    Thread-safe camera stream that continuously captures frames in the
    background and exposes the latest processed frame for MJPEG streaming.

    Parameters
    ----------
    camera_id : int
        Database ID of the camera (used for logging).
    source : str | int
        Video source — integer for webcam, string URL for files / RTSP.
    detection_pipeline : callable | None
        Optional callable ``fn(frame) -> annotated_frame``.  When provided
        it is applied inside the capture thread so every frame carries live
        AI detections.
    timeout : float
        Seconds to wait for a successful frame before declaring the stream
        offline and initiating reconnect.
    max_retries : int
        Maximum reconnect attempts before the stream gives up permanently.
        Use -1 for unlimited retries.
    """

    def __init__(
        self,
        camera_id: int,
        source,
        detection_pipeline=None,
        timeout: float = 10.0,
        max_retries: int = -1,
    ):
        self.camera_id = camera_id
        self.source = self._normalize_source(source)
        self.detection_pipeline = detection_pipeline
        self.timeout = timeout
        self.max_retries = max_retries

        # True when source is a local video file (enables auto-loop at EOF)
        self._is_file = self._detect_is_file(self.source)

        # Public health state
        self.is_online: bool = False
        self.fps_actual: float = 0.0
        self.resolution: str = "Unknown"

        # Internal state
        self._cap: cv2.VideoCapture | None = None
        self._frame = None
        self._frame_lock = threading.Lock()
        self._running = False
        self._thread: threading.Thread | None = None
        self._retry_count = 0
        self._fps_times: deque = deque(maxlen=30)  # rolling FPS window

        self.start()

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def start(self):
        """Start the background capture thread."""
        if self._running:
            return
        self._running = True
        self._thread = threading.Thread(target=self._run, daemon=True, name=f"cam-{self.camera_id}")
        self._thread.start()
        logger.info(f"[Camera {self.camera_id}] Stream thread started — source: {self.source}")

    def stop(self):
        """Signal the capture thread to stop and release resources."""
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)
        self._release_cap()
        logger.info(f"[Camera {self.camera_id}] Stream stopped.")

    # ------------------------------------------------------------------
    # Frame access (consumer side)
    # ------------------------------------------------------------------

    def get_frame(self) -> bytes | None:
        """
        Return the latest JPEG-encoded frame as bytes, or None if no frame
        is available yet.
        """
        with self._frame_lock:
            if self._frame is None:
                return None
            ok, jpeg = cv2.imencode(
                ".jpg", self._frame, [cv2.IMWRITE_JPEG_QUALITY, 85]
            )
            return jpeg.tobytes() if ok else None

    # ------------------------------------------------------------------
    # Internal capture loop
    # ------------------------------------------------------------------

    def _run(self):
        while self._running:
            if not self._connect():
                # Exponential back-off before retrying
                wait = min(30, 2 ** min(self._retry_count, 5))
                logger.warning(
                    f"[Camera {self.camera_id}] Reconnect in {wait}s "
                    f"(attempt {self._retry_count})"
                )
                self._wait_interruptible(wait)
                continue

            self._retry_count = 0
            self.is_online = True
            logger.info(f"[Camera {self.camera_id}] Connected — {self.resolution}")

            last_frame_time = time.time()

            while self._running:
                ok, frame = self._cap.read()

                if not ok or frame is None:
                    # --- Video-file EOF: loop back to frame 0 instead of reconnecting ---
                    if self._is_file and self._cap is not None:
                        self._cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                        continue

                    # Check if timeout exceeded
                    if time.time() - last_frame_time > self.timeout:
                        logger.warning(
                            f"[Camera {self.camera_id}] Timeout — no frame for "
                            f"{self.timeout}s. Reconnecting…"
                        )
                        break
                    time.sleep(0.02)
                    continue

                last_frame_time = time.time()
                self._update_fps()

                # Run detection pipeline if wired up
                if self.detection_pipeline is not None:
                    try:
                        frame = self.detection_pipeline(frame)
                    except Exception as exc:
                        logger.error(
                            f"[Camera {self.camera_id}] Detection error: {exc}"
                        )

                with self._frame_lock:
                    self._frame = frame

            # Stream dropped — mark offline and reconnect
            self.is_online = False
            self._release_cap()

            if self.max_retries != -1:
                self._retry_count += 1
                if self._retry_count > self.max_retries:
                    logger.error(
                        f"[Camera {self.camera_id}] Max retries reached. Giving up."
                    )
                    break

    def _connect(self) -> bool:
        """Open the video capture. Returns True on success."""
        try:
            self._release_cap()

            is_rtsp = isinstance(self.source, str) and self.source.lower().startswith("rtsp")

            if is_rtsp:
                self._cap = cv2.VideoCapture(self.source, _RTSP_FLAGS)
                # Low-latency: keep only the most recent frame in buffer
                self._cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
            else:
                self._cap = cv2.VideoCapture(self.source)

            if not self._cap.isOpened():
                return False

            # Read actual properties
            w = int(self._cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            h = int(self._cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            if w and h:
                self.resolution = f"{w}x{h}"

            return True

        except Exception as exc:
            logger.error(f"[Camera {self.camera_id}] Connection error: {exc}")
            return False

    def _release_cap(self):
        if self._cap is not None:
            try:
                self._cap.release()
            except Exception:
                pass
            self._cap = None

    def _update_fps(self):
        now = time.time()
        self._fps_times.append(now)
        if len(self._fps_times) >= 2:
            elapsed = self._fps_times[-1] - self._fps_times[0]
            if elapsed > 0:
                self.fps_actual = round((len(self._fps_times) - 1) / elapsed, 1)

    def _wait_interruptible(self, seconds: float):
        """Sleep in short intervals so stop() is responsive."""
        deadline = time.time() + seconds
        while self._running and time.time() < deadline:
            time.sleep(0.5)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _normalize_source(source):
        """Convert source string to int if it represents a device index."""
        if isinstance(source, str) and source.strip().isdigit():
            return int(source.strip())
        return source

    @staticmethod
    def _detect_is_file(source) -> bool:
        """Return True when source looks like a local file path (not RTSP/HTTP/device)."""
        if isinstance(source, int):
            return False
        s = str(source).lower().strip()
        if s.startswith(("rtsp://", "rtmp://", "http://", "https://")):
            return False
        # Treat anything else (relative or absolute path) as a file
        return True

    def is_open(self) -> bool:
        """Legacy compatibility check."""
        return self.is_online

    def release(self):
        """Alias for stop()."""
        self.stop()
```

---

### `database/__init__.py`

```python

```

---

### `database/db.py`

```python
"""
SQLite Database Manager Module

Provides persistent storage for AI detection logs, events, camera registry,
snapshot metadata, notifications, and persistent application settings.

Phase 6: Added event lifecycle (status/notes/acknowledge/close), snapshot
         management (soft-delete, file_size, resolution), notifications table,
         filtered/paginated queries, storage info, and auto-cleanup.
"""

import os
import sqlite3
from datetime import datetime, timedelta

import config

# ---------------------------------------------------------------------------
# Default settings — seeded once on first launch via INSERT OR IGNORE
# ---------------------------------------------------------------------------
DEFAULT_SETTINGS = {
    "confidence_threshold":  str(0.60),
    "snapshot_enabled":      "true",
    "auto_refresh_interval": "5",
    "compute_mode":          "auto",
    "logging_level":         "INFO",
    "camera_reconnect_delay":"5",
    "theme":                 "dark",
    "notifications_enabled": "true",
    "max_snapshot_storage":  "500",
    "facility_name":         "AI Surveillance Platform",
    "data_retention_days":   "90",
    # Phase 6 additions
    "snapshot_cleanup_enabled": "false",
    "snapshot_cleanup_days":    "90",
}


class DatabaseManager:

    def __init__(self, db_path=None):
        self.db_path = db_path or config.DATABASE_NAME
        self.connection = sqlite3.connect(self.db_path, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self._lock = __import__("threading").Lock()
        self.create_table()
        self._migrate()

    def _cursor(self):
        """Return a fresh cursor for each query to avoid cross-thread cursor reuse."""
        return self.connection.cursor()

    # =========================================================================
    # SCHEMA CREATION
    # =========================================================================

    def create_table(self):
        """Initialize all tables if not already created."""
        with self._lock:
            cur = self._cursor()

            # Detections / events table
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS detections (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    camera_name TEXT,
                    detector_name TEXT,
                    threat_level TEXT,
                    class_name TEXT,
                    confidence REAL,
                    processing_time_ms REAL,
                    x1 INTEGER,
                    y1 INTEGER,
                    x2 INTEGER,
                    y2 INTEGER,
                    image_path TEXT,
                    -- Phase 6 additions
                    status TEXT DEFAULT 'new',
                    notes TEXT DEFAULT '',
                    reviewed_by TEXT DEFAULT '',
                    reviewed_at TEXT DEFAULT '',
                    deleted INTEGER DEFAULT 0,
                    file_size INTEGER DEFAULT 0,
                    snap_resolution TEXT DEFAULT ''
                )
                """
            )

            # Camera registry table
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS cameras (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    source TEXT NOT NULL,
                    type TEXT DEFAULT 'Webcam',
                    status TEXT DEFAULT 'Offline',
                    enabled INTEGER DEFAULT 1,
                    fps INTEGER DEFAULT 30,
                    last_seen TEXT,
                    resolution TEXT DEFAULT 'Unknown'
                )
                """
            )

            # Persistent settings table
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL,
                    updated_at TEXT
                )
                """
            )

            # Notifications table (Phase 6)
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS notifications (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    message TEXT DEFAULT '',
                    type TEXT DEFAULT 'info',
                    timestamp TEXT NOT NULL,
                    read INTEGER DEFAULT 0
                )
                """
            )

            self.connection.commit()

        # Auto-seed defaults on first launch
        self._seed_default_camera()
        self._seed_default_settings()

    def _migrate(self):
        """Add Phase 6 columns to existing databases that were created before."""
        phase6_columns = [
            ("detections", "status",         "TEXT DEFAULT 'new'"),
            ("detections", "notes",          "TEXT DEFAULT ''"),
            ("detections", "reviewed_by",    "TEXT DEFAULT ''"),
            ("detections", "reviewed_at",    "TEXT DEFAULT ''"),
            ("detections", "deleted",        "INTEGER DEFAULT 0"),
            ("detections", "file_size",      "INTEGER DEFAULT 0"),
            ("detections", "snap_resolution","TEXT DEFAULT ''"),
        ]
        with self._lock:
            cur = self._cursor()
            cur.execute("PRAGMA table_info(detections)")
            existing = {row["name"] for row in cur.fetchall()}
            for table, col, coldef in phase6_columns:
                if col not in existing:
                    cur.execute(f"ALTER TABLE {table} ADD COLUMN {col} {coldef}")
            self.connection.commit()

    def _seed_default_camera(self):
        """Insert a default webcam entry if no cameras exist yet."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT COUNT(*) FROM cameras")
            count = cur.fetchone()[0]
        if count == 0:
            self.add_camera(
                name="Default Camera",
                source=str(config.VIDEO_SOURCE),
                cam_type="Webcam",
                fps=30,
            )

    def _seed_default_settings(self):
        """Insert default settings rows — skips keys that already exist."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            for key, value in DEFAULT_SETTINGS.items():
                cur.execute(
                    "INSERT OR IGNORE INTO settings (key, value, updated_at) VALUES (?, ?, ?)",
                    (key, value, ts),
                )
            self.connection.commit()

    # =========================================================================
    # CAMERA CRUD
    # =========================================================================

    def add_camera(self, name, source, cam_type="Webcam", fps=30, resolution="Unknown"):
        """Insert a new camera and return its id."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                INSERT INTO cameras (name, source, type, status, enabled, fps, last_seen, resolution)
                VALUES (?, ?, ?, 'Offline', 1, ?, NULL, ?)
                """,
                (name, source, cam_type, fps, resolution),
            )
            self.connection.commit()
            return cur.lastrowid

    def get_all_cameras(self):
        """Return all camera records as a list of dicts."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM cameras ORDER BY id ASC")
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_camera(self, camera_id):
        """Return a single camera record or None."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM cameras WHERE id = ?", (camera_id,))
            row = cur.fetchone()
        return dict(row) if row else None

    def update_camera(self, camera_id, **fields):
        """Update allowed fields on a camera record."""
        allowed = {"name", "source", "type", "fps", "resolution", "enabled"}
        updates = {k: v for k, v in fields.items() if k in allowed}
        if not updates:
            return False
        set_clause = ", ".join(f"{k} = ?" for k in updates)
        values = list(updates.values()) + [camera_id]
        with self._lock:
            cur = self._cursor()
            cur.execute(
                f"UPDATE cameras SET {set_clause} WHERE id = ?", values
            )
            self.connection.commit()
        return cur.rowcount > 0

    def set_camera_status(self, camera_id, status, last_seen=None, resolution=None):
        """Update runtime status fields (called by the health-check thread)."""
        ts = last_seen or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            if resolution:
                cur.execute(
                    "UPDATE cameras SET status = ?, last_seen = ?, resolution = ? WHERE id = ?",
                    (status, ts, resolution, camera_id),
                )
            else:
                cur.execute(
                    "UPDATE cameras SET status = ?, last_seen = ? WHERE id = ?",
                    (status, ts, camera_id),
                )
            self.connection.commit()

    def delete_camera(self, camera_id):
        """Remove a camera record. Returns True if a row was deleted."""
        with self._lock:
            cur = self._cursor()
            cur.execute("DELETE FROM cameras WHERE id = ?", (camera_id,))
            deleted = cur.rowcount > 0
            self.connection.commit()
        return deleted

    # =========================================================================
    # SETTINGS CRUD
    # =========================================================================

    def get_all_settings(self):
        """Return all settings as a plain {key: value} dict."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT key, value FROM settings ORDER BY key ASC")
            rows = cur.fetchall()
        return {row["key"]: row["value"] for row in rows}

    def get_setting(self, key):
        """Return the value of a single setting, or None if missing."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT value FROM settings WHERE key = ?", (key,))
            row = cur.fetchone()
        return row["value"] if row else None

    def set_setting(self, key, value):
        """Upsert a setting. Returns True on success, False if key unknown."""
        if key not in DEFAULT_SETTINGS:
            return False
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                INSERT INTO settings (key, value, updated_at)
                VALUES (?, ?, ?)
                ON CONFLICT(key) DO UPDATE SET value = excluded.value,
                                               updated_at = excluded.updated_at
                """,
                (key, str(value), ts),
            )
            self.connection.commit()
        return True

    def reset_settings(self):
        """Delete all settings rows and re-seed defaults."""
        with self._lock:
            cur = self._cursor()
            cur.execute("DELETE FROM settings")
            self.connection.commit()
        self._seed_default_settings()

    # =========================================================================
    # DETECTIONS / EVENTS
    # =========================================================================

    def add_detection(
        self,
        detection,
        image_path,
        camera_name="Camera 1",
        detector_name="Weapon Detector",
        threat_level="LOW",
    ):
        """Insert a detection event into the database."""
        # Measure file size if path exists
        file_size = 0
        if image_path and os.path.isfile(image_path):
            file_size = os.path.getsize(image_path)

        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                INSERT INTO detections (
                    timestamp, camera_name, detector_name, threat_level,
                    class_name, confidence, processing_time_ms,
                    x1, y1, x2, y2, image_path,
                    status, notes, file_size
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'new', '', ?)
                """,
                (
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    camera_name,
                    detector_name,
                    threat_level,
                    detection.class_name,
                    detection.confidence,
                    detection.inference_time,
                    detection.x1,
                    detection.y1,
                    detection.x2,
                    detection.y2,
                    image_path,
                    file_size,
                ),
            )
            self.connection.commit()

    def get_all_events(self):
        """Retrieve all detection events ordered by latest (excludes soft-deleted)."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM detections WHERE deleted = 0 ORDER BY id DESC")
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_event(self, event_id):
        """Retrieve a single event by id."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM detections WHERE id = ? AND deleted = 0", (event_id,))
            row = cur.fetchone()
        return dict(row) if row else None

    def get_latest_events(self, limit=20):
        """Retrieve the N most recent events (excludes soft-deleted)."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "SELECT * FROM detections WHERE deleted = 0 ORDER BY id DESC LIMIT ?", (limit,)
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_events_filtered(
        self,
        camera=None,
        threat=None,
        confidence_min=None,
        confidence_max=None,
        date_from=None,
        date_to=None,
        status=None,
        class_name=None,
        sort="newest",
        page=1,
        per_page=25,
    ):
        """Filtered, sorted, paginated event query. Returns (rows, total_count)."""
        conditions = ["deleted = 0"]
        params = []

        if camera:
            conditions.append("camera_name LIKE ?")
            params.append(f"%{camera}%")
        if threat:
            conditions.append("threat_level = ?")
            params.append(threat.upper())
        if class_name:
            conditions.append("class_name LIKE ?")
            params.append(f"%{class_name}%")
        if confidence_min is not None:
            conditions.append("confidence >= ?")
            params.append(float(confidence_min) / 100)
        if confidence_max is not None:
            conditions.append("confidence <= ?")
            params.append(float(confidence_max) / 100)
        if date_from:
            conditions.append("timestamp >= ?")
            params.append(date_from)
        if date_to:
            conditions.append("timestamp <= ?")
            params.append(date_to + " 23:59:59")
        if status:
            conditions.append("status = ?")
            params.append(status.lower())

        where = " AND ".join(conditions)
        sort_map = {
            "newest":    "id DESC",
            "oldest":    "id ASC",
            "conf_high": "confidence DESC",
            "conf_low":  "confidence ASC",
            "threat":    "threat_level DESC",
        }
        order = sort_map.get(sort, "id DESC")
        offset = (page - 1) * per_page

        with self._lock:
            cur = self._cursor()
            cur.execute(f"SELECT COUNT(*) FROM detections WHERE {where}", params)
            total = cur.fetchone()[0]
            cur.execute(
                f"SELECT * FROM detections WHERE {where} ORDER BY {order} LIMIT ? OFFSET ?",
                params + [per_page, offset],
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows], total

    def acknowledge_event(self, event_id, reviewed_by="operator"):
        """Set event status to acknowledged."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "UPDATE detections SET status = 'acknowledged', reviewed_by = ?, reviewed_at = ? WHERE id = ?",
                (reviewed_by, ts, event_id),
            )
            self.connection.commit()
        return cur.rowcount > 0

    def close_event(self, event_id, reviewed_by="operator"):
        """Set event status to closed."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "UPDATE detections SET status = 'closed', reviewed_by = ?, reviewed_at = ? WHERE id = ?",
                (reviewed_by, ts, event_id),
            )
            self.connection.commit()
        return cur.rowcount > 0

    def delete_event(self, event_id):
        """Soft-delete a single event."""
        with self._lock:
            cur = self._cursor()
            cur.execute("UPDATE detections SET deleted = 1 WHERE id = ?", (event_id,))
            self.connection.commit()
        return cur.rowcount > 0

    def bulk_delete_events(self, event_ids):
        """Soft-delete multiple events. event_ids: list of int."""
        if not event_ids:
            return 0
        placeholders = ",".join("?" * len(event_ids))
        with self._lock:
            cur = self._cursor()
            cur.execute(
                f"UPDATE detections SET deleted = 1 WHERE id IN ({placeholders})",
                event_ids,
            )
            self.connection.commit()
        return cur.rowcount

    def update_event_notes(self, event_id, notes):
        """Save operator notes for an event."""
        with self._lock:
            cur = self._cursor()
            cur.execute("UPDATE detections SET notes = ? WHERE id = ?", (notes, event_id))
            self.connection.commit()
        return cur.rowcount > 0

    # =========================================================================
    # SNAPSHOTS
    # =========================================================================

    def get_latest_detection(self):
        """Retrieve the single most recent detection."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM detections WHERE deleted = 0 ORDER BY id DESC LIMIT 1")
            row = cur.fetchone()
        return dict(row) if row else None

    def get_snapshots(self, limit=20):
        """Retrieve the N most recent snapshot metadata records."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                SELECT id, timestamp, class_name, confidence, image_path,
                       threat_level, camera_name, file_size, snap_resolution
                FROM detections
                WHERE deleted = 0 AND image_path IS NOT NULL AND image_path != ''
                ORDER BY id DESC
                LIMIT ?
                """,
                (limit,),
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_snapshots_filtered(
        self,
        camera=None,
        threat=None,
        filename=None,
        date_from=None,
        date_to=None,
        page=1,
        per_page=24,
    ):
        """Filtered, paginated snapshot query. Returns (rows, total_count)."""
        conditions = ["deleted = 0", "image_path IS NOT NULL", "image_path != ''"]
        params = []

        if camera:
            conditions.append("camera_name LIKE ?")
            params.append(f"%{camera}%")
        if threat:
            conditions.append("threat_level = ?")
            params.append(threat.upper())
        if filename:
            conditions.append("image_path LIKE ?")
            params.append(f"%{filename}%")
        if date_from:
            conditions.append("timestamp >= ?")
            params.append(date_from)
        if date_to:
            conditions.append("timestamp <= ?")
            params.append(date_to + " 23:59:59")

        where = " AND ".join(conditions)
        offset = (page - 1) * per_page

        with self._lock:
            cur = self._cursor()
            cur.execute(f"SELECT COUNT(*) FROM detections WHERE {where}", params)
            total = cur.fetchone()[0]
            cur.execute(
                f"""
                SELECT id, timestamp, class_name, confidence, image_path,
                       threat_level, camera_name, file_size, snap_resolution
                FROM detections
                WHERE {where}
                ORDER BY id DESC
                LIMIT ? OFFSET ?
                """,
                params + [per_page, offset],
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows], total

    def delete_snapshot(self, snapshot_id):
        """Soft-delete a snapshot record."""
        with self._lock:
            cur = self._cursor()
            cur.execute("UPDATE detections SET deleted = 1 WHERE id = ?", (snapshot_id,))
            self.connection.commit()
        return cur.rowcount > 0

    def bulk_delete_snapshots(self, snapshot_ids):
        """Soft-delete multiple snapshots."""
        if not snapshot_ids:
            return 0
        placeholders = ",".join("?" * len(snapshot_ids))
        with self._lock:
            cur = self._cursor()
            cur.execute(
                f"UPDATE detections SET deleted = 1 WHERE id IN ({placeholders})",
                snapshot_ids,
            )
            self.connection.commit()
        return cur.rowcount

    def get_storage_info(self):
        """Return snapshot count and total file size in bytes."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                SELECT COUNT(*) as count, COALESCE(SUM(file_size), 0) as total_bytes
                FROM detections
                WHERE deleted = 0 AND image_path IS NOT NULL AND image_path != ''
                """
            )
            row = cur.fetchone()
        return {
            "snapshot_count": row["count"],
            "total_bytes": row["total_bytes"],
        }

    def cleanup_old_snapshots(self, days=90):
        """Soft-delete snapshots older than `days` days."""
        cutoff = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "UPDATE detections SET deleted = 1 WHERE timestamp < ? AND image_path IS NOT NULL",
                (cutoff,),
            )
            self.connection.commit()
        return cur.rowcount

    def get_detections_today_count(self):
        """Count detections recorded today."""
        today = datetime.now().strftime("%Y-%m-%d")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "SELECT COUNT(*) FROM detections WHERE timestamp LIKE ? AND deleted = 0",
                (f"{today}%",),
            )
            row = cur.fetchone()
        return row[0]

    # =========================================================================
    # NOTIFICATIONS
    # =========================================================================

    def add_notification(self, title, message="", notif_type="info"):
        """Insert a new notification."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "INSERT INTO notifications (title, message, type, timestamp, read) VALUES (?, ?, ?, ?, 0)",
                (title, message, notif_type, ts),
            )
            self.connection.commit()
            return cur.lastrowid

    def get_notifications(self, limit=50):
        """Return most recent notifications."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "SELECT * FROM notifications ORDER BY id DESC LIMIT ?", (limit,)
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_unread_count(self):
        """Return the count of unread notifications."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT COUNT(*) FROM notifications WHERE read = 0")
            row = cur.fetchone()
        return row[0]

    def mark_notification_read(self, notif_id):
        """Mark a single notification as read."""
        with self._lock:
            cur = self._cursor()
            cur.execute("UPDATE notifications SET read = 1 WHERE id = ?", (notif_id,))
            self.connection.commit()
        return cur.rowcount > 0

    def mark_all_notifications_read(self):
        """Mark all notifications as read."""
        with self._lock:
            cur = self._cursor()
            cur.execute("UPDATE notifications SET read = 1 WHERE read = 0")
            self.connection.commit()
        return cur.rowcount

    def global_search(self, query, limit=20):
        """Search across events and cameras by query string."""
        q = f"%{query}%"
        results = {"events": [], "cameras": []}
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                SELECT id, timestamp, class_name, camera_name, threat_level, confidence
                FROM detections
                WHERE deleted = 0 AND (class_name LIKE ? OR camera_name LIKE ? OR threat_level LIKE ?)
                ORDER BY id DESC LIMIT ?
                """,
                (q, q, q, limit),
            )
            results["events"] = [dict(r) for r in cur.fetchall()]

            cur.execute(
                "SELECT id, name, source, type, status FROM cameras WHERE name LIKE ? OR source LIKE ?",
                (q, q),
            )
            results["cameras"] = [dict(r) for r in cur.fetchall()]

        return results

    def close(self):
        """Close SQLite database connection."""
        self.connection.close()
```

---

### `detection/__init__.py`

```python

```

---

### `detection/base_detector.py`

```python
"""
Base Detector Abstract Wrapper

Encapsulates YOLO model inference, hardware acceleration, and output formatting.
"""

import time
from ultralytics import YOLO

import config
from detection.detection import Detection


class BaseDetector:

    def __init__(self, model_path):
        self.model = YOLO(model_path)
        self.model.to(config.DEVICE)
        self.class_names = self.model.names

    def detect(self, frame):
        """Run YOLO model inference on input frame and return formatted Detections."""
        start = time.perf_counter()

        results = self.model.predict(
            source=frame,
            conf=config.CONFIDENCE_THRESHOLD,
            device=config.DEVICE,
            verbose=False,
        )

        inference_time = (time.perf_counter() - start) * 1000
        detections = []

        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                confidence = float(box.conf[0])
                class_id = int(box.cls[0])

                detections.append(
                    Detection(
                        class_id=class_id,
                        class_name=self.class_names[class_id],
                        confidence=confidence,
                        x1=x1,
                        y1=y1,
                        x2=x2,
                        y2=y2,
                        inference_time=inference_time,
                    )
                )

        return detections
```

---

### `detection/detection.py`

```python
"""
Detection Data Class

Encapsulates individual detection attributes, bounding box metrics, and timing metadata.
"""

from dataclasses import dataclass


@dataclass
class Detection:
    class_id: int
    class_name: str
    confidence: float
    x1: int
    y1: int
    x2: int
    y2: int
    inference_time: float

    @property
    def bbox(self):
        return (self.x1, self.y1, self.x2, self.y2)

    @property
    def center(self):
        return ((self.x1 + self.x2) // 2, (self.y1 + self.y2) // 2)

    @property
    def width(self):
        return self.x2 - self.x1

    @property
    def height(self):
        return self.y2 - self.y1
```

---

### `detection/detection_manager.py`

```python
"""
Detection Manager Module

Runs all registered AI detectors (Weapon, Fire, etc.) and aggregates detections.
"""

from detection.fire_detector import FireDetector
from detection.weapon_detector import WeaponDetector


class DetectionManager:

    def __init__(self):
        self.detectors = [WeaponDetector(), FireDetector()]

    def detect(self, frame):
        """Run all active detectors on frame and aggregate results."""
        detections = []
        for detector in self.detectors:
            detections.extend(detector.detect(frame))
        return detections

    def add_detector(self, detector):
        """Register a new detector into the pipeline."""
        self.detectors.append(detector)
```

---

### `detection/fire_detector.py`

```python
"""
Fire & Smoke Detector Module
"""

import os
from detection.base_detector import BaseDetector


class FireDetector(BaseDetector):

    def __init__(self):
        model_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "models",
            "fire.pt"
        )
        super().__init__(model_path)
```

---

### `detection/weapon_detector.py`

```python
"""
Weapon Detector Module
"""

import config
from detection.base_detector import BaseDetector


class WeaponDetector(BaseDetector):

    def __init__(self):
        super().__init__(config.MODEL_PATH)
```

---

### `event_manager/__init__.py`

```python

```

---

### `event_manager/event_manager.py`

```python
"""
Event Manager Module

Handles logging, image snapshots, and database persistence
for events generated by the AI detection pipeline.
"""

from datetime import datetime

import config
from utils.logger import logger


class EventManager:

    def __init__(self, database, snapshot_manager):
        self.database = database
        self.snapshot_manager = snapshot_manager
        self.last_saved = None

    def process(self, frame, detections):
        """Process detections, save snapshot, and log event to database."""
        for detection in detections:
            if detection.confidence < config.CONFIDENCE_THRESHOLD:
                continue

            current = datetime.now().strftime("%Y%m%d_%H%M%S")

            if current == self.last_saved:
                continue

            image_path = self.snapshot_manager.save(frame)

            # Determine threat level
            threat = "LOW"
            if detection.class_name in ["Handgun", "heavy-weapon", "fire"]:
                threat = "CRITICAL"
            elif detection.class_name == "smoke":
                threat = "HIGH"

            # Save detection to database
            self.database.add_detection(
                detection=detection,
                image_path=image_path,
                camera_name="Camera 1",
                detector_name="AI Detector",
                threat_level=threat,
            )

            logger.info(
                f"EVENT SAVED | Threat={threat} | "
                f"Object={detection.class_name} | "
                f"Confidence={detection.confidence:.2f} | Camera=Camera 1"
            )

            self.last_saved = current
```

---

### `frontend/.gitignore`

```
# Logs
logs
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*
pnpm-debug.log*
lerna-debug.log*

node_modules
dist
dist-ssr
*.local

# Editor directories and files
.vscode/*
!.vscode/extensions.json
.idea
.DS_Store
*.suo
*.ntvs*
*.njsproj
*.sln
*.sw?

```

---

### `frontend/eslint.config.js`

```javascript
import js from '@eslint/js'
import globals from 'globals'
import reactHooks from 'eslint-plugin-react-hooks'
import reactRefresh from 'eslint-plugin-react-refresh'
import react from 'eslint-plugin-react'

export default [
  { ignores: ['dist', 'node_modules'] },
  {
    files: ['**/*.{js,jsx}'],
    plugins: {
      'react-hooks': reactHooks,
      'react-refresh': reactRefresh,
      react,
    },
    rules: {
      ...js.configs.recommended.rules,
      ...reactHooks.configs.recommended.rules,
      'react-refresh/only-export-components': ['warn', { allowConstantExport: true }],
      // These two rules ensure JSX references are not flagged as unused
      'react/jsx-uses-react': 'error',
      'react/jsx-uses-vars': 'error',
      // Allow unused catch binding
      'no-unused-vars': ['error', { varsIgnorePattern: '^_', argsIgnorePattern: '^_', caughtErrors: 'none' }],
    },
    languageOptions: {
      globals: globals.browser,
      parserOptions: { ecmaFeatures: { jsx: true } },
    },
  },
]

```

---

### `frontend/index.html`

```html
<!DOCTYPE html>
<html lang="en" class="dark">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1" />
    <title>AI Surveillance Platform</title>
    <meta name="description" content="AI Surveillance Platform — Update this description to reflect the app." />
    <meta name="robots" content="index, follow" />
    <meta property="og:title" content="AI Surveillance Platform" />
    <meta property="og:description" content="AI Surveillance Platform — Update this description to reflect the app." />
    <meta property="og:type" content="website" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="AI Surveillance Platform" />
    <meta name="twitter:description" content="AI Surveillance Platform —  Update this description to reflect the app." />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>

```

---

### `frontend/package.json`

```json
{
  "name": "frontend",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "lint": "eslint .",
    "preview": "vite preview"
  },
  "dependencies": {
    "@tailwindcss/typography": "^0.5.20",
    "@tailwindcss/vite": "^4.3.2",
    "axios": "^1.18.1",
    "framer-motion": "^12.42.2",
    "lucide-react": "^1.24.0",
    "react": "^19.1.1",
    "react-dom": "^19.1.1",
    "tailwindcss": "^4.3.2",
    "tw-animate-css": "^1.4.0",
    "wouter": "^3.10.0"
  },
  "devDependencies": {
    "@eslint/js": "^9.35.0",
    "@types/react": "^19.1.10",
    "@types/react-dom": "^19.1.7",
    "@vitejs/plugin-react": "^5.0.4",
    "eslint": "^9.35.0",
    "eslint-plugin-react": "^7.37.5",
    "eslint-plugin-react-hooks": "^5.2.0",
    "eslint-plugin-react-refresh": "^0.4.20",
    "globals": "^16.4.0",
    "vite": "^7.1.5"
  }
}

```

---

### `frontend/vite.config.js`

```javascript
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig({
  plugins: [
    react(),
    tailwindcss(),
  ],
});
```

---

### `frontend/public/favicon.svg`

```
<svg xmlns="http://www.w3.org/2000/svg" width="48" height="46" fill="none" viewBox="0 0 48 46"><path fill="#863bff" d="M25.946 44.938c-.664.845-2.021.375-2.021-.698V33.937a2.26 2.26 0 0 0-2.262-2.262H10.287c-.92 0-1.456-1.04-.92-1.788l7.48-10.471c1.07-1.497 0-3.578-1.842-3.578H1.237c-.92 0-1.456-1.04-.92-1.788L10.013.474c.214-.297.556-.474.92-.474h28.894c.92 0 1.456 1.04.92 1.788l-7.48 10.471c-1.07 1.498 0 3.579 1.842 3.579h11.377c.943 0 1.473 1.088.89 1.83L25.947 44.94z" style="fill:#863bff;fill:color(display-p3 .5252 .23 1);fill-opacity:1"/><mask id="a" width="48" height="46" x="0" y="0" maskUnits="userSpaceOnUse" style="mask-type:alpha"><path fill="#000" d="M25.842 44.938c-.664.844-2.021.375-2.021-.698V33.937a2.26 2.26 0 0 0-2.262-2.262H10.183c-.92 0-1.456-1.04-.92-1.788l7.48-10.471c1.07-1.498 0-3.579-1.842-3.579H1.133c-.92 0-1.456-1.04-.92-1.787L9.91.473c.214-.297.556-.474.92-.474h28.894c.92 0 1.456 1.04.92 1.788l-7.48 10.471c-1.07 1.498 0 3.578 1.842 3.578h11.377c.943 0 1.473 1.088.89 1.832L25.843 44.94z" style="fill:#000;fill-opacity:1"/></mask><g mask="url(#a)"><g filter="url(#b)"><ellipse cx="5.508" cy="14.704" fill="#ede6ff" rx="5.508" ry="14.704" style="fill:#ede6ff;fill:color(display-p3 .9275 .9033 1);fill-opacity:1" transform="matrix(.00324 1 1 -.00324 -4.47 31.516)"/></g><g filter="url(#c)"><ellipse cx="10.399" cy="29.851" fill="#ede6ff" rx="10.399" ry="29.851" style="fill:#ede6ff;fill:color(display-p3 .9275 .9033 1);fill-opacity:1" transform="matrix(.00324 1 1 -.00324 -39.328 7.883)"/></g><g filter="url(#d)"><ellipse cx="5.508" cy="30.487" fill="#7e14ff" rx="5.508" ry="30.487" style="fill:#7e14ff;fill:color(display-p3 .4922 .0767 1);fill-opacity:1" transform="rotate(89.814 -25.913 -14.639)scale(1 -1)"/></g><g filter="url(#e)"><ellipse cx="5.508" cy="30.599" fill="#7e14ff" rx="5.508" ry="30.599" style="fill:#7e14ff;fill:color(display-p3 .4922 .0767 1);fill-opacity:1" transform="rotate(89.814 -32.644 -3.334)scale(1 -1)"/></g><g filter="url(#f)"><ellipse cx="5.508" cy="30.599" fill="#7e14ff" rx="5.508" ry="30.599" style="fill:#7e14ff;fill:color(display-p3 .4922 .0767 1);fill-opacity:1" transform="matrix(.00324 1 1 -.00324 -34.34 30.47)"/></g><g filter="url(#g)"><ellipse cx="14.072" cy="22.078" fill="#ede6ff" rx="14.072" ry="22.078" style="fill:#ede6ff;fill:color(display-p3 .9275 .9033 1);fill-opacity:1" transform="rotate(93.35 24.506 48.493)scale(-1 1)"/></g><g filter="url(#h)"><ellipse cx="3.47" cy="21.501" fill="#7e14ff" rx="3.47" ry="21.501" style="fill:#7e14ff;fill:color(display-p3 .4922 .0767 1);fill-opacity:1" transform="rotate(89.009 28.708 47.59)scale(-1 1)"/></g><g filter="url(#i)"><ellipse cx="3.47" cy="21.501" fill="#7e14ff" rx="3.47" ry="21.501" style="fill:#7e14ff;fill:color(display-p3 .4922 .0767 1);fill-opacity:1" transform="rotate(89.009 28.708 47.59)scale(-1 1)"/></g><g filter="url(#j)"><ellipse cx=".387" cy="8.972" fill="#7e14ff" rx="4.407" ry="29.108" style="fill:#7e14ff;fill:color(display-p3 .4922 .0767 1);fill-opacity:1" transform="rotate(39.51 .387 8.972)"/></g><g filter="url(#k)"><ellipse cx="47.523" cy="-6.092" fill="#7e14ff" rx="4.407" ry="29.108" style="fill:#7e14ff;fill:color(display-p3 .4922 .0767 1);fill-opacity:1" transform="rotate(37.892 47.523 -6.092)"/></g><g filter="url(#l)"><ellipse cx="41.412" cy="6.333" fill="#47bfff" rx="5.971" ry="9.665" style="fill:#47bfff;fill:color(display-p3 .2799 .748 1);fill-opacity:1" transform="rotate(37.892 41.412 6.333)"/></g><g filter="url(#m)"><ellipse cx="-1.879" cy="38.332" fill="#7e14ff" rx="4.407" ry="29.108" style="fill:#7e14ff;fill:color(display-p3 .4922 .0767 1);fill-opacity:1" transform="rotate(37.892 -1.88 38.332)"/></g><g filter="url(#n)"><ellipse cx="-1.879" cy="38.332" fill="#7e14ff" rx="4.407" ry="29.108" style="fill:#7e14ff;fill:color(display-p3 .4922 .0767 1);fill-opacity:1" transform="rotate(37.892 -1.88 38.332)"/></g><g filter="url(#o)"><ellipse cx="35.651" cy="29.907" fill="#7e14ff" rx="4.407" ry="29.108" style="fill:#7e14ff;fill:color(display-p3 .4922 .0767 1);fill-opacity:1" transform="rotate(37.892 35.651 29.907)"/></g><g filter="url(#p)"><ellipse cx="38.418" cy="32.4" fill="#47bfff" rx="5.971" ry="15.297" style="fill:#47bfff;fill:color(display-p3 .2799 .748 1);fill-opacity:1" transform="rotate(37.892 38.418 32.4)"/></g></g><defs><filter id="b" width="60.045" height="41.654" x="-19.77" y="16.149" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="7.659"/></filter><filter id="c" width="90.34" height="51.437" x="-54.613" y="-7.533" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="7.659"/></filter><filter id="d" width="79.355" height="29.4" x="-49.64" y="2.03" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="e" width="79.579" height="29.4" x="-45.045" y="20.029" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="f" width="79.579" height="29.4" x="-43.513" y="21.178" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="g" width="74.749" height="58.852" x="15.756" y="-17.901" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="7.659"/></filter><filter id="h" width="61.377" height="25.362" x="23.548" y="2.284" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="i" width="61.377" height="25.362" x="23.548" y="2.284" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="j" width="56.045" height="63.649" x="-27.636" y="-22.853" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="k" width="54.814" height="64.646" x="20.116" y="-38.415" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="l" width="33.541" height="35.313" x="24.641" y="-11.323" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="m" width="54.814" height="64.646" x="-29.286" y="6.009" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="n" width="54.814" height="64.646" x="-29.286" y="6.009" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="o" width="54.814" height="64.646" x="8.244" y="-2.416" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter><filter id="p" width="39.409" height="43.623" x="18.713" y="10.588" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse"><feFlood flood-opacity="0" result="BackgroundImageFix"/><feBlend in="SourceGraphic" in2="BackgroundImageFix" result="shape"/><feGaussianBlur result="effect1_foregroundBlur_2002_17158" stdDeviation="4.596"/></filter></defs></svg>
```

---

### `frontend/public/icons.svg`

```
<svg xmlns="http://www.w3.org/2000/svg">
  <symbol id="bluesky-icon" viewBox="0 0 16 17">
    <g clip-path="url(#bluesky-clip)"><path fill="#08060d" d="M7.75 7.735c-.693-1.348-2.58-3.86-4.334-5.097-1.68-1.187-2.32-.981-2.74-.79C.188 2.065.1 2.812.1 3.251s.241 3.602.398 4.13c.52 1.744 2.367 2.333 4.07 2.145-2.495.37-4.71 1.278-1.805 4.512 3.196 3.309 4.38-.71 4.987-2.746.608 2.036 1.307 5.91 4.93 2.746 2.72-2.746.747-4.143-1.747-4.512 1.702.189 3.55-.4 4.07-2.145.156-.528.397-3.691.397-4.13s-.088-1.186-.575-1.406c-.42-.19-1.06-.395-2.741.79-1.755 1.24-3.64 3.752-4.334 5.099"/></g>
    <defs><clipPath id="bluesky-clip"><path fill="#fff" d="M.1.85h15.3v15.3H.1z"/></clipPath></defs>
  </symbol>
  <symbol id="discord-icon" viewBox="0 0 20 19">
    <path fill="#08060d" d="M16.224 3.768a14.5 14.5 0 0 0-3.67-1.153c-.158.286-.343.67-.47.976a13.5 13.5 0 0 0-4.067 0c-.128-.306-.317-.69-.476-.976A14.4 14.4 0 0 0 3.868 3.77C1.546 7.28.916 10.703 1.231 14.077a14.7 14.7 0 0 0 4.5 2.306q.545-.748.965-1.587a9.5 9.5 0 0 1-1.518-.74q.191-.14.372-.293c2.927 1.369 6.107 1.369 8.999 0q.183.152.372.294-.723.437-1.52.74.418.838.963 1.588a14.6 14.6 0 0 0 4.504-2.308c.37-3.911-.63-7.302-2.644-10.309m-9.13 8.234c-.878 0-1.599-.82-1.599-1.82 0-.998.705-1.82 1.6-1.82.894 0 1.614.82 1.599 1.82.001 1-.705 1.82-1.6 1.82m5.91 0c-.878 0-1.599-.82-1.599-1.82 0-.998.705-1.82 1.6-1.82.893 0 1.614.82 1.599 1.82 0 1-.706 1.82-1.6 1.82"/>
  </symbol>
  <symbol id="documentation-icon" viewBox="0 0 21 20">
    <path fill="none" stroke="#aa3bff" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.35" d="m15.5 13.333 1.533 1.322c.645.555.967.833.967 1.178s-.322.623-.967 1.179L15.5 18.333m-3.333-5-1.534 1.322c-.644.555-.966.833-.966 1.178s.322.623.966 1.179l1.534 1.321"/>
    <path fill="none" stroke="#aa3bff" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.35" d="M17.167 10.836v-4.32c0-1.41 0-2.117-.224-2.68-.359-.906-1.118-1.621-2.08-1.96-.599-.21-1.349-.21-2.848-.21-2.623 0-3.935 0-4.983.369-1.684.591-3.013 1.842-3.641 3.428C3 6.449 3 7.684 3 10.154v2.122c0 2.558 0 3.838.706 4.726q.306.383.713.671c.76.536 1.79.64 3.581.66"/>
    <path fill="none" stroke="#aa3bff" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.35" d="M3 10a2.78 2.78 0 0 1 2.778-2.778c.555 0 1.209.097 1.748-.047.48-.129.854-.503.982-.982.145-.54.048-1.194.048-1.749a2.78 2.78 0 0 1 2.777-2.777"/>
  </symbol>
  <symbol id="github-icon" viewBox="0 0 19 19">
    <path fill="#08060d" fill-rule="evenodd" d="M9.356 1.85C5.05 1.85 1.57 5.356 1.57 9.694a7.84 7.84 0 0 0 5.324 7.44c.387.079.528-.168.528-.376 0-.182-.013-.805-.013-1.454-2.165.467-2.616-.935-2.616-.935-.349-.91-.864-1.143-.864-1.143-.71-.48.051-.48.051-.48.787.051 1.2.805 1.2.805.695 1.194 1.817.857 2.268.649.064-.507.27-.857.49-1.052-1.728-.182-3.545-.857-3.545-3.87 0-.857.31-1.558.8-2.104-.078-.195-.349-1 .077-2.078 0 0 .657-.208 2.14.805a7.5 7.5 0 0 1 1.946-.26c.657 0 1.328.092 1.946.26 1.483-1.013 2.14-.805 2.14-.805.426 1.078.155 1.883.078 2.078.502.546.799 1.247.799 2.104 0 3.013-1.818 3.675-3.558 3.87.284.247.528.714.528 1.454 0 1.052-.012 1.896-.012 2.156 0 .208.142.455.528.377a7.84 7.84 0 0 0 5.324-7.441c.013-4.338-3.48-7.844-7.773-7.844" clip-rule="evenodd"/>
  </symbol>
  <symbol id="social-icon" viewBox="0 0 20 20">
    <path fill="none" stroke="#aa3bff" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.35" d="M12.5 6.667a4.167 4.167 0 1 0-8.334 0 4.167 4.167 0 0 0 8.334 0"/>
    <path fill="none" stroke="#aa3bff" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.35" d="M2.5 16.667a5.833 5.833 0 0 1 8.75-5.053m3.837.474.513 1.035c.07.144.257.282.414.309l.93.155c.596.1.736.536.307.965l-.723.73a.64.64 0 0 0-.152.531l.207.903c.164.715-.213.991-.84.618l-.872-.52a.63.63 0 0 0-.577 0l-.872.52c-.624.373-1.003.094-.84-.618l.207-.903a.64.64 0 0 0-.152-.532l-.723-.729c-.426-.43-.289-.864.306-.964l.93-.156a.64.64 0 0 0 .412-.31l.513-1.034c.28-.562.735-.562 1.012 0"/>
  </symbol>
  <symbol id="x-icon" viewBox="0 0 19 19">
    <path fill="#08060d" fill-rule="evenodd" d="M1.893 1.98c.052.072 1.245 1.769 2.653 3.77l2.892 4.114c.183.261.333.48.333.486s-.068.089-.152.183l-.522.593-.765.867-3.597 4.087c-.375.426-.734.834-.798.905a1 1 0 0 0-.118.148c0 .01.236.017.664.017h.663l.729-.83c.4-.457.796-.906.879-.999a692 692 0 0 0 1.794-2.038c.034-.037.301-.34.594-.675l.551-.624.345-.392a7 7 0 0 1 .34-.374c.006 0 .93 1.306 2.052 2.903l2.084 2.965.045.063h2.275c1.87 0 2.273-.003 2.266-.021-.008-.02-1.098-1.572-3.894-5.547-2.013-2.862-2.28-3.246-2.273-3.266.008-.019.282-.332 2.085-2.38l2-2.274 1.567-1.782c.022-.028-.016-.03-.65-.03h-.674l-.3.342a871 871 0 0 1-1.782 2.025c-.067.075-.405.458-.75.852a100 100 0 0 1-.803.91c-.148.172-.299.344-.99 1.127-.304.343-.32.358-.345.327-.015-.019-.904-1.282-1.976-2.808L6.365 1.85H1.8zm1.782.91 8.078 11.294c.772 1.08 1.413 1.973 1.425 1.984.016.017.241.02 1.05.017l1.03-.004-2.694-3.766L7.796 5.75 5.722 2.852l-1.039-.004-1.039-.004z" clip-rule="evenodd"/>
  </symbol>
</svg>

```

---

### `frontend/src/App.jsx`

```jsx
import { useState } from 'react';
import { motion } from 'framer-motion';
import { Route, Switch, Router as WouterRouter, Redirect } from 'wouter';

import Sidebar from './components/Sidebar';
import Navbar  from './components/Navbar';
import { ToastProvider } from './components/ToastProvider';

import Dashboard from './pages/Dashboard';
import Cameras   from './pages/Cameras';
import Events    from './pages/Events';
import Analytics from './pages/Analytics';
import Settings  from './pages/Settings';
import Snapshots from './pages/Snapshots';

// Stable layout wrapper — state lives here so it survives route changes
function AppShell({ children }) {
  const [collapsed, setCollapsed] = useState(false);

  return (
    <div className="min-h-screen bg-background text-foreground flex overflow-hidden">
      <Sidebar collapsed={collapsed} setCollapsed={setCollapsed} />
      <Navbar sidebarCollapsed={collapsed} />
      <motion.main
        initial={false}
        animate={{ marginLeft: collapsed ? 64 : 240 }}
        transition={{ duration: 0.3, ease: 'easeInOut' }}
        className="flex-1 mt-16 p-6 overflow-y-auto relative"
        style={{ height: 'calc(100vh - 64px)' }}
      >
        {children}
      </motion.main>
    </div>
  );
}

function Router() {
  return (
    <Switch>
      <Route path="/">
        <Redirect to="/dashboard" />
      </Route>

      <Route path="/dashboard">
        <AppShell><Dashboard /></AppShell>
      </Route>

      <Route path="/cameras">
        <AppShell><Cameras /></AppShell>
      </Route>

      <Route path="/analytics">
        <AppShell><Analytics /></AppShell>
      </Route>

      <Route path="/events">
        <AppShell><Events /></AppShell>
      </Route>

      <Route path="/snapshots">
        <AppShell><Snapshots /></AppShell>
      </Route>

      <Route path="/settings">
        <AppShell><Settings /></AppShell>
      </Route>

      {/* Fallback */}
      <Route>
        <Redirect to="/dashboard" />
      </Route>
    </Switch>
  );
}

export default function App() {
  return (
    <WouterRouter base={import.meta.env.BASE_URL.replace(/\/$/, '')}>
      <ToastProvider>
        <Router />
      </ToastProvider>
    </WouterRouter>
  );
}

```

---

### `frontend/src/index.css`

```css
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&display=swap');
@import 'tailwindcss';
@import 'tw-animate-css';
@plugin "@tailwindcss/typography";

@custom-variant dark (&:is(.dark *));

@theme inline {
  --color-background: hsl(var(--background));
  --color-foreground: hsl(var(--foreground));
  --color-border: hsl(var(--border));
  --color-input: hsl(var(--input));
  --color-ring: hsl(var(--ring));

  --color-card: hsl(var(--card));
  --color-card-foreground: hsl(var(--card-foreground));
  --color-card-border: hsl(var(--card-border));

  --color-popover: hsl(var(--popover));
  --color-popover-foreground: hsl(var(--popover-foreground));
  --color-popover-border: hsl(var(--popover-border));

  --color-primary: hsl(var(--primary));
  --color-primary-foreground: hsl(var(--primary-foreground));

  --color-secondary: hsl(var(--secondary));
  --color-secondary-foreground: hsl(var(--secondary-foreground));

  --color-muted: hsl(var(--muted));
  --color-muted-foreground: hsl(var(--muted-foreground));

  --color-accent: hsl(var(--accent));
  --color-accent-foreground: hsl(var(--accent-foreground));

  --color-destructive: hsl(var(--destructive));
  --color-destructive-foreground: hsl(var(--destructive-foreground));

  --color-warning: hsl(var(--warning));
  --color-success: hsl(var(--success));

  --color-sidebar: hsl(var(--sidebar));
  --color-sidebar-foreground: hsl(var(--sidebar-foreground));
  --color-sidebar-border: hsl(var(--sidebar-border));
  --color-sidebar-primary: hsl(var(--sidebar-primary));
  --color-sidebar-primary-foreground: hsl(var(--sidebar-primary-foreground));
  --color-sidebar-accent: hsl(var(--sidebar-accent));
  --color-sidebar-accent-foreground: hsl(var(--sidebar-accent-foreground));

  --font-sans: var(--app-font-sans);
  --font-serif: var(--app-font-serif);
  --font-mono: var(--app-font-mono);

  --radius-sm: calc(var(--radius) - 4px);
  --radius-md: calc(var(--radius) - 2px);
  --radius-lg: var(--radius);
  --radius-xl: calc(var(--radius) + 4px);
}

:root, .dark {
  --background: 0 0% 3%;
  --foreground: 0 0% 96%;
  --border: 0 0% 15%;
  --input: 0 0% 15%;
  --ring: 356 89% 47%;
  
  --card: 0 0% 8%;
  --card-foreground: 0 0% 96%;
  --card-border: 0 0% 15%;

  --sidebar: 0 0% 8%;
  --sidebar-foreground: 0 0% 96%;
  --sidebar-border: 0 0% 15%;
  --sidebar-primary: 356 89% 47%;
  --sidebar-primary-foreground: 0 0% 96%;
  --sidebar-accent: 0 0% 15%;
  --sidebar-accent-foreground: 0 0% 96%;
  --sidebar-ring: 356 89% 47%;

  --popover: 0 0% 8%;
  --popover-foreground: 0 0% 96%;
  --popover-border: 0 0% 15%;

  --primary: 356 89% 47%;
  --primary-foreground: 0 0% 96%;

  --secondary: 0 0% 15%;
  --secondary-foreground: 0 0% 96%;

  --muted: 0 0% 15%;
  --muted-foreground: 0 0% 60%;

  --accent: 0 0% 15%;
  --accent-foreground: 0 0% 96%;

  --destructive: 3 100% 59%;
  --destructive-foreground: 0 0% 96%;

  --warning: 39 100% 56%;
  --success: 145 100% 39%;

  --app-font-sans: 'Inter', sans-serif;
  --app-font-serif: Georgia, serif;
  --app-font-mono: 'JetBrains Mono', monospace;
  --radius: 0.5rem;
}

@layer base {
  * {
    @apply border-border;
  }

  body {
    @apply font-sans antialiased bg-background text-foreground;
  }
}
```

---

### `frontend/src/main.jsx`

```jsx
import { createRoot } from 'react-dom/client';
import App from './App';
import './index.css';

createRoot(document.getElementById('root')).render(<App />);

```

---

### `frontend/src/api/api.js`

```javascript
import axios from "axios";

// -----------------------------------------------
// Axios instance pointed at Flask API backend
// -----------------------------------------------
const API = axios.create({
  baseURL: "http://127.0.0.1:5000/api",
  timeout: 8000,
});

// -----------------------------------------------
// Helper: classify severity from class_name
// -----------------------------------------------
export function classifySeverity(className) {
  if (!className) return "low";
  if (["Handgun", "heavy-weapon", "fire"].includes(className)) return "critical";
  if (className === "smoke") return "high";
  return "low";
}

// -----------------------------------------------
// Utility: format ISO/datetime timestamp to HH:MM
// -----------------------------------------------
export function formatTimestamp(ts) {
  if (!ts) return "--:--";
  if (/^\d{2}:\d{2}/.test(ts)) return ts.slice(0, 5);
  try {
    const d = new Date(ts.includes("T") ? ts : ts.replace(" ", "T"));
    if (!isNaN(d.getTime())) {
      return d.toLocaleTimeString("en-US", {
        hour12: false,
        hour: "2-digit",
        minute: "2-digit",
      });
    }
  } catch {
    // fall through
  }
  return ts;
}

// -----------------------------------------------
// Video feed URL helper (Phase 4)
// -----------------------------------------------
export function videoFeedUrl(cameraId) {
  return `http://127.0.0.1:5000/api/video_feed/${cameraId}`;
}

// -----------------------------------------------
// SYSTEM STATUS
// GET /api/status (legacy)
// -----------------------------------------------
export async function getStatus() {
  const { data } = await API.get("/status");
  return data;
}

// -----------------------------------------------
// SYSTEM STATUS PANEL — Phase 6
// GET /api/system/status
// -----------------------------------------------
export async function getSystemStatus() {
  const { data } = await API.get("/system/status");
  return data;
}

// -----------------------------------------------
// PERFORMANCE METRICS — Phase 6
// GET /api/performance
// -----------------------------------------------
export async function getPerformance() {
  const { data } = await API.get("/performance");
  return data;
}

// -----------------------------------------------
// STORAGE INFO — Phase 6
// GET /api/storage
// -----------------------------------------------
export async function getStorage() {
  const { data } = await API.get("/storage");
  return data;
}

// -----------------------------------------------
// CAMERAS — Phase 2
// -----------------------------------------------

/** Normalize a raw camera object from the backend */
function normalizeCamera(camera) {
  return {
    id: camera.id,
    name: camera.name ?? `Camera ${camera.id}`,
    source: camera.source ?? "",
    type: camera.type ?? "Webcam",
    status: (camera.status ?? "Offline").toLowerCase(),
    enabled: Boolean(camera.enabled ?? true),
    fps: camera.fps ?? 30,
    last_seen: camera.last_seen ?? null,
    resolution: camera.resolution ?? "Unknown",
    // Legacy / UI fields
    location: camera.location ?? "",
    signal: camera.signal ?? 95,
    threatLevel: camera.threat_level ?? "safe",
  };
}

/** GET /api/cameras */
export async function getCameras() {
  const { data } = await API.get("/cameras");
  return data.map(normalizeCamera);
}

/** POST /api/cameras */
export async function addCamera(payload) {
  const { data } = await API.post("/cameras", payload);
  return normalizeCamera(data);
}

/** PUT /api/cameras/:id */
export async function updateCamera(id, payload) {
  const { data } = await API.put(`/cameras/${id}`, payload);
  return normalizeCamera(data);
}

/** DELETE /api/cameras/:id */
export async function deleteCamera(id) {
  const { data } = await API.delete(`/cameras/${id}`);
  return data;
}

/** PATCH /api/cameras/:id/toggle */
export async function toggleCamera(id) {
  const { data } = await API.patch(`/cameras/${id}/toggle`);
  return normalizeCamera(data);
}

/** GET /api/camera/:id/diagnostics */
export async function getCameraDiagnostics(id) {
  const { data } = await API.get(`/camera/${id}/diagnostics`);
  return data;
}

/** POST /api/camera/:id/restart */
export async function restartCameraStream(id) {
  const { data } = await API.post(`/camera/${id}/restart`);
  return data;
}

// -----------------------------------------------
// EVENTS — Phase 2 + Phase 6 extensions
// -----------------------------------------------

/** Normalize a raw event row */
function normalizeEvent(event) {
  return {
    id: event.id,
    time: formatTimestamp(event.timestamp),
    rawTimestamp: event.timestamp,
    camera: event.camera_name ?? event.camera ?? "Camera 1",
    threat: event.class_name,
    severity: classifySeverity(event.class_name),
    status: event.status ?? "new",
    confidence: Math.round((event.confidence ?? 0) * 100),
    image: event.image_path ?? null,
    notes: event.notes ?? "",
    reviewedBy: event.reviewed_by ?? "",
    reviewedAt: event.reviewed_at ?? "",
    threatLevel: event.threat_level ?? "",
    bbox: {
      x1: event.x1,
      y1: event.y1,
      x2: event.x2,
      y2: event.y2,
    },
    processingTimeMs: event.processing_time_ms ?? 0,
  };
}

/** GET /api/events */
export async function getEvents() {
  const { data } = await API.get("/events");
  if (Array.isArray(data)) return data.map(normalizeEvent);
  return (data.events ?? []).map(normalizeEvent);
}

/**
 * GET /api/events with full filter/sort/pagination support
 * params: { camera, threat, confidence_min, confidence_max,
 *           date_from, date_to, status, class: className,
 *           sort, page, per_page }
 */
export async function getFilteredEvents(params = {}) {
  const { data } = await API.get("/events", { params });
  const rows = Array.isArray(data) ? data : (data.events ?? []);
  const total = data.total ?? rows.length;
  return { events: rows.map(normalizeEvent), total };
}

/** GET /api/events/:id */
export async function getEvent(id) {
  const { data } = await API.get(`/events/${id}`);
  return normalizeEvent(data);
}

/** POST /api/events/:id/acknowledge */
export async function acknowledgeEvent(id) {
  const { data } = await API.post(`/events/${id}/acknowledge`);
  return data;
}

/** POST /api/events/:id/close */
export async function closeEvent(id) {
  const { data } = await API.post(`/events/${id}/close`);
  return data;
}

/** DELETE /api/events/:id */
export async function deleteEvent(id) {
  const { data } = await API.delete(`/events/${id}`);
  return data;
}

/** DELETE /api/events/bulk-delete  body: { ids: [] } */
export async function bulkDeleteEvents(ids) {
  const { data } = await API.delete("/events/bulk-delete", { data: { ids } });
  return data;
}

/** PATCH /api/events/:id/notes  body: { notes } */
export async function updateEventNotes(id, notes) {
  const { data } = await API.patch(`/events/${id}/notes`, { notes });
  return data;
}

// -----------------------------------------------
// CLIENT-SIDE EXPORT HELPERS
// -----------------------------------------------

export function exportToCSV(events) {
  const headers = ["ID", "Time", "Camera", "Threat", "Severity", "Status", "Confidence (%)"];
  const rows = events.map((e) => [
    e.id, e.time, e.camera, e.threat, e.severity, e.status, e.confidence,
  ]);
  const csv = [headers, ...rows]
    .map((row) => row.map((cell) => `"${String(cell ?? "").replace(/"/g, '""')}"`).join(","))
    .join("\n");
  const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `events_${new Date().toISOString().slice(0, 10)}.csv`;
  a.click();
  URL.revokeObjectURL(url);
}

export function exportToJSON(events) {
  const blob = new Blob([JSON.stringify(events, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `events_${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  URL.revokeObjectURL(url);
}

// -----------------------------------------------
// STATISTICS
// GET /api/statistics
// -----------------------------------------------
export async function getStatistics() {
  const { data } = await API.get("/statistics");
  return data;
}

// -----------------------------------------------
// LATEST THREAT
// GET /api/latest-threat
// -----------------------------------------------
export async function getLatestThreat() {
  const { data } = await API.get("/latest-threat");

  if (!data || data.status === "No Threat" || !data.level) return null;

  return {
    level: data.level.toLowerCase(),
    object: data.object,
    confidence: Math.round(data.confidence ?? 0),
    camera: data.camera ?? "Camera 1",
    timestamp: formatTimestamp(data.timestamp),
    rawTimestamp: data.timestamp,
    snapshot: data.snapshot ?? null,
    severity: classifySeverity(data.object),
  };
}

// -----------------------------------------------
// SNAPSHOTS — Phase 6 enhanced
// -----------------------------------------------

function normalizeSnapshot(snap) {
  return {
    id: snap.id,
    time: formatTimestamp(snap.timestamp),
    rawTimestamp: snap.timestamp,
    threat: snap.class_name,
    severity: classifySeverity(snap.class_name),
    confidence: Math.round((snap.confidence ?? 0) * 100),
    imagePath: snap.image_path ?? null,
    camera: snap.camera_name ?? "Unknown",
    threatLevel: snap.threat_level ?? "",
    fileSizeBytes: snap.file_size ?? 0,
    resolution: snap.snap_resolution ?? "",
    imageUrl: snap.image_path
      ? `http://127.0.0.1:5000/api/snapshots/${encodeURIComponent(
          snap.image_path.split(/[\\\/]/).pop()
        )}`
      : null,
  };
}

/** GET /api/snapshots (simple) */
export async function getSnapshots() {
  const { data } = await API.get("/snapshots");
  if (Array.isArray(data)) return data.map(normalizeSnapshot);
  return (data.snapshots ?? []).map(normalizeSnapshot);
}

/**
 * GET /api/snapshots with filters
 * params: { camera, threat, filename, date_from, date_to, page, per_page }
 */
export async function getFilteredSnapshots(params = {}) {
  const { data } = await API.get("/snapshots", { params });
  const rows = Array.isArray(data) ? data : (data.snapshots ?? []);
  const total = data.total ?? rows.length;
  return { snapshots: rows.map(normalizeSnapshot), total };
}

/** DELETE /api/snapshots/:id */
export async function deleteSnapshot(id) {
  const { data } = await API.delete(`/snapshots/${id}`);
  return data;
}

/** DELETE /api/snapshots/bulk-delete  body: { ids: [] } */
export async function bulkDeleteSnapshots(ids) {
  const { data } = await API.delete("/snapshots/bulk-delete", { data: { ids } });
  return data;
}

// -----------------------------------------------
// NOTIFICATIONS — Phase 6
// -----------------------------------------------

/** GET /api/notifications */
export async function getNotifications(limit = 50) {
  const { data } = await API.get("/notifications", { params: { limit } });
  return data; // { notifications: [], unread_count: N }
}

/** PATCH /api/notifications/:id/read */
export async function markNotificationRead(id) {
  const { data } = await API.patch(`/notifications/${id}/read`);
  return data;
}

/** POST /api/notifications/read-all */
export async function markAllNotificationsRead() {
  const { data } = await API.post("/notifications/read-all");
  return data;
}

// -----------------------------------------------
// GLOBAL SEARCH — Phase 6
// GET /api/search?q=query
// -----------------------------------------------
export async function globalSearch(query) {
  const { data } = await API.get("/search", { params: { q: query } });
  return data; // { events: [], cameras: [], snapshots: [] }
}

// -----------------------------------------------
// SETTINGS — Phase 5
// -----------------------------------------------

/** GET /api/settings → {key: value, ...} */
export async function getSettings() {
  const { data } = await API.get("/settings");
  return data;
}

/** PUT /api/settings  — bulk update {key: value, ...} */
export async function updateSettings(payload) {
  const { data } = await API.put("/settings", payload);
  return data;
}

/** POST /api/settings/reset → resets all to defaults */
export async function resetSettings() {
  const { data } = await API.post("/settings/reset");
  return data.settings; // returns the full settings dict after reset
}
```

---

### `frontend/src/components/AIPerformancePanel.jsx`

```jsx
import { useState, useEffect, useCallback, memo } from "react";
import { motion } from "framer-motion";
import { Activity, Zap, Clock, TrendingUp, AlertTriangle, Target } from "lucide-react";
import { getPerformance } from "../api/api";

function Metric({ icon: Icon, label, value, sub, accent }) {
  return (
    <div className="flex items-center gap-3 p-3 bg-background rounded-lg border border-border">
      <div className={`p-2 rounded-lg ${accent ?? "bg-primary/10"}`}>
        <Icon className={`w-3.5 h-3.5 ${accent ? "text-inherit" : "text-primary"}`} />
      </div>
      <div className="flex-1 min-w-0">
        <div className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground">{label}</div>
        <div className="text-sm font-bold font-mono text-foreground mt-0.5">{value}</div>
      </div>
      {sub && (
        <div className="text-[10px] font-mono text-muted-foreground text-right">{sub}</div>
      )}
    </div>
  );
}

export default memo(function AIPerformancePanel() {
  const [perf, setPerf] = useState(null);

  const load = useCallback(async () => {
    try {
      const data = await getPerformance();
      setPerf(data);
    } catch {
      // silent
    }
  }, []);

  useEffect(() => {
    load();
    const id = setInterval(load, 3000);
    return () => clearInterval(id);
  }, [load]);

  if (!perf) {
    return (
      <div className="bg-card border border-border rounded-xl p-4 space-y-2 animate-pulse">
        <div className="h-4 bg-muted rounded w-1/2" />
        {Array.from({ length: 4 }).map((_, i) => (
          <div key={i} className="h-12 bg-muted rounded" />
        ))}
      </div>
    );
  }

  return (
    <div className="bg-card border border-border rounded-xl p-4 space-y-3">
      <h3 className="text-[11px] font-mono uppercase tracking-widest text-muted-foreground">
        AI Performance
      </h3>

      <div className="grid grid-cols-2 gap-2">
        <Metric
          icon={Clock}
          label="Inference"
          value={perf.avg_inference_time_ms ? `${perf.avg_inference_time_ms.toFixed(1)} ms` : "—"}
          accent="bg-blue-500/10 text-blue-400"
        />
        <Metric
          icon={Activity}
          label="Current FPS"
          value={perf.current_fps ?? "—"}
          accent="bg-green-500/10 text-green-400"
        />
        <Metric
          icon={TrendingUp}
          label="Avg FPS"
          value={perf.avg_fps ?? "—"}
          accent="bg-purple-500/10 text-purple-400"
        />
        <Metric
          icon={Target}
          label="Today"
          value={perf.detections_today ?? 0}
          sub="detections"
          accent="bg-primary/10 text-primary"
        />
        <Metric
          icon={Zap}
          label="Frames"
          value={perf.frames_processed ?? 0}
          sub="total"
          accent="bg-yellow-500/10 text-yellow-400"
        />
        <Metric
          icon={AlertTriangle}
          label="Dropped"
          value={perf.dropped_frames ?? 0}
          sub="frames"
          accent="bg-red-500/10 text-red-400"
        />
      </div>
    </div>
  );
});

```

---

### `frontend/src/components/ActivityFeed.jsx`

```jsx
import { useState, useEffect, useCallback, memo } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { ShieldAlert, Camera, Wifi, Image, AlertTriangle } from "lucide-react";
import { getEvents } from "../api/api";

const ACTIVITY_ICONS = {
  critical: <ShieldAlert className="w-3.5 h-3.5 text-red-400" />,
  high:     <AlertTriangle className="w-3.5 h-3.5 text-orange-400" />,
  medium:   <AlertTriangle className="w-3.5 h-3.5 text-yellow-400" />,
  low:      <ShieldAlert className="w-3.5 h-3.5 text-green-400" />,
  camera:   <Camera className="w-3.5 h-3.5 text-red-400" />,
};

const DOT_COLOR = {
  critical: "bg-red-500 animate-pulse",
  high:     "bg-orange-400",
  medium:   "bg-yellow-400",
  low:      "bg-green-500",
};

export default memo(function ActivityFeed({ maxItems = 12 }) {
  const [activities, setActivities] = useState([]);

  const load = useCallback(async () => {
    try {
      const events = await getEvents();
      setActivities(events.slice(0, maxItems));
    } catch {
      // silent
    }
  }, [maxItems]);

  useEffect(() => {
    load();
    const id = setInterval(load, 3000);
    return () => clearInterval(id);
  }, [load]);

  return (
    <div className="bg-card border border-border rounded-xl flex flex-col overflow-hidden flex-1">
      <div className="px-4 py-3 border-b border-border bg-muted/20 flex items-center justify-between shrink-0">
        <h3 className="text-[11px] font-mono tracking-widest uppercase text-foreground">
          Activity Feed
        </h3>
        <div className="flex items-center gap-1.5">
          <span className="w-1.5 h-1.5 rounded-full bg-green-500 animate-pulse" />
          <span className="text-[10px] font-mono text-muted-foreground uppercase">Live</span>
        </div>
      </div>

      <div className="flex-1 overflow-y-auto">
        <AnimatePresence initial={false}>
          {activities.length === 0 && (
            <div className="flex items-center justify-center h-20 text-muted-foreground text-xs font-mono uppercase tracking-widest">
              No recent activity
            </div>
          )}
          {activities.map((evt, i) => (
            <motion.div
              key={evt.id}
              initial={{ opacity: 0, x: -10 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: i * 0.02 }}
              className="flex items-center px-4 py-2.5 border-b border-border/60 hover:bg-muted/20 transition-colors gap-3"
            >
              {/* Status dot */}
              <div className={`w-1.5 h-1.5 rounded-full shrink-0 ${DOT_COLOR[evt.severity] ?? "bg-zinc-500"}`} />

              {/* Icon */}
              <div className="shrink-0">
                {ACTIVITY_ICONS[evt.severity] ?? ACTIVITY_ICONS.low}
              </div>

              {/* Content */}
              <div className="flex-1 min-w-0">
                <div className="text-xs font-medium text-foreground truncate">{evt.threat}</div>
                <div className="flex items-center gap-1.5 mt-0.5">
                  <Camera className="w-2.5 h-2.5 text-muted-foreground" />
                  <span className="text-[10px] text-muted-foreground font-mono truncate">{evt.camera}</span>
                </div>
              </div>

              {/* Time + confidence */}
              <div className="shrink-0 text-right">
                <div className="text-[10px] font-mono text-muted-foreground">{evt.time}</div>
                <div className="text-[10px] font-mono text-muted-foreground/60">
                  {evt.confidence}%
                </div>
              </div>
            </motion.div>
          ))}
        </AnimatePresence>
      </div>
    </div>
  );
});

```

---

### `frontend/src/components/CameraCard.jsx`

```jsx
import { useState, useRef } from "react";
import { motion } from "framer-motion";
import {
  Maximize, X, AlertTriangle, Info, MoreVertical,
  Edit2, Trash2, Power, PowerOff, RefreshCw, Clock,
} from "lucide-react";
import ThreatBadge from "./ThreatBadge";
import { videoFeedUrl } from "../api/api";

// -----------------------------------------------
// Health dot indicator
// -----------------------------------------------
function HealthDot({ status }) {
  if (status === "online") {
    return (
      <span className="inline-flex items-center gap-1.5 text-[10px] font-mono text-green-400">
        <span className="w-1.5 h-1.5 rounded-full bg-green-400 animate-pulse" />
        ONLINE
      </span>
    );
  }
  if (status === "warning") {
    return (
      <span className="inline-flex items-center gap-1.5 text-[10px] font-mono text-yellow-400">
        <span className="w-1.5 h-1.5 rounded-full bg-yellow-400 animate-pulse" />
        WARNING
      </span>
    );
  }
  return (
    <span className="inline-flex items-center gap-1.5 text-[10px] font-mono text-zinc-500">
      <span className="w-1.5 h-1.5 rounded-full bg-zinc-600" />
      OFFLINE
    </span>
  );
}

// -----------------------------------------------
// Full-screen camera modal
// -----------------------------------------------
function FullscreenModal({ camera, onClose }) {
  const feedUrl = videoFeedUrl(camera.id);
  return (
    <div className="fixed inset-0 z-50 bg-black flex flex-col" onClick={onClose}>
      {/* Top bar */}
      <div
        className="flex items-center justify-between px-6 py-3 bg-black/80 backdrop-blur shrink-0"
        onClick={(e) => e.stopPropagation()}
      >
        <div>
          <span className="font-bold text-sm text-white font-mono">{camera.name}</span>
          {camera.resolution && camera.resolution !== "Unknown" && (
            <span className="text-xs text-white/50 ml-2 font-mono">{camera.resolution}</span>
          )}
        </div>
        <div className="flex items-center gap-4">
          <HealthDot status={camera.status} />
          {camera.fps > 0 && (
            <span className="text-[10px] font-mono text-white/50">{camera.fps} fps</span>
          )}
          {camera.threatLevel && camera.threatLevel !== "safe" && (
            <ThreatBadge level={camera.threatLevel} />
          )}
          <button
            onClick={onClose}
            className="p-2 rounded-lg bg-white/10 hover:bg-white/20 text-white transition-colors cursor-pointer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>
      </div>

      {/* Feed */}
      <div
        className="flex-1 flex items-center justify-center bg-black"
        onClick={(e) => e.stopPropagation()}
      >
        {camera.status === "offline" || !camera.enabled ? (
          <OfflinePlaceholder />
        ) : (
          <img
            src={feedUrl}
            alt={`${camera.name} fullscreen`}
            className="max-w-full max-h-full object-contain"
          />
        )}
      </div>
    </div>
  );
}

// -----------------------------------------------
// Offline / disabled placeholder
// -----------------------------------------------
function OfflinePlaceholder({ disabled }) {
  return (
    <div className="flex flex-col items-center text-zinc-500 z-10 gap-2">
      <AlertTriangle className="w-8 h-8 opacity-40" />
      <span className="font-mono text-xs uppercase tracking-widest">
        {disabled ? "Camera Disabled" : "Signal Lost"}
      </span>
    </div>
  );
}

// -----------------------------------------------
// Camera info popover
// -----------------------------------------------
function CameraInfoPopover({ camera, onClose }) {
  const lastSeen = camera.last_seen
    ? new Date(camera.last_seen.replace(" ", "T")).toLocaleTimeString("en-US", {
        hour12: false, hour: "2-digit", minute: "2-digit",
      })
    : "—";

  return (
    <>
      <div className="fixed inset-0 z-40" onClick={onClose} />
      <div
        className="absolute top-9 right-0 z-50 w-52 bg-card border border-border rounded-xl shadow-xl p-3 text-xs font-mono space-y-2"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="font-bold text-foreground uppercase tracking-widest mb-1 text-[10px]">
          Camera Info
        </div>
        <Row label="ID" value={`#${camera.id}`} />
        <Row label="Name" value={camera.name} />
        <Row label="Type" value={camera.type ?? "Webcam"} />
        <Row label="Source" value={camera.source || "—"} mono />
        <Row label="Resolution" value={camera.resolution ?? "Unknown"} />
        <Row label="FPS" value={camera.fps ? `${camera.fps} fps` : "—"} />
        <Row label="Status" value={camera.status} />
        <div className="flex justify-between text-[10px]">
          <span className="text-muted-foreground flex items-center gap-1">
            <Clock className="w-2.5 h-2.5" />Last seen
          </span>
          <span className="text-foreground">{lastSeen}</span>
        </div>
      </div>
    </>
  );
}

function Row({ label, value, mono }) {
  return (
    <div className="flex justify-between text-[10px] gap-2">
      <span className="text-muted-foreground shrink-0">{label}</span>
      <span className={`text-foreground truncate capitalize ${mono ? "font-mono text-[9px]" : ""}`}>{value}</span>
    </div>
  );
}

// -----------------------------------------------
// Action menu (Edit / Delete / Toggle)
// -----------------------------------------------
function ActionMenu({ camera, onEdit, onDelete, onToggle, onClose }) {
  return (
    <>
      <div className="fixed inset-0 z-40" onClick={onClose} />
      <div
        className="absolute top-9 right-0 z-50 w-44 bg-card border border-border rounded-xl shadow-xl py-1 text-xs font-mono"
        onClick={(e) => e.stopPropagation()}
      >
        <button
          onClick={() => { onEdit(); onClose(); }}
          className="w-full flex items-center gap-2.5 px-3 py-2 hover:bg-muted/50 text-foreground transition-colors cursor-pointer"
        >
          <Edit2 className="w-3.5 h-3.5 text-muted-foreground" />
          Edit Camera
        </button>
        <button
          onClick={() => { onToggle(); onClose(); }}
          className="w-full flex items-center gap-2.5 px-3 py-2 hover:bg-muted/50 transition-colors cursor-pointer"
        >
          {camera.enabled ? (
            <>
              <PowerOff className="w-3.5 h-3.5 text-yellow-500" />
              <span className="text-yellow-400">Disable</span>
            </>
          ) : (
            <>
              <Power className="w-3.5 h-3.5 text-green-500" />
              <span className="text-green-400">Enable</span>
            </>
          )}
        </button>
        <div className="border-t border-border my-1" />
        <button
          onClick={() => { onDelete(); onClose(); }}
          className="w-full flex items-center gap-2.5 px-3 py-2 hover:bg-red-950/40 text-red-400 transition-colors cursor-pointer"
        >
          <Trash2 className="w-3.5 h-3.5" />
          Delete Camera
        </button>
      </div>
    </>
  );
}

// -----------------------------------------------
// CameraCard Component
// -----------------------------------------------
export default function CameraCard({ camera, onEdit, onDelete, onToggle }) {
  const { name, status, fps, resolution, threatLevel, id, enabled } = camera;
  const isAlert = threatLevel === "critical" || threatLevel === "high";
  const isOnline = status === "online" && enabled;

  const [fullscreen, setFullscreen] = useState(false);
  const [showInfo, setShowInfo] = useState(false);
  const [showMenu, setShowMenu] = useState(false);
  const [imgError, setImgError] = useState(false);

  const feedUrl = videoFeedUrl(id);

  return (
    <>
      {fullscreen && (
        <FullscreenModal camera={camera} onClose={() => setFullscreen(false)} />
      )}

      <motion.div
        whileHover={{ scale: 1.02 }}
        className={`bg-card border rounded-xl overflow-visible flex flex-col transition-shadow h-full ${
          isAlert
            ? "border-red-500/50 shadow-[0_0_18px_rgba(255,59,48,0.18)]"
            : !enabled
            ? "border-border opacity-60"
            : "border-border"
        }`}
      >
        {/* Feed area */}
        <div className="relative flex-1 bg-black min-h-[150px] flex items-center justify-center group rounded-xl">
          <div className="absolute inset-0 bg-gradient-to-t from-black/85 via-transparent to-black/40 pointer-events-none z-10 rounded-xl" />
          {/* Overflow clip wrapper for the feed image — keeps rounded corners without clipping the action menu */}
          <div className="absolute inset-0 overflow-hidden rounded-xl z-0">
            {!isOnline || imgError ? (
              <OfflinePlaceholder disabled={!enabled} />
            ) : (
              <img
                src={feedUrl}
                alt={`${name} live feed`}
                className="absolute inset-0 w-full h-full object-cover"
                onError={() => setImgError(true)}
                onLoad={() => setImgError(false)}
              />
            )}
          </div>

          {/* Top-left badges */}
          <div className="absolute top-2 left-2 z-20 flex gap-1.5">
            {isOnline && (
              <div className="bg-black/60 backdrop-blur text-[10px] px-2 py-0.5 rounded border border-white/10 flex items-center gap-1.5 font-mono text-white">
                <div className="w-1.5 h-1.5 bg-green-400 rounded-full animate-pulse" />
                LIVE
              </div>
            )}
            {fps > 0 && isOnline && (
              <div className="bg-black/60 backdrop-blur text-[10px] px-2 py-0.5 rounded border border-white/10 font-mono text-white/70">
                {fps} fps
              </div>
            )}
            {threatLevel && threatLevel !== "safe" && (
              <ThreatBadge level={threatLevel} />
            )}
          </div>

          {/* Resolution badge top-center */}
          {resolution && resolution !== "Unknown" && isOnline && (
            <div className="absolute top-2 left-1/2 -translate-x-1/2 z-20 bg-black/50 backdrop-blur text-[9px] px-2 py-0.5 rounded border border-white/10 font-mono text-white/50">
              {resolution}
            </div>
          )}

          {/* Hover action buttons — stay visible when a popover / menu is open */}
          <div className={`absolute top-2 right-2 flex gap-1 transition-opacity ${showMenu || showInfo ? "opacity-100 z-50" : "opacity-0 group-hover:opacity-100 z-20"}`}>
            {/* Info popover */}
            <div className="relative">
              <button
                onClick={(e) => { e.stopPropagation(); setShowInfo((v) => !v); }}
                title="Camera info"
                className="p-1.5 bg-black/60 backdrop-blur rounded border border-white/10 text-white hover:text-primary transition-colors cursor-pointer"
              >
                <Info className="w-4 h-4" />
              </button>
              {showInfo && (
                <CameraInfoPopover camera={camera} onClose={() => setShowInfo(false)} />
              )}
            </div>

            {/* Action menu */}
            {(onEdit || onDelete || onToggle) && (
              <div className="relative">
                <button
                  onClick={(e) => { e.stopPropagation(); setShowMenu((v) => !v); }}
                  title="Camera options"
                  className="p-1.5 bg-black/60 backdrop-blur rounded border border-white/10 text-white hover:text-primary transition-colors cursor-pointer"
                >
                  <MoreVertical className="w-4 h-4" />
                </button>
                {showMenu && (
                  <ActionMenu
                    camera={camera}
                    onEdit={() => onEdit?.(camera)}
                    onDelete={() => onDelete?.(camera)}
                    onToggle={() => onToggle?.(camera)}
                    onClose={() => setShowMenu(false)}
                  />
                )}
              </div>
            )}

            {/* Fullscreen */}
            <button
              onClick={(e) => { e.stopPropagation(); setFullscreen(true); }}
              title="Fullscreen view"
              className="p-1.5 bg-black/60 backdrop-blur rounded border border-white/10 text-white hover:text-primary transition-colors cursor-pointer"
            >
              <Maximize className="w-4 h-4" />
            </button>
          </div>

          {/* Bottom info overlay */}
          <div className="absolute bottom-2 left-2 right-2 z-20 flex justify-between items-end">
            <div>
              <h3 className="font-bold text-sm text-white drop-shadow-md leading-tight">{name}</h3>
              <div className="flex items-center gap-2 mt-0.5">
                <HealthDot status={enabled ? status : "offline"} />
                <span className="text-[10px] font-mono text-white/40">#{id}</span>
              </div>
            </div>
            {/* Type badge */}
            <div className="text-[9px] font-mono text-white/40 bg-black/40 px-1.5 py-0.5 rounded border border-white/10">
              {camera.type ?? "CAM"}
            </div>
          </div>
        </div>
      </motion.div>
    </>
  );
}

```

---

### `frontend/src/components/CameraDialog.jsx`

```jsx
import { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { X, Camera, Wifi, Monitor, Video, HardDrive, Server } from "lucide-react";

// -----------------------------------------------
// Source-type hint helper
// -----------------------------------------------
const TYPE_OPTIONS = [
  { value: "Webcam",     label: "Webcam",       icon: Camera,    hint: "Device index (e.g. 0, 1, 2)" },
  { value: "IP Webcam",  label: "IP Webcam",    icon: Monitor,   hint: "http://192.168.x.x:8080/video" },
  { value: "IP Camera",  label: "IP Camera",    icon: Monitor,   hint: "http://192.168.x.x/stream" },
  { value: "RTSP",       label: "RTSP Stream",  icon: Wifi,      hint: "rtsp://user:pass@ip/stream" },
  { value: "NVR",        label: "NVR",          icon: Server,    hint: "rtsp://nvr-ip/ch1/main" },
  { value: "DVR",        label: "DVR",          icon: HardDrive, hint: "rtsp://dvr-ip/ch1/main" },
  { value: "File",       label: "Video File",   icon: Video,     hint: "Absolute path e.g. C:/videos/test.mp4" },
];


const RESOLUTION_OPTIONS = [
  "Auto", "3840x2160", "1920x1080", "1280x720", "640x480", "320x240",
];

const DEFAULT_FORM = {
  name: "",
  source: "",
  type: "Webcam",
  fps: 30,
  resolution: "Auto",
  enabled: true,
};

// -----------------------------------------------
// Form field wrapper
// -----------------------------------------------
function Field({ label, children }) {
  return (
    <div className="space-y-1.5">
      <label className="block text-[11px] font-mono uppercase tracking-widest text-muted-foreground">
        {label}
      </label>
      {children}
    </div>
  );
}

// -----------------------------------------------
// CameraDialog — shared Add & Edit modal
// -----------------------------------------------
export default function CameraDialog({ open, camera = null, onSave, onClose }) {
  const isEdit = camera !== null;

  const [form, setForm] = useState(DEFAULT_FORM);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");

  // Populate form when editing
  useEffect(() => {
    if (open) {
      if (isEdit) {
        setForm({
          name: camera.name ?? "",
          source: camera.source ?? "",
          type: camera.type ?? "Webcam",
          fps: camera.fps ?? 30,
          resolution: camera.resolution && camera.resolution !== "Unknown"
            ? camera.resolution
            : "Auto",
          enabled: camera.enabled ?? true,
        });
      } else {
        setForm(DEFAULT_FORM);
      }
      setError("");
    }
  }, [open, camera, isEdit]);

  if (!open) return null;

  const set = (field, value) => setForm((f) => ({ ...f, [field]: value }));

  const currentType = TYPE_OPTIONS.find((t) => t.value === form.type) ?? TYPE_OPTIONS[0];

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");

    if (!form.name.trim()) { setError("Camera name is required."); return; }
    if (!form.source.trim()) { setError("Source / URL is required."); return; }

    setSaving(true);
    try {
      await onSave({
        name: form.name.trim(),
        source: form.source.trim(),
        type: form.type,
        fps: Number(form.fps),
        resolution: form.resolution === "Auto" ? "Unknown" : form.resolution,
        enabled: form.enabled,
      });
      onClose();
    } catch (err) {
      setError(err?.response?.data?.error ?? err?.message ?? "Save failed.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <AnimatePresence>
      {open && (
        <div className="fixed inset-0 z-50 flex items-center justify-center">
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="absolute inset-0 bg-black/75 backdrop-blur-sm"
            onClick={onClose}
          />

          {/* Panel */}
          <motion.div
            initial={{ opacity: 0, scale: 0.93, y: 16 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.93, y: 16 }}
            transition={{ type: "spring", stiffness: 380, damping: 32 }}
            className="relative bg-card border border-border rounded-2xl p-6 w-full max-w-lg shadow-2xl z-10 mx-4"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Header */}
            <div className="flex items-center justify-between mb-6">
              <div className="flex items-center gap-2.5">
                <div className="w-7 h-7 rounded-lg bg-primary/10 flex items-center justify-center">
                  <Camera className="w-4 h-4 text-primary" />
                </div>
                <h2 className="text-sm font-bold font-mono uppercase tracking-widest text-foreground">
                  {isEdit ? "Edit Camera" : "Add Camera"}
                </h2>
              </div>
              <button
                onClick={onClose}
                className="p-1.5 rounded-lg hover:bg-muted/50 transition-colors text-muted-foreground hover:text-foreground cursor-pointer"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <form onSubmit={handleSubmit} className="space-y-4">
              {/* Name */}
              <Field label="Camera Name">
                <input
                  id="camera-name"
                  type="text"
                  required
                  placeholder="e.g. Entrance Cam"
                  value={form.name}
                  onChange={(e) => set("name", e.target.value)}
                  className="w-full bg-background border border-border rounded-lg px-3 py-2.5 text-sm focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/40 transition-all"
                />
              </Field>

              {/* Type selector */}
              <Field label="Camera Type">
              <div className="grid grid-cols-4 gap-1.5">
                  {TYPE_OPTIONS.map((opt) => {
                    const Icon = opt.icon;
                    return (
                      <button
                        key={opt.value}
                        type="button"
                        onClick={() => set("type", opt.value)}
                        className={`flex flex-col items-center gap-1 py-2.5 px-2 rounded-lg border text-xs font-mono transition-all cursor-pointer ${
                          form.type === opt.value
                            ? "border-primary bg-primary/10 text-primary"
                            : "border-border bg-background text-muted-foreground hover:border-primary/40 hover:text-foreground"
                        }`}
                      >
                        <Icon className="w-4 h-4" />
                        {opt.label}
                      </button>
                    );
                  })}
                </div>
              </Field>

              {/* Source / URL */}
              <Field label={`Source — ${currentType.hint}`}>
                <input
                  id="camera-source"
                  type="text"
                  required
                  placeholder={currentType.hint}
                  value={form.source}
                  onChange={(e) => set("source", e.target.value)}
                  className="w-full bg-background border border-border rounded-lg px-3 py-2.5 text-sm font-mono focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/40 transition-all"
                />
              </Field>

              {/* FPS + Resolution row */}
              <div className="grid grid-cols-2 gap-3">
                <Field label="Target FPS">
                  <input
                    id="camera-fps"
                    type="number"
                    min={1}
                    max={120}
                    value={form.fps}
                    onChange={(e) => set("fps", e.target.value)}
                    className="w-full bg-background border border-border rounded-lg px-3 py-2.5 text-sm focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/40 transition-all"
                  />
                </Field>
                <Field label="Resolution">
                  <select
                    id="camera-resolution"
                    value={form.resolution}
                    onChange={(e) => set("resolution", e.target.value)}
                    className="w-full bg-background border border-border rounded-lg px-3 py-2.5 text-sm focus:border-primary focus:outline-none transition-all"
                  >
                    {RESOLUTION_OPTIONS.map((r) => (
                      <option key={r}>{r}</option>
                    ))}
                  </select>
                </Field>
              </div>

              {/* Enabled toggle */}
              <div className="flex items-center justify-between bg-background border border-border rounded-lg px-4 py-3">
                <div>
                  <p className="text-sm font-medium text-foreground">Enable Camera</p>
                  <p className="text-xs text-muted-foreground font-mono">
                    Start streaming on save
                  </p>
                </div>
                <button
                  type="button"
                  role="switch"
                  aria-checked={form.enabled}
                  onClick={() => set("enabled", !form.enabled)}
                  className={`relative w-11 h-6 rounded-full transition-colors cursor-pointer focus:outline-none ${
                    form.enabled ? "bg-primary" : "bg-muted"
                  }`}
                >
                  <span
                    className={`absolute top-0.5 left-0.5 w-5 h-5 bg-white rounded-full shadow transition-transform ${
                      form.enabled ? "translate-x-5" : "translate-x-0"
                    }`}
                  />
                </button>
              </div>

              {/* Error */}
              {error && (
                <p className="text-xs text-red-400 font-mono bg-red-950/40 border border-red-500/30 rounded-lg px-3 py-2">
                  {error}
                </p>
              )}

              {/* Actions */}
              <div className="flex justify-end gap-3 pt-1">
                <button
                  type="button"
                  onClick={onClose}
                  disabled={saving}
                  className="px-4 py-2 text-xs font-mono uppercase text-muted-foreground hover:text-foreground border border-border rounded-lg transition-colors cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={saving}
                  className="px-5 py-2 text-xs font-mono uppercase bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-all shadow-[0_0_14px_rgba(229,9,20,0.25)] disabled:opacity-50 cursor-pointer flex items-center gap-2"
                >
                  {saving ? (
                    <>
                      <span className="w-3 h-3 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                      Saving…
                    </>
                  ) : isEdit ? (
                    "Update Camera"
                  ) : (
                    "Add Camera"
                  )}
                </button>
              </div>
            </form>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}

```

---

### `frontend/src/components/DeleteConfirmDialog.jsx`

```jsx
import { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { AlertTriangle, Trash2, X } from "lucide-react";

/**
 * Destructive action confirmation dialog.
 *
 * Props:
 *   open       — boolean
 *   cameraName — string  (name shown in the warning message)
 *   onConfirm  — async () => void  (called when user clicks Delete)
 *   onClose    — () => void
 */
export default function DeleteConfirmDialog({ open, cameraName, onConfirm, onClose }) {
  const [deleting, setDeleting] = useState(false);
  const [error, setError] = useState("");

  // Reset state every time the dialog opens so a previous success/failure
  // doesn't leave the button stuck in "Deleting…" or show a stale error.
  useEffect(() => {
    if (open) {
      setDeleting(false);
      setError("");
    }
  }, [open]);

  const handleConfirm = async () => {
    setDeleting(true);
    setError("");
    try {
      await onConfirm();
      setDeleting(false);
      onClose();
    } catch (err) {
      setError(err?.response?.data?.error ?? err?.message ?? "Delete failed.");
      setDeleting(false);
    }
  };

  return (
    <AnimatePresence>
      {open && (
        <div className="fixed inset-0 z-50 flex items-center justify-center">
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="absolute inset-0 bg-black/80 backdrop-blur-sm"
            onClick={onClose}
          />

          {/* Panel */}
          <motion.div
            initial={{ opacity: 0, scale: 0.92, y: 12 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.92, y: 12 }}
            transition={{ type: "spring", stiffness: 400, damping: 34 }}
            className="relative bg-card border border-red-500/40 rounded-2xl p-6 w-full max-w-sm shadow-2xl shadow-red-900/30 z-10 mx-4"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Close button */}
            <button
              onClick={onClose}
              disabled={deleting}
              className="absolute top-4 right-4 p-1 rounded-lg hover:bg-muted/50 text-muted-foreground hover:text-foreground transition-colors cursor-pointer"
            >
              <X className="w-4 h-4" />
            </button>

            {/* Icon */}
            <div className="flex items-center justify-center w-12 h-12 rounded-full bg-red-950/60 border border-red-500/40 mx-auto mb-4">
              <AlertTriangle className="w-6 h-6 text-red-400" />
            </div>

            {/* Text */}
            <h2 className="text-base font-bold text-center text-foreground mb-1">
              Delete Camera?
            </h2>
            <p className="text-sm text-center text-muted-foreground mb-6 leading-relaxed">
              <span className="text-foreground font-medium">{cameraName}</span> will be
              permanently removed. Its live stream will be stopped immediately.
              This action cannot be undone.
            </p>

            {error && (
              <p className="text-xs text-red-400 font-mono bg-red-950/40 border border-red-500/30 rounded-lg px-3 py-2 mb-4">
                {error}
              </p>
            )}

            {/* Actions */}
            <div className="flex gap-3">
              <button
                onClick={onClose}
                disabled={deleting}
                className="flex-1 px-4 py-2.5 text-xs font-mono uppercase text-muted-foreground hover:text-foreground border border-border rounded-lg transition-colors cursor-pointer"
              >
                Cancel
              </button>
              <button
                id="confirm-delete-camera"
                onClick={handleConfirm}
                disabled={deleting}
                className="flex-1 flex items-center justify-center gap-2 px-4 py-2.5 text-xs font-mono uppercase bg-red-600 hover:bg-red-500 text-white rounded-lg transition-colors shadow-[0_0_14px_rgba(220,38,38,0.3)] disabled:opacity-50 cursor-pointer"
              >
                {deleting ? (
                  <>
                    <span className="w-3 h-3 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                    Deleting…
                  </>
                ) : (
                  <>
                    <Trash2 className="w-3.5 h-3.5" />
                    Delete
                  </>
                )}
              </button>
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}

```

---

### `frontend/src/components/EventTable.jsx`

```jsx
import { useState, useEffect, useCallback, useMemo, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  Clock3, ShieldAlert, Download, Activity, Search, RefreshCw,
  AlertCircle, X, Check, Lock, Trash2, ChevronLeft, ChevronRight,
  FileText, Filter, SortAsc, SlidersHorizontal, Save, CheckSquare,
} from "lucide-react";
import ThreatBadge from "./ThreatBadge";
import {
  getFilteredEvents,
  acknowledgeEvent,
  closeEvent,
  deleteEvent,
  bulkDeleteEvents,
  updateEventNotes,
  exportToCSV,
  exportToJSON,
  getCameras,
} from "../api/api";

const SNAP_BASE = "http://127.0.0.1:5000/api/snapshots";

const STATUS_INFO = {
  new:          { dot: "bg-red-500 animate-pulse shadow-[0_0_6px_rgba(255,59,48,0.8)]", label: "New" },
  acknowledged: { dot: "bg-yellow-400",  label: "Acknowledged" },
  closed:       { dot: "bg-green-500",   label: "Closed" },
};

const SEVERITY_FILTERS = ["all", "critical", "high", "medium", "low"];
const STATUS_FILTERS   = ["all", "new", "acknowledged", "closed"];
const SORT_OPTIONS = [
  { value: "newest",    label: "Newest First" },
  { value: "oldest",   label: "Oldest First" },
  { value: "conf_high",label: "Highest Confidence" },
  { value: "conf_low", label: "Lowest Confidence" },
  { value: "threat",   label: "Threat Level" },
];
const PER_PAGE_OPTIONS = [10, 25, 50, 100];

// ─── Confirmation Dialog ──────────────────────────────────────────────────────
function ConfirmDialog({ title, message, onConfirm, onCancel }) {
  return (
    <div className="fixed inset-0 z-[80] flex items-center justify-center">
      <div className="absolute inset-0 bg-black/60 backdrop-blur-sm" onClick={onCancel} />
      <motion.div
        initial={{ opacity: 0, scale: 0.92 }}
        animate={{ opacity: 1, scale: 1 }}
        className="relative bg-card border border-border rounded-xl p-6 w-80 shadow-2xl z-10"
      >
        <h3 className="text-sm font-bold font-mono uppercase tracking-widest text-foreground mb-2">{title}</h3>
        <p className="text-sm text-muted-foreground mb-5">{message}</p>
        <div className="flex gap-3">
          <button
            onClick={onCancel}
            className="flex-1 py-2 text-xs font-mono uppercase border border-border rounded-lg hover:bg-muted/40 transition-colors text-muted-foreground"
          >
            Cancel
          </button>
          <button
            onClick={onConfirm}
            className="flex-1 py-2 text-xs font-mono uppercase bg-destructive text-destructive-foreground rounded-lg hover:opacity-90 transition-opacity"
          >
            Confirm
          </button>
        </div>
      </motion.div>
    </div>
  );
}

// ─── Event Detail Modal ───────────────────────────────────────────────────────
function EventDetailModal({ event, onClose, onAcknowledge, onClose2, onDelete, onNotesSaved }) {
  const [notes, setNotes]   = useState(event?.notes ?? "");
  const [saving, setSaving] = useState(false);
  const [saved,  setSaved]  = useState(false);

  useEffect(() => {
    setNotes(event?.notes ?? "");
    setSaved(false);
  }, [event?.id]);

  if (!event) return null;

  const snapUrl = event.image
    ? `${SNAP_BASE}/${encodeURIComponent(event.image.split(/[/\\]/).pop())}`
    : null;

  const handleSaveNotes = async () => {
    setSaving(true);
    await updateEventNotes(event.id, notes);
    setSaving(false);
    setSaved(true);
    onNotesSaved?.(event.id, notes);
    setTimeout(() => setSaved(false), 2000);
  };

  return (
    <div className="fixed inset-0 z-[70] flex items-center justify-center">
      <div className="absolute inset-0 bg-black/70 backdrop-blur-sm" onClick={onClose} />
      <motion.div
        initial={{ opacity: 0, scale: 0.92 }}
        animate={{ opacity: 1, scale: 1 }}
        className="relative bg-card border border-border rounded-xl w-full max-w-lg shadow-2xl z-10 overflow-hidden max-h-[90vh] flex flex-col"
      >
        {/* Header */}
        <div className="flex items-center justify-between px-5 py-4 border-b border-border bg-muted/20 shrink-0">
          <h2 className="text-sm font-bold font-mono uppercase tracking-widest text-foreground">
            Event #{event.id}
          </h2>
          <button onClick={onClose} className="text-muted-foreground hover:text-foreground p-1 transition-colors">
            <X className="w-4 h-4" />
          </button>
        </div>

        <div className="overflow-y-auto flex-1">
          {/* Snapshot */}
          {snapUrl && (
            <div className="relative bg-black">
              <img
                src={snapUrl}
                alt={`Event ${event.id}`}
                className="w-full max-h-52 object-contain"
                onError={(e) => { e.currentTarget.style.display = "none"; }}
              />
              {/* Bounding box overlay indicator */}
              <div className="absolute bottom-2 right-2 text-[10px] font-mono text-white/60 bg-black/50 px-2 py-0.5 rounded">
                {event.bbox?.x1 != null ? `BBox: ${event.bbox.x1},${event.bbox.y1} → ${event.bbox.x2},${event.bbox.y2}` : ""}
              </div>
            </div>
          )}

          <div className="p-5 space-y-3">
            {/* Details grid */}
            <div className="grid grid-cols-2 gap-3">
              {[
                { label: "Time",       value: event.time },
                { label: "Camera",     value: event.camera },
                { label: "Threat",     value: event.threat },
                { label: "Confidence", value: `${event.confidence}%` },
                { label: "Latency",    value: event.processingTimeMs ? `${event.processingTimeMs.toFixed(1)} ms` : "—" },
                { label: "Reviewed By",value: event.reviewedBy || "—" },
              ].map(({ label, value }) => (
                <div key={label} className="bg-background border border-border rounded-lg p-3">
                  <div className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground">{label}</div>
                  <div className="text-sm font-medium text-foreground mt-0.5 truncate">{value}</div>
                </div>
              ))}
            </div>

            {/* Severity + Status */}
            <div className="flex items-center gap-3">
              <ThreatBadge level={event.severity} />
              <div className="flex items-center gap-1.5">
                <div className={`w-2 h-2 rounded-full ${STATUS_INFO[event.status]?.dot ?? "bg-zinc-500"}`} />
                <span className="text-xs font-mono uppercase text-muted-foreground">
                  {STATUS_INFO[event.status]?.label ?? event.status}
                </span>
              </div>
            </div>

            {/* Notes */}
            <div>
              <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground mb-1 block">
                Operator Notes
              </label>
              <textarea
                value={notes}
                onChange={(e) => setNotes(e.target.value)}
                rows={3}
                placeholder="Add investigation notes…"
                className="w-full bg-background border border-border rounded-lg px-3 py-2 text-sm text-foreground placeholder:text-muted-foreground outline-none focus:border-primary resize-none transition-colors"
              />
              <button
                onClick={handleSaveNotes}
                disabled={saving}
                className={`mt-2 flex items-center gap-1.5 text-xs font-mono uppercase px-3 py-1.5 rounded-lg transition-colors ${
                  saved
                    ? "bg-green-500/20 text-green-400 border border-green-500/30"
                    : "bg-primary/10 text-primary border border-primary/30 hover:bg-primary/20"
                }`}
              >
                {saved ? <Check className="w-3 h-3" /> : <Save className="w-3 h-3" />}
                {saving ? "Saving…" : saved ? "Saved" : "Save Notes"}
              </button>
            </div>
          </div>
        </div>

        {/* Actions */}
        <div className="flex items-center gap-2 px-5 py-4 border-t border-border bg-muted/10 shrink-0 flex-wrap">
          {event.status === "new" && (
            <button
              onClick={() => onAcknowledge(event.id)}
              className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono uppercase border border-yellow-500/50 text-yellow-400 rounded-lg hover:bg-yellow-500/10 transition-colors"
            >
              <Check className="w-3.5 h-3.5" /> Acknowledge
            </button>
          )}
          {event.status !== "closed" && (
            <button
              onClick={() => onClose2(event.id)}
              className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono uppercase border border-green-500/50 text-green-400 rounded-lg hover:bg-green-500/10 transition-colors"
            >
              <Lock className="w-3.5 h-3.5" /> Close
            </button>
          )}
          <button
            onClick={() => onDelete(event.id)}
            className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono uppercase border border-red-500/50 text-red-400 rounded-lg hover:bg-red-500/10 transition-colors ml-auto"
          >
            <Trash2 className="w-3.5 h-3.5" /> Delete
          </button>
        </div>
      </motion.div>
    </div>
  );
}

// ─── Main EventTable ──────────────────────────────────────────────────────────
export default function EventTable({ initialFilter = "all", initialStatus = "all" }) {
  // Filter state
  const [severityFilter, setSeverityFilter] = useState(initialFilter);
  const [statusFilter,   setStatusFilter]   = useState(initialStatus);
  const [searchQuery,    setSearchQuery]     = useState("");
  const [dateFrom,       setDateFrom]        = useState("");
  const [dateTo,         setDateTo]          = useState("");
  const [sortBy,         setSortBy]          = useState("newest");
  const [perPage,        setPerPage]         = useState(25);
  const [page,           setPage]            = useState(1);
  const [showFilters,    setShowFilters]     = useState(false);

  // Data state
  const [events,       setEvents]       = useState([]);
  const [total,        setTotal]        = useState(0);
  const [loading,      setLoading]      = useState(true);
  const [error,        setError]        = useState(null);
  const [lastUpdated,  setLastUpdated]  = useState(null);

  // UI state
  const [selectedEvent,  setSelectedEvent]  = useState(null);
  const [selected,       setSelected]       = useState(new Set());
  const [confirmDelete,  setConfirmDelete]  = useState(null);   // {ids, isBulk}
  const [cameras,        setCameras]        = useState([]);

  const totalPages = Math.max(1, Math.ceil(total / perPage));

  const loadEvents = useCallback(async () => {
    try {
      const params = {
        sort: sortBy,
        page,
        per_page: perPage,
      };
      if (severityFilter !== "all") params.threat = severityFilter;
      if (statusFilter   !== "all") params.status = statusFilter;
      if (dateFrom) params.date_from = dateFrom;
      if (dateTo)   params.date_to   = dateTo;

      const { events: data, total: t } = await getFilteredEvents(params);
      // Client-side search filter
      const q = searchQuery.toLowerCase().trim();
      const filtered = q
        ? data.filter((e) =>
            e.threat?.toLowerCase().includes(q) ||
            e.camera?.toLowerCase().includes(q) ||
            String(e.id).includes(q)
          )
        : data;
      setEvents(filtered);
      setTotal(q ? filtered.length : t);
      setError(null);
      setLastUpdated(new Date());
    } catch {
      setError("Failed to load events from backend.");
    } finally {
      setLoading(false);
    }
  }, [severityFilter, statusFilter, searchQuery, dateFrom, dateTo, sortBy, page, perPage]);

  useEffect(() => {
    setLoading(true);
    setPage(1);
  }, [severityFilter, statusFilter, dateFrom, dateTo, sortBy, perPage, searchQuery]);

  useEffect(() => {
    loadEvents();
    const id = setInterval(loadEvents, 5000);
    return () => clearInterval(id);
  }, [loadEvents]);

  useEffect(() => {
    getCameras().then(setCameras).catch(() => {});
  }, []);

  // Selection
  const allSelected = events.length > 0 && events.every((e) => selected.has(e.id));
  const toggleSelectAll = () => {
    if (allSelected) setSelected(new Set());
    else setSelected(new Set(events.map((e) => e.id)));
  };
  const toggleSelect = (id) => {
    setSelected((prev) => {
      const next = new Set(prev);
      next.has(id) ? next.delete(id) : next.add(id);
      return next;
    });
  };

  // Actions
  const handleAcknowledge = async (id) => {
    await acknowledgeEvent(id);
    setSelectedEvent((e) => e?.id === id ? { ...e, status: "acknowledged" } : e);
    loadEvents();
  };

  const handleClose = async (id) => {
    await closeEvent(id);
    setSelectedEvent((e) => e?.id === id ? { ...e, status: "closed" } : e);
    loadEvents();
  };

  const handleDelete = (id) => {
    setConfirmDelete({ ids: [id], isBulk: false });
  };

  const handleBulkDelete = () => {
    if (selected.size === 0) return;
    setConfirmDelete({ ids: [...selected], isBulk: true });
  };

  const confirmDeleteAction = async () => {
    const { ids, isBulk } = confirmDelete;
    if (ids.length === 1 && !isBulk) {
      await deleteEvent(ids[0]);
      if (selectedEvent?.id === ids[0]) setSelectedEvent(null);
    } else {
      await bulkDeleteEvents(ids);
      setSelected(new Set());
      if (selectedEvent && ids.includes(selectedEvent.id)) setSelectedEvent(null);
    }
    setConfirmDelete(null);
    loadEvents();
  };

  const handleNotesSaved = (id, notes) => {
    setEvents((prev) => prev.map((e) => e.id === id ? { ...e, notes } : e));
    if (selectedEvent?.id === id) setSelectedEvent((e) => ({ ...e, notes }));
  };

  const handleExportCSV  = () => exportToCSV(events);
  const handleExportJSON = () => exportToJSON(events);

  const lastUpdatedStr = lastUpdated
    ? lastUpdated.toLocaleTimeString("en-US", { hour12: false })
    : null;

  return (
    <>
      {/* Modals */}
      {selectedEvent && (
        <EventDetailModal
          event={selectedEvent}
          onClose={() => setSelectedEvent(null)}
          onAcknowledge={handleAcknowledge}
          onClose2={handleClose}
          onDelete={handleDelete}
          onNotesSaved={handleNotesSaved}
        />
      )}
      {confirmDelete && (
        <ConfirmDialog
          title={confirmDelete.isBulk ? "Bulk Delete Events" : "Delete Event"}
          message={
            confirmDelete.isBulk
              ? `Permanently delete ${confirmDelete.ids.length} selected event(s)?`
              : `Delete event #${confirmDelete.ids[0]}?`
          }
          onConfirm={confirmDeleteAction}
          onCancel={() => setConfirmDelete(null)}
        />
      )}

      <div className="flex flex-col h-full gap-4">
        {/* ── Header ── */}
        <div className="flex items-center justify-between shrink-0 flex-wrap gap-4">
          <div>
            <h1 className="text-2xl font-bold font-mono tracking-widest uppercase flex items-center gap-3">
              <Activity className="w-7 h-7 text-primary" />
              Event Log
            </h1>
            <p className="text-muted-foreground text-xs mt-1 font-mono">
              {total} event{total !== 1 ? "s" : ""}
              {lastUpdatedStr && <span className="ml-2 text-muted-foreground/60">· Updated {lastUpdatedStr}</span>}
            </p>
          </div>

          <div className="flex items-center gap-2 flex-wrap">
            {/* Search */}
            <div className="relative group">
              <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground group-focus-within:text-primary transition-colors" />
              <input
                type="search"
                placeholder="Search…"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="bg-card border border-border rounded-lg pl-9 pr-4 py-2 text-xs w-36 focus:w-48 transition-all outline-none focus:border-primary text-foreground placeholder:text-muted-foreground"
              />
            </div>

            {/* Filter toggle */}
            <button
              onClick={() => setShowFilters((v) => !v)}
              className={`flex items-center gap-1.5 px-3 py-2 text-xs font-mono uppercase border rounded-lg transition-colors ${
                showFilters
                  ? "border-primary text-primary bg-primary/10"
                  : "border-border text-muted-foreground hover:text-foreground bg-card"
              }`}
            >
              <SlidersHorizontal className="w-3.5 h-3.5" />
              Filters
            </button>

            {/* Sort */}
            <select
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value)}
              className="bg-card border border-border rounded-lg px-3 py-2 text-xs font-mono text-foreground outline-none focus:border-primary cursor-pointer"
            >
              {SORT_OPTIONS.map((o) => (
                <option key={o.value} value={o.value}>{o.label}</option>
              ))}
            </select>

            {/* Refresh */}
            <button
              onClick={loadEvents}
              className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground cursor-pointer"
            >
              <RefreshCw className={`w-4 h-4 ${loading ? "animate-spin" : ""}`} />
            </button>

            {/* Export */}
            <div className="flex border border-border rounded-lg overflow-hidden">
              <button
                onClick={handleExportCSV}
                className="px-3 py-2 text-xs font-mono uppercase bg-card text-muted-foreground hover:text-primary hover:bg-muted/40 transition-colors border-r border-border"
                title="Export CSV"
              >
                CSV
              </button>
              <button
                onClick={handleExportJSON}
                className="px-3 py-2 text-xs font-mono uppercase bg-card text-muted-foreground hover:text-primary hover:bg-muted/40 transition-colors"
                title="Export JSON"
              >
                JSON
              </button>
            </div>

            {/* Bulk delete */}
            {selected.size > 0 && (
              <button
                onClick={handleBulkDelete}
                className="flex items-center gap-1.5 px-3 py-2 text-xs font-mono uppercase bg-red-950/40 border border-red-500/40 text-red-400 rounded-lg hover:bg-red-950/60 transition-colors"
              >
                <Trash2 className="w-3.5 h-3.5" />
                Delete {selected.size}
              </button>
            )}
          </div>
        </div>

        {/* ── Filter Panel ── */}
        <AnimatePresence>
          {showFilters && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: "auto" }}
              exit={{ opacity: 0, height: 0 }}
              className="overflow-hidden shrink-0"
            >
              <div className="bg-card border border-border rounded-xl p-4 flex flex-wrap gap-4">
                {/* Severity */}
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Severity</label>
                  <div className="flex bg-background border border-border rounded-lg p-1 gap-0.5">
                    {SEVERITY_FILTERS.map((f) => (
                      <button
                        key={f}
                        onClick={() => setSeverityFilter(f)}
                        className={`px-2.5 py-1 text-xs font-mono uppercase rounded-md transition-colors ${
                          severityFilter === f
                            ? "bg-primary text-primary-foreground"
                            : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                        }`}
                      >
                        {f}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Status */}
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Status</label>
                  <div className="flex bg-background border border-border rounded-lg p-1 gap-0.5">
                    {STATUS_FILTERS.map((f) => (
                      <button
                        key={f}
                        onClick={() => setStatusFilter(f)}
                        className={`px-2.5 py-1 text-xs font-mono uppercase rounded-md transition-colors ${
                          statusFilter === f
                            ? "bg-primary text-primary-foreground"
                            : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                        }`}
                      >
                        {f}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Date range */}
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Date From</label>
                  <input
                    type="date"
                    value={dateFrom}
                    onChange={(e) => setDateFrom(e.target.value)}
                    className="bg-background border border-border rounded-lg px-3 py-1.5 text-xs text-foreground outline-none focus:border-primary"
                  />
                </div>
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Date To</label>
                  <input
                    type="date"
                    value={dateTo}
                    onChange={(e) => setDateTo(e.target.value)}
                    className="bg-background border border-border rounded-lg px-3 py-1.5 text-xs text-foreground outline-none focus:border-primary"
                  />
                </div>

                {/* Per page */}
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Per Page</label>
                  <select
                    value={perPage}
                    onChange={(e) => setPerPage(Number(e.target.value))}
                    className="bg-background border border-border rounded-lg px-3 py-1.5 text-xs text-foreground outline-none focus:border-primary"
                  >
                    {PER_PAGE_OPTIONS.map((n) => (
                      <option key={n} value={n}>{n}</option>
                    ))}
                  </select>
                </div>

                <button
                  onClick={() => {
                    setSeverityFilter("all");
                    setStatusFilter("all");
                    setDateFrom("");
                    setDateTo("");
                    setSearchQuery("");
                  }}
                  className="self-end px-3 py-1.5 text-xs font-mono uppercase text-muted-foreground border border-border rounded-lg hover:text-foreground hover:bg-muted/40 transition-colors"
                >
                  Clear
                </button>
              </div>
            </motion.div>
          )}
        </AnimatePresence>

        {/* ── Error ── */}
        {error && (
          <div className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shrink-0">
            <AlertCircle className="w-4 h-4 shrink-0" />
            <span className="flex-1">{error}</span>
            <button onClick={loadEvents} className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs">
              <RefreshCw className="w-3 h-3" /> Retry
            </button>
          </div>
        )}

        {/* ── Table ── */}
        <div className="flex-1 bg-card border border-border rounded-xl flex flex-col overflow-hidden">
          {/* Column headers */}
          <div className="grid grid-cols-12 gap-3 px-4 py-3 border-b border-border bg-muted/20 text-[10px] font-mono uppercase text-muted-foreground font-bold tracking-wider shrink-0">
            <div className="col-span-1 flex items-center">
              <button onClick={toggleSelectAll} className="p-0.5 text-muted-foreground hover:text-foreground transition-colors">
                <CheckSquare className={`w-3.5 h-3.5 ${allSelected ? "text-primary" : ""}`} />
              </button>
            </div>
            <div className="col-span-2">Time</div>
            <div className="col-span-2">Camera</div>
            <div className="col-span-2">Event Type</div>
            <div className="col-span-2 text-center">Severity</div>
            <div className="col-span-2 text-center">Status</div>
            <div className="col-span-1 text-right">Action</div>
          </div>

          <div className="flex-1 overflow-y-auto">
            {/* Skeleton */}
            {loading && (
              <div className="space-y-0">
                {Array.from({ length: 8 }).map((_, i) => (
                  <div key={i} className="grid grid-cols-12 gap-3 px-4 py-3 border-b border-border/60 animate-pulse">
                    {[1, 2, 2, 2, 2, 2, 1].map((cols, j) => (
                      <div key={j} className={`col-span-${cols} h-5 bg-muted rounded`} />
                    ))}
                  </div>
                ))}
              </div>
            )}

            {!loading && events.map((evt, i) => {
              const statusInfo = STATUS_INFO[evt.status] ?? STATUS_INFO.new;
              const isSelected = selected.has(evt.id);
              return (
                <motion.div
                  key={evt.id}
                  initial={{ opacity: 0, x: -10 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: i * 0.02 }}
                  className={`grid grid-cols-12 gap-3 px-4 py-3 border-b border-border hover:bg-muted/20 transition-colors items-center text-sm ${
                    isSelected ? "bg-primary/5 border-primary/20" : ""
                  }`}
                >
                  <div className="col-span-1">
                    <input
                      type="checkbox"
                      checked={isSelected}
                      onChange={() => toggleSelect(evt.id)}
                      className="accent-primary w-3.5 h-3.5 cursor-pointer"
                    />
                  </div>
                  <div className="col-span-2 flex items-center gap-1.5 text-muted-foreground font-mono text-xs">
                    <Clock3 className="w-3 h-3 shrink-0" />
                    {evt.time}
                  </div>
                  <div className="col-span-2 text-muted-foreground truncate text-xs">{evt.camera}</div>
                  <div className="col-span-2 font-medium text-foreground truncate">{evt.threat}</div>
                  <div className="col-span-2 flex justify-center">
                    <ThreatBadge level={evt.severity} />
                  </div>
                  <div className="col-span-2 flex justify-center items-center gap-1.5">
                    <div className={`w-2 h-2 rounded-full shrink-0 ${statusInfo.dot}`} />
                    <span className="text-xs uppercase font-mono tracking-wider text-muted-foreground">{statusInfo.label}</span>
                  </div>
                  <div className="col-span-1 flex justify-end gap-1">
                    <button
                      onClick={() => setSelectedEvent(evt)}
                      className="text-[10px] font-mono bg-background hover:bg-primary/20 text-foreground hover:text-primary border border-border px-2 py-1 rounded transition-colors cursor-pointer"
                    >
                      VIEW
                    </button>
                  </div>
                </motion.div>
              );
            })}

            {!loading && events.length === 0 && (
              <div className="flex flex-col items-center justify-center h-48 text-muted-foreground">
                <ShieldAlert className="w-12 h-12 mb-4 opacity-20" />
                <p className="font-mono text-sm uppercase tracking-widest">No matching events</p>
              </div>
            )}
          </div>

          {/* ── Pagination ── */}
          <div className="flex items-center justify-between px-4 py-3 border-t border-border bg-muted/10 shrink-0">
            <span className="text-xs font-mono text-muted-foreground">
              Page {page} of {totalPages} · {total} total
            </span>
            <div className="flex items-center gap-2">
              <button
                onClick={() => setPage((p) => Math.max(1, p - 1))}
                disabled={page === 1}
                className="p-1.5 rounded-lg border border-border hover:bg-muted/40 disabled:opacity-30 disabled:cursor-not-allowed transition-colors"
              >
                <ChevronLeft className="w-4 h-4" />
              </button>

              {Array.from({ length: Math.min(5, totalPages) }, (_, i) => {
                const start = Math.max(1, Math.min(page - 2, totalPages - 4));
                const p = start + i;
                return p <= totalPages ? (
                  <button
                    key={p}
                    onClick={() => setPage(p)}
                    className={`w-7 h-7 text-xs font-mono rounded-lg border transition-colors ${
                      p === page
                        ? "bg-primary text-primary-foreground border-primary"
                        : "border-border text-muted-foreground hover:text-foreground hover:bg-muted/40"
                    }`}
                  >
                    {p}
                  </button>
                ) : null;
              })}

              <button
                onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
                disabled={page >= totalPages}
                className="p-1.5 rounded-lg border border-border hover:bg-muted/40 disabled:opacity-30 disabled:cursor-not-allowed transition-colors"
              >
                <ChevronRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}

```

---

### `frontend/src/components/GlobalSearch.jsx`

```jsx
import { useState, useEffect, useRef, useCallback } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Search, X, Activity, Camera, Image, ChevronRight } from "lucide-react";
import { globalSearch, classifySeverity } from "../api/api";
import { useLocation } from "wouter";

function useDebounce(value, delay) {
  const [debouncedValue, setDebouncedValue] = useState(value);
  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);
  return debouncedValue;
}

export default function GlobalSearch({ open, onClose }) {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const inputRef = useRef(null);
  const [, navigate] = useLocation();
  const debouncedQuery = useDebounce(query, 300);

  useEffect(() => {
    if (open && inputRef.current) {
      setTimeout(() => inputRef.current?.focus(), 80);
    }
    if (!open) {
      setQuery("");
      setResults(null);
    }
  }, [open]);

  useEffect(() => {
    if (!debouncedQuery || debouncedQuery.length < 2) {
      setResults(null);
      return;
    }
    let cancelled = false;
    setLoading(true);
    globalSearch(debouncedQuery).then((data) => {
      if (!cancelled) {
        setResults(data);
        setLoading(false);
      }
    }).catch(() => {
      if (!cancelled) setLoading(false);
    });
    return () => { cancelled = true; };
  }, [debouncedQuery]);

  const goTo = useCallback((path) => {
    navigate(path);
    onClose();
  }, [navigate, onClose]);

  const totalResults = results
    ? (results.events?.length ?? 0) + (results.cameras?.length ?? 0)
    : 0;

  return (
    <AnimatePresence>
      {open && (
        <>
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-[100] bg-black/60 backdrop-blur-sm"
            onClick={onClose}
          />

          {/* Panel */}
          <motion.div
            initial={{ opacity: 0, y: -20, scale: 0.97 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: -20, scale: 0.97 }}
            transition={{ duration: 0.18, ease: "easeOut" }}
            className="fixed top-24 left-1/2 -translate-x-1/2 w-full max-w-xl z-[110] px-4"
          >
            <div className="bg-card border border-border rounded-2xl shadow-2xl overflow-hidden">
              {/* Search input */}
              <div className="flex items-center gap-3 px-4 py-3.5 border-b border-border">
                <Search className="w-4 h-4 text-muted-foreground shrink-0" />
                <input
                  ref={inputRef}
                  type="text"
                  placeholder="Search events, cameras, threats…"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  className="flex-1 bg-transparent text-sm text-foreground placeholder:text-muted-foreground outline-none"
                />
                {query && (
                  <button
                    onClick={() => setQuery("")}
                    className="text-muted-foreground hover:text-foreground transition-colors"
                  >
                    <X className="w-4 h-4" />
                  </button>
                )}
                <kbd className="text-[10px] font-mono text-muted-foreground border border-border rounded px-1.5 py-0.5">
                  ESC
                </kbd>
              </div>

              {/* Results */}
              <div className="max-h-80 overflow-y-auto">
                {loading && (
                  <div className="py-6 text-center text-xs font-mono text-muted-foreground uppercase tracking-widest">
                    Searching…
                  </div>
                )}

                {!loading && results && totalResults === 0 && (
                  <div className="py-6 text-center text-xs font-mono text-muted-foreground uppercase tracking-widest">
                    No results for "{query}"
                  </div>
                )}

                {!loading && results && results.events?.length > 0 && (
                  <div>
                    <div className="px-4 py-2 text-[10px] font-mono uppercase tracking-widest text-muted-foreground border-b border-border bg-muted/10">
                      Events ({results.events.length})
                    </div>
                    {results.events.map((e) => (
                      <button
                        key={e.id}
                        onClick={() => goTo("/events")}
                        className="w-full flex items-center gap-3 px-4 py-3 hover:bg-muted/30 transition-colors text-left border-b border-border/50"
                      >
                        <Activity className="w-4 h-4 text-primary shrink-0" />
                        <div className="flex-1 min-w-0">
                          <div className="text-sm font-medium text-foreground truncate">{e.class_name}</div>
                          <div className="text-xs text-muted-foreground truncate">{e.camera_name} · {e.timestamp}</div>
                        </div>
                        <span className={`text-[10px] font-mono uppercase px-2 py-0.5 rounded-full border shrink-0 ${
                          classifySeverity(e.class_name) === "critical"
                            ? "border-red-500/50 text-red-400 bg-red-950/30"
                            : classifySeverity(e.class_name) === "high"
                            ? "border-orange-500/50 text-orange-400 bg-orange-950/30"
                            : "border-zinc-500/50 text-zinc-400"
                        }`}>
                          {classifySeverity(e.class_name)}
                        </span>
                        <ChevronRight className="w-3.5 h-3.5 text-muted-foreground" />
                      </button>
                    ))}
                  </div>
                )}

                {!loading && results && results.cameras?.length > 0 && (
                  <div>
                    <div className="px-4 py-2 text-[10px] font-mono uppercase tracking-widest text-muted-foreground border-b border-border bg-muted/10">
                      Cameras ({results.cameras.length})
                    </div>
                    {results.cameras.map((c) => (
                      <button
                        key={c.id}
                        onClick={() => goTo("/cameras")}
                        className="w-full flex items-center gap-3 px-4 py-3 hover:bg-muted/30 transition-colors text-left border-b border-border/50"
                      >
                        <Camera className="w-4 h-4 text-blue-400 shrink-0" />
                        <div className="flex-1 min-w-0">
                          <div className="text-sm font-medium text-foreground truncate">{c.name}</div>
                          <div className="text-xs text-muted-foreground truncate">{c.source} · {c.status}</div>
                        </div>
                        <ChevronRight className="w-3.5 h-3.5 text-muted-foreground" />
                      </button>
                    ))}
                  </div>
                )}

                {!query && (
                  <div className="px-4 py-5 space-y-1">
                    <p className="text-xs text-muted-foreground font-mono uppercase tracking-widest mb-3">Quick Access</p>
                    {[
                      { label: "Critical Events", path: "/events?filter=critical", icon: <Activity className="w-4 h-4 text-red-400" /> },
                      { label: "All Cameras", path: "/cameras", icon: <Camera className="w-4 h-4 text-blue-400" /> },
                      { label: "Snapshot Gallery", path: "/snapshots", icon: <Image className="w-4 h-4 text-green-400" /> },
                    ].map(({ label, path, icon }) => (
                      <button
                        key={path}
                        onClick={() => goTo(path)}
                        className="w-full flex items-center gap-3 px-3 py-2.5 rounded-lg hover:bg-muted/40 transition-colors text-left"
                      >
                        {icon}
                        <span className="text-sm text-foreground">{label}</span>
                        <ChevronRight className="w-3.5 h-3.5 text-muted-foreground ml-auto" />
                      </button>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}

```

---

### `frontend/src/components/Navbar.jsx`

```jsx
import { useState, useEffect, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Clock3, Search, Bell, Wifi, WifiOff } from 'lucide-react';
import NotificationCenter from './NotificationCenter';
import GlobalSearch from './GlobalSearch';

export default function Navbar({ sidebarCollapsed }) {
  const [time, setTime] = useState(new Date());
  const [notifOpen, setNotifOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [unreadCount, setUnreadCount] = useState(0);
  const [connected, setConnected] = useState(true);

  useEffect(() => {
    const timer = setInterval(() => setTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  // Keyboard shortcut: Ctrl+K opens global search
  useEffect(() => {
    const handler = (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        setSearchOpen(true);
      }
      if (e.key === 'Escape') {
        setSearchOpen(false);
        setNotifOpen(false);
      }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
  }, []);

  // Monitor backend connection
  useEffect(() => {
    const check = async () => {
      try {
        const res = await fetch('http://127.0.0.1:5000/api/status', { signal: AbortSignal.timeout(3000) });
        setConnected(res.ok);
      } catch {
        setConnected(false);
      }
    };
    check();
    const id = setInterval(check, 10000);
    return () => clearInterval(id);
  }, []);

  const timeString = time.toLocaleTimeString('en-US', { hour12: false });
  const dateString = time.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' });

  return (
    <>
      <motion.header
        initial={false}
        animate={{ paddingLeft: sidebarCollapsed ? '64px' : '240px' }}
        transition={{ duration: 0.3, ease: 'easeInOut' }}
        className="fixed top-0 right-0 left-0 h-16 bg-background border-b border-border z-10 flex items-center justify-between px-6"
      >
        {/* Left — connection status */}
        <div className="flex-1 flex items-center gap-2">
          {connected ? (
            <Wifi className="w-3.5 h-3.5 text-green-500" />
          ) : (
            <WifiOff className="w-3.5 h-3.5 text-red-500 animate-pulse" />
          )}
          <span className={`font-mono text-[11px] tracking-[0.2em] uppercase ${connected ? 'text-muted-foreground' : 'text-red-400'}`}>
            {connected ? 'System Active' : 'Connection Lost'}
          </span>
        </div>

        {/* Center — live clock */}
        <div className="flex flex-col items-center justify-center flex-1">
          <div className="flex items-center gap-2 text-primary">
            <Clock3 className="w-4 h-4" />
            <span className="font-mono text-xl font-bold tracking-wider">{timeString}</span>
          </div>
          <span className="font-mono text-[10px] text-muted-foreground uppercase tracking-wider">{dateString}</span>
        </div>

        {/* Right — search + notifications + avatar */}
        <div className="flex-1 flex justify-end items-center gap-3">
          {/* Search trigger */}
          <button
            onClick={() => setSearchOpen(true)}
            className="relative group flex items-center gap-2 bg-card border border-border rounded-full pl-3 pr-3 py-1.5 text-sm text-muted-foreground hover:border-primary/50 hover:text-foreground transition-all"
          >
            <Search className="w-4 h-4" />
            <span className="text-xs hidden sm:block">Search</span>
            <kbd className="hidden sm:block text-[10px] font-mono border border-border rounded px-1 py-0.5 ml-1">⌃K</kbd>
          </button>

          {/* Notification bell */}
          <button
            onClick={() => setNotifOpen((v) => !v)}
            className="relative p-2 rounded-full hover:bg-secondary transition-colors group"
          >
            <Bell className="w-5 h-5 text-muted-foreground group-hover:text-foreground transition-colors" />
            <AnimatePresence>
              {unreadCount > 0 && (
                <motion.span
                  key="badge"
                  initial={{ scale: 0 }}
                  animate={{ scale: 1 }}
                  exit={{ scale: 0 }}
                  className="absolute -top-0.5 -right-0.5 min-w-[16px] h-4 bg-primary text-primary-foreground text-[9px] font-bold font-mono rounded-full flex items-center justify-center px-1 shadow-[0_0_8px_rgba(229,9,20,0.8)]"
                >
                  {unreadCount > 99 ? '99+' : unreadCount}
                </motion.span>
              )}
              {unreadCount === 0 && (
                <motion.span
                  key="dot"
                  className="absolute top-1.5 right-1.5 w-2 h-2 bg-primary rounded-full animate-pulse shadow-[0_0_6px_rgba(229,9,20,0.6)]"
                />
              )}
            </AnimatePresence>
          </button>

          {/* Avatar */}
          <div className="h-8 w-8 rounded-full bg-secondary border border-border flex items-center justify-center font-mono text-xs font-bold text-foreground cursor-pointer select-none hover:border-primary/50 transition-colors">
            AD
          </div>
        </div>
      </motion.header>

      {/* Notification Center */}
      <NotificationCenter
        open={notifOpen}
        onClose={() => setNotifOpen(false)}
        onUnreadChange={setUnreadCount}
      />

      {/* Global Search */}
      <GlobalSearch
        open={searchOpen}
        onClose={() => setSearchOpen(false)}
      />
    </>
  );
}

```

---

### `frontend/src/components/NotificationCenter.jsx`

```jsx
import { useState, useEffect, useCallback, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Bell, X, ShieldAlert, Camera, Image, Server, Settings, Info, CheckCheck } from "lucide-react";
import { getNotifications, markNotificationRead, markAllNotificationsRead } from "../api/api";

const TYPE_ICONS = {
  detection:     <ShieldAlert className="w-3.5 h-3.5 text-red-400" />,
  camera_offline:<Camera className="w-3.5 h-3.5 text-yellow-400" />,
  snapshot:      <Image className="w-3.5 h-3.5 text-blue-400" />,
  backend:       <Server className="w-3.5 h-3.5 text-purple-400" />,
  settings:      <Settings className="w-3.5 h-3.5 text-green-400" />,
  info:          <Info className="w-3.5 h-3.5 text-zinc-400" />,
  warning:       <ShieldAlert className="w-3.5 h-3.5 text-orange-400" />,
};

const TYPE_DOT = {
  detection:     "bg-red-500",
  camera_offline:"bg-yellow-500",
  snapshot:      "bg-blue-500",
  backend:       "bg-purple-500",
  settings:      "bg-green-500",
  info:          "bg-zinc-500",
  warning:       "bg-orange-500",
};

function timeAgo(ts) {
  if (!ts) return "";
  const d = new Date(ts.includes("T") ? ts : ts.replace(" ", "T"));
  const diffSec = Math.floor((Date.now() - d.getTime()) / 1000);
  if (diffSec < 60) return "just now";
  if (diffSec < 3600) return `${Math.floor(diffSec / 60)}m ago`;
  if (diffSec < 86400) return `${Math.floor(diffSec / 3600)}h ago`;
  return `${Math.floor(diffSec / 86400)}d ago`;
}

export default function NotificationCenter({ open, onClose, onUnreadChange }) {
  const [notifications, setNotifications] = useState([]);
  const [unreadCount, setUnreadCount] = useState(0);
  const [loading, setLoading] = useState(false);
  const pollRef = useRef(null);

  const load = useCallback(async () => {
    try {
      const data = await getNotifications(50);
      setNotifications(data.notifications ?? []);
      const count = data.unread_count ?? 0;
      setUnreadCount(count);
      onUnreadChange?.(count);
    } catch {
      // silent
    }
  }, [onUnreadChange]);

  useEffect(() => {
    load();
    pollRef.current = setInterval(load, 5000);
    return () => clearInterval(pollRef.current);
  }, [load]);

  const handleMarkOne = async (id) => {
    await markNotificationRead(id);
    setNotifications((prev) =>
      prev.map((n) => (n.id === id ? { ...n, read: 1 } : n))
    );
    setUnreadCount((c) => Math.max(0, c - 1));
    onUnreadChange?.(Math.max(0, unreadCount - 1));
  };

  const handleMarkAll = async () => {
    await markAllNotificationsRead();
    setNotifications((prev) => prev.map((n) => ({ ...n, read: 1 })));
    setUnreadCount(0);
    onUnreadChange?.(0);
  };

  return (
    <AnimatePresence>
      {open && (
        <>
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-[90]"
            onClick={onClose}
          />
          <motion.div
            initial={{ opacity: 0, y: -8, scale: 0.96 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: -8, scale: 0.96 }}
            transition={{ duration: 0.18, ease: "easeOut" }}
            className="fixed top-16 right-4 w-80 z-[100] bg-card border border-border rounded-2xl shadow-2xl overflow-hidden"
          >
            {/* Header */}
            <div className="flex items-center justify-between px-4 py-3 border-b border-border bg-muted/20">
              <div className="flex items-center gap-2">
                <Bell className="w-4 h-4 text-primary" />
                <span className="text-sm font-bold font-mono uppercase tracking-wider text-foreground">
                  Notifications
                </span>
                {unreadCount > 0 && (
                  <span className="bg-primary text-primary-foreground text-[10px] font-bold font-mono px-1.5 py-0.5 rounded-full">
                    {unreadCount}
                  </span>
                )}
              </div>
              <div className="flex items-center gap-2">
                {unreadCount > 0 && (
                  <button
                    onClick={handleMarkAll}
                    title="Mark all read"
                    className="p-1.5 rounded-lg text-muted-foreground hover:text-foreground hover:bg-muted/40 transition-colors"
                  >
                    <CheckCheck className="w-4 h-4" />
                  </button>
                )}
                <button
                  onClick={onClose}
                  className="p-1.5 rounded-lg text-muted-foreground hover:text-foreground hover:bg-muted/40 transition-colors"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>
            </div>

            {/* List */}
            <div className="max-h-96 overflow-y-auto">
              {notifications.length === 0 && (
                <div className="py-10 text-center">
                  <Bell className="w-8 h-8 mx-auto text-muted-foreground opacity-20 mb-2" />
                  <p className="text-xs font-mono text-muted-foreground uppercase tracking-widest">
                    No notifications
                  </p>
                </div>
              )}

              {notifications.map((n) => (
                <div
                  key={n.id}
                  className={`flex items-start gap-3 px-4 py-3 border-b border-border/60 transition-colors ${
                    !n.read ? "bg-primary/5" : "hover:bg-muted/20"
                  }`}
                >
                  <div className="mt-0.5 shrink-0">
                    {TYPE_ICONS[n.type] ?? TYPE_ICONS.info}
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-start justify-between gap-2">
                      <span className={`text-sm font-medium truncate ${!n.read ? "text-foreground" : "text-muted-foreground"}`}>
                        {n.title}
                      </span>
                      {!n.read && (
                        <div className={`w-2 h-2 rounded-full shrink-0 mt-1 ${TYPE_DOT[n.type] ?? "bg-zinc-500"}`} />
                      )}
                    </div>
                    {n.message && (
                      <p className="text-xs text-muted-foreground mt-0.5 line-clamp-2">{n.message}</p>
                    )}
                    <div className="flex items-center justify-between mt-1">
                      <span className="text-[10px] font-mono text-muted-foreground/60">{timeAgo(n.timestamp)}</span>
                      {!n.read && (
                        <button
                          onClick={() => handleMarkOne(n.id)}
                          className="text-[10px] font-mono text-primary/70 hover:text-primary transition-colors"
                        >
                          Mark read
                        </button>
                      )}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}

```

---

### `frontend/src/components/Sidebar.jsx`

```jsx
import { Link, useLocation } from 'wouter';
import { motion } from 'framer-motion';
import {
  LayoutDashboard,
  Camera,
  BarChart3,
  Activity,
  Settings,
  LogOut,
  ChevronLeft,
  ChevronRight,
  ShieldAlert,
  Image,
} from 'lucide-react';

const NAV_ITEMS = [
  { name: 'Dashboard',    path: '/dashboard',  icon: LayoutDashboard },
  { name: 'Live Cameras', path: '/cameras',    icon: Camera },
  { name: 'Analytics',    path: '/analytics',  icon: BarChart3 },
  { name: 'Events',       path: '/events',     icon: Activity },
  { name: 'Snapshots',    path: '/snapshots',  icon: Image },
  { name: 'Settings',     path: '/settings',   icon: Settings },
];

export default function Sidebar({ collapsed, setCollapsed }) {
  const [location] = useLocation();

  return (
    <motion.aside
      initial={{ width: 240 }}
      animate={{ width: collapsed ? 64 : 240 }}
      transition={{ duration: 0.3, ease: 'easeInOut' }}
      className="fixed left-0 top-0 h-screen bg-sidebar border-r border-sidebar-border z-20 flex flex-col overflow-hidden"
    >
      {/* Logo */}
      <div className="h-16 flex items-center px-4 border-b border-sidebar-border shrink-0">
        <ShieldAlert className="w-7 h-7 text-primary shrink-0" />
        <motion.span
          animate={{ opacity: collapsed ? 0 : 1, width: collapsed ? 0 : 'auto' }}
          transition={{ duration: 0.2 }}
          className="font-bold text-base tracking-[0.2em] text-sidebar-foreground ml-3 whitespace-nowrap overflow-hidden"
        >
          KAVACH
        </motion.span>
      </div>

      {/* Nav */}
      <nav className="flex-1 overflow-y-auto py-4 flex flex-col gap-1 px-2">
        {NAV_ITEMS.map(({ name, path, icon: Icon }) => {
          const active = location === path;
          return (
            <Link key={path} href={path} className="block">
              <div
                className={`flex items-center px-3 py-2.5 rounded-md cursor-pointer transition-colors ${
                  active
                    ? 'bg-sidebar-accent border-l-[3px] border-primary text-primary'
                    : 'text-sidebar-foreground hover:bg-sidebar-accent/50 border-l-[3px] border-transparent'
                }`}
              >
                <Icon className={`w-5 h-5 shrink-0 ${active ? 'text-primary' : 'text-sidebar-foreground'}`} />
                <motion.span
                  animate={{ opacity: collapsed ? 0 : 1, width: collapsed ? 0 : 'auto' }}
                  transition={{ duration: 0.2 }}
                  className="ml-3 text-sm font-medium whitespace-nowrap overflow-hidden"
                >
                  {name}
                </motion.span>
              </div>
            </Link>
          );
        })}
      </nav>

      {/* Logout */}
      <div className="p-2 border-t border-sidebar-border shrink-0">
        <Link href="/" className="block">
          <div className="flex items-center px-3 py-2.5 rounded-md cursor-pointer text-sidebar-foreground hover:bg-sidebar-accent/50 transition-colors">
            <LogOut className="w-5 h-5 shrink-0" />
            <motion.span
              animate={{ opacity: collapsed ? 0 : 1, width: collapsed ? 0 : 'auto' }}
              transition={{ duration: 0.2 }}
              className="ml-3 text-sm font-medium whitespace-nowrap overflow-hidden"
            >
              Logout
            </motion.span>
          </div>
        </Link>
      </div>

      {/* Collapse toggle */}
      <button
        onClick={() => setCollapsed(!collapsed)}
        className="absolute -right-3 top-20 bg-sidebar border border-sidebar-border rounded-full p-1 text-sidebar-foreground hover:text-primary transition-colors z-30"
      >
        {collapsed ? <ChevronRight className="w-4 h-4" /> : <ChevronLeft className="w-4 h-4" />}
      </button>
    </motion.aside>
  );
}

```

---

### `frontend/src/components/StatCard.jsx`

```jsx
import { motion } from 'framer-motion';

export default function StatCard({ label, value, icon: Icon, color, delay = 0 }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay }}
      className="bg-card border border-border p-6 rounded-xl flex items-start justify-between"
    >
      <div>
        <div className="text-3xl font-bold font-mono text-foreground mb-1">{value}</div>
        <div className="text-xs text-muted-foreground uppercase tracking-widest">{label}</div>
      </div>
      {Icon && <Icon className={`w-6 h-6 opacity-80 ${color}`} />}
    </motion.div>
  );
}

```

---

### `frontend/src/components/SystemStatusPanel.jsx`

```jsx
import { useState, useEffect, useCallback, memo } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Cpu, HardDrive, MemoryStick, Activity, Database, Server, Zap, Wifi } from "lucide-react";
import { getSystemStatus } from "../api/api";

function ProgressBar({ value, color = "bg-primary" }) {
  const clamped = Math.min(100, Math.max(0, value ?? 0));
  return (
    <div className="w-full h-1.5 bg-muted rounded-full overflow-hidden">
      <motion.div
        className={`h-full rounded-full ${color}`}
        initial={{ width: 0 }}
        animate={{ width: `${clamped}%` }}
        transition={{ duration: 0.6, ease: "easeOut" }}
      />
    </div>
  );
}

function colorForPct(pct) {
  if (pct >= 90) return "bg-red-500";
  if (pct >= 70) return "bg-yellow-400";
  return "bg-green-500";
}

function StatusDot({ value }) {
  const ok = value === "Online" || value === "Connected" || (typeof value === "string" && value.startsWith("Loaded"));
  return (
    <span className={`inline-block w-2 h-2 rounded-full shrink-0 ${ok ? "bg-green-500" : "bg-red-500"}`} />
  );
}

function MetricRow({ icon: Icon, label, pct, value, color }) {
  return (
    <div className="space-y-1">
      <div className="flex items-center justify-between text-xs">
        <div className="flex items-center gap-1.5 text-muted-foreground">
          <Icon className="w-3.5 h-3.5" />
          <span className="font-mono uppercase tracking-wider">{label}</span>
        </div>
        <span className="font-mono text-foreground font-medium">{value}</span>
      </div>
      <ProgressBar value={pct} color={color || colorForPct(pct)} />
    </div>
  );
}

function StatusRow({ icon: Icon, label, value }) {
  return (
    <div className="flex items-center justify-between">
      <div className="flex items-center gap-1.5 text-xs text-muted-foreground font-mono uppercase tracking-wider">
        <Icon className="w-3.5 h-3.5" />
        {label}
      </div>
      <div className="flex items-center gap-1.5">
        <StatusDot value={value} />
        <span className="text-xs font-mono text-foreground truncate max-w-[120px]">{value}</span>
      </div>
    </div>
  );
}

export default memo(function SystemStatusPanel() {
  const [status, setStatus] = useState(null);

  const load = useCallback(async () => {
    try {
      const data = await getSystemStatus();
      setStatus(data);
    } catch {
      // silent
    }
  }, []);

  useEffect(() => {
    load();
    const id = setInterval(load, 2000);
    return () => clearInterval(id);
  }, [load]);

  if (!status) {
    return (
      <div className="bg-card border border-border rounded-xl p-4 space-y-3 animate-pulse">
        {Array.from({ length: 4 }).map((_, i) => (
          <div key={i} className="h-6 bg-muted rounded" />
        ))}
      </div>
    );
  }

  const uptimeMins = Math.floor((status.uptime_seconds ?? 0) / 60);
  const uptimeStr = uptimeMins < 60
    ? `${uptimeMins}m`
    : `${Math.floor(uptimeMins / 60)}h ${uptimeMins % 60}m`;

  return (
    <div className="bg-card border border-border rounded-xl p-4 space-y-4">
      <div className="flex items-center justify-between">
        <h3 className="text-[11px] font-mono uppercase tracking-widest text-muted-foreground">System Status</h3>
        <span className="text-[10px] font-mono text-muted-foreground">Up {uptimeStr}</span>
      </div>

      {/* Metrics */}
      <div className="space-y-3">
        <MetricRow
          icon={Cpu}
          label="CPU"
          pct={status.cpu_pct}
          value={`${status.cpu_pct}%`}
        />
        <MetricRow
          icon={MemoryStick}
          label="RAM"
          pct={status.ram_pct}
          value={`${status.ram_used_gb}/${status.ram_total_gb} GB`}
        />
        <MetricRow
          icon={HardDrive}
          label="Disk"
          pct={status.disk_pct}
          value={`${status.disk_used_gb}/${status.disk_total_gb} GB`}
        />
        {status.gpu_vram_total > 0 && (
          <>
            <MetricRow
              icon={Zap}
              label="VRAM"
              pct={status.gpu_pct}
              value={`${status.gpu_vram_used}/${status.gpu_vram_total} MB`}
              color="bg-purple-500"
            />
            <MetricRow
              icon={Activity}
              label="GPU"
              pct={status.gpu_util_pct ?? 0}
              value={`${status.gpu_util_pct ?? 0}%`}
              color="bg-violet-400"
            />
          </>
        )}
      </div>

      {/* Divider */}
      <div className="border-t border-border" />

      {/* Service statuses */}
      <div className="space-y-2.5">
        <StatusRow icon={Zap}     label="AI Model"  value={status.ai_model} />
        <StatusRow icon={Database} label="Database" value={status.database} />
        <StatusRow icon={Server}  label="Backend"   value={status.backend} />
        <StatusRow icon={Wifi}    label="API"       value={status.api} />
      </div>

      {status.gpu_name && status.gpu_name !== "CPU (no GPU)" && (
        <div className="text-[10px] font-mono text-muted-foreground truncate border-t border-border pt-2">
          GPU: {status.gpu_name}
        </div>
      )}
    </div>
  );
});

```

---

### `frontend/src/components/ThreatBadge.jsx`

```jsx
const BADGE_CLASSES = {
  critical: 'bg-red-950/60 text-red-400 border-red-500/50',
  high:     'bg-orange-950/60 text-orange-400 border-orange-500/50',
  medium:   'bg-yellow-950/60 text-yellow-400 border-yellow-500/50',
  safe:     'bg-green-950/60 text-green-400 border-green-500/50',
  low:      'bg-green-950/60 text-green-400 border-green-500/50',
};

export default function ThreatBadge({ level, className = '' }) {
  const cls = BADGE_CLASSES[level] ?? 'bg-zinc-900 text-zinc-400 border-zinc-600';
  return (
    <span
      className={`inline-block text-[10px] px-2 py-0.5 rounded border font-mono font-bold uppercase tracking-wider ${cls} ${className}`}
    >
      {level}
    </span>
  );
}

```

---

### `frontend/src/components/ToastProvider.jsx`

```jsx
import { createContext, useContext, useState, useCallback, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { X, ShieldAlert, Camera, Image, Server, Settings, Info } from "lucide-react";

const ToastContext = createContext(null);

const ICONS = {
  detection:     <ShieldAlert className="w-4 h-4 text-red-400" />,
  camera_offline:<Camera className="w-4 h-4 text-yellow-400" />,
  snapshot:      <Image className="w-4 h-4 text-blue-400" />,
  backend:       <Server className="w-4 h-4 text-purple-400" />,
  settings:      <Settings className="w-4 h-4 text-green-400" />,
  info:          <Info className="w-4 h-4 text-zinc-400" />,
  success:       <Info className="w-4 h-4 text-green-400" />,
  error:         <ShieldAlert className="w-4 h-4 text-red-400" />,
};

const BORDER_COLOR = {
  detection:     "border-red-500/40",
  camera_offline:"border-yellow-500/40",
  snapshot:      "border-blue-500/40",
  backend:       "border-purple-500/40",
  settings:      "border-green-500/40",
  success:       "border-green-500/40",
  error:         "border-red-500/40",
  info:          "border-zinc-500/40",
};

export function ToastProvider({ children }) {
  const [toasts, setToasts] = useState([]);
  const counterRef = useRef(0);

  const addToast = useCallback(({ title, message = "", type = "info", duration = 4000 }) => {
    const id = ++counterRef.current;
    setToasts((prev) => [...prev.slice(-4), { id, title, message, type }]);
    if (duration > 0) {
      setTimeout(() => removeToast(id), duration);
    }
  }, []);

  const removeToast = useCallback((id) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  return (
    <ToastContext.Provider value={addToast}>
      {children}
      <div className="fixed bottom-6 right-6 z-[200] flex flex-col gap-3 pointer-events-none">
        <AnimatePresence mode="sync">
          {toasts.map((toast) => (
            <motion.div
              key={toast.id}
              initial={{ opacity: 0, x: 80, scale: 0.95 }}
              animate={{ opacity: 1, x: 0, scale: 1 }}
              exit={{ opacity: 0, x: 80, scale: 0.9 }}
              transition={{ duration: 0.25, ease: "easeOut" }}
              className={`pointer-events-auto w-80 bg-card border ${BORDER_COLOR[toast.type] ?? BORDER_COLOR.info} rounded-xl shadow-2xl p-4 flex items-start gap-3`}
            >
              <div className="mt-0.5 shrink-0">
                {ICONS[toast.type] ?? ICONS.info}
              </div>
              <div className="flex-1 min-w-0">
                <div className="font-semibold text-sm text-foreground truncate">{toast.title}</div>
                {toast.message && (
                  <div className="text-xs text-muted-foreground mt-0.5 line-clamp-2">{toast.message}</div>
                )}
              </div>
              <button
                onClick={() => removeToast(toast.id)}
                className="shrink-0 p-0.5 text-muted-foreground hover:text-foreground transition-colors"
              >
                <X className="w-3.5 h-3.5" />
              </button>
            </motion.div>
          ))}
        </AnimatePresence>
      </div>
    </ToastContext.Provider>
  );
}

/** Hook: const toast = useToast(); toast({ title, message, type }) */
export function useToast() {
  return useContext(ToastContext);
}

```

---

### `frontend/src/components/ui/accordion.tsx`

```tsx
import * as React from 'react';
import * as AccordionPrimitive from '@radix-ui/react-accordion';
import { cn } from '@/lib/utils';
import { ChevronDown } from 'lucide-react';

const Accordion = AccordionPrimitive.Root;

const AccordionItem = React.forwardRef<
  React.ElementRef<typeof AccordionPrimitive.Item>,
  React.ComponentPropsWithoutRef<typeof AccordionPrimitive.Item>
>(({ className, ...props }, ref) => (
  <AccordionPrimitive.Item
    ref={ref}
    className={cn('border-b', className)}
    {...props}
  />
));
AccordionItem.displayName = 'AccordionItem';

const AccordionTrigger = React.forwardRef<
  React.ElementRef<typeof AccordionPrimitive.Trigger>,
  React.ComponentPropsWithoutRef<typeof AccordionPrimitive.Trigger>
>(({ className, children, ...props }, ref) => (
  <AccordionPrimitive.Header className="flex">
    <AccordionPrimitive.Trigger
      ref={ref}
      className={cn(
        'flex flex-1 items-center justify-between py-4 text-sm font-medium transition-all hover:underline text-left [&[data-state=open]>svg]:rotate-180',
        className,
      )}
      {...props}
    >
      {children}
      <ChevronDown className="h-4 w-4 shrink-0 text-muted-foreground transition-transform duration-200" />
    </AccordionPrimitive.Trigger>
  </AccordionPrimitive.Header>
));
AccordionTrigger.displayName = AccordionPrimitive.Trigger.displayName;

const AccordionContent = React.forwardRef<
  React.ElementRef<typeof AccordionPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof AccordionPrimitive.Content>
>(({ className, children, ...props }, ref) => (
  <AccordionPrimitive.Content
    ref={ref}
    className="overflow-hidden text-sm data-[state=closed]:animate-accordion-up data-[state=open]:animate-accordion-down"
    {...props}
  >
    <div className={cn('pb-4 pt-0', className)}>{children}</div>
  </AccordionPrimitive.Content>
));
AccordionContent.displayName = AccordionPrimitive.Content.displayName;

export { Accordion, AccordionItem, AccordionTrigger, AccordionContent };

```

---

### `frontend/src/components/ui/alert-dialog.tsx`

```tsx
import * as React from 'react';
import * as AlertDialogPrimitive from '@radix-ui/react-alert-dialog';
import { buttonVariants } from '@/components/ui/button';
import { cn } from '@/lib/utils';

const AlertDialog = AlertDialogPrimitive.Root;

const AlertDialogTrigger = AlertDialogPrimitive.Trigger;

const AlertDialogPortal = AlertDialogPrimitive.Portal;

const AlertDialogOverlay = React.forwardRef<
  React.ElementRef<typeof AlertDialogPrimitive.Overlay>,
  React.ComponentPropsWithoutRef<typeof AlertDialogPrimitive.Overlay>
>(({ className, ...props }, ref) => (
  <AlertDialogPrimitive.Overlay
    className={cn(
      'fixed inset-0 z-50 bg-black/80 data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
      className,
    )}
    {...props}
    ref={ref}
  />
));
AlertDialogOverlay.displayName = AlertDialogPrimitive.Overlay.displayName;

const AlertDialogContent = React.forwardRef<
  React.ElementRef<typeof AlertDialogPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof AlertDialogPrimitive.Content>
>(({ className, ...props }, ref) => (
  <AlertDialogPortal>
    <AlertDialogOverlay />
    <AlertDialogPrimitive.Content
      ref={ref}
      className={cn(
        'fixed left-[50%] top-[50%] z-50 grid w-full max-w-lg translate-x-[-50%] translate-y-[-50%] gap-4 border bg-background p-6 shadow-lg duration-200 data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[state=closed]:slide-out-to-left-1/2 data-[state=closed]:slide-out-to-top-[48%] data-[state=open]:slide-in-from-left-1/2 data-[state=open]:slide-in-from-top-[48%] sm:rounded-lg',
        className,
      )}
      {...props}
    />
  </AlertDialogPortal>
));
AlertDialogContent.displayName = AlertDialogPrimitive.Content.displayName;

const AlertDialogHeader = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
    className={cn(
      'flex flex-col space-y-2 text-center sm:text-left',
      className,
    )}
    {...props}
  />
);
AlertDialogHeader.displayName = 'AlertDialogHeader';

const AlertDialogFooter = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
    className={cn(
      'flex flex-col-reverse sm:flex-row sm:justify-end sm:space-x-2',
      className,
    )}
    {...props}
  />
);
AlertDialogFooter.displayName = 'AlertDialogFooter';

const AlertDialogTitle = React.forwardRef<
  React.ElementRef<typeof AlertDialogPrimitive.Title>,
  React.ComponentPropsWithoutRef<typeof AlertDialogPrimitive.Title>
>(({ className, ...props }, ref) => (
  <AlertDialogPrimitive.Title
    ref={ref}
    className={cn('text-lg font-semibold', className)}
    {...props}
  />
));
AlertDialogTitle.displayName = AlertDialogPrimitive.Title.displayName;

const AlertDialogDescription = React.forwardRef<
  React.ElementRef<typeof AlertDialogPrimitive.Description>,
  React.ComponentPropsWithoutRef<typeof AlertDialogPrimitive.Description>
>(({ className, ...props }, ref) => (
  <AlertDialogPrimitive.Description
    ref={ref}
    className={cn('text-sm text-muted-foreground', className)}
    {...props}
  />
));
AlertDialogDescription.displayName =
  AlertDialogPrimitive.Description.displayName;

const AlertDialogAction = React.forwardRef<
  React.ElementRef<typeof AlertDialogPrimitive.Action>,
  React.ComponentPropsWithoutRef<typeof AlertDialogPrimitive.Action>
>(({ className, ...props }, ref) => (
  <AlertDialogPrimitive.Action
    ref={ref}
    className={cn(buttonVariants(), className)}
    {...props}
  />
));
AlertDialogAction.displayName = AlertDialogPrimitive.Action.displayName;

const AlertDialogCancel = React.forwardRef<
  React.ElementRef<typeof AlertDialogPrimitive.Cancel>,
  React.ComponentPropsWithoutRef<typeof AlertDialogPrimitive.Cancel>
>(({ className, ...props }, ref) => (
  <AlertDialogPrimitive.Cancel
    ref={ref}
    className={cn(
      buttonVariants({ variant: 'outline' }),
      'mt-2 sm:mt-0',
      className,
    )}
    {...props}
  />
));
AlertDialogCancel.displayName = AlertDialogPrimitive.Cancel.displayName;

export {
  AlertDialog,
  AlertDialogPortal,
  AlertDialogOverlay,
  AlertDialogTrigger,
  AlertDialogContent,
  AlertDialogHeader,
  AlertDialogFooter,
  AlertDialogTitle,
  AlertDialogDescription,
  AlertDialogAction,
  AlertDialogCancel,
};

```

---

### `frontend/src/components/ui/alert.tsx`

```tsx
import * as React from 'react';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

const alertVariants = cva(
  'relative w-full rounded-lg border px-4 py-3 text-sm [&>svg+div]:translate-y-[-3px] [&>svg]:absolute [&>svg]:left-4 [&>svg]:top-4 [&>svg]:text-foreground [&>svg~*]:pl-7',
  {
    variants: {
      variant: {
        default: 'bg-background text-foreground',
        destructive:
          'border-destructive/50 text-destructive dark:border-destructive [&>svg]:text-destructive',
      },
    },
    defaultVariants: {
      variant: 'default',
    },
  },
);

const Alert = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement> & VariantProps<typeof alertVariants>
>(({ className, variant, ...props }, ref) => (
  <div
    ref={ref}
    role="alert"
    className={cn(alertVariants({ variant }), className)}
    {...props}
  />
));
Alert.displayName = 'Alert';

const AlertTitle = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLHeadingElement>
>(({ className, ...props }, ref) => (
  <h5
    ref={ref}
    className={cn('mb-1 font-medium leading-none tracking-tight', className)}
    {...props}
  />
));
AlertTitle.displayName = 'AlertTitle';

const AlertDescription = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLParagraphElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('text-sm [&_p]:leading-relaxed', className)}
    {...props}
  />
));
AlertDescription.displayName = 'AlertDescription';

export { Alert, AlertTitle, AlertDescription };

```

---

### `frontend/src/components/ui/aspect-ratio.tsx`

```tsx
import * as AspectRatioPrimitive from '@radix-ui/react-aspect-ratio';

const AspectRatio = AspectRatioPrimitive.Root;

export { AspectRatio };

```

---

### `frontend/src/components/ui/avatar.tsx`

```tsx
'use client';

import * as React from 'react';
import * as AvatarPrimitive from '@radix-ui/react-avatar';
import { cn } from '@/lib/utils';

const Avatar = React.forwardRef<
  React.ElementRef<typeof AvatarPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof AvatarPrimitive.Root>
>(({ className, ...props }, ref) => (
  <AvatarPrimitive.Root
    ref={ref}
    className={cn(
      'relative flex h-10 w-10 shrink-0 overflow-hidden rounded-full',
      className,
    )}
    {...props}
  />
));
Avatar.displayName = AvatarPrimitive.Root.displayName;

const AvatarImage = React.forwardRef<
  React.ElementRef<typeof AvatarPrimitive.Image>,
  React.ComponentPropsWithoutRef<typeof AvatarPrimitive.Image>
>(({ className, ...props }, ref) => (
  <AvatarPrimitive.Image
    ref={ref}
    className={cn('aspect-square h-full w-full', className)}
    {...props}
  />
));
AvatarImage.displayName = AvatarPrimitive.Image.displayName;

const AvatarFallback = React.forwardRef<
  React.ElementRef<typeof AvatarPrimitive.Fallback>,
  React.ComponentPropsWithoutRef<typeof AvatarPrimitive.Fallback>
>(({ className, ...props }, ref) => (
  <AvatarPrimitive.Fallback
    ref={ref}
    className={cn(
      'flex h-full w-full items-center justify-center rounded-full bg-muted',
      className,
    )}
    {...props}
  />
));
AvatarFallback.displayName = AvatarPrimitive.Fallback.displayName;

export { Avatar, AvatarImage, AvatarFallback };

```

---

### `frontend/src/components/ui/badge.tsx`

```tsx
import * as React from 'react';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

const badgeVariants = cva(
  // @replit
  // Whitespace-nowrap: Badges should never wrap.
  'whitespace-nowrap inline-flex items-center rounded-md border px-2.5 py-0.5 text-xs font-semibold transition-colors focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2' +
    ' hover-elevate ',
  {
    variants: {
      variant: {
        default:
          // @replit shadow-xs instead of shadow, no hover because we use hover-elevate
          'border-transparent bg-primary text-primary-foreground shadow-xs',
        secondary:
          // @replit no hover because we use hover-elevate
          'border-transparent bg-secondary text-secondary-foreground',
        destructive:
          // @replit shadow-xs instead of shadow, no hover because we use hover-elevate
          'border-transparent bg-destructive text-destructive-foreground shadow-xs',
        // @replit shadow-xs" - use badge outline variable
        outline: 'text-foreground border [border-color:var(--badge-outline)]',
      },
    },
    defaultVariants: {
      variant: 'default',
    },
  },
);

export interface BadgeProps
  extends React.HTMLAttributes<HTMLDivElement>,
    VariantProps<typeof badgeVariants> {}

function Badge({ className, variant, ...props }: BadgeProps) {
  return (
    <div className={cn(badgeVariants({ variant }), className)} {...props} />
  );
}

export { Badge, badgeVariants };

```

---

### `frontend/src/components/ui/breadcrumb.tsx`

```tsx
import * as React from 'react';
import { Slot } from '@radix-ui/react-slot';
import { cn } from '@/lib/utils';
import { ChevronRight, MoreHorizontal } from 'lucide-react';

const Breadcrumb = React.forwardRef<
  HTMLElement,
  React.ComponentPropsWithoutRef<'nav'> & {
    separator?: React.ReactNode;
  }
>(({ ...props }, ref) => <nav ref={ref} aria-label="breadcrumb" {...props} />);
Breadcrumb.displayName = 'Breadcrumb';

const BreadcrumbList = React.forwardRef<
  HTMLOListElement,
  React.ComponentPropsWithoutRef<'ol'>
>(({ className, ...props }, ref) => (
  <ol
    ref={ref}
    className={cn(
      'flex flex-wrap items-center gap-1.5 break-words text-sm text-muted-foreground sm:gap-2.5',
      className,
    )}
    {...props}
  />
));
BreadcrumbList.displayName = 'BreadcrumbList';

const BreadcrumbItem = React.forwardRef<
  HTMLLIElement,
  React.ComponentPropsWithoutRef<'li'>
>(({ className, ...props }, ref) => (
  <li
    ref={ref}
    className={cn('inline-flex items-center gap-1.5', className)}
    {...props}
  />
));
BreadcrumbItem.displayName = 'BreadcrumbItem';

const BreadcrumbLink = React.forwardRef<
  HTMLAnchorElement,
  React.ComponentPropsWithoutRef<'a'> & {
    asChild?: boolean;
  }
>(({ asChild, className, ...props }, ref) => {
  const Comp = asChild ? Slot : 'a';

  return (
    <Comp
      ref={ref}
      className={cn('transition-colors hover:text-foreground', className)}
      {...props}
    />
  );
});
BreadcrumbLink.displayName = 'BreadcrumbLink';

const BreadcrumbPage = React.forwardRef<
  HTMLSpanElement,
  React.ComponentPropsWithoutRef<'span'>
>(({ className, ...props }, ref) => (
  <span
    ref={ref}
    role="link"
    aria-disabled="true"
    aria-current="page"
    className={cn('font-normal text-foreground', className)}
    {...props}
  />
));
BreadcrumbPage.displayName = 'BreadcrumbPage';

const BreadcrumbSeparator = ({
  children,
  className,
  ...props
}: React.ComponentProps<'li'>) => (
  <li
    role="presentation"
    aria-hidden="true"
    className={cn('[&>svg]:w-3.5 [&>svg]:h-3.5', className)}
    {...props}
  >
    {children ?? <ChevronRight />}
  </li>
);
BreadcrumbSeparator.displayName = 'BreadcrumbSeparator';

const BreadcrumbEllipsis = ({
  className,
  ...props
}: React.ComponentProps<'span'>) => (
  <span
    role="presentation"
    aria-hidden="true"
    className={cn('flex h-9 w-9 items-center justify-center', className)}
    {...props}
  >
    <MoreHorizontal className="h-4 w-4" />
    <span className="sr-only">More</span>
  </span>
);
BreadcrumbEllipsis.displayName = 'BreadcrumbElipssis';

export {
  Breadcrumb,
  BreadcrumbList,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbPage,
  BreadcrumbSeparator,
  BreadcrumbEllipsis,
};

```

---

### `frontend/src/components/ui/button-group.tsx`

```tsx
import { Slot } from '@radix-ui/react-slot';
import { Separator } from '@/components/ui/separator';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

const buttonGroupVariants = cva(
  "flex w-fit items-stretch has-[>[data-slot=button-group]]:gap-2 [&>*]:focus-visible:relative [&>*]:focus-visible:z-10 has-[select[aria-hidden=true]:last-child]:[&>[data-slot=select-trigger]:last-of-type]:rounded-r-md [&>[data-slot=select-trigger]:not([class*='w-'])]:w-fit [&>input]:flex-1",
  {
    variants: {
      orientation: {
        horizontal:
          '[&>*:not(:first-child)]:rounded-l-none [&>*:not(:first-child)]:border-l-0 [&>*:not(:last-child)]:rounded-r-none',
        vertical:
          'flex-col [&>*:not(:first-child)]:rounded-t-none [&>*:not(:first-child)]:border-t-0 [&>*:not(:last-child)]:rounded-b-none',
      },
    },
    defaultVariants: {
      orientation: 'horizontal',
    },
  },
);

function ButtonGroup({
  className,
  orientation,
  ...props
}: React.ComponentProps<'div'> & VariantProps<typeof buttonGroupVariants>) {
  return (
    <div
      role="group"
      data-slot="button-group"
      data-orientation={orientation}
      className={cn(buttonGroupVariants({ orientation }), className)}
      {...props}
    />
  );
}

function ButtonGroupText({
  className,
  asChild = false,
  ...props
}: React.ComponentProps<'div'> & {
  asChild?: boolean;
}) {
  const Comp = asChild ? Slot : 'div';

  return (
    <Comp
      className={cn(
        "bg-muted shadow-xs flex items-center gap-2 rounded-md border px-4 text-sm font-medium [&_svg:not([class*='size-'])]:size-4 [&_svg]:pointer-events-none",
        className,
      )}
      {...props}
    />
  );
}

function ButtonGroupSeparator({
  className,
  orientation = 'vertical',
  ...props
}: React.ComponentProps<typeof Separator>) {
  return (
    <Separator
      data-slot="button-group-separator"
      orientation={orientation}
      className={cn(
        'bg-input relative !m-0 self-stretch data-[orientation=vertical]:h-auto',
        className,
      )}
      {...props}
    />
  );
}

export {
  ButtonGroup,
  ButtonGroupSeparator,
  ButtonGroupText,
  buttonGroupVariants,
};

```

---

### `frontend/src/components/ui/button.tsx`

```tsx
import * as React from 'react';
import { Slot } from '@radix-ui/react-slot';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

const buttonVariants = cva(
  'inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0' +
    ' hover-elevate active-elevate-2',
  {
    variants: {
      variant: {
        default:
          // @replit: no hover, and add primary border
          'bg-primary text-primary-foreground border border-primary-border',
        destructive:
          'bg-destructive text-destructive-foreground shadow-sm border-destructive-border',
        outline:
          // @replit Shows the background color of whatever card / sidebar / accent background it is inside of.
          // Inherits the current text color. Uses shadow-xs. no shadow on active
          // No hover state
          ' border [border-color:var(--button-outline)] shadow-xs active:shadow-none ',
        secondary:
          // @replit border, no hover, no shadow, secondary border.
          'border bg-secondary text-secondary-foreground border border-secondary-border ',
        // @replit no hover, transparent border
        ghost: 'border border-transparent',
        link: 'text-primary underline-offset-4 hover:underline',
      },
      size: {
        // @replit changed sizes
        default: 'min-h-9 px-4 py-2',
        sm: 'min-h-8 rounded-md px-3 text-xs',
        lg: 'min-h-10 rounded-md px-8',
        icon: 'h-9 w-9',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  },
);

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {
  asChild?: boolean;
}

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant, size, asChild = false, ...props }, ref) => {
    const Comp = asChild ? Slot : 'button';
    return (
      <Comp
        className={cn(buttonVariants({ variant, size, className }))}
        ref={ref}
        {...props}
      />
    );
  },
);
Button.displayName = 'Button';

export { Button, buttonVariants };

```

---

### `frontend/src/components/ui/calendar.tsx`

```tsx
'use client';

import * as React from 'react';
import { DayButton, DayPicker, getDefaultClassNames } from 'react-day-picker';
import { Button, buttonVariants } from '@/components/ui/button';
import { cn } from '@/lib/utils';
import {
  ChevronDownIcon,
  ChevronLeftIcon,
  ChevronRightIcon,
} from 'lucide-react';

function Calendar({
  className,
  classNames,
  showOutsideDays = true,
  captionLayout = 'label',
  buttonVariant = 'ghost',
  formatters,
  components,
  ...props
}: React.ComponentProps<typeof DayPicker> & {
  buttonVariant?: React.ComponentProps<typeof Button>['variant'];
}) {
  const defaultClassNames = getDefaultClassNames();

  return (
    <DayPicker
      showOutsideDays={showOutsideDays}
      className={cn(
        'bg-background group/calendar p-3 [--cell-size:2rem] [[data-slot=card-content]_&]:bg-transparent [[data-slot=popover-content]_&]:bg-transparent',
        String.raw`rtl:**:[.rdp-button\_next>svg]:rotate-180`,
        String.raw`rtl:**:[.rdp-button\_previous>svg]:rotate-180`,
        className,
      )}
      captionLayout={captionLayout}
      formatters={{
        formatMonthDropdown: (date) =>
          date.toLocaleString('default', { month: 'short' }),
        ...formatters,
      }}
      classNames={{
        root: cn('w-fit', defaultClassNames.root),
        months: cn(
          'relative flex flex-col gap-4 md:flex-row',
          defaultClassNames.months,
        ),
        month: cn('flex w-full flex-col gap-4', defaultClassNames.month),
        nav: cn(
          'absolute inset-x-0 top-0 flex w-full items-center justify-between gap-1',
          defaultClassNames.nav,
        ),
        button_previous: cn(
          buttonVariants({ variant: buttonVariant }),
          'h-[--cell-size] w-[--cell-size] select-none p-0 aria-disabled:opacity-50',
          defaultClassNames.button_previous,
        ),
        button_next: cn(
          buttonVariants({ variant: buttonVariant }),
          'h-[--cell-size] w-[--cell-size] select-none p-0 aria-disabled:opacity-50',
          defaultClassNames.button_next,
        ),
        month_caption: cn(
          'flex h-[--cell-size] w-full items-center justify-center px-[--cell-size]',
          defaultClassNames.month_caption,
        ),
        dropdowns: cn(
          'flex h-[--cell-size] w-full items-center justify-center gap-1.5 text-sm font-medium',
          defaultClassNames.dropdowns,
        ),
        dropdown_root: cn(
          'has-focus:border-ring border-input shadow-xs has-focus:ring-ring/50 has-focus:ring-[3px] relative rounded-md border',
          defaultClassNames.dropdown_root,
        ),
        dropdown: cn(
          'bg-popover absolute inset-0 opacity-0',
          defaultClassNames.dropdown,
        ),
        caption_label: cn(
          'select-none font-medium',
          captionLayout === 'label'
            ? 'text-sm'
            : '[&>svg]:text-muted-foreground flex h-8 items-center gap-1 rounded-md pl-2 pr-1 text-sm [&>svg]:size-3.5',
          defaultClassNames.caption_label,
        ),
        table: 'w-full border-collapse',
        weekdays: cn('flex', defaultClassNames.weekdays),
        weekday: cn(
          'text-muted-foreground flex-1 select-none rounded-md text-[0.8rem] font-normal',
          defaultClassNames.weekday,
        ),
        week: cn('mt-2 flex w-full', defaultClassNames.week),
        week_number_header: cn(
          'w-[--cell-size] select-none',
          defaultClassNames.week_number_header,
        ),
        week_number: cn(
          'text-muted-foreground select-none text-[0.8rem]',
          defaultClassNames.week_number,
        ),
        day: cn(
          'group/day relative aspect-square h-full w-full select-none p-0 text-center [&:first-child[data-selected=true]_button]:rounded-l-md [&:last-child[data-selected=true]_button]:rounded-r-md',
          defaultClassNames.day,
        ),
        range_start: cn(
          'bg-accent rounded-l-md',
          defaultClassNames.range_start,
        ),
        range_middle: cn('rounded-none', defaultClassNames.range_middle),
        range_end: cn('bg-accent rounded-r-md', defaultClassNames.range_end),
        today: cn(
          'bg-accent text-accent-foreground rounded-md data-[selected=true]:rounded-none',
          defaultClassNames.today,
        ),
        outside: cn(
          'text-muted-foreground aria-selected:text-muted-foreground',
          defaultClassNames.outside,
        ),
        disabled: cn(
          'text-muted-foreground opacity-50',
          defaultClassNames.disabled,
        ),
        hidden: cn('invisible', defaultClassNames.hidden),
        ...classNames,
      }}
      components={{
        Root: ({ className, rootRef, ...props }) => {
          return (
            <div
              data-slot="calendar"
              ref={rootRef}
              className={cn(className)}
              {...props}
            />
          );
        },
        Chevron: ({ className, orientation, ...props }) => {
          if (orientation === 'left') {
            return (
              <ChevronLeftIcon className={cn('size-4', className)} {...props} />
            );
          }

          if (orientation === 'right') {
            return (
              <ChevronRightIcon
                className={cn('size-4', className)}
                {...props}
              />
            );
          }

          return (
            <ChevronDownIcon className={cn('size-4', className)} {...props} />
          );
        },
        DayButton: CalendarDayButton,
        WeekNumber: ({ children, ...props }) => {
          return (
            <td {...props}>
              <div className="flex size-[--cell-size] items-center justify-center text-center">
                {children}
              </div>
            </td>
          );
        },
        ...components,
      }}
      {...props}
    />
  );
}

function CalendarDayButton({
  className,
  day,
  modifiers,
  ...props
}: React.ComponentProps<typeof DayButton>) {
  const defaultClassNames = getDefaultClassNames();

  const ref = React.useRef<HTMLButtonElement>(null);
  React.useEffect(() => {
    if (modifiers.focused) ref.current?.focus();
  }, [modifiers.focused]);

  return (
    <Button
      ref={ref}
      variant="ghost"
      size="icon"
      data-day={day.date.toLocaleDateString()}
      data-selected-single={
        modifiers.selected &&
        !modifiers.range_start &&
        !modifiers.range_end &&
        !modifiers.range_middle
      }
      data-range-start={modifiers.range_start}
      data-range-end={modifiers.range_end}
      data-range-middle={modifiers.range_middle}
      className={cn(
        'data-[selected-single=true]:bg-primary data-[selected-single=true]:text-primary-foreground data-[range-middle=true]:bg-accent data-[range-middle=true]:text-accent-foreground data-[range-start=true]:bg-primary data-[range-start=true]:text-primary-foreground data-[range-end=true]:bg-primary data-[range-end=true]:text-primary-foreground group-data-[focused=true]/day:border-ring group-data-[focused=true]/day:ring-ring/50 flex aspect-square h-auto w-full min-w-[--cell-size] flex-col gap-1 font-normal leading-none data-[range-end=true]:rounded-md data-[range-middle=true]:rounded-none data-[range-start=true]:rounded-md group-data-[focused=true]/day:relative group-data-[focused=true]/day:z-10 group-data-[focused=true]/day:ring-[3px] [&>span]:text-xs [&>span]:opacity-70',
        defaultClassNames.day,
        className,
      )}
      {...props}
    />
  );
}

export { Calendar, CalendarDayButton };

```

---

### `frontend/src/components/ui/card.tsx`

```tsx
import * as React from 'react';
import { cn } from '@/lib/utils';

const Card = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn(
      'rounded-xl border bg-card text-card-foreground shadow',
      className,
    )}
    {...props}
  />
));
Card.displayName = 'Card';

const CardHeader = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('flex flex-col space-y-1.5 p-6', className)}
    {...props}
  />
));
CardHeader.displayName = 'CardHeader';

const CardTitle = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('font-semibold leading-none tracking-tight', className)}
    {...props}
  />
));
CardTitle.displayName = 'CardTitle';

const CardDescription = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('text-sm text-muted-foreground', className)}
    {...props}
  />
));
CardDescription.displayName = 'CardDescription';

const CardContent = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div ref={ref} className={cn('p-6 pt-0', className)} {...props} />
));
CardContent.displayName = 'CardContent';

const CardFooter = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('flex items-center p-6 pt-0', className)}
    {...props}
  />
));
CardFooter.displayName = 'CardFooter';

export {
  Card,
  CardHeader,
  CardFooter,
  CardTitle,
  CardDescription,
  CardContent,
};

```

---

### `frontend/src/components/ui/carousel.tsx`

```tsx
import * as React from 'react';
import { Button } from '@/components/ui/button';
import { cn } from '@/lib/utils';
import useEmblaCarousel, {
  type UseEmblaCarouselType,
} from 'embla-carousel-react';
import { ArrowLeft, ArrowRight } from 'lucide-react';

type CarouselApi = UseEmblaCarouselType[1];
type UseCarouselParameters = Parameters<typeof useEmblaCarousel>;
type CarouselOptions = UseCarouselParameters[0];
type CarouselPlugin = UseCarouselParameters[1];

type CarouselProps = {
  opts?: CarouselOptions;
  plugins?: CarouselPlugin;
  orientation?: 'horizontal' | 'vertical';
  setApi?: (api: CarouselApi) => void;
};

type CarouselContextProps = {
  carouselRef: ReturnType<typeof useEmblaCarousel>[0];
  api: ReturnType<typeof useEmblaCarousel>[1];
  scrollPrev: () => void;
  scrollNext: () => void;
  canScrollPrev: boolean;
  canScrollNext: boolean;
} & CarouselProps;

const CarouselContext = React.createContext<CarouselContextProps | null>(null);

function useCarousel() {
  const context = React.useContext(CarouselContext);

  if (!context) {
    throw new Error('useCarousel must be used within a <Carousel />');
  }

  return context;
}

const Carousel = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement> & CarouselProps
>(
  (
    {
      orientation = 'horizontal',
      opts,
      setApi,
      plugins,
      className,
      children,
      ...props
    },
    ref,
  ) => {
    const [carouselRef, api] = useEmblaCarousel(
      {
        ...opts,
        axis: orientation === 'horizontal' ? 'x' : 'y',
      },
      plugins,
    );
    const [canScrollPrev, setCanScrollPrev] = React.useState(false);
    const [canScrollNext, setCanScrollNext] = React.useState(false);

    const onSelect = React.useCallback((api: CarouselApi) => {
      if (!api) {
        return;
      }

      setCanScrollPrev(api.canScrollPrev());
      setCanScrollNext(api.canScrollNext());
    }, []);

    const scrollPrev = React.useCallback(() => {
      api?.scrollPrev();
    }, [api]);

    const scrollNext = React.useCallback(() => {
      api?.scrollNext();
    }, [api]);

    const handleKeyDown = React.useCallback(
      (event: React.KeyboardEvent<HTMLDivElement>) => {
        if (event.key === 'ArrowLeft') {
          event.preventDefault();
          scrollPrev();
        } else if (event.key === 'ArrowRight') {
          event.preventDefault();
          scrollNext();
        }
      },
      [scrollPrev, scrollNext],
    );

    React.useEffect(() => {
      if (!api || !setApi) {
        return;
      }

      setApi(api);
    }, [api, setApi]);

    React.useEffect(() => {
      if (!api) {
        return;
      }

      onSelect(api);
      api.on('reInit', onSelect);
      api.on('select', onSelect);

      return () => {
        api?.off('select', onSelect);
      };
    }, [api, onSelect]);

    return (
      <CarouselContext.Provider
        value={{
          carouselRef,
          api: api,
          opts,
          orientation:
            orientation || (opts?.axis === 'y' ? 'vertical' : 'horizontal'),
          scrollPrev,
          scrollNext,
          canScrollPrev,
          canScrollNext,
        }}
      >
        <div
          ref={ref}
          onKeyDownCapture={handleKeyDown}
          className={cn('relative', className)}
          role="region"
          aria-roledescription="carousel"
          {...props}
        >
          {children}
        </div>
      </CarouselContext.Provider>
    );
  },
);
Carousel.displayName = 'Carousel';

const CarouselContent = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => {
  const { carouselRef, orientation } = useCarousel();

  return (
    <div ref={carouselRef} className="overflow-hidden">
      <div
        ref={ref}
        className={cn(
          'flex',
          orientation === 'horizontal' ? '-ml-4' : '-mt-4 flex-col',
          className,
        )}
        {...props}
      />
    </div>
  );
});
CarouselContent.displayName = 'CarouselContent';

const CarouselItem = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => {
  const { orientation } = useCarousel();

  return (
    <div
      ref={ref}
      role="group"
      aria-roledescription="slide"
      className={cn(
        'min-w-0 shrink-0 grow-0 basis-full',
        orientation === 'horizontal' ? 'pl-4' : 'pt-4',
        className,
      )}
      {...props}
    />
  );
});
CarouselItem.displayName = 'CarouselItem';

const CarouselPrevious = React.forwardRef<
  HTMLButtonElement,
  React.ComponentProps<typeof Button>
>(({ className, variant = 'outline', size = 'icon', ...props }, ref) => {
  const { orientation, scrollPrev, canScrollPrev } = useCarousel();

  return (
    <Button
      ref={ref}
      variant={variant}
      size={size}
      className={cn(
        'absolute  h-8 w-8 rounded-full',
        orientation === 'horizontal'
          ? '-left-12 top-1/2 -translate-y-1/2'
          : '-top-12 left-1/2 -translate-x-1/2 rotate-90',
        className,
      )}
      disabled={!canScrollPrev}
      onClick={scrollPrev}
      {...props}
    >
      <ArrowLeft className="h-4 w-4" />
      <span className="sr-only">Previous slide</span>
    </Button>
  );
});
CarouselPrevious.displayName = 'CarouselPrevious';

const CarouselNext = React.forwardRef<
  HTMLButtonElement,
  React.ComponentProps<typeof Button>
>(({ className, variant = 'outline', size = 'icon', ...props }, ref) => {
  const { orientation, scrollNext, canScrollNext } = useCarousel();

  return (
    <Button
      ref={ref}
      variant={variant}
      size={size}
      className={cn(
        'absolute h-8 w-8 rounded-full',
        orientation === 'horizontal'
          ? '-right-12 top-1/2 -translate-y-1/2'
          : '-bottom-12 left-1/2 -translate-x-1/2 rotate-90',
        className,
      )}
      disabled={!canScrollNext}
      onClick={scrollNext}
      {...props}
    >
      <ArrowRight className="h-4 w-4" />
      <span className="sr-only">Next slide</span>
    </Button>
  );
});
CarouselNext.displayName = 'CarouselNext';

export {
  type CarouselApi,
  Carousel,
  CarouselContent,
  CarouselItem,
  CarouselPrevious,
  CarouselNext,
};

```

---

### `frontend/src/components/ui/chart.tsx`

```tsx
import * as React from 'react';
import { cn } from '@/lib/utils';
import * as RechartsPrimitive from 'recharts';

// Format: { THEME_NAME: CSS_SELECTOR }
const THEMES = { light: '', dark: '.dark' } as const;

export type ChartConfig = {
  [k in string]: {
    label?: React.ReactNode;
    icon?: React.ComponentType;
  } & (
    | { color?: string; theme?: never }
    | { color?: never; theme: Record<keyof typeof THEMES, string> }
  );
};

type ChartContextProps = {
  config: ChartConfig;
};

const ChartContext = React.createContext<ChartContextProps | null>(null);

function useChart() {
  const context = React.useContext(ChartContext);

  if (!context) {
    throw new Error('useChart must be used within a <ChartContainer />');
  }

  return context;
}

const ChartContainer = React.forwardRef<
  HTMLDivElement,
  React.ComponentProps<'div'> & {
    config: ChartConfig;
    children: React.ComponentProps<
      typeof RechartsPrimitive.ResponsiveContainer
    >['children'];
  }
>(({ id, className, children, config, ...props }, ref) => {
  const uniqueId = React.useId();
  const chartId = `chart-${id || uniqueId.replace(/:/g, '')}`;

  return (
    <ChartContext.Provider value={{ config }}>
      <div
        data-chart={chartId}
        ref={ref}
        className={cn(
          "flex aspect-video justify-center text-xs [&_.recharts-cartesian-axis-tick_text]:fill-muted-foreground [&_.recharts-cartesian-grid_line[stroke='#ccc']]:stroke-border/50 [&_.recharts-curve.recharts-tooltip-cursor]:stroke-border [&_.recharts-dot[stroke='#fff']]:stroke-transparent [&_.recharts-layer]:outline-none [&_.recharts-polar-grid_[stroke='#ccc']]:stroke-border [&_.recharts-radial-bar-background-sector]:fill-muted [&_.recharts-rectangle.recharts-tooltip-cursor]:fill-muted [&_.recharts-reference-line_[stroke='#ccc']]:stroke-border [&_.recharts-sector[stroke='#fff']]:stroke-transparent [&_.recharts-sector]:outline-none [&_.recharts-surface]:outline-none",
          className,
        )}
        {...props}
      >
        <ChartStyle id={chartId} config={config} />
        <RechartsPrimitive.ResponsiveContainer>
          {children}
        </RechartsPrimitive.ResponsiveContainer>
      </div>
    </ChartContext.Provider>
  );
});
ChartContainer.displayName = 'Chart';

const ChartStyle = ({ id, config }: { id: string; config: ChartConfig }) => {
  const colorConfig = Object.entries(config).filter(
    ([, config]) => config.theme || config.color,
  );

  if (!colorConfig.length) {
    return null;
  }

  return (
    <style
      dangerouslySetInnerHTML={{
        __html: Object.entries(THEMES)
          .map(
            ([theme, prefix]) => `
${prefix} [data-chart=${id}] {
${colorConfig
  .map(([key, itemConfig]) => {
    const color =
      itemConfig.theme?.[theme as keyof typeof itemConfig.theme] ||
      itemConfig.color;
    return color ? `  --color-${key}: ${color};` : null;
  })
  .join('\n')}
}
`,
          )
          .join('\n'),
      }}
    />
  );
};

const ChartTooltip = RechartsPrimitive.Tooltip;

const ChartTooltipContent = React.forwardRef<
  HTMLDivElement,
  React.ComponentProps<typeof RechartsPrimitive.Tooltip> &
    React.ComponentProps<'div'> & {
      hideLabel?: boolean;
      hideIndicator?: boolean;
      indicator?: 'line' | 'dot' | 'dashed';
      nameKey?: string;
      labelKey?: string;
    }
>(
  (
    {
      active,
      payload,
      className,
      indicator = 'dot',
      hideLabel = false,
      hideIndicator = false,
      label,
      labelFormatter,
      labelClassName,
      formatter,
      color,
      nameKey,
      labelKey,
    },
    ref,
  ) => {
    const { config } = useChart();

    const tooltipLabel = React.useMemo(() => {
      if (hideLabel || !payload?.length) {
        return null;
      }

      const [item] = payload;
      const key = `${labelKey || item?.dataKey || item?.name || 'value'}`;
      const itemConfig = getPayloadConfigFromPayload(config, item, key);
      const value =
        !labelKey && typeof label === 'string'
          ? config[label as keyof typeof config]?.label || label
          : itemConfig?.label;

      if (labelFormatter) {
        return (
          <div className={cn('font-medium', labelClassName)}>
            {labelFormatter(value, payload)}
          </div>
        );
      }

      if (!value) {
        return null;
      }

      return <div className={cn('font-medium', labelClassName)}>{value}</div>;
    }, [
      label,
      labelFormatter,
      payload,
      hideLabel,
      labelClassName,
      config,
      labelKey,
    ]);

    if (!active || !payload?.length) {
      return null;
    }

    const nestLabel = payload.length === 1 && indicator !== 'dot';

    return (
      <div
        ref={ref}
        className={cn(
          'grid min-w-[8rem] items-start gap-1.5 rounded-lg border border-border/50 bg-background px-2.5 py-1.5 text-xs shadow-xl',
          className,
        )}
      >
        {!nestLabel ? tooltipLabel : null}
        <div className="grid gap-1.5">
          {payload
            .filter((item) => item.type !== 'none')
            .map((item, index) => {
              const key = `${nameKey || item.name || item.dataKey || 'value'}`;
              const itemConfig = getPayloadConfigFromPayload(config, item, key);
              const indicatorColor = color || item.payload.fill || item.color;

              return (
                <div
                  key={item.dataKey}
                  className={cn(
                    'flex w-full flex-wrap items-stretch gap-2 [&>svg]:h-2.5 [&>svg]:w-2.5 [&>svg]:text-muted-foreground',
                    indicator === 'dot' && 'items-center',
                  )}
                >
                  {formatter && item?.value !== undefined && item.name ? (
                    formatter(item.value, item.name, item, index, item.payload)
                  ) : (
                    <>
                      {itemConfig?.icon ? (
                        <itemConfig.icon />
                      ) : (
                        !hideIndicator && (
                          <div
                            className={cn(
                              'shrink-0 rounded-[2px] border-[--color-border] bg-[--color-bg]',
                              {
                                'h-2.5 w-2.5': indicator === 'dot',
                                'w-1': indicator === 'line',
                                'w-0 border-[1.5px] border-dashed bg-transparent':
                                  indicator === 'dashed',
                                'my-0.5': nestLabel && indicator === 'dashed',
                              },
                            )}
                            style={
                              {
                                '--color-bg': indicatorColor,
                                '--color-border': indicatorColor,
                              } as React.CSSProperties
                            }
                          />
                        )
                      )}
                      <div
                        className={cn(
                          'flex flex-1 justify-between leading-none',
                          nestLabel ? 'items-end' : 'items-center',
                        )}
                      >
                        <div className="grid gap-1.5">
                          {nestLabel ? tooltipLabel : null}
                          <span className="text-muted-foreground">
                            {itemConfig?.label || item.name}
                          </span>
                        </div>
                        {item.value && (
                          <span className="font-mono font-medium tabular-nums text-foreground">
                            {item.value.toLocaleString()}
                          </span>
                        )}
                      </div>
                    </>
                  )}
                </div>
              );
            })}
        </div>
      </div>
    );
  },
);
ChartTooltipContent.displayName = 'ChartTooltip';

const ChartLegend = RechartsPrimitive.Legend;

const ChartLegendContent = React.forwardRef<
  HTMLDivElement,
  React.ComponentProps<'div'> &
    Pick<RechartsPrimitive.LegendProps, 'payload' | 'verticalAlign'> & {
      hideIcon?: boolean;
      nameKey?: string;
    }
>(
  (
    { className, hideIcon = false, payload, verticalAlign = 'bottom', nameKey },
    ref,
  ) => {
    const { config } = useChart();

    if (!payload?.length) {
      return null;
    }

    return (
      <div
        ref={ref}
        className={cn(
          'flex items-center justify-center gap-4',
          verticalAlign === 'top' ? 'pb-3' : 'pt-3',
          className,
        )}
      >
        {payload
          .filter((item) => item.type !== 'none')
          .map((item) => {
            const key = `${nameKey || item.dataKey || 'value'}`;
            const itemConfig = getPayloadConfigFromPayload(config, item, key);

            return (
              <div
                key={item.value}
                className={cn(
                  'flex items-center gap-1.5 [&>svg]:h-3 [&>svg]:w-3 [&>svg]:text-muted-foreground',
                )}
              >
                {itemConfig?.icon && !hideIcon ? (
                  <itemConfig.icon />
                ) : (
                  <div
                    className="h-2 w-2 shrink-0 rounded-[2px]"
                    style={{
                      backgroundColor: item.color,
                    }}
                  />
                )}
                {itemConfig?.label}
              </div>
            );
          })}
      </div>
    );
  },
);
ChartLegendContent.displayName = 'ChartLegend';

// Helper to extract item config from a payload.
function getPayloadConfigFromPayload(
  config: ChartConfig,
  payload: unknown,
  key: string,
) {
  if (typeof payload !== 'object' || payload === null) {
    return undefined;
  }

  const payloadPayload =
    'payload' in payload &&
    typeof payload.payload === 'object' &&
    payload.payload !== null
      ? payload.payload
      : undefined;

  let configLabelKey: string = key;

  if (
    key in payload &&
    typeof payload[key as keyof typeof payload] === 'string'
  ) {
    configLabelKey = payload[key as keyof typeof payload] as string;
  } else if (
    payloadPayload &&
    key in payloadPayload &&
    typeof payloadPayload[key as keyof typeof payloadPayload] === 'string'
  ) {
    configLabelKey = payloadPayload[
      key as keyof typeof payloadPayload
    ] as string;
  }

  return configLabelKey in config
    ? config[configLabelKey]
    : config[key as keyof typeof config];
}

export {
  ChartContainer,
  ChartTooltip,
  ChartTooltipContent,
  ChartLegend,
  ChartLegendContent,
  ChartStyle,
};

```

---

### `frontend/src/components/ui/checkbox.tsx`

```tsx
import * as React from 'react';
import * as CheckboxPrimitive from '@radix-ui/react-checkbox';
import { cn } from '@/lib/utils';
import { Check } from 'lucide-react';

const Checkbox = React.forwardRef<
  React.ElementRef<typeof CheckboxPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof CheckboxPrimitive.Root>
>(({ className, ...props }, ref) => (
  <CheckboxPrimitive.Root
    ref={ref}
    className={cn(
      'grid place-content-center peer h-4 w-4 shrink-0 rounded-sm border border-primary shadow focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50 data-[state=checked]:bg-primary data-[state=checked]:text-primary-foreground',
      className,
    )}
    {...props}
  >
    <CheckboxPrimitive.Indicator
      className={cn('grid place-content-center text-current')}
    >
      <Check className="h-4 w-4" />
    </CheckboxPrimitive.Indicator>
  </CheckboxPrimitive.Root>
));
Checkbox.displayName = CheckboxPrimitive.Root.displayName;

export { Checkbox };

```

---

### `frontend/src/components/ui/collapsible.tsx`

```tsx
'use client';

import * as CollapsiblePrimitive from '@radix-ui/react-collapsible';

const Collapsible = CollapsiblePrimitive.Root;

const CollapsibleTrigger = CollapsiblePrimitive.CollapsibleTrigger;

const CollapsibleContent = CollapsiblePrimitive.CollapsibleContent;

export { Collapsible, CollapsibleTrigger, CollapsibleContent };

```

---

### `frontend/src/components/ui/command.tsx`

```tsx
'use client';

import * as React from 'react';
import { type DialogProps } from '@radix-ui/react-dialog';
import { Dialog, DialogContent } from '@/components/ui/dialog';
import { cn } from '@/lib/utils';
import { Command as CommandPrimitive } from 'cmdk';
import { Search } from 'lucide-react';

const Command = React.forwardRef<
  React.ElementRef<typeof CommandPrimitive>,
  React.ComponentPropsWithoutRef<typeof CommandPrimitive>
>(({ className, ...props }, ref) => (
  <CommandPrimitive
    ref={ref}
    className={cn(
      'flex h-full w-full flex-col overflow-hidden rounded-md bg-popover text-popover-foreground',
      className,
    )}
    {...props}
  />
));
Command.displayName = CommandPrimitive.displayName;

const CommandDialog = ({ children, ...props }: DialogProps) => {
  return (
    <Dialog {...props}>
      <DialogContent className="overflow-hidden p-0">
        <Command className="[&_[cmdk-group-heading]]:px-2 [&_[cmdk-group-heading]]:font-medium [&_[cmdk-group-heading]]:text-muted-foreground [&_[cmdk-group]:not([hidden])_~[cmdk-group]]:pt-0 [&_[cmdk-group]]:px-2 [&_[cmdk-input-wrapper]_svg]:h-5 [&_[cmdk-input-wrapper]_svg]:w-5 [&_[cmdk-input]]:h-12 [&_[cmdk-item]]:px-2 [&_[cmdk-item]]:py-3 [&_[cmdk-item]_svg]:h-5 [&_[cmdk-item]_svg]:w-5">
          {children}
        </Command>
      </DialogContent>
    </Dialog>
  );
};

const CommandInput = React.forwardRef<
  React.ElementRef<typeof CommandPrimitive.Input>,
  React.ComponentPropsWithoutRef<typeof CommandPrimitive.Input>
>(({ className, ...props }, ref) => (
  <div className="flex items-center border-b px-3" cmdk-input-wrapper="">
    <Search className="mr-2 h-4 w-4 shrink-0 opacity-50" />
    <CommandPrimitive.Input
      ref={ref}
      className={cn(
        'flex h-10 w-full rounded-md bg-transparent py-3 text-sm outline-none placeholder:text-muted-foreground disabled:cursor-not-allowed disabled:opacity-50',
        className,
      )}
      {...props}
    />
  </div>
));

CommandInput.displayName = CommandPrimitive.Input.displayName;

const CommandList = React.forwardRef<
  React.ElementRef<typeof CommandPrimitive.List>,
  React.ComponentPropsWithoutRef<typeof CommandPrimitive.List>
>(({ className, ...props }, ref) => (
  <CommandPrimitive.List
    ref={ref}
    className={cn('max-h-[300px] overflow-y-auto overflow-x-hidden', className)}
    {...props}
  />
));

CommandList.displayName = CommandPrimitive.List.displayName;

const CommandEmpty = React.forwardRef<
  React.ElementRef<typeof CommandPrimitive.Empty>,
  React.ComponentPropsWithoutRef<typeof CommandPrimitive.Empty>
>((props, ref) => (
  <CommandPrimitive.Empty
    ref={ref}
    className="py-6 text-center text-sm"
    {...props}
  />
));

CommandEmpty.displayName = CommandPrimitive.Empty.displayName;

const CommandGroup = React.forwardRef<
  React.ElementRef<typeof CommandPrimitive.Group>,
  React.ComponentPropsWithoutRef<typeof CommandPrimitive.Group>
>(({ className, ...props }, ref) => (
  <CommandPrimitive.Group
    ref={ref}
    className={cn(
      'overflow-hidden p-1 text-foreground [&_[cmdk-group-heading]]:px-2 [&_[cmdk-group-heading]]:py-1.5 [&_[cmdk-group-heading]]:text-xs [&_[cmdk-group-heading]]:font-medium [&_[cmdk-group-heading]]:text-muted-foreground',
      className,
    )}
    {...props}
  />
));

CommandGroup.displayName = CommandPrimitive.Group.displayName;

const CommandSeparator = React.forwardRef<
  React.ElementRef<typeof CommandPrimitive.Separator>,
  React.ComponentPropsWithoutRef<typeof CommandPrimitive.Separator>
>(({ className, ...props }, ref) => (
  <CommandPrimitive.Separator
    ref={ref}
    className={cn('-mx-1 h-px bg-border', className)}
    {...props}
  />
));
CommandSeparator.displayName = CommandPrimitive.Separator.displayName;

const CommandItem = React.forwardRef<
  React.ElementRef<typeof CommandPrimitive.Item>,
  React.ComponentPropsWithoutRef<typeof CommandPrimitive.Item>
>(({ className, ...props }, ref) => (
  <CommandPrimitive.Item
    ref={ref}
    className={cn(
      'relative flex cursor-default gap-2 select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none data-[disabled=true]:pointer-events-none data-[selected=true]:bg-accent data-[selected=true]:text-accent-foreground data-[disabled=true]:opacity-50 [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0',
      className,
    )}
    {...props}
  />
));

CommandItem.displayName = CommandPrimitive.Item.displayName;

const CommandShortcut = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLSpanElement>) => {
  return (
    <span
      className={cn(
        'ml-auto text-xs tracking-widest text-muted-foreground',
        className,
      )}
      {...props}
    />
  );
};
CommandShortcut.displayName = 'CommandShortcut';

export {
  Command,
  CommandDialog,
  CommandInput,
  CommandList,
  CommandEmpty,
  CommandGroup,
  CommandItem,
  CommandShortcut,
  CommandSeparator,
};

```

---

### `frontend/src/components/ui/context-menu.tsx`

```tsx
import * as React from 'react';
import * as ContextMenuPrimitive from '@radix-ui/react-context-menu';
import { cn } from '@/lib/utils';
import { Check, ChevronRight, Circle } from 'lucide-react';

const ContextMenu = ContextMenuPrimitive.Root;

const ContextMenuTrigger = ContextMenuPrimitive.Trigger;

const ContextMenuGroup = ContextMenuPrimitive.Group;

const ContextMenuPortal = ContextMenuPrimitive.Portal;

const ContextMenuSub = ContextMenuPrimitive.Sub;

const ContextMenuRadioGroup = ContextMenuPrimitive.RadioGroup;

const ContextMenuSubTrigger = React.forwardRef<
  React.ElementRef<typeof ContextMenuPrimitive.SubTrigger>,
  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.SubTrigger> & {
    inset?: boolean;
  }
>(({ className, inset, children, ...props }, ref) => (
  <ContextMenuPrimitive.SubTrigger
    ref={ref}
    className={cn(
      'flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[state=open]:bg-accent data-[state=open]:text-accent-foreground',
      inset && 'pl-8',
      className,
    )}
    {...props}
  >
    {children}
    <ChevronRight className="ml-auto h-4 w-4" />
  </ContextMenuPrimitive.SubTrigger>
));
ContextMenuSubTrigger.displayName = ContextMenuPrimitive.SubTrigger.displayName;

const ContextMenuSubContent = React.forwardRef<
  React.ElementRef<typeof ContextMenuPrimitive.SubContent>,
  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.SubContent>
>(({ className, ...props }, ref) => (
  <ContextMenuPrimitive.SubContent
    ref={ref}
    className={cn(
      'z-50 min-w-[8rem] overflow-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-lg data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-context-menu-content-transform-origin]',
      className,
    )}
    {...props}
  />
));
ContextMenuSubContent.displayName = ContextMenuPrimitive.SubContent.displayName;

const ContextMenuContent = React.forwardRef<
  React.ElementRef<typeof ContextMenuPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Content>
>(({ className, ...props }, ref) => (
  <ContextMenuPrimitive.Portal>
    <ContextMenuPrimitive.Content
      ref={ref}
      className={cn(
        'z-50 max-h-[--radix-context-menu-content-available-height] min-w-[8rem] overflow-y-auto overflow-x-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-md data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-context-menu-content-transform-origin]',
        className,
      )}
      {...props}
    />
  </ContextMenuPrimitive.Portal>
));
ContextMenuContent.displayName = ContextMenuPrimitive.Content.displayName;

const ContextMenuItem = React.forwardRef<
  React.ElementRef<typeof ContextMenuPrimitive.Item>,
  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Item> & {
    inset?: boolean;
  }
>(({ className, inset, ...props }, ref) => (
  <ContextMenuPrimitive.Item
    ref={ref}
    className={cn(
      'relative flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
      inset && 'pl-8',
      className,
    )}
    {...props}
  />
));
ContextMenuItem.displayName = ContextMenuPrimitive.Item.displayName;

const ContextMenuCheckboxItem = React.forwardRef<
  React.ElementRef<typeof ContextMenuPrimitive.CheckboxItem>,
  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.CheckboxItem>
>(({ className, children, checked, ...props }, ref) => (
  <ContextMenuPrimitive.CheckboxItem
    ref={ref}
    className={cn(
      'relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
      className,
    )}
    checked={checked}
    {...props}
  >
    <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
      <ContextMenuPrimitive.ItemIndicator>
        <Check className="h-4 w-4" />
      </ContextMenuPrimitive.ItemIndicator>
    </span>
    {children}
  </ContextMenuPrimitive.CheckboxItem>
));
ContextMenuCheckboxItem.displayName =
  ContextMenuPrimitive.CheckboxItem.displayName;

const ContextMenuRadioItem = React.forwardRef<
  React.ElementRef<typeof ContextMenuPrimitive.RadioItem>,
  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.RadioItem>
>(({ className, children, ...props }, ref) => (
  <ContextMenuPrimitive.RadioItem
    ref={ref}
    className={cn(
      'relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
      className,
    )}
    {...props}
  >
    <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
      <ContextMenuPrimitive.ItemIndicator>
        <Circle className="h-4 w-4 fill-current" />
      </ContextMenuPrimitive.ItemIndicator>
    </span>
    {children}
  </ContextMenuPrimitive.RadioItem>
));
ContextMenuRadioItem.displayName = ContextMenuPrimitive.RadioItem.displayName;

const ContextMenuLabel = React.forwardRef<
  React.ElementRef<typeof ContextMenuPrimitive.Label>,
  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Label> & {
    inset?: boolean;
  }
>(({ className, inset, ...props }, ref) => (
  <ContextMenuPrimitive.Label
    ref={ref}
    className={cn(
      'px-2 py-1.5 text-sm font-semibold text-foreground',
      inset && 'pl-8',
      className,
    )}
    {...props}
  />
));
ContextMenuLabel.displayName = ContextMenuPrimitive.Label.displayName;

const ContextMenuSeparator = React.forwardRef<
  React.ElementRef<typeof ContextMenuPrimitive.Separator>,
  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Separator>
>(({ className, ...props }, ref) => (
  <ContextMenuPrimitive.Separator
    ref={ref}
    className={cn('-mx-1 my-1 h-px bg-border', className)}
    {...props}
  />
));
ContextMenuSeparator.displayName = ContextMenuPrimitive.Separator.displayName;

const ContextMenuShortcut = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLSpanElement>) => {
  return (
    <span
      className={cn(
        'ml-auto text-xs tracking-widest text-muted-foreground',
        className,
      )}
      {...props}
    />
  );
};
ContextMenuShortcut.displayName = 'ContextMenuShortcut';

export {
  ContextMenu,
  ContextMenuTrigger,
  ContextMenuContent,
  ContextMenuItem,
  ContextMenuCheckboxItem,
  ContextMenuRadioItem,
  ContextMenuLabel,
  ContextMenuSeparator,
  ContextMenuShortcut,
  ContextMenuGroup,
  ContextMenuPortal,
  ContextMenuSub,
  ContextMenuSubContent,
  ContextMenuSubTrigger,
  ContextMenuRadioGroup,
};

```

---

### `frontend/src/components/ui/dialog.tsx`

```tsx
import * as React from 'react';
import * as DialogPrimitive from '@radix-ui/react-dialog';
import { cn } from '@/lib/utils';
import { X } from 'lucide-react';

const Dialog = DialogPrimitive.Root;

const DialogTrigger = DialogPrimitive.Trigger;

const DialogPortal = DialogPrimitive.Portal;

const DialogClose = DialogPrimitive.Close;

const DialogOverlay = React.forwardRef<
  React.ElementRef<typeof DialogPrimitive.Overlay>,
  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Overlay>
>(({ className, ...props }, ref) => (
  <DialogPrimitive.Overlay
    ref={ref}
    className={cn(
      'fixed inset-0 z-50 bg-black/80  data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
      className,
    )}
    {...props}
  />
));
DialogOverlay.displayName = DialogPrimitive.Overlay.displayName;

const DialogContent = React.forwardRef<
  React.ElementRef<typeof DialogPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Content>
>(({ className, children, ...props }, ref) => (
  <DialogPortal>
    <DialogOverlay />
    <DialogPrimitive.Content
      ref={ref}
      className={cn(
        'fixed left-[50%] top-[50%] z-50 grid w-full max-w-lg max-h-[85vh] translate-x-[-50%] translate-y-[-50%] gap-4 overflow-y-auto border bg-background p-6 shadow-lg duration-200 data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[state=closed]:slide-out-to-left-1/2 data-[state=closed]:slide-out-to-top-[48%] data-[state=open]:slide-in-from-left-1/2 data-[state=open]:slide-in-from-top-[48%] sm:rounded-lg',
        className,
      )}
      {...props}
    >
      {children}
      <DialogPrimitive.Close className="absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:pointer-events-none data-[state=open]:bg-accent data-[state=open]:text-muted-foreground">
        <X className="h-4 w-4" />
        <span className="sr-only">Close</span>
      </DialogPrimitive.Close>
    </DialogPrimitive.Content>
  </DialogPortal>
));
DialogContent.displayName = DialogPrimitive.Content.displayName;

const DialogHeader = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
    className={cn(
      'flex flex-col space-y-1.5 text-center sm:text-left',
      className,
    )}
    {...props}
  />
);
DialogHeader.displayName = 'DialogHeader';

const DialogFooter = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
    className={cn(
      'flex flex-col-reverse sm:flex-row sm:justify-end sm:space-x-2',
      className,
    )}
    {...props}
  />
);
DialogFooter.displayName = 'DialogFooter';

const DialogTitle = React.forwardRef<
  React.ElementRef<typeof DialogPrimitive.Title>,
  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Title>
>(({ className, ...props }, ref) => (
  <DialogPrimitive.Title
    ref={ref}
    className={cn(
      'text-lg font-semibold leading-none tracking-tight',
      className,
    )}
    {...props}
  />
));
DialogTitle.displayName = DialogPrimitive.Title.displayName;

const DialogDescription = React.forwardRef<
  React.ElementRef<typeof DialogPrimitive.Description>,
  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Description>
>(({ className, ...props }, ref) => (
  <DialogPrimitive.Description
    ref={ref}
    className={cn('text-sm text-muted-foreground', className)}
    {...props}
  />
));
DialogDescription.displayName = DialogPrimitive.Description.displayName;

export {
  Dialog,
  DialogPortal,
  DialogOverlay,
  DialogTrigger,
  DialogClose,
  DialogContent,
  DialogHeader,
  DialogFooter,
  DialogTitle,
  DialogDescription,
};

```

---

### `frontend/src/components/ui/drawer.tsx`

```tsx
import * as React from 'react';
import { cn } from '@/lib/utils';
import { Drawer as DrawerPrimitive } from 'vaul';

const Drawer = ({
  shouldScaleBackground = true,
  ...props
}: React.ComponentProps<typeof DrawerPrimitive.Root>) => (
  <DrawerPrimitive.Root
    shouldScaleBackground={shouldScaleBackground}
    {...props}
  />
);
Drawer.displayName = 'Drawer';

const DrawerTrigger = DrawerPrimitive.Trigger;

const DrawerPortal = DrawerPrimitive.Portal;

const DrawerClose = DrawerPrimitive.Close;

const DrawerOverlay = React.forwardRef<
  React.ElementRef<typeof DrawerPrimitive.Overlay>,
  React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Overlay>
>(({ className, ...props }, ref) => (
  <DrawerPrimitive.Overlay
    ref={ref}
    className={cn('fixed inset-0 z-50 bg-black/80', className)}
    {...props}
  />
));
DrawerOverlay.displayName = DrawerPrimitive.Overlay.displayName;

const DrawerContent = React.forwardRef<
  React.ElementRef<typeof DrawerPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Content>
>(({ className, children, ...props }, ref) => (
  <DrawerPortal>
    <DrawerOverlay />
    <DrawerPrimitive.Content
      ref={ref}
      className={cn(
        'fixed inset-x-0 bottom-0 z-50 mt-24 flex h-auto flex-col rounded-t-[10px] border bg-background',
        className,
      )}
      {...props}
    >
      <div className="mx-auto mt-4 h-2 w-[100px] rounded-full bg-muted" />
      {children}
    </DrawerPrimitive.Content>
  </DrawerPortal>
));
DrawerContent.displayName = 'DrawerContent';

const DrawerHeader = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
    className={cn('grid gap-1.5 p-4 text-center sm:text-left', className)}
    {...props}
  />
);
DrawerHeader.displayName = 'DrawerHeader';

const DrawerFooter = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
    className={cn('mt-auto flex flex-col gap-2 p-4', className)}
    {...props}
  />
);
DrawerFooter.displayName = 'DrawerFooter';

const DrawerTitle = React.forwardRef<
  React.ElementRef<typeof DrawerPrimitive.Title>,
  React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Title>
>(({ className, ...props }, ref) => (
  <DrawerPrimitive.Title
    ref={ref}
    className={cn(
      'text-lg font-semibold leading-none tracking-tight',
      className,
    )}
    {...props}
  />
));
DrawerTitle.displayName = DrawerPrimitive.Title.displayName;

const DrawerDescription = React.forwardRef<
  React.ElementRef<typeof DrawerPrimitive.Description>,
  React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Description>
>(({ className, ...props }, ref) => (
  <DrawerPrimitive.Description
    ref={ref}
    className={cn('text-sm text-muted-foreground', className)}
    {...props}
  />
));
DrawerDescription.displayName = DrawerPrimitive.Description.displayName;

export {
  Drawer,
  DrawerPortal,
  DrawerOverlay,
  DrawerTrigger,
  DrawerClose,
  DrawerContent,
  DrawerHeader,
  DrawerFooter,
  DrawerTitle,
  DrawerDescription,
};

```

---

### `frontend/src/components/ui/dropdown-menu.tsx`

```tsx
'use client';

import * as React from 'react';
import * as DropdownMenuPrimitive from '@radix-ui/react-dropdown-menu';
import { cn } from '@/lib/utils';
import { Check, ChevronRight, Circle } from 'lucide-react';

const DropdownMenu = DropdownMenuPrimitive.Root;

const DropdownMenuTrigger = DropdownMenuPrimitive.Trigger;

const DropdownMenuGroup = DropdownMenuPrimitive.Group;

const DropdownMenuPortal = DropdownMenuPrimitive.Portal;

const DropdownMenuSub = DropdownMenuPrimitive.Sub;

const DropdownMenuRadioGroup = DropdownMenuPrimitive.RadioGroup;

const DropdownMenuSubTrigger = React.forwardRef<
  React.ElementRef<typeof DropdownMenuPrimitive.SubTrigger>,
  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.SubTrigger> & {
    inset?: boolean;
  }
>(({ className, inset, children, ...props }, ref) => (
  <DropdownMenuPrimitive.SubTrigger
    ref={ref}
    className={cn(
      'flex cursor-default select-none items-center gap-2 rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent data-[state=open]:bg-accent [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0',
      inset && 'pl-8',
      className,
    )}
    {...props}
  >
    {children}
    <ChevronRight className="ml-auto" />
  </DropdownMenuPrimitive.SubTrigger>
));
DropdownMenuSubTrigger.displayName =
  DropdownMenuPrimitive.SubTrigger.displayName;

const DropdownMenuSubContent = React.forwardRef<
  React.ElementRef<typeof DropdownMenuPrimitive.SubContent>,
  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.SubContent>
>(({ className, ...props }, ref) => (
  <DropdownMenuPrimitive.SubContent
    ref={ref}
    className={cn(
      'z-50 min-w-[8rem] overflow-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-lg data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-dropdown-menu-content-transform-origin]',
      className,
    )}
    {...props}
  />
));
DropdownMenuSubContent.displayName =
  DropdownMenuPrimitive.SubContent.displayName;

const DropdownMenuContent = React.forwardRef<
  React.ElementRef<typeof DropdownMenuPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.Content>
>(({ className, sideOffset = 4, ...props }, ref) => (
  <DropdownMenuPrimitive.Portal>
    <DropdownMenuPrimitive.Content
      ref={ref}
      sideOffset={sideOffset}
      className={cn(
        'z-50 max-h-[var(--radix-dropdown-menu-content-available-height)] min-w-[8rem] overflow-y-auto overflow-x-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-md',
        'data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-dropdown-menu-content-transform-origin]',
        className,
      )}
      {...props}
    />
  </DropdownMenuPrimitive.Portal>
));
DropdownMenuContent.displayName = DropdownMenuPrimitive.Content.displayName;

const DropdownMenuItem = React.forwardRef<
  React.ElementRef<typeof DropdownMenuPrimitive.Item>,
  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.Item> & {
    inset?: boolean;
  }
>(({ className, inset, ...props }, ref) => (
  <DropdownMenuPrimitive.Item
    ref={ref}
    className={cn(
      'relative flex cursor-default select-none items-center gap-2 rounded-sm px-2 py-1.5 text-sm outline-none transition-colors focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50 [&>svg]:size-4 [&>svg]:shrink-0',
      inset && 'pl-8',
      className,
    )}
    {...props}
  />
));
DropdownMenuItem.displayName = DropdownMenuPrimitive.Item.displayName;

const DropdownMenuCheckboxItem = React.forwardRef<
  React.ElementRef<typeof DropdownMenuPrimitive.CheckboxItem>,
  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.CheckboxItem>
>(({ className, children, checked, ...props }, ref) => (
  <DropdownMenuPrimitive.CheckboxItem
    ref={ref}
    className={cn(
      'relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none transition-colors focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
      className,
    )}
    checked={checked}
    {...props}
  >
    <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
      <DropdownMenuPrimitive.ItemIndicator>
        <Check className="h-4 w-4" />
      </DropdownMenuPrimitive.ItemIndicator>
    </span>
    {children}
  </DropdownMenuPrimitive.CheckboxItem>
));
DropdownMenuCheckboxItem.displayName =
  DropdownMenuPrimitive.CheckboxItem.displayName;

const DropdownMenuRadioItem = React.forwardRef<
  React.ElementRef<typeof DropdownMenuPrimitive.RadioItem>,
  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.RadioItem>
>(({ className, children, ...props }, ref) => (
  <DropdownMenuPrimitive.RadioItem
    ref={ref}
    className={cn(
      'relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none transition-colors focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
      className,
    )}
    {...props}
  >
    <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
      <DropdownMenuPrimitive.ItemIndicator>
        <Circle className="h-2 w-2 fill-current" />
      </DropdownMenuPrimitive.ItemIndicator>
    </span>
    {children}
  </DropdownMenuPrimitive.RadioItem>
));
DropdownMenuRadioItem.displayName = DropdownMenuPrimitive.RadioItem.displayName;

const DropdownMenuLabel = React.forwardRef<
  React.ElementRef<typeof DropdownMenuPrimitive.Label>,
  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.Label> & {
    inset?: boolean;
  }
>(({ className, inset, ...props }, ref) => (
  <DropdownMenuPrimitive.Label
    ref={ref}
    className={cn(
      'px-2 py-1.5 text-sm font-semibold',
      inset && 'pl-8',
      className,
    )}
    {...props}
  />
));
DropdownMenuLabel.displayName = DropdownMenuPrimitive.Label.displayName;

const DropdownMenuSeparator = React.forwardRef<
  React.ElementRef<typeof DropdownMenuPrimitive.Separator>,
  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.Separator>
>(({ className, ...props }, ref) => (
  <DropdownMenuPrimitive.Separator
    ref={ref}
    className={cn('-mx-1 my-1 h-px bg-muted', className)}
    {...props}
  />
));
DropdownMenuSeparator.displayName = DropdownMenuPrimitive.Separator.displayName;

const DropdownMenuShortcut = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLSpanElement>) => {
  return (
    <span
      className={cn('ml-auto text-xs tracking-widest opacity-60', className)}
      {...props}
    />
  );
};
DropdownMenuShortcut.displayName = 'DropdownMenuShortcut';

export {
  DropdownMenu,
  DropdownMenuTrigger,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuCheckboxItem,
  DropdownMenuRadioItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuShortcut,
  DropdownMenuGroup,
  DropdownMenuPortal,
  DropdownMenuSub,
  DropdownMenuSubContent,
  DropdownMenuSubTrigger,
  DropdownMenuRadioGroup,
};

```

---

### `frontend/src/components/ui/empty.tsx`

```tsx
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

function Empty({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="empty"
      className={cn(
        'flex min-w-0 flex-1 flex-col items-center justify-center gap-6 text-balance rounded-lg border-dashed p-6 text-center md:p-12',
        className,
      )}
      {...props}
    />
  );
}

function EmptyHeader({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="empty-header"
      className={cn(
        'flex max-w-sm flex-col items-center gap-2 text-center',
        className,
      )}
      {...props}
    />
  );
}

const emptyMediaVariants = cva(
  'mb-2 flex shrink-0 items-center justify-center [&_svg]:pointer-events-none [&_svg]:shrink-0',
  {
    variants: {
      variant: {
        default: 'bg-transparent',
        icon: "bg-muted text-foreground flex size-10 shrink-0 items-center justify-center rounded-lg [&_svg:not([class*='size-'])]:size-6",
      },
    },
    defaultVariants: {
      variant: 'default',
    },
  },
);

function EmptyMedia({
  className,
  variant = 'default',
  ...props
}: React.ComponentProps<'div'> & VariantProps<typeof emptyMediaVariants>) {
  return (
    <div
      data-slot="empty-icon"
      data-variant={variant}
      className={cn(emptyMediaVariants({ variant, className }))}
      {...props}
    />
  );
}

function EmptyTitle({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="empty-title"
      className={cn('text-lg font-medium tracking-tight', className)}
      {...props}
    />
  );
}

function EmptyDescription({ className, ...props }: React.ComponentProps<'p'>) {
  return (
    <div
      data-slot="empty-description"
      className={cn(
        'text-muted-foreground [&>a:hover]:text-primary text-sm/relaxed [&>a]:underline [&>a]:underline-offset-4',
        className,
      )}
      {...props}
    />
  );
}

function EmptyContent({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="empty-content"
      className={cn(
        'flex w-full min-w-0 max-w-sm flex-col items-center gap-4 text-balance text-sm',
        className,
      )}
      {...props}
    />
  );
}

export {
  Empty,
  EmptyHeader,
  EmptyTitle,
  EmptyDescription,
  EmptyContent,
  EmptyMedia,
};

```

---

### `frontend/src/components/ui/field.tsx`

```tsx
'use client';

import { useMemo } from 'react';
import { Label } from '@/components/ui/label';
import { Separator } from '@/components/ui/separator';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

function FieldSet({ className, ...props }: React.ComponentProps<'fieldset'>) {
  return (
    <fieldset
      data-slot="field-set"
      className={cn(
        'flex flex-col gap-6',
        'has-[>[data-slot=checkbox-group]]:gap-3 has-[>[data-slot=radio-group]]:gap-3',
        className,
      )}
      {...props}
    />
  );
}

function FieldLegend({
  className,
  variant = 'legend',
  ...props
}: React.ComponentProps<'legend'> & { variant?: 'legend' | 'label' }) {
  return (
    <legend
      data-slot="field-legend"
      data-variant={variant}
      className={cn(
        'mb-3 font-medium',
        'data-[variant=legend]:text-base',
        'data-[variant=label]:text-sm',
        className,
      )}
      {...props}
    />
  );
}

function FieldGroup({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="field-group"
      className={cn(
        'group/field-group @container/field-group flex w-full flex-col gap-7 data-[slot=checkbox-group]:gap-3 [&>[data-slot=field-group]]:gap-4',
        className,
      )}
      {...props}
    />
  );
}

const fieldVariants = cva(
  'group/field data-[invalid=true]:text-destructive flex w-full gap-3',
  {
    variants: {
      orientation: {
        vertical: ['flex-col [&>*]:w-full [&>.sr-only]:w-auto'],
        horizontal: [
          'flex-row items-center',
          '[&>[data-slot=field-label]]:flex-auto',
          'has-[>[data-slot=field-content]]:[&>[role=checkbox],[role=radio]]:mt-px has-[>[data-slot=field-content]]:items-start',
        ],
        responsive: [
          '@md/field-group:flex-row @md/field-group:items-center @md/field-group:[&>*]:w-auto flex-col [&>*]:w-full [&>.sr-only]:w-auto',
          '@md/field-group:[&>[data-slot=field-label]]:flex-auto',
          '@md/field-group:has-[>[data-slot=field-content]]:items-start @md/field-group:has-[>[data-slot=field-content]]:[&>[role=checkbox],[role=radio]]:mt-px',
        ],
      },
    },
    defaultVariants: {
      orientation: 'vertical',
    },
  },
);

function Field({
  className,
  orientation = 'vertical',
  ...props
}: React.ComponentProps<'div'> & VariantProps<typeof fieldVariants>) {
  return (
    <div
      role="group"
      data-slot="field"
      data-orientation={orientation}
      className={cn(fieldVariants({ orientation }), className)}
      {...props}
    />
  );
}

function FieldContent({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="field-content"
      className={cn(
        'group/field-content flex flex-1 flex-col gap-1.5 leading-snug',
        className,
      )}
      {...props}
    />
  );
}

function FieldLabel({
  className,
  ...props
}: React.ComponentProps<typeof Label>) {
  return (
    <Label
      data-slot="field-label"
      className={cn(
        'group/field-label peer/field-label flex w-fit gap-2 leading-snug group-data-[disabled=true]/field:opacity-50',
        'has-[>[data-slot=field]]:w-full has-[>[data-slot=field]]:flex-col has-[>[data-slot=field]]:rounded-md has-[>[data-slot=field]]:border [&>[data-slot=field]]:p-4',
        'has-data-[state=checked]:bg-primary/5 has-data-[state=checked]:border-primary dark:has-data-[state=checked]:bg-primary/10',
        className,
      )}
      {...props}
    />
  );
}

function FieldTitle({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="field-label"
      className={cn(
        'flex w-fit items-center gap-2 text-sm font-medium leading-snug group-data-[disabled=true]/field:opacity-50',
        className,
      )}
      {...props}
    />
  );
}

function FieldDescription({ className, ...props }: React.ComponentProps<'p'>) {
  return (
    <p
      data-slot="field-description"
      className={cn(
        'text-muted-foreground text-sm font-normal leading-normal group-has-[[data-orientation=horizontal]]/field:text-balance',
        'nth-last-2:-mt-1 last:mt-0 [[data-variant=legend]+&]:-mt-1.5',
        '[&>a:hover]:text-primary [&>a]:underline [&>a]:underline-offset-4',
        className,
      )}
      {...props}
    />
  );
}

function FieldSeparator({
  children,
  className,
  ...props
}: React.ComponentProps<'div'> & {
  children?: React.ReactNode;
}) {
  return (
    <div
      data-slot="field-separator"
      data-content={!!children}
      className={cn(
        'relative -my-2 h-5 text-sm group-data-[variant=outline]/field-group:-mb-2',
        className,
      )}
      {...props}
    >
      <Separator className="absolute inset-0 top-1/2" />
      {children && (
        <span
          className="bg-background text-muted-foreground relative mx-auto block w-fit px-2"
          data-slot="field-separator-content"
        >
          {children}
        </span>
      )}
    </div>
  );
}

function FieldError({
  className,
  children,
  errors,
  ...props
}: React.ComponentProps<'div'> & {
  errors?: Array<{ message?: string } | undefined>;
}) {
  const content = useMemo(() => {
    if (children) {
      return children;
    }

    if (!errors) {
      return null;
    }

    if (errors?.length === 1 && errors[0]?.message) {
      return errors[0].message;
    }

    return (
      <ul className="ml-4 flex list-disc flex-col gap-1">
        {errors.map(
          (error, index) =>
            error?.message && <li key={index}>{error.message}</li>,
        )}
      </ul>
    );
  }, [children, errors]);

  if (!content) {
    return null;
  }

  return (
    <div
      role="alert"
      data-slot="field-error"
      className={cn('text-destructive text-sm font-normal', className)}
      {...props}
    >
      {content}
    </div>
  );
}

export {
  Field,
  FieldLabel,
  FieldDescription,
  FieldError,
  FieldGroup,
  FieldLegend,
  FieldSeparator,
  FieldSet,
  FieldContent,
  FieldTitle,
};

```

---

### `frontend/src/components/ui/form.tsx`

```tsx
import * as React from 'react';
import * as LabelPrimitive from '@radix-ui/react-label';
import { Slot } from '@radix-ui/react-slot';
import {
  Controller,
  FormProvider,
  useFormContext,
  type ControllerProps,
  type FieldPath,
  type FieldValues,
} from 'react-hook-form';
import { Label } from '@/components/ui/label';
import { cn } from '@/lib/utils';

const Form = FormProvider;

type FormFieldContextValue<
  TFieldValues extends FieldValues = FieldValues,
  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
> = {
  name: TName;
};

const FormFieldContext = React.createContext<FormFieldContextValue | null>(
  null,
);

const FormField = <
  TFieldValues extends FieldValues = FieldValues,
  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
>({
  ...props
}: ControllerProps<TFieldValues, TName>) => {
  return (
    <FormFieldContext.Provider value={{ name: props.name }}>
      <Controller {...props} />
    </FormFieldContext.Provider>
  );
};

const useFormField = () => {
  const fieldContext = React.useContext(FormFieldContext);
  const itemContext = React.useContext(FormItemContext);
  const { getFieldState, formState } = useFormContext();

  if (!fieldContext) {
    throw new Error('useFormField should be used within <FormField>');
  }

  if (!itemContext) {
    throw new Error('useFormField should be used within <FormItem>');
  }

  const fieldState = getFieldState(fieldContext.name, formState);

  const { id } = itemContext;

  return {
    id,
    name: fieldContext.name,
    formItemId: `${id}-form-item`,
    formDescriptionId: `${id}-form-item-description`,
    formMessageId: `${id}-form-item-message`,
    ...fieldState,
  };
};

type FormItemContextValue = {
  id: string;
};

const FormItemContext = React.createContext<FormItemContextValue | null>(null);

const FormItem = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => {
  const id = React.useId();

  return (
    <FormItemContext.Provider value={{ id }}>
      <div ref={ref} className={cn('space-y-2', className)} {...props} />
    </FormItemContext.Provider>
  );
});
FormItem.displayName = 'FormItem';

const FormLabel = React.forwardRef<
  React.ElementRef<typeof LabelPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof LabelPrimitive.Root>
>(({ className, ...props }, ref) => {
  const { error, formItemId } = useFormField();

  return (
    <Label
      ref={ref}
      className={cn(error && 'text-destructive', className)}
      htmlFor={formItemId}
      {...props}
    />
  );
});
FormLabel.displayName = 'FormLabel';

const FormControl = React.forwardRef<
  React.ElementRef<typeof Slot>,
  React.ComponentPropsWithoutRef<typeof Slot>
>(({ ...props }, ref) => {
  const { error, formItemId, formDescriptionId, formMessageId } =
    useFormField();

  return (
    <Slot
      ref={ref}
      id={formItemId}
      aria-describedby={
        !error
          ? `${formDescriptionId}`
          : `${formDescriptionId} ${formMessageId}`
      }
      aria-invalid={!!error}
      {...props}
    />
  );
});
FormControl.displayName = 'FormControl';

const FormDescription = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLParagraphElement>
>(({ className, ...props }, ref) => {
  const { formDescriptionId } = useFormField();

  return (
    <p
      ref={ref}
      id={formDescriptionId}
      className={cn('text-[0.8rem] text-muted-foreground', className)}
      {...props}
    />
  );
});
FormDescription.displayName = 'FormDescription';

const FormMessage = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLParagraphElement>
>(({ className, children, ...props }, ref) => {
  const { error, formMessageId } = useFormField();
  const body = error ? String(error?.message ?? '') : children;

  if (!body) {
    return null;
  }

  return (
    <p
      ref={ref}
      id={formMessageId}
      className={cn('text-[0.8rem] font-medium text-destructive', className)}
      {...props}
    >
      {body}
    </p>
  );
});
FormMessage.displayName = 'FormMessage';

export {
  useFormField,
  Form,
  FormItem,
  FormLabel,
  FormControl,
  FormDescription,
  FormMessage,
  FormField,
};

```

---

### `frontend/src/components/ui/hover-card.tsx`

```tsx
import * as React from 'react';
import * as HoverCardPrimitive from '@radix-ui/react-hover-card';
import { cn } from '@/lib/utils';

const HoverCard = HoverCardPrimitive.Root;

const HoverCardTrigger = HoverCardPrimitive.Trigger;

const HoverCardContent = React.forwardRef<
  React.ElementRef<typeof HoverCardPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof HoverCardPrimitive.Content>
>(({ className, align = 'center', sideOffset = 4, ...props }, ref) => (
  <HoverCardPrimitive.Content
    ref={ref}
    align={align}
    sideOffset={sideOffset}
    className={cn(
      'z-50 w-64 rounded-md border bg-popover p-4 text-popover-foreground shadow-md outline-none data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-hover-card-content-transform-origin]',
      className,
    )}
    {...props}
  />
));
HoverCardContent.displayName = HoverCardPrimitive.Content.displayName;

export { HoverCard, HoverCardTrigger, HoverCardContent };

```

---

### `frontend/src/components/ui/input-group.tsx`

```tsx
import * as React from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

function InputGroup({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="input-group"
      role="group"
      className={cn(
        'group/input-group border-input dark:bg-input/30 shadow-xs relative flex w-full items-center rounded-md border outline-none transition-[color,box-shadow]',
        'h-9 has-[>textarea]:h-auto',

        // Variants based on alignment.
        'has-[>[data-align=inline-start]]:[&>input]:pl-2',
        'has-[>[data-align=inline-end]]:[&>input]:pr-2',
        'has-[>[data-align=block-start]]:h-auto has-[>[data-align=block-start]]:flex-col has-[>[data-align=block-start]]:[&>input]:pb-3',
        'has-[>[data-align=block-end]]:h-auto has-[>[data-align=block-end]]:flex-col has-[>[data-align=block-end]]:[&>input]:pt-3',

        // Focus state.
        'has-[[data-slot=input-group-control]:focus-visible]:ring-ring has-[[data-slot=input-group-control]:focus-visible]:ring-1',

        // Error state.
        'has-[[data-slot][aria-invalid=true]]:ring-destructive/20 has-[[data-slot][aria-invalid=true]]:border-destructive dark:has-[[data-slot][aria-invalid=true]]:ring-destructive/40',

        className,
      )}
      {...props}
    />
  );
}

const inputGroupAddonVariants = cva(
  "text-muted-foreground flex h-auto cursor-text select-none items-center justify-center gap-2 py-1.5 text-sm font-medium group-data-[disabled=true]/input-group:opacity-50 [&>kbd]:rounded-[calc(var(--radius)-5px)] [&>svg:not([class*='size-'])]:size-4",
  {
    variants: {
      align: {
        'inline-start':
          'order-first pl-3 has-[>button]:ml-[-0.45rem] has-[>kbd]:ml-[-0.35rem]',
        'inline-end':
          'order-last pr-3 has-[>button]:mr-[-0.4rem] has-[>kbd]:mr-[-0.35rem]',
        'block-start':
          '[.border-b]:pb-3 order-first w-full justify-start px-3 pt-3 group-has-[>input]/input-group:pt-2.5',
        'block-end':
          '[.border-t]:pt-3 order-last w-full justify-start px-3 pb-3 group-has-[>input]/input-group:pb-2.5',
      },
    },
    defaultVariants: {
      align: 'inline-start',
    },
  },
);

function InputGroupAddon({
  className,
  align = 'inline-start',
  ...props
}: React.ComponentProps<'div'> & VariantProps<typeof inputGroupAddonVariants>) {
  return (
    <div
      role="group"
      data-slot="input-group-addon"
      data-align={align}
      className={cn(inputGroupAddonVariants({ align }), className)}
      onClick={(e) => {
        if ((e.target as HTMLElement).closest('button')) {
          return;
        }
        e.currentTarget.parentElement?.querySelector('input')?.focus();
      }}
      {...props}
    />
  );
}

const inputGroupButtonVariants = cva(
  'flex items-center gap-2 text-sm shadow-none',
  {
    variants: {
      size: {
        xs: "h-6 gap-1 rounded-[calc(var(--radius)-5px)] px-2 has-[>svg]:px-2 [&>svg:not([class*='size-'])]:size-3.5",
        sm: 'h-8 gap-1.5 rounded-md px-2.5 has-[>svg]:px-2.5',
        'icon-xs':
          'size-6 rounded-[calc(var(--radius)-5px)] p-0 has-[>svg]:p-0',
        'icon-sm': 'size-8 p-0 has-[>svg]:p-0',
      },
    },
    defaultVariants: {
      size: 'xs',
    },
  },
);

function InputGroupButton({
  className,
  type = 'button',
  variant = 'ghost',
  size = 'xs',
  ...props
}: Omit<React.ComponentProps<typeof Button>, 'size'> &
  VariantProps<typeof inputGroupButtonVariants>) {
  return (
    <Button
      type={type}
      data-size={size}
      variant={variant}
      className={cn(inputGroupButtonVariants({ size }), className)}
      {...props}
    />
  );
}

function InputGroupText({ className, ...props }: React.ComponentProps<'span'>) {
  return (
    <span
      className={cn(
        "text-muted-foreground flex items-center gap-2 text-sm [&_svg:not([class*='size-'])]:size-4 [&_svg]:pointer-events-none",
        className,
      )}
      {...props}
    />
  );
}

function InputGroupInput({
  className,
  ...props
}: React.ComponentProps<'input'>) {
  return (
    <Input
      data-slot="input-group-control"
      className={cn(
        'flex-1 rounded-none border-0 bg-transparent shadow-none focus-visible:ring-0 dark:bg-transparent',
        className,
      )}
      {...props}
    />
  );
}

function InputGroupTextarea({
  className,
  ...props
}: React.ComponentProps<'textarea'>) {
  return (
    <Textarea
      data-slot="input-group-control"
      className={cn(
        'flex-1 resize-none rounded-none border-0 bg-transparent py-3 shadow-none focus-visible:ring-0 dark:bg-transparent',
        className,
      )}
      {...props}
    />
  );
}

export {
  InputGroup,
  InputGroupAddon,
  InputGroupButton,
  InputGroupText,
  InputGroupInput,
  InputGroupTextarea,
};

```

---

### `frontend/src/components/ui/input-otp.tsx`

```tsx
import * as React from 'react';
import { cn } from '@/lib/utils';
import { OTPInput, OTPInputContext } from 'input-otp';
import { Minus } from 'lucide-react';

const InputOTP = React.forwardRef<
  React.ElementRef<typeof OTPInput>,
  React.ComponentPropsWithoutRef<typeof OTPInput>
>(({ className, containerClassName, ...props }, ref) => (
  <OTPInput
    ref={ref}
    containerClassName={cn(
      'flex items-center gap-2 has-[:disabled]:opacity-50',
      containerClassName,
    )}
    className={cn('disabled:cursor-not-allowed', className)}
    {...props}
  />
));
InputOTP.displayName = 'InputOTP';

const InputOTPGroup = React.forwardRef<
  React.ElementRef<'div'>,
  React.ComponentPropsWithoutRef<'div'>
>(({ className, ...props }, ref) => (
  <div ref={ref} className={cn('flex items-center', className)} {...props} />
));
InputOTPGroup.displayName = 'InputOTPGroup';

const InputOTPSlot = React.forwardRef<
  React.ElementRef<'div'>,
  React.ComponentPropsWithoutRef<'div'> & { index: number }
>(({ index, className, ...props }, ref) => {
  const inputOTPContext = React.useContext(OTPInputContext);
  const { char, hasFakeCaret, isActive } = inputOTPContext.slots[index];

  return (
    <div
      ref={ref}
      className={cn(
        'relative flex h-9 w-9 items-center justify-center border-y border-r border-input text-sm shadow-sm transition-all first:rounded-l-md first:border-l last:rounded-r-md',
        isActive && 'z-10 ring-1 ring-ring',
        className,
      )}
      {...props}
    >
      {char}
      {hasFakeCaret && (
        <div className="pointer-events-none absolute inset-0 flex items-center justify-center">
          <div className="h-4 w-px animate-caret-blink bg-foreground duration-1000" />
        </div>
      )}
    </div>
  );
});
InputOTPSlot.displayName = 'InputOTPSlot';

const InputOTPSeparator = React.forwardRef<
  React.ElementRef<'div'>,
  React.ComponentPropsWithoutRef<'div'>
>(({ ...props }, ref) => (
  <div ref={ref} role="separator" {...props}>
    <Minus />
  </div>
));
InputOTPSeparator.displayName = 'InputOTPSeparator';

export { InputOTP, InputOTPGroup, InputOTPSlot, InputOTPSeparator };

```

---

### `frontend/src/components/ui/input.tsx`

```tsx
import * as React from 'react';
import { cn } from '@/lib/utils';

const Input = React.forwardRef<HTMLInputElement, React.ComponentProps<'input'>>(
  ({ className, type, ...props }, ref) => {
    return (
      <input
        type={type}
        className={cn(
          'flex h-9 w-full rounded-md border border-input bg-transparent px-3 py-1 text-base shadow-sm transition-colors file:border-0 file:bg-transparent file:text-sm file:font-medium file:text-foreground placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50 md:text-sm',
          className,
        )}
        ref={ref}
        {...props}
      />
    );
  },
);
Input.displayName = 'Input';

export { Input };

```

---

### `frontend/src/components/ui/item.tsx`

```tsx
import * as React from 'react';
import { Slot } from '@radix-ui/react-slot';
import { Separator } from '@/components/ui/separator';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

function ItemGroup({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      role="list"
      data-slot="item-group"
      className={cn('group/item-group flex flex-col', className)}
      {...props}
    />
  );
}

function ItemSeparator({
  className,
  ...props
}: React.ComponentProps<typeof Separator>) {
  return (
    <Separator
      data-slot="item-separator"
      orientation="horizontal"
      className={cn('my-0', className)}
      {...props}
    />
  );
}

const itemVariants = cva(
  'group/item [a]:hover:bg-accent/50 focus-visible:border-ring focus-visible:ring-ring/50 [a]:transition-colors flex flex-wrap items-center rounded-md border border-transparent text-sm outline-none transition-colors duration-100 focus-visible:ring-[3px]',
  {
    variants: {
      variant: {
        default: 'bg-transparent',
        outline: 'border-border',
        muted: 'bg-muted/50',
      },
      size: {
        default: 'gap-4 p-4 ',
        sm: 'gap-2.5 px-4 py-3',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  },
);

function Item({
  className,
  variant = 'default',
  size = 'default',
  asChild = false,
  ...props
}: React.ComponentProps<'div'> &
  VariantProps<typeof itemVariants> & { asChild?: boolean }) {
  const Comp = asChild ? Slot : 'div';
  return (
    <Comp
      data-slot="item"
      data-variant={variant}
      data-size={size}
      className={cn(itemVariants({ variant, size, className }))}
      {...props}
    />
  );
}

const itemMediaVariants = cva(
  'flex shrink-0 items-center justify-center gap-2 group-has-[[data-slot=item-description]]/item:translate-y-0.5 group-has-[[data-slot=item-description]]/item:self-start [&_svg]:pointer-events-none',
  {
    variants: {
      variant: {
        default: 'bg-transparent',
        icon: "bg-muted size-8 rounded-sm border [&_svg:not([class*='size-'])]:size-4",
        image:
          'size-10 overflow-hidden rounded-sm [&_img]:size-full [&_img]:object-cover',
      },
    },
    defaultVariants: {
      variant: 'default',
    },
  },
);

function ItemMedia({
  className,
  variant = 'default',
  ...props
}: React.ComponentProps<'div'> & VariantProps<typeof itemMediaVariants>) {
  return (
    <div
      data-slot="item-media"
      data-variant={variant}
      className={cn(itemMediaVariants({ variant, className }))}
      {...props}
    />
  );
}

function ItemContent({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="item-content"
      className={cn(
        'flex flex-1 flex-col gap-1 [&+[data-slot=item-content]]:flex-none',
        className,
      )}
      {...props}
    />
  );
}

function ItemTitle({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="item-title"
      className={cn(
        'flex w-fit items-center gap-2 text-sm font-medium leading-snug',
        className,
      )}
      {...props}
    />
  );
}

function ItemDescription({ className, ...props }: React.ComponentProps<'p'>) {
  return (
    <p
      data-slot="item-description"
      className={cn(
        'text-muted-foreground line-clamp-2 text-balance text-sm font-normal leading-normal',
        '[&>a:hover]:text-primary [&>a]:underline [&>a]:underline-offset-4',
        className,
      )}
      {...props}
    />
  );
}

function ItemActions({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="item-actions"
      className={cn('flex items-center gap-2', className)}
      {...props}
    />
  );
}

function ItemHeader({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="item-header"
      className={cn(
        'flex basis-full items-center justify-between gap-2',
        className,
      )}
      {...props}
    />
  );
}

function ItemFooter({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="item-footer"
      className={cn(
        'flex basis-full items-center justify-between gap-2',
        className,
      )}
      {...props}
    />
  );
}

export {
  Item,
  ItemMedia,
  ItemContent,
  ItemActions,
  ItemGroup,
  ItemSeparator,
  ItemTitle,
  ItemDescription,
  ItemHeader,
  ItemFooter,
};

```

---

### `frontend/src/components/ui/kbd.tsx`

```tsx
import { cn } from '@/lib/utils';

function Kbd({ className, ...props }: React.ComponentProps<'kbd'>) {
  return (
    <kbd
      data-slot="kbd"
      className={cn(
        'bg-muted text-muted-foreground pointer-events-none inline-flex h-5 w-fit min-w-5 select-none items-center justify-center gap-1 rounded-sm px-1 font-sans text-xs font-medium',
        "[&_svg:not([class*='size-'])]:size-3",
        '[[data-slot=tooltip-content]_&]:bg-background/20 [[data-slot=tooltip-content]_&]:text-background dark:[[data-slot=tooltip-content]_&]:bg-background/10',
        className,
      )}
      {...props}
    />
  );
}

function KbdGroup({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <kbd
      data-slot="kbd-group"
      className={cn('inline-flex items-center gap-1', className)}
      {...props}
    />
  );
}

export { Kbd, KbdGroup };

```

---

### `frontend/src/components/ui/label.tsx`

```tsx
'use client';

import * as React from 'react';
import * as LabelPrimitive from '@radix-ui/react-label';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

const labelVariants = cva(
  'text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70',
);

const Label = React.forwardRef<
  React.ElementRef<typeof LabelPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof LabelPrimitive.Root> &
    VariantProps<typeof labelVariants>
>(({ className, ...props }, ref) => (
  <LabelPrimitive.Root
    ref={ref}
    className={cn(labelVariants(), className)}
    {...props}
  />
));
Label.displayName = LabelPrimitive.Root.displayName;

export { Label };

```

---

### `frontend/src/components/ui/menubar.tsx`

```tsx
import * as React from 'react';
import * as MenubarPrimitive from '@radix-ui/react-menubar';
import { cn } from '@/lib/utils';
import { Check, ChevronRight, Circle } from 'lucide-react';

function MenubarMenu({
  ...props
}: React.ComponentProps<typeof MenubarPrimitive.Menu>) {
  return <MenubarPrimitive.Menu {...props} />;
}

function MenubarGroup({
  ...props
}: React.ComponentProps<typeof MenubarPrimitive.Group>) {
  return <MenubarPrimitive.Group {...props} />;
}

function MenubarPortal({
  ...props
}: React.ComponentProps<typeof MenubarPrimitive.Portal>) {
  return <MenubarPrimitive.Portal {...props} />;
}

function MenubarRadioGroup({
  ...props
}: React.ComponentProps<typeof MenubarPrimitive.RadioGroup>) {
  return <MenubarPrimitive.RadioGroup {...props} />;
}

function MenubarSub({
  ...props
}: React.ComponentProps<typeof MenubarPrimitive.Sub>) {
  return <MenubarPrimitive.Sub data-slot="menubar-sub" {...props} />;
}

const Menubar = React.forwardRef<
  React.ElementRef<typeof MenubarPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Root>
>(({ className, ...props }, ref) => (
  <MenubarPrimitive.Root
    ref={ref}
    className={cn(
      'flex h-9 items-center space-x-1 rounded-md border bg-background p-1 shadow-sm',
      className,
    )}
    {...props}
  />
));
Menubar.displayName = MenubarPrimitive.Root.displayName;

const MenubarTrigger = React.forwardRef<
  React.ElementRef<typeof MenubarPrimitive.Trigger>,
  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Trigger>
>(({ className, ...props }, ref) => (
  <MenubarPrimitive.Trigger
    ref={ref}
    className={cn(
      'flex cursor-default select-none items-center rounded-sm px-3 py-1 text-sm font-medium outline-none focus:bg-accent focus:text-accent-foreground data-[state=open]:bg-accent data-[state=open]:text-accent-foreground',
      className,
    )}
    {...props}
  />
));
MenubarTrigger.displayName = MenubarPrimitive.Trigger.displayName;

const MenubarSubTrigger = React.forwardRef<
  React.ElementRef<typeof MenubarPrimitive.SubTrigger>,
  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.SubTrigger> & {
    inset?: boolean;
  }
>(({ className, inset, children, ...props }, ref) => (
  <MenubarPrimitive.SubTrigger
    ref={ref}
    className={cn(
      'flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[state=open]:bg-accent data-[state=open]:text-accent-foreground',
      inset && 'pl-8',
      className,
    )}
    {...props}
  >
    {children}
    <ChevronRight className="ml-auto h-4 w-4" />
  </MenubarPrimitive.SubTrigger>
));
MenubarSubTrigger.displayName = MenubarPrimitive.SubTrigger.displayName;

const MenubarSubContent = React.forwardRef<
  React.ElementRef<typeof MenubarPrimitive.SubContent>,
  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.SubContent>
>(({ className, ...props }, ref) => (
  <MenubarPrimitive.SubContent
    ref={ref}
    className={cn(
      'z-50 min-w-[8rem] overflow-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-lg data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-menubar-content-transform-origin]',
      className,
    )}
    {...props}
  />
));
MenubarSubContent.displayName = MenubarPrimitive.SubContent.displayName;

const MenubarContent = React.forwardRef<
  React.ElementRef<typeof MenubarPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Content>
>(
  (
    { className, align = 'start', alignOffset = -4, sideOffset = 8, ...props },
    ref,
  ) => (
    <MenubarPrimitive.Portal>
      <MenubarPrimitive.Content
        ref={ref}
        align={align}
        alignOffset={alignOffset}
        sideOffset={sideOffset}
        className={cn(
          'z-50 min-w-[12rem] overflow-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-md data-[state=open]:animate-in data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-menubar-content-transform-origin]',
          className,
        )}
        {...props}
      />
    </MenubarPrimitive.Portal>
  ),
);
MenubarContent.displayName = MenubarPrimitive.Content.displayName;

const MenubarItem = React.forwardRef<
  React.ElementRef<typeof MenubarPrimitive.Item>,
  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Item> & {
    inset?: boolean;
  }
>(({ className, inset, ...props }, ref) => (
  <MenubarPrimitive.Item
    ref={ref}
    className={cn(
      'relative flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
      inset && 'pl-8',
      className,
    )}
    {...props}
  />
));
MenubarItem.displayName = MenubarPrimitive.Item.displayName;

const MenubarCheckboxItem = React.forwardRef<
  React.ElementRef<typeof MenubarPrimitive.CheckboxItem>,
  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.CheckboxItem>
>(({ className, children, checked, ...props }, ref) => (
  <MenubarPrimitive.CheckboxItem
    ref={ref}
    className={cn(
      'relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
      className,
    )}
    checked={checked}
    {...props}
  >
    <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
      <MenubarPrimitive.ItemIndicator>
        <Check className="h-4 w-4" />
      </MenubarPrimitive.ItemIndicator>
    </span>
    {children}
  </MenubarPrimitive.CheckboxItem>
));
MenubarCheckboxItem.displayName = MenubarPrimitive.CheckboxItem.displayName;

const MenubarRadioItem = React.forwardRef<
  React.ElementRef<typeof MenubarPrimitive.RadioItem>,
  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.RadioItem>
>(({ className, children, ...props }, ref) => (
  <MenubarPrimitive.RadioItem
    ref={ref}
    className={cn(
      'relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
      className,
    )}
    {...props}
  >
    <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
      <MenubarPrimitive.ItemIndicator>
        <Circle className="h-4 w-4 fill-current" />
      </MenubarPrimitive.ItemIndicator>
    </span>
    {children}
  </MenubarPrimitive.RadioItem>
));
MenubarRadioItem.displayName = MenubarPrimitive.RadioItem.displayName;

const MenubarLabel = React.forwardRef<
  React.ElementRef<typeof MenubarPrimitive.Label>,
  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Label> & {
    inset?: boolean;
  }
>(({ className, inset, ...props }, ref) => (
  <MenubarPrimitive.Label
    ref={ref}
    className={cn(
      'px-2 py-1.5 text-sm font-semibold',
      inset && 'pl-8',
      className,
    )}
    {...props}
  />
));
MenubarLabel.displayName = MenubarPrimitive.Label.displayName;

const MenubarSeparator = React.forwardRef<
  React.ElementRef<typeof MenubarPrimitive.Separator>,
  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Separator>
>(({ className, ...props }, ref) => (
  <MenubarPrimitive.Separator
    ref={ref}
    className={cn('-mx-1 my-1 h-px bg-muted', className)}
    {...props}
  />
));
MenubarSeparator.displayName = MenubarPrimitive.Separator.displayName;

const MenubarShortcut = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLSpanElement>) => {
  return (
    <span
      className={cn(
        'ml-auto text-xs tracking-widest text-muted-foreground',
        className,
      )}
      {...props}
    />
  );
};
MenubarShortcut.displayname = 'MenubarShortcut';

export {
  Menubar,
  MenubarMenu,
  MenubarTrigger,
  MenubarContent,
  MenubarItem,
  MenubarSeparator,
  MenubarLabel,
  MenubarCheckboxItem,
  MenubarRadioGroup,
  MenubarRadioItem,
  MenubarPortal,
  MenubarSubContent,
  MenubarSubTrigger,
  MenubarGroup,
  MenubarSub,
  MenubarShortcut,
};

```

---

### `frontend/src/components/ui/navigation-menu.tsx`

```tsx
import * as React from 'react';
import * as NavigationMenuPrimitive from '@radix-ui/react-navigation-menu';
import { cn } from '@/lib/utils';
import { cva } from 'class-variance-authority';
import { ChevronDown } from 'lucide-react';

const NavigationMenu = React.forwardRef<
  React.ElementRef<typeof NavigationMenuPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.Root>
>(({ className, children, ...props }, ref) => (
  <NavigationMenuPrimitive.Root
    ref={ref}
    className={cn(
      'relative z-10 flex max-w-max flex-1 items-center justify-center',
      className,
    )}
    {...props}
  >
    {children}
    <NavigationMenuViewport />
  </NavigationMenuPrimitive.Root>
));
NavigationMenu.displayName = NavigationMenuPrimitive.Root.displayName;

const NavigationMenuList = React.forwardRef<
  React.ElementRef<typeof NavigationMenuPrimitive.List>,
  React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.List>
>(({ className, ...props }, ref) => (
  <NavigationMenuPrimitive.List
    ref={ref}
    className={cn(
      'group flex flex-1 list-none items-center justify-center space-x-1',
      className,
    )}
    {...props}
  />
));
NavigationMenuList.displayName = NavigationMenuPrimitive.List.displayName;

const NavigationMenuItem = NavigationMenuPrimitive.Item;

const navigationMenuTriggerStyle = cva(
  'group inline-flex h-9 w-max items-center justify-center rounded-md bg-background px-4 py-2 text-sm font-medium transition-colors hover:bg-accent hover:text-accent-foreground focus:bg-accent focus:text-accent-foreground focus:outline-none disabled:pointer-events-none disabled:opacity-50 data-[state=open]:text-accent-foreground data-[state=open]:bg-accent/50 data-[state=open]:hover:bg-accent data-[state=open]:focus:bg-accent',
);

const NavigationMenuTrigger = React.forwardRef<
  React.ElementRef<typeof NavigationMenuPrimitive.Trigger>,
  React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.Trigger>
>(({ className, children, ...props }, ref) => (
  <NavigationMenuPrimitive.Trigger
    ref={ref}
    className={cn(navigationMenuTriggerStyle(), 'group', className)}
    {...props}
  >
    {children}{' '}
    <ChevronDown
      className="relative top-[1px] ml-1 h-3 w-3 transition duration-300 group-data-[state=open]:rotate-180"
      aria-hidden="true"
    />
  </NavigationMenuPrimitive.Trigger>
));
NavigationMenuTrigger.displayName = NavigationMenuPrimitive.Trigger.displayName;

const NavigationMenuContent = React.forwardRef<
  React.ElementRef<typeof NavigationMenuPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.Content>
>(({ className, ...props }, ref) => (
  <NavigationMenuPrimitive.Content
    ref={ref}
    className={cn(
      'left-0 top-0 w-full data-[motion^=from-]:animate-in data-[motion^=to-]:animate-out data-[motion^=from-]:fade-in data-[motion^=to-]:fade-out data-[motion=from-end]:slide-in-from-right-52 data-[motion=from-start]:slide-in-from-left-52 data-[motion=to-end]:slide-out-to-right-52 data-[motion=to-start]:slide-out-to-left-52 md:absolute md:w-auto ',
      className,
    )}
    {...props}
  />
));
NavigationMenuContent.displayName = NavigationMenuPrimitive.Content.displayName;

const NavigationMenuLink = NavigationMenuPrimitive.Link;

const NavigationMenuViewport = React.forwardRef<
  React.ElementRef<typeof NavigationMenuPrimitive.Viewport>,
  React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.Viewport>
>(({ className, ...props }, ref) => (
  <div className={cn('absolute left-0 top-full flex justify-center')}>
    <NavigationMenuPrimitive.Viewport
      className={cn(
        'origin-top-center relative mt-1.5 h-[var(--radix-navigation-menu-viewport-height)] w-full overflow-hidden rounded-md border bg-popover text-popover-foreground shadow data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-90 md:w-[var(--radix-navigation-menu-viewport-width)]',
        className,
      )}
      ref={ref}
      {...props}
    />
  </div>
));
NavigationMenuViewport.displayName =
  NavigationMenuPrimitive.Viewport.displayName;

const NavigationMenuIndicator = React.forwardRef<
  React.ElementRef<typeof NavigationMenuPrimitive.Indicator>,
  React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.Indicator>
>(({ className, ...props }, ref) => (
  <NavigationMenuPrimitive.Indicator
    ref={ref}
    className={cn(
      'top-full z-[1] flex h-1.5 items-end justify-center overflow-hidden data-[state=visible]:animate-in data-[state=hidden]:animate-out data-[state=hidden]:fade-out data-[state=visible]:fade-in',
      className,
    )}
    {...props}
  >
    <div className="relative top-[60%] h-2 w-2 rotate-45 rounded-tl-sm bg-border shadow-md" />
  </NavigationMenuPrimitive.Indicator>
));
NavigationMenuIndicator.displayName =
  NavigationMenuPrimitive.Indicator.displayName;

export {
  navigationMenuTriggerStyle,
  NavigationMenu,
  NavigationMenuList,
  NavigationMenuItem,
  NavigationMenuContent,
  NavigationMenuTrigger,
  NavigationMenuLink,
  NavigationMenuIndicator,
  NavigationMenuViewport,
};

```

---

### `frontend/src/components/ui/pagination.tsx`

```tsx
import * as React from 'react';
import { ButtonProps, buttonVariants } from '@/components/ui/button';
import { cn } from '@/lib/utils';
import { ChevronLeft, ChevronRight, MoreHorizontal } from 'lucide-react';

const Pagination = ({ className, ...props }: React.ComponentProps<'nav'>) => (
  <nav
    role="navigation"
    aria-label="pagination"
    className={cn('mx-auto flex w-full justify-center', className)}
    {...props}
  />
);
Pagination.displayName = 'Pagination';

const PaginationContent = React.forwardRef<
  HTMLUListElement,
  React.ComponentProps<'ul'>
>(({ className, ...props }, ref) => (
  <ul
    ref={ref}
    className={cn('flex flex-row items-center gap-1', className)}
    {...props}
  />
));
PaginationContent.displayName = 'PaginationContent';

const PaginationItem = React.forwardRef<
  HTMLLIElement,
  React.ComponentProps<'li'>
>(({ className, ...props }, ref) => (
  <li ref={ref} className={cn('', className)} {...props} />
));
PaginationItem.displayName = 'PaginationItem';

type PaginationLinkProps = {
  isActive?: boolean;
} & Pick<ButtonProps, 'size'> &
  React.ComponentProps<'a'>;

const PaginationLink = ({
  className,
  isActive,
  size = 'icon',
  ...props
}: PaginationLinkProps) => (
  <a
    aria-current={isActive ? 'page' : undefined}
    className={cn(
      buttonVariants({
        variant: isActive ? 'outline' : 'ghost',
        size,
      }),
      className,
    )}
    {...props}
  />
);
PaginationLink.displayName = 'PaginationLink';

const PaginationPrevious = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to previous page"
    size="default"
    className={cn('gap-1 pl-2.5', className)}
    {...props}
  >
    <ChevronLeft className="h-4 w-4" />
    <span>Previous</span>
  </PaginationLink>
);
PaginationPrevious.displayName = 'PaginationPrevious';

const PaginationNext = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to next page"
    size="default"
    className={cn('gap-1 pr-2.5', className)}
    {...props}
  >
    <span>Next</span>
    <ChevronRight className="h-4 w-4" />
  </PaginationLink>
);
PaginationNext.displayName = 'PaginationNext';

const PaginationEllipsis = ({
  className,
  ...props
}: React.ComponentProps<'span'>) => (
  <span
    aria-hidden
    className={cn('flex h-9 w-9 items-center justify-center', className)}
    {...props}
  >
    <MoreHorizontal className="h-4 w-4" />
    <span className="sr-only">More pages</span>
  </span>
);
PaginationEllipsis.displayName = 'PaginationEllipsis';

export {
  Pagination,
  PaginationContent,
  PaginationLink,
  PaginationItem,
  PaginationPrevious,
  PaginationNext,
  PaginationEllipsis,
};

```

---

### `frontend/src/components/ui/popover.tsx`

```tsx
import * as React from 'react';
import * as PopoverPrimitive from '@radix-ui/react-popover';
import { cn } from '@/lib/utils';

const Popover = PopoverPrimitive.Root;

const PopoverTrigger = PopoverPrimitive.Trigger;

const PopoverAnchor = PopoverPrimitive.Anchor;

const PopoverContent = React.forwardRef<
  React.ElementRef<typeof PopoverPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof PopoverPrimitive.Content>
>(({ className, align = 'center', sideOffset = 4, ...props }, ref) => (
  <PopoverPrimitive.Portal>
    <PopoverPrimitive.Content
      ref={ref}
      align={align}
      sideOffset={sideOffset}
      className={cn(
        'z-50 w-72 rounded-md border bg-popover p-4 text-popover-foreground shadow-md outline-none data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-popover-content-transform-origin]',
        className,
      )}
      {...props}
    />
  </PopoverPrimitive.Portal>
));
PopoverContent.displayName = PopoverPrimitive.Content.displayName;

export { Popover, PopoverTrigger, PopoverContent, PopoverAnchor };

```

---

### `frontend/src/components/ui/progress.tsx`

```tsx
'use client';

import * as React from 'react';
import * as ProgressPrimitive from '@radix-ui/react-progress';
import { cn } from '@/lib/utils';

const Progress = React.forwardRef<
  React.ElementRef<typeof ProgressPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof ProgressPrimitive.Root>
>(({ className, value, ...props }, ref) => (
  <ProgressPrimitive.Root
    ref={ref}
    className={cn(
      'relative h-2 w-full overflow-hidden rounded-full bg-primary/20',
      className,
    )}
    {...props}
  >
    <ProgressPrimitive.Indicator
      className="h-full w-full flex-1 bg-primary transition-all"
      style={{ transform: `translateX(-${100 - (value || 0)}%)` }}
    />
  </ProgressPrimitive.Root>
));
Progress.displayName = ProgressPrimitive.Root.displayName;

export { Progress };

```

---

### `frontend/src/components/ui/radio-group.tsx`

```tsx
import * as React from 'react';
import * as RadioGroupPrimitive from '@radix-ui/react-radio-group';
import { cn } from '@/lib/utils';
import { Circle } from 'lucide-react';

const RadioGroup = React.forwardRef<
  React.ElementRef<typeof RadioGroupPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof RadioGroupPrimitive.Root>
>(({ className, ...props }, ref) => {
  return (
    <RadioGroupPrimitive.Root
      className={cn('grid gap-2', className)}
      {...props}
      ref={ref}
    />
  );
});
RadioGroup.displayName = RadioGroupPrimitive.Root.displayName;

const RadioGroupItem = React.forwardRef<
  React.ElementRef<typeof RadioGroupPrimitive.Item>,
  React.ComponentPropsWithoutRef<typeof RadioGroupPrimitive.Item>
>(({ className, ...props }, ref) => {
  return (
    <RadioGroupPrimitive.Item
      ref={ref}
      className={cn(
        'aspect-square h-4 w-4 rounded-full border border-primary text-primary shadow focus:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50',
        className,
      )}
      {...props}
    >
      <RadioGroupPrimitive.Indicator className="flex items-center justify-center">
        <Circle className="h-3.5 w-3.5 fill-primary" />
      </RadioGroupPrimitive.Indicator>
    </RadioGroupPrimitive.Item>
  );
});
RadioGroupItem.displayName = RadioGroupPrimitive.Item.displayName;

export { RadioGroup, RadioGroupItem };

```

---

### `frontend/src/components/ui/resizable.tsx`

```tsx
'use client';

import * as ResizablePrimitive from 'react-resizable-panels';
import { cn } from '@/lib/utils';
import { GripVertical } from 'lucide-react';

const ResizablePanelGroup = ({
  className,
  ...props
}: React.ComponentProps<typeof ResizablePrimitive.PanelGroup>) => (
  <ResizablePrimitive.PanelGroup
    className={cn(
      'flex h-full w-full data-[panel-group-direction=vertical]:flex-col',
      className,
    )}
    {...props}
  />
);

const ResizablePanel = ResizablePrimitive.Panel;

const ResizableHandle = ({
  withHandle,
  className,
  ...props
}: React.ComponentProps<typeof ResizablePrimitive.PanelResizeHandle> & {
  withHandle?: boolean;
}) => (
  <ResizablePrimitive.PanelResizeHandle
    className={cn(
      'relative flex w-px items-center justify-center bg-border after:absolute after:inset-y-0 after:left-1/2 after:w-1 after:-translate-x-1/2 focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring focus-visible:ring-offset-1 data-[panel-group-direction=vertical]:h-px data-[panel-group-direction=vertical]:w-full data-[panel-group-direction=vertical]:after:left-0 data-[panel-group-direction=vertical]:after:h-1 data-[panel-group-direction=vertical]:after:w-full data-[panel-group-direction=vertical]:after:-translate-y-1/2 data-[panel-group-direction=vertical]:after:translate-x-0 [&[data-panel-group-direction=vertical]>div]:rotate-90',
      className,
    )}
    {...props}
  >
    {withHandle && (
      <div className="z-10 flex h-4 w-3 items-center justify-center rounded-sm border bg-border">
        <GripVertical className="h-2.5 w-2.5" />
      </div>
    )}
  </ResizablePrimitive.PanelResizeHandle>
);

export { ResizablePanelGroup, ResizablePanel, ResizableHandle };

```

---

### `frontend/src/components/ui/scroll-area.tsx`

```tsx
import * as React from 'react';
import * as ScrollAreaPrimitive from '@radix-ui/react-scroll-area';
import { cn } from '@/lib/utils';

const ScrollArea = React.forwardRef<
  React.ElementRef<typeof ScrollAreaPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof ScrollAreaPrimitive.Root>
>(({ className, children, ...props }, ref) => (
  <ScrollAreaPrimitive.Root
    ref={ref}
    className={cn('relative overflow-hidden', className)}
    {...props}
  >
    <ScrollAreaPrimitive.Viewport className="h-full w-full rounded-[inherit]">
      {children}
    </ScrollAreaPrimitive.Viewport>
    <ScrollBar />
    <ScrollAreaPrimitive.Corner />
  </ScrollAreaPrimitive.Root>
));
ScrollArea.displayName = ScrollAreaPrimitive.Root.displayName;

const ScrollBar = React.forwardRef<
  React.ElementRef<typeof ScrollAreaPrimitive.ScrollAreaScrollbar>,
  React.ComponentPropsWithoutRef<typeof ScrollAreaPrimitive.ScrollAreaScrollbar>
>(({ className, orientation = 'vertical', ...props }, ref) => (
  <ScrollAreaPrimitive.ScrollAreaScrollbar
    ref={ref}
    orientation={orientation}
    className={cn(
      'flex touch-none select-none transition-colors',
      orientation === 'vertical' &&
        'h-full w-2.5 border-l border-l-transparent p-[1px]',
      orientation === 'horizontal' &&
        'h-2.5 flex-col border-t border-t-transparent p-[1px]',
      className,
    )}
    {...props}
  >
    <ScrollAreaPrimitive.ScrollAreaThumb className="relative flex-1 rounded-full bg-border" />
  </ScrollAreaPrimitive.ScrollAreaScrollbar>
));
ScrollBar.displayName = ScrollAreaPrimitive.ScrollAreaScrollbar.displayName;

export { ScrollArea, ScrollBar };

```

---

### `frontend/src/components/ui/select.tsx`

```tsx
'use client';

import * as React from 'react';
import * as SelectPrimitive from '@radix-ui/react-select';
import { cn } from '@/lib/utils';
import { Check, ChevronDown, ChevronUp } from 'lucide-react';

const Select = SelectPrimitive.Root;

const SelectGroup = SelectPrimitive.Group;

const SelectValue = SelectPrimitive.Value;

const SelectTrigger = React.forwardRef<
  React.ElementRef<typeof SelectPrimitive.Trigger>,
  React.ComponentPropsWithoutRef<typeof SelectPrimitive.Trigger>
>(({ className, children, ...props }, ref) => (
  <SelectPrimitive.Trigger
    ref={ref}
    className={cn(
      'flex h-9 w-full items-center justify-between whitespace-nowrap rounded-md border border-input bg-transparent px-3 py-2 text-sm shadow-sm ring-offset-background data-[placeholder]:text-muted-foreground focus:outline-none focus:ring-1 focus:ring-ring disabled:cursor-not-allowed disabled:opacity-50 [&>span]:line-clamp-1',
      className,
    )}
    {...props}
  >
    {children}
    <SelectPrimitive.Icon asChild>
      <ChevronDown className="h-4 w-4 opacity-50" />
    </SelectPrimitive.Icon>
  </SelectPrimitive.Trigger>
));
SelectTrigger.displayName = SelectPrimitive.Trigger.displayName;

const SelectScrollUpButton = React.forwardRef<
  React.ElementRef<typeof SelectPrimitive.ScrollUpButton>,
  React.ComponentPropsWithoutRef<typeof SelectPrimitive.ScrollUpButton>
>(({ className, ...props }, ref) => (
  <SelectPrimitive.ScrollUpButton
    ref={ref}
    className={cn(
      'flex cursor-default items-center justify-center py-1',
      className,
    )}
    {...props}
  >
    <ChevronUp className="h-4 w-4" />
  </SelectPrimitive.ScrollUpButton>
));
SelectScrollUpButton.displayName = SelectPrimitive.ScrollUpButton.displayName;

const SelectScrollDownButton = React.forwardRef<
  React.ElementRef<typeof SelectPrimitive.ScrollDownButton>,
  React.ComponentPropsWithoutRef<typeof SelectPrimitive.ScrollDownButton>
>(({ className, ...props }, ref) => (
  <SelectPrimitive.ScrollDownButton
    ref={ref}
    className={cn(
      'flex cursor-default items-center justify-center py-1',
      className,
    )}
    {...props}
  >
    <ChevronDown className="h-4 w-4" />
  </SelectPrimitive.ScrollDownButton>
));
SelectScrollDownButton.displayName =
  SelectPrimitive.ScrollDownButton.displayName;

const SelectContent = React.forwardRef<
  React.ElementRef<typeof SelectPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof SelectPrimitive.Content>
>(({ className, children, position = 'popper', ...props }, ref) => (
  <SelectPrimitive.Portal>
    <SelectPrimitive.Content
      ref={ref}
      className={cn(
        'relative z-50 max-h-[--radix-select-content-available-height] min-w-[8rem] overflow-y-auto overflow-x-hidden rounded-md border bg-popover text-popover-foreground shadow-md data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-select-content-transform-origin]',
        position === 'popper' &&
          'data-[side=bottom]:translate-y-1 data-[side=left]:-translate-x-1 data-[side=right]:translate-x-1 data-[side=top]:-translate-y-1',
        className,
      )}
      position={position}
      {...props}
    >
      <SelectScrollUpButton />
      <SelectPrimitive.Viewport
        className={cn(
          'p-1',
          position === 'popper' &&
            'h-[var(--radix-select-trigger-height)] w-full min-w-[var(--radix-select-trigger-width)]',
        )}
      >
        {children}
      </SelectPrimitive.Viewport>
      <SelectScrollDownButton />
    </SelectPrimitive.Content>
  </SelectPrimitive.Portal>
));
SelectContent.displayName = SelectPrimitive.Content.displayName;

const SelectLabel = React.forwardRef<
  React.ElementRef<typeof SelectPrimitive.Label>,
  React.ComponentPropsWithoutRef<typeof SelectPrimitive.Label>
>(({ className, ...props }, ref) => (
  <SelectPrimitive.Label
    ref={ref}
    className={cn('px-2 py-1.5 text-sm font-semibold', className)}
    {...props}
  />
));
SelectLabel.displayName = SelectPrimitive.Label.displayName;

const SelectItem = React.forwardRef<
  React.ElementRef<typeof SelectPrimitive.Item>,
  React.ComponentPropsWithoutRef<typeof SelectPrimitive.Item>
>(({ className, children, ...props }, ref) => (
  <SelectPrimitive.Item
    ref={ref}
    className={cn(
      'relative flex w-full cursor-default select-none items-center rounded-sm py-1.5 pl-2 pr-8 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
      className,
    )}
    {...props}
  >
    <span className="absolute right-2 flex h-3.5 w-3.5 items-center justify-center">
      <SelectPrimitive.ItemIndicator>
        <Check className="h-4 w-4" />
      </SelectPrimitive.ItemIndicator>
    </span>
    <SelectPrimitive.ItemText>{children}</SelectPrimitive.ItemText>
  </SelectPrimitive.Item>
));
SelectItem.displayName = SelectPrimitive.Item.displayName;

const SelectSeparator = React.forwardRef<
  React.ElementRef<typeof SelectPrimitive.Separator>,
  React.ComponentPropsWithoutRef<typeof SelectPrimitive.Separator>
>(({ className, ...props }, ref) => (
  <SelectPrimitive.Separator
    ref={ref}
    className={cn('-mx-1 my-1 h-px bg-muted', className)}
    {...props}
  />
));
SelectSeparator.displayName = SelectPrimitive.Separator.displayName;

export {
  Select,
  SelectGroup,
  SelectValue,
  SelectTrigger,
  SelectContent,
  SelectLabel,
  SelectItem,
  SelectSeparator,
  SelectScrollUpButton,
  SelectScrollDownButton,
};

```

---

### `frontend/src/components/ui/separator.tsx`

```tsx
import * as React from 'react';
import * as SeparatorPrimitive from '@radix-ui/react-separator';
import { cn } from '@/lib/utils';

const Separator = React.forwardRef<
  React.ElementRef<typeof SeparatorPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof SeparatorPrimitive.Root>
>(
  (
    { className, orientation = 'horizontal', decorative = true, ...props },
    ref,
  ) => (
    <SeparatorPrimitive.Root
      ref={ref}
      decorative={decorative}
      orientation={orientation}
      className={cn(
        'shrink-0 bg-border',
        orientation === 'horizontal' ? 'h-[1px] w-full' : 'h-full w-[1px]',
        className,
      )}
      {...props}
    />
  ),
);
Separator.displayName = SeparatorPrimitive.Root.displayName;

export { Separator };

```

---

### `frontend/src/components/ui/sheet.tsx`

```tsx
'use client';

import * as React from 'react';
import * as SheetPrimitive from '@radix-ui/react-dialog';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';
import { X } from 'lucide-react';

const Sheet = SheetPrimitive.Root;

const SheetTrigger = SheetPrimitive.Trigger;

const SheetClose = SheetPrimitive.Close;

const SheetPortal = SheetPrimitive.Portal;

const SheetOverlay = React.forwardRef<
  React.ElementRef<typeof SheetPrimitive.Overlay>,
  React.ComponentPropsWithoutRef<typeof SheetPrimitive.Overlay>
>(({ className, ...props }, ref) => (
  <SheetPrimitive.Overlay
    className={cn(
      'fixed inset-0 z-50 bg-black/80  data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
      className,
    )}
    {...props}
    ref={ref}
  />
));
SheetOverlay.displayName = SheetPrimitive.Overlay.displayName;

const sheetVariants = cva(
  'fixed z-50 gap-4 bg-background p-6 shadow-lg transition ease-in-out data-[state=closed]:duration-300 data-[state=open]:duration-500 data-[state=open]:animate-in data-[state=closed]:animate-out',
  {
    variants: {
      side: {
        top: 'inset-x-0 top-0 border-b data-[state=closed]:slide-out-to-top data-[state=open]:slide-in-from-top',
        bottom:
          'inset-x-0 bottom-0 border-t data-[state=closed]:slide-out-to-bottom data-[state=open]:slide-in-from-bottom',
        left: 'inset-y-0 left-0 h-full w-3/4 border-r data-[state=closed]:slide-out-to-left data-[state=open]:slide-in-from-left sm:max-w-sm',
        right:
          'inset-y-0 right-0 h-full w-3/4 border-l data-[state=closed]:slide-out-to-right data-[state=open]:slide-in-from-right sm:max-w-sm',
      },
    },
    defaultVariants: {
      side: 'right',
    },
  },
);

interface SheetContentProps
  extends React.ComponentPropsWithoutRef<typeof SheetPrimitive.Content>,
    VariantProps<typeof sheetVariants> {}

const SheetContent = React.forwardRef<
  React.ElementRef<typeof SheetPrimitive.Content>,
  SheetContentProps
>(({ side = 'right', className, children, ...props }, ref) => (
  <SheetPortal>
    <SheetOverlay />
    <SheetPrimitive.Content
      ref={ref}
      className={cn(sheetVariants({ side }), className)}
      {...props}
    >
      <SheetPrimitive.Close className="absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:pointer-events-none data-[state=open]:bg-secondary">
        <X className="h-4 w-4" />
        <span className="sr-only">Close</span>
      </SheetPrimitive.Close>
      {children}
    </SheetPrimitive.Content>
  </SheetPortal>
));
SheetContent.displayName = SheetPrimitive.Content.displayName;

const SheetHeader = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
    className={cn(
      'flex flex-col space-y-2 text-center sm:text-left',
      className,
    )}
    {...props}
  />
);
SheetHeader.displayName = 'SheetHeader';

const SheetFooter = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
    className={cn(
      'flex flex-col-reverse sm:flex-row sm:justify-end sm:space-x-2',
      className,
    )}
    {...props}
  />
);
SheetFooter.displayName = 'SheetFooter';

const SheetTitle = React.forwardRef<
  React.ElementRef<typeof SheetPrimitive.Title>,
  React.ComponentPropsWithoutRef<typeof SheetPrimitive.Title>
>(({ className, ...props }, ref) => (
  <SheetPrimitive.Title
    ref={ref}
    className={cn('text-lg font-semibold text-foreground', className)}
    {...props}
  />
));
SheetTitle.displayName = SheetPrimitive.Title.displayName;

const SheetDescription = React.forwardRef<
  React.ElementRef<typeof SheetPrimitive.Description>,
  React.ComponentPropsWithoutRef<typeof SheetPrimitive.Description>
>(({ className, ...props }, ref) => (
  <SheetPrimitive.Description
    ref={ref}
    className={cn('text-sm text-muted-foreground', className)}
    {...props}
  />
));
SheetDescription.displayName = SheetPrimitive.Description.displayName;

export {
  Sheet,
  SheetPortal,
  SheetOverlay,
  SheetTrigger,
  SheetClose,
  SheetContent,
  SheetHeader,
  SheetFooter,
  SheetTitle,
  SheetDescription,
};

```

---

### `frontend/src/components/ui/sidebar.tsx`

```tsx
'use client';

import * as React from 'react';
import { Slot } from '@radix-ui/react-slot';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Separator } from '@/components/ui/separator';
import {
  Sheet,
  SheetContent,
  SheetDescription,
  SheetHeader,
  SheetTitle,
} from '@/components/ui/sheet';
import { Skeleton } from '@/components/ui/skeleton';
import {
  Tooltip,
  TooltipContent,
  TooltipProvider,
  TooltipTrigger,
} from '@/components/ui/tooltip';
import { useIsMobile } from '@/hooks/use-mobile';
import { cn } from '@/lib/utils';
import { cva, VariantProps } from 'class-variance-authority';
import { PanelLeftIcon } from 'lucide-react';

const SIDEBAR_COOKIE_NAME = 'sidebar_state';
const SIDEBAR_COOKIE_MAX_AGE = 60 * 60 * 24 * 7;
const SIDEBAR_WIDTH = '16rem';
const SIDEBAR_WIDTH_MOBILE = '18rem';
const SIDEBAR_WIDTH_ICON = '3rem';
const SIDEBAR_KEYBOARD_SHORTCUT = 'b';

type SidebarContextProps = {
  state: 'expanded' | 'collapsed';
  open: boolean;
  setOpen: (open: boolean) => void;
  openMobile: boolean;
  setOpenMobile: (open: boolean) => void;
  isMobile: boolean;
  toggleSidebar: () => void;
};

const SidebarContext = React.createContext<SidebarContextProps | null>(null);

function useSidebar() {
  const context = React.useContext(SidebarContext);
  if (!context) {
    throw new Error('useSidebar must be used within a SidebarProvider.');
  }

  return context;
}

function SidebarProvider({
  defaultOpen = true,
  open: openProp,
  onOpenChange: setOpenProp,
  className,
  style,
  children,
  ...props
}: React.ComponentProps<'div'> & {
  defaultOpen?: boolean;
  open?: boolean;
  onOpenChange?: (open: boolean) => void;
}) {
  const isMobile = useIsMobile();
  const [openMobile, setOpenMobile] = React.useState(false);

  // This is the internal state of the sidebar.
  // We use openProp and setOpenProp for control from outside the component.
  const [_open, _setOpen] = React.useState(defaultOpen);
  const open = openProp ?? _open;
  const setOpen = React.useCallback(
    (value: boolean | ((value: boolean) => boolean)) => {
      const openState = typeof value === 'function' ? value(open) : value;
      if (setOpenProp) {
        setOpenProp(openState);
      } else {
        _setOpen(openState);
      }

      // This sets the cookie to keep the sidebar state.
      document.cookie = `${SIDEBAR_COOKIE_NAME}=${openState}; path=/; max-age=${SIDEBAR_COOKIE_MAX_AGE}`;
    },
    [setOpenProp, open],
  );

  // Helper to toggle the sidebar.
  const toggleSidebar = React.useCallback(() => {
    return isMobile ? setOpenMobile((open) => !open) : setOpen((open) => !open);
  }, [isMobile, setOpen, setOpenMobile]);

  // Adds a keyboard shortcut to toggle the sidebar.
  React.useEffect(() => {
    const handleKeyDown = (event: KeyboardEvent) => {
      if (
        event.key === SIDEBAR_KEYBOARD_SHORTCUT &&
        (event.metaKey || event.ctrlKey)
      ) {
        event.preventDefault();
        toggleSidebar();
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [toggleSidebar]);

  // We add a state so that we can do data-state="expanded" or "collapsed".
  // This makes it easier to style the sidebar with Tailwind classes.
  const state = open ? 'expanded' : 'collapsed';

  const contextValue = React.useMemo<SidebarContextProps>(
    () => ({
      state,
      open,
      setOpen,
      isMobile,
      openMobile,
      setOpenMobile,
      toggleSidebar,
    }),
    [state, open, setOpen, isMobile, openMobile, setOpenMobile, toggleSidebar],
  );

  return (
    <SidebarContext.Provider value={contextValue}>
      <TooltipProvider delayDuration={0}>
        <div
          data-slot="sidebar-wrapper"
          style={
            {
              '--sidebar-width': SIDEBAR_WIDTH,
              '--sidebar-width-icon': SIDEBAR_WIDTH_ICON,
              ...style,
            } as React.CSSProperties
          }
          className={cn(
            'group/sidebar-wrapper has-data-[variant=inset]:bg-sidebar flex min-h-svh w-full',
            className,
          )}
          {...props}
        >
          {children}
        </div>
      </TooltipProvider>
    </SidebarContext.Provider>
  );
}

function Sidebar({
  side = 'left',
  variant = 'sidebar',
  collapsible = 'offcanvas',
  className,
  children,
  ...props
}: React.ComponentProps<'div'> & {
  side?: 'left' | 'right';
  variant?: 'sidebar' | 'floating' | 'inset';
  collapsible?: 'offcanvas' | 'icon' | 'none';
}) {
  const { isMobile, state, openMobile, setOpenMobile } = useSidebar();

  if (collapsible === 'none') {
    return (
      <div
        data-slot="sidebar"
        className={cn(
          'bg-sidebar text-sidebar-foreground flex h-full w-[var(--sidebar-width)] flex-col',
          className,
        )}
        {...props}
      >
        {children}
      </div>
    );
  }

  if (isMobile) {
    return (
      <Sheet open={openMobile} onOpenChange={setOpenMobile} {...props}>
        <SheetContent
          data-sidebar="sidebar"
          data-slot="sidebar"
          data-mobile="true"
          className="bg-sidebar text-sidebar-foreground w-[var(--sidebar-width)] p-0 [&>button]:hidden"
          style={
            {
              '--sidebar-width': SIDEBAR_WIDTH_MOBILE,
            } as React.CSSProperties
          }
          side={side}
        >
          <SheetHeader className="sr-only">
            <SheetTitle>Sidebar</SheetTitle>
            <SheetDescription>Displays the mobile sidebar.</SheetDescription>
          </SheetHeader>
          <div className="flex h-full w-full flex-col">{children}</div>
        </SheetContent>
      </Sheet>
    );
  }

  return (
    <div
      className="group peer text-sidebar-foreground hidden md:block"
      data-state={state}
      data-collapsible={state === 'collapsed' ? collapsible : ''}
      data-variant={variant}
      data-side={side}
      data-slot="sidebar"
    >
      {/* This is what handles the sidebar gap on desktop */}
      <div
        data-slot="sidebar-gap"
        className={cn(
          'relative w-[var(--sidebar-width)] bg-transparent transition-[width] duration-200 ease-linear',
          'group-data-[collapsible=offcanvas]:w-0',
          'group-data-[side=right]:rotate-180',
          variant === 'floating' || variant === 'inset'
            ? 'group-data-[collapsible=icon]:w-[calc(var(--sidebar-width-icon)+var(--spacing-4))]'
            : 'group-data-[collapsible=icon]:w-[var(--sidebar-width-icon)]',
        )}
      />
      <div
        data-slot="sidebar-container"
        className={cn(
          'fixed inset-y-0 z-10 hidden h-svh w-[var(--sidebar-width)] transition-[left,right,width] duration-200 ease-linear md:flex',
          side === 'left'
            ? 'left-0 group-data-[collapsible=offcanvas]:left-[calc(var(--sidebar-width)*-1)]'
            : 'right-0 group-data-[collapsible=offcanvas]:right-[calc(var(--sidebar-width)*-1)]',
          // Adjust the padding for floating and inset variants.
          variant === 'floating' || variant === 'inset'
            ? 'p-2 group-data-[collapsible=icon]:w-[calc(var(--sidebar-width-icon)+var(--spacing-4)+2px)]'
            : 'group-data-[collapsible=icon]:w-[var(--sidebar-width-icon)] group-data-[side=left]:border-r group-data-[side=right]:border-l',
          className,
        )}
        {...props}
      >
        <div
          data-sidebar="sidebar"
          data-slot="sidebar-inner"
          className="bg-sidebar group-data-[variant=floating]:border-sidebar-border flex h-full w-full flex-col group-data-[variant=floating]:rounded-lg group-data-[variant=floating]:border group-data-[variant=floating]:shadow-sm"
        >
          {children}
        </div>
      </div>
    </div>
  );
}

function SidebarTrigger({
  className,
  onClick,
  ...props
}: React.ComponentProps<typeof Button>) {
  const { toggleSidebar } = useSidebar();

  return (
    <Button
      data-sidebar="trigger"
      data-slot="sidebar-trigger"
      variant="ghost"
      size="icon"
      className={cn('h-7 w-7', className)}
      onClick={(event) => {
        onClick?.(event);
        toggleSidebar();
      }}
      {...props}
    >
      <PanelLeftIcon />
      <span className="sr-only">Toggle Sidebar</span>
    </Button>
  );
}

function SidebarRail({ className, ...props }: React.ComponentProps<'button'>) {
  const { toggleSidebar } = useSidebar();

  // Note: Tailwind v3.4 doesn't support "in-" selectors. So the rail won't work perfectly.
  return (
    <button
      data-sidebar="rail"
      data-slot="sidebar-rail"
      aria-label="Toggle Sidebar"
      tabIndex={-1}
      onClick={toggleSidebar}
      title="Toggle Sidebar"
      className={cn(
        'hover:after:bg-sidebar-border absolute inset-y-0 z-20 hidden w-4 -translate-x-1/2 transition-all ease-linear group-data-[side=left]:-right-4 group-data-[side=right]:left-0 after:absolute after:inset-y-0 after:left-1/2 after:w-[2px] sm:flex',
        'in-data-[side=left]:cursor-w-resize in-data-[side=right]:cursor-e-resize',
        '[[data-side=left][data-state=collapsed]_&]:cursor-e-resize [[data-side=right][data-state=collapsed]_&]:cursor-w-resize',
        'hover:group-data-[collapsible=offcanvas]:bg-sidebar group-data-[collapsible=offcanvas]:translate-x-0 group-data-[collapsible=offcanvas]:after:left-full',
        '[[data-side=left][data-collapsible=offcanvas]_&]:-right-2',
        '[[data-side=right][data-collapsible=offcanvas]_&]:-left-2',
        className,
      )}
      {...props}
    />
  );
}

function SidebarInset({ className, ...props }: React.ComponentProps<'main'>) {
  return (
    <main
      data-slot="sidebar-inset"
      className={cn(
        'bg-background relative flex w-full flex-1 flex-col',
        'md:peer-data-[variant=inset]:m-2 md:peer-data-[variant=inset]:ml-0 md:peer-data-[variant=inset]:rounded-xl md:peer-data-[variant=inset]:shadow-sm md:peer-data-[variant=inset]:peer-data-[state=collapsed]:ml-2',
        className,
      )}
      {...props}
    />
  );
}

function SidebarInput({
  className,
  ...props
}: React.ComponentProps<typeof Input>) {
  return (
    <Input
      data-slot="sidebar-input"
      data-sidebar="input"
      className={cn('bg-background h-8 w-full shadow-none', className)}
      {...props}
    />
  );
}

function SidebarHeader({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="sidebar-header"
      data-sidebar="header"
      className={cn('flex flex-col gap-2 p-2', className)}
      {...props}
    />
  );
}

function SidebarFooter({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="sidebar-footer"
      data-sidebar="footer"
      className={cn('flex flex-col gap-2 p-2', className)}
      {...props}
    />
  );
}

function SidebarSeparator({
  className,
  ...props
}: React.ComponentProps<typeof Separator>) {
  return (
    <Separator
      data-slot="sidebar-separator"
      data-sidebar="separator"
      className={cn('bg-sidebar-border mx-2 w-auto', className)}
      {...props}
    />
  );
}

function SidebarContent({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="sidebar-content"
      data-sidebar="content"
      className={cn(
        'flex min-h-0 flex-1 flex-col gap-2 overflow-auto group-data-[collapsible=icon]:overflow-hidden',
        className,
      )}
      {...props}
    />
  );
}

function SidebarGroup({ className, ...props }: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="sidebar-group"
      data-sidebar="group"
      className={cn('relative flex w-full min-w-0 flex-col p-2', className)}
      {...props}
    />
  );
}

function SidebarGroupLabel({
  className,
  asChild = false,
  ...props
}: React.ComponentProps<'div'> & { asChild?: boolean }) {
  const Comp = asChild ? Slot : 'div';

  return (
    <Comp
      data-slot="sidebar-group-label"
      data-sidebar="group-label"
      className={cn(
        'text-sidebar-foreground/70 ring-sidebar-ring flex h-8 shrink-0 items-center rounded-md px-2 text-xs font-medium outline-hidden transition-[margin,opacity] duration-200 ease-linear focus-visible:ring-2 [&>svg]:h-4 [&>svg]:w-4 [&>svg]:shrink-0',
        'group-data-[collapsible=icon]:-mt-8 group-data-[collapsible=icon]:opacity-0',
        className,
      )}
      {...props}
    />
  );
}

function SidebarGroupAction({
  className,
  asChild = false,
  ...props
}: React.ComponentProps<'button'> & { asChild?: boolean }) {
  const Comp = asChild ? Slot : 'button';

  return (
    <Comp
      data-slot="sidebar-group-action"
      data-sidebar="group-action"
      className={cn(
        'text-sidebar-foreground ring-sidebar-ring hover:bg-sidebar-accent hover:text-sidebar-accent-foreground absolute top-3.5 right-3 flex aspect-square w-5 items-center justify-center rounded-md p-0 outline-hidden transition-transform focus-visible:ring-2 [&>svg]:size-4 [&>svg]:shrink-0',
        // Increases the hit area of the button on mobile.
        'after:absolute after:-inset-2 md:after:hidden',
        'group-data-[collapsible=icon]:hidden',
        className,
      )}
      {...props}
    />
  );
}

function SidebarGroupContent({
  className,
  ...props
}: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="sidebar-group-content"
      data-sidebar="group-content"
      className={cn('w-full text-sm', className)}
      {...props}
    />
  );
}

function SidebarMenu({ className, ...props }: React.ComponentProps<'ul'>) {
  return (
    <ul
      data-slot="sidebar-menu"
      data-sidebar="menu"
      className={cn('flex w-full min-w-0 flex-col gap-1', className)}
      {...props}
    />
  );
}

function SidebarMenuItem({ className, ...props }: React.ComponentProps<'li'>) {
  return (
    <li
      data-slot="sidebar-menu-item"
      data-sidebar="menu-item"
      className={cn('group/menu-item relative', className)}
      {...props}
    />
  );
}

const sidebarMenuButtonVariants = cva(
  'peer/menu-button flex w-full items-center gap-2 overflow-hidden rounded-md p-2 text-left text-sm outline-hidden ring-sidebar-ring transition-[width,height,padding] hover:bg-sidebar-accent hover:text-sidebar-accent-foreground focus-visible:ring-2 active:bg-sidebar-accent active:text-sidebar-accent-foreground disabled:pointer-events-none disabled:opacity-50 group-has-data-[sidebar=menu-action]/menu-item:pr-8 aria-disabled:pointer-events-none aria-disabled:opacity-50 data-[active=true]:bg-sidebar-accent data-[active=true]:font-medium data-[active=true]:text-sidebar-accent-foreground data-[state=open]:hover:bg-sidebar-accent data-[state=open]:hover:text-sidebar-accent-foreground group-data-[collapsible=icon]:w-8! group-data-[collapsible=icon]:h-8! group-data-[collapsible=icon]:p-2! [&>span:last-child]:truncate [&>svg]:size-4 [&>svg]:shrink-0',
  {
    variants: {
      variant: {
        default: 'hover:bg-sidebar-accent hover:text-sidebar-accent-foreground',
        outline:
          'bg-background shadow-[0_0_0_1px_hsl(var(--sidebar-border))] hover:bg-sidebar-accent hover:text-sidebar-accent-foreground hover:shadow-[0_0_0_1px_hsl(var(--sidebar-accent))]',
      },
      size: {
        default: 'h-8 text-sm',
        sm: 'h-7 text-xs',
        lg: 'h-12 text-sm group-data-[collapsible=icon]:p-0!',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  },
);

function SidebarMenuButton({
  asChild = false,
  isActive = false,
  variant = 'default',
  size = 'default',
  tooltip,
  className,
  ...props
}: React.ComponentProps<'button'> & {
  asChild?: boolean;
  isActive?: boolean;
  tooltip?: string | React.ComponentProps<typeof TooltipContent>;
} & VariantProps<typeof sidebarMenuButtonVariants>) {
  const Comp = asChild ? Slot : 'button';
  const { isMobile, state } = useSidebar();

  const button = (
    <Comp
      data-slot="sidebar-menu-button"
      data-sidebar="menu-button"
      data-size={size}
      data-active={isActive}
      className={cn(sidebarMenuButtonVariants({ variant, size }), className)}
      {...props}
    />
  );

  if (!tooltip) {
    return button;
  }

  if (typeof tooltip === 'string') {
    tooltip = {
      children: tooltip,
    };
  }

  return (
    <Tooltip>
      <TooltipTrigger asChild>{button}</TooltipTrigger>
      <TooltipContent
        side="right"
        align="center"
        hidden={state !== 'collapsed' || isMobile}
        {...tooltip}
      />
    </Tooltip>
  );
}

function SidebarMenuAction({
  className,
  asChild = false,
  showOnHover = false,
  ...props
}: React.ComponentProps<'button'> & {
  asChild?: boolean;
  showOnHover?: boolean;
}) {
  const Comp = asChild ? Slot : 'button';

  return (
    <Comp
      data-slot="sidebar-menu-action"
      data-sidebar="menu-action"
      className={cn(
        'text-sidebar-foreground ring-sidebar-ring hover:bg-sidebar-accent hover:text-sidebar-accent-foreground peer-hover/menu-button:text-sidebar-accent-foreground absolute top-1.5 right-1 flex aspect-square w-5 items-center justify-center rounded-md p-0 outline-hidden transition-transform focus-visible:ring-2 [&>svg]:size-4 [&>svg]:shrink-0',
        // Increases the hit area of the button on mobile.
        'after:absolute after:-inset-2 md:after:hidden',
        'peer-data-[size=sm]/menu-button:top-1',
        'peer-data-[size=default]/menu-button:top-1.5',
        'peer-data-[size=lg]/menu-button:top-2.5',
        'group-data-[collapsible=icon]:hidden',
        showOnHover &&
          'peer-data-[active=true]/menu-button:text-sidebar-accent-foreground group-focus-within/menu-item:opacity-100 group-hover/menu-item:opacity-100 data-[state=open]:opacity-100 md:opacity-0',
        className,
      )}
      {...props}
    />
  );
}

function SidebarMenuBadge({
  className,
  ...props
}: React.ComponentProps<'div'>) {
  return (
    <div
      data-slot="sidebar-menu-badge"
      data-sidebar="menu-badge"
      className={cn(
        'text-sidebar-foreground pointer-events-none absolute right-1 flex h-5 min-w-5 items-center justify-center rounded-md px-1 text-xs font-medium tabular-nums select-none',
        'peer-hover/menu-button:text-sidebar-accent-foreground peer-data-[active=true]/menu-button:text-sidebar-accent-foreground',
        'peer-data-[size=sm]/menu-button:top-1',
        'peer-data-[size=default]/menu-button:top-1.5',
        'peer-data-[size=lg]/menu-button:top-2.5',
        'group-data-[collapsible=icon]:hidden',
        className,
      )}
      {...props}
    />
  );
}

function SidebarMenuSkeleton({
  className,
  showIcon = false,
  ...props
}: React.ComponentProps<'div'> & {
  showIcon?: boolean;
}) {
  // Random width between 50 to 90%.
  const width = React.useMemo(() => {
    return `${Math.floor(Math.random() * 40) + 50}%`;
  }, []);

  return (
    <div
      data-slot="sidebar-menu-skeleton"
      data-sidebar="menu-skeleton"
      className={cn('flex h-8 items-center gap-2 rounded-md px-2', className)}
      {...props}
    >
      {showIcon && (
        <Skeleton
          className="size-4 rounded-md"
          data-sidebar="menu-skeleton-icon"
        />
      )}
      <Skeleton
        className="h-4 max-w-[var(--skeleton-width)] flex-1"
        data-sidebar="menu-skeleton-text"
        style={
          {
            '--skeleton-width': width,
          } as React.CSSProperties
        }
      />
    </div>
  );
}

function SidebarMenuSub({ className, ...props }: React.ComponentProps<'ul'>) {
  return (
    <ul
      data-slot="sidebar-menu-sub"
      data-sidebar="menu-sub"
      className={cn(
        'border-sidebar-border mx-3.5 flex min-w-0 translate-x-px flex-col gap-1 border-l px-2.5 py-0.5',
        'group-data-[collapsible=icon]:hidden',
        className,
      )}
      {...props}
    />
  );
}

function SidebarMenuSubItem({
  className,
  ...props
}: React.ComponentProps<'li'>) {
  return (
    <li
      data-slot="sidebar-menu-sub-item"
      data-sidebar="menu-sub-item"
      className={cn('group/menu-sub-item relative', className)}
      {...props}
    />
  );
}

function SidebarMenuSubButton({
  asChild = false,
  size = 'md',
  isActive = false,
  className,
  ...props
}: React.ComponentProps<'a'> & {
  asChild?: boolean;
  size?: 'sm' | 'md';
  isActive?: boolean;
}) {
  const Comp = asChild ? Slot : 'a';

  return (
    <Comp
      data-slot="sidebar-menu-sub-button"
      data-sidebar="menu-sub-button"
      data-size={size}
      data-active={isActive}
      className={cn(
        'text-sidebar-foreground ring-sidebar-ring hover:bg-sidebar-accent hover:text-sidebar-accent-foreground active:bg-sidebar-accent active:text-sidebar-accent-foreground [&>svg]:text-sidebar-accent-foreground flex h-7 min-w-0 -translate-x-px items-center gap-2 overflow-hidden rounded-md px-2 outline outline-2 outline-transparent outline-offset-2 focus-visible:ring-2 disabled:pointer-events-none disabled:opacity-50 aria-disabled:pointer-events-none aria-disabled:opacity-50 [&>span:last-child]:truncate [&>svg]:size-4 [&>svg]:shrink-0',
        'data-[active=true]:bg-sidebar-accent data-[active=true]:text-sidebar-accent-foreground',
        size === 'sm' && 'text-xs',
        size === 'md' && 'text-sm',
        'group-data-[collapsible=icon]:hidden',
        className,
      )}
      {...props}
    />
  );
}

export {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarGroup,
  SidebarGroupAction,
  SidebarGroupContent,
  SidebarGroupLabel,
  SidebarHeader,
  SidebarInput,
  SidebarInset,
  SidebarMenu,
  SidebarMenuAction,
  SidebarMenuBadge,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarMenuSkeleton,
  SidebarMenuSub,
  SidebarMenuSubButton,
  SidebarMenuSubItem,
  SidebarProvider,
  SidebarRail,
  SidebarSeparator,
  SidebarTrigger,
  useSidebar,
};

```

---

### `frontend/src/components/ui/skeleton.tsx`

```tsx
import { cn } from '@/lib/utils';

function Skeleton({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn('animate-pulse rounded-md bg-primary/10', className)}
      {...props}
    />
  );
}

export { Skeleton };

```

---

### `frontend/src/components/ui/slider.tsx`

```tsx
import * as React from 'react';
import * as SliderPrimitive from '@radix-ui/react-slider';
import { cn } from '@/lib/utils';

const Slider = React.forwardRef<
  React.ElementRef<typeof SliderPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof SliderPrimitive.Root>
>(({ className, ...props }, ref) => (
  <SliderPrimitive.Root
    ref={ref}
    className={cn(
      'relative flex w-full touch-none select-none items-center',
      className,
    )}
    {...props}
  >
    <SliderPrimitive.Track className="relative h-1.5 w-full grow overflow-hidden rounded-full bg-primary/20">
      <SliderPrimitive.Range className="absolute h-full bg-primary" />
    </SliderPrimitive.Track>
    <SliderPrimitive.Thumb className="block h-4 w-4 rounded-full border border-primary/50 bg-background shadow transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50" />
  </SliderPrimitive.Root>
));
Slider.displayName = SliderPrimitive.Root.displayName;

export { Slider };

```

---

### `frontend/src/components/ui/sonner.tsx`

```tsx
'use client';

import { useTheme } from 'next-themes';
import { Toaster as Sonner } from 'sonner';

type ToasterProps = React.ComponentProps<typeof Sonner>;

const Toaster = ({ ...props }: ToasterProps) => {
  const { theme = 'system' } = useTheme();

  return (
    <Sonner
      theme={theme as ToasterProps['theme']}
      className="toaster group"
      toastOptions={{
        classNames: {
          toast:
            'group toast group-[.toaster]:bg-background group-[.toaster]:text-foreground group-[.toaster]:border-border group-[.toaster]:shadow-lg',
          description: 'group-[.toast]:text-muted-foreground',
          actionButton:
            'group-[.toast]:bg-primary group-[.toast]:text-primary-foreground',
          cancelButton:
            'group-[.toast]:bg-muted group-[.toast]:text-muted-foreground',
        },
      }}
      {...props}
    />
  );
};

export { Toaster };

```

---

### `frontend/src/components/ui/spinner.tsx`

```tsx
import { cn } from '@/lib/utils';
import { Loader2Icon } from 'lucide-react';

function Spinner({ className, ...props }: React.ComponentProps<'svg'>) {
  return (
    <Loader2Icon
      role="status"
      aria-label="Loading"
      className={cn('size-4 animate-spin', className)}
      {...props}
    />
  );
}

export { Spinner };

```

---

### `frontend/src/components/ui/switch.tsx`

```tsx
import * as React from 'react';
import * as SwitchPrimitives from '@radix-ui/react-switch';
import { cn } from '@/lib/utils';

const Switch = React.forwardRef<
  React.ElementRef<typeof SwitchPrimitives.Root>,
  React.ComponentPropsWithoutRef<typeof SwitchPrimitives.Root>
>(({ className, ...props }, ref) => (
  <SwitchPrimitives.Root
    className={cn(
      'peer inline-flex h-5 w-9 shrink-0 cursor-pointer items-center rounded-full border-2 border-transparent shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background disabled:cursor-not-allowed disabled:opacity-50 data-[state=checked]:bg-primary data-[state=unchecked]:bg-input',
      className,
    )}
    {...props}
    ref={ref}
  >
    <SwitchPrimitives.Thumb
      className={cn(
        'pointer-events-none block h-4 w-4 rounded-full bg-background shadow-lg ring-0 transition-transform data-[state=checked]:translate-x-4 data-[state=unchecked]:translate-x-0',
      )}
    />
  </SwitchPrimitives.Root>
));
Switch.displayName = SwitchPrimitives.Root.displayName;

export { Switch };

```

---

### `frontend/src/components/ui/table.tsx`

```tsx
import * as React from 'react';
import { cn } from '@/lib/utils';

const Table = React.forwardRef<
  HTMLTableElement,
  React.HTMLAttributes<HTMLTableElement>
>(({ className, ...props }, ref) => (
  <div className="relative w-full overflow-auto">
    <table
      ref={ref}
      className={cn('w-full caption-bottom text-sm', className)}
      {...props}
    />
  </div>
));
Table.displayName = 'Table';

const TableHeader = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <thead ref={ref} className={cn('[&_tr]:border-b', className)} {...props} />
));
TableHeader.displayName = 'TableHeader';

const TableBody = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <tbody
    ref={ref}
    className={cn('[&_tr:last-child]:border-0', className)}
    {...props}
  />
));
TableBody.displayName = 'TableBody';

const TableFooter = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <tfoot
    ref={ref}
    className={cn(
      'border-t bg-muted/50 font-medium [&>tr]:last:border-b-0',
      className,
    )}
    {...props}
  />
));
TableFooter.displayName = 'TableFooter';

const TableRow = React.forwardRef<
  HTMLTableRowElement,
  React.HTMLAttributes<HTMLTableRowElement>
>(({ className, ...props }, ref) => (
  <tr
    ref={ref}
    className={cn(
      'border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted',
      className,
    )}
    {...props}
  />
));
TableRow.displayName = 'TableRow';

const TableHead = React.forwardRef<
  HTMLTableCellElement,
  React.ThHTMLAttributes<HTMLTableCellElement>
>(({ className, ...props }, ref) => (
  <th
    ref={ref}
    className={cn(
      'h-10 px-2 text-left align-middle font-medium text-muted-foreground [&:has([role=checkbox])]:pr-0 [&>[role=checkbox]]:translate-y-[2px]',
      className,
    )}
    {...props}
  />
));
TableHead.displayName = 'TableHead';

const TableCell = React.forwardRef<
  HTMLTableCellElement,
  React.TdHTMLAttributes<HTMLTableCellElement>
>(({ className, ...props }, ref) => (
  <td
    ref={ref}
    className={cn(
      'p-2 align-middle [&:has([role=checkbox])]:pr-0 [&>[role=checkbox]]:translate-y-[2px]',
      className,
    )}
    {...props}
  />
));
TableCell.displayName = 'TableCell';

const TableCaption = React.forwardRef<
  HTMLTableCaptionElement,
  React.HTMLAttributes<HTMLTableCaptionElement>
>(({ className, ...props }, ref) => (
  <caption
    ref={ref}
    className={cn('mt-4 text-sm text-muted-foreground', className)}
    {...props}
  />
));
TableCaption.displayName = 'TableCaption';

export {
  Table,
  TableHeader,
  TableBody,
  TableFooter,
  TableHead,
  TableRow,
  TableCell,
  TableCaption,
};

```

---

### `frontend/src/components/ui/tabs.tsx`

```tsx
import * as React from 'react';
import * as TabsPrimitive from '@radix-ui/react-tabs';
import { cn } from '@/lib/utils';

const Tabs = TabsPrimitive.Root;

const TabsList = React.forwardRef<
  React.ElementRef<typeof TabsPrimitive.List>,
  React.ComponentPropsWithoutRef<typeof TabsPrimitive.List>
>(({ className, ...props }, ref) => (
  <TabsPrimitive.List
    ref={ref}
    className={cn(
      'inline-flex h-9 items-center justify-center rounded-lg bg-muted p-1 text-muted-foreground',
      className,
    )}
    {...props}
  />
));
TabsList.displayName = TabsPrimitive.List.displayName;

const TabsTrigger = React.forwardRef<
  React.ElementRef<typeof TabsPrimitive.Trigger>,
  React.ComponentPropsWithoutRef<typeof TabsPrimitive.Trigger>
>(({ className, ...props }, ref) => (
  <TabsPrimitive.Trigger
    ref={ref}
    className={cn(
      'inline-flex items-center justify-center whitespace-nowrap rounded-md px-3 py-1 text-sm font-medium ring-offset-background transition-all focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50 data-[state=active]:bg-background data-[state=active]:text-foreground data-[state=active]:shadow',
      className,
    )}
    {...props}
  />
));
TabsTrigger.displayName = TabsPrimitive.Trigger.displayName;

const TabsContent = React.forwardRef<
  React.ElementRef<typeof TabsPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof TabsPrimitive.Content>
>(({ className, ...props }, ref) => (
  <TabsPrimitive.Content
    ref={ref}
    className={cn(
      'mt-2 ring-offset-background focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2',
      className,
    )}
    {...props}
  />
));
TabsContent.displayName = TabsPrimitive.Content.displayName;

export { Tabs, TabsList, TabsTrigger, TabsContent };

```

---

### `frontend/src/components/ui/textarea.tsx`

```tsx
import * as React from 'react';
import { cn } from '@/lib/utils';

const Textarea = React.forwardRef<
  HTMLTextAreaElement,
  React.ComponentProps<'textarea'>
>(({ className, ...props }, ref) => {
  return (
    <textarea
      className={cn(
        'flex min-h-[60px] w-full rounded-md border border-input bg-transparent px-3 py-2 text-base shadow-sm placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50 md:text-sm',
        className,
      )}
      ref={ref}
      {...props}
    />
  );
});
Textarea.displayName = 'Textarea';

export { Textarea };

```

---

### `frontend/src/components/ui/toast.tsx`

```tsx
import * as React from 'react';
import * as ToastPrimitives from '@radix-ui/react-toast';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';
import { X } from 'lucide-react';

const ToastProvider = ToastPrimitives.Provider;

const ToastViewport = React.forwardRef<
  React.ElementRef<typeof ToastPrimitives.Viewport>,
  React.ComponentPropsWithoutRef<typeof ToastPrimitives.Viewport>
>(({ className, ...props }, ref) => (
  <ToastPrimitives.Viewport
    ref={ref}
    className={cn(
      'fixed top-0 z-[100] flex max-h-screen w-full flex-col-reverse p-4 sm:bottom-0 sm:right-0 sm:top-auto sm:flex-col md:max-w-[420px]',
      className,
    )}
    {...props}
  />
));
ToastViewport.displayName = ToastPrimitives.Viewport.displayName;

const toastVariants = cva(
  'group pointer-events-auto relative flex w-full items-center justify-between space-x-4 overflow-hidden rounded-md border p-6 pr-8 shadow-lg transition-all data-[swipe=cancel]:translate-x-0 data-[swipe=end]:translate-x-[var(--radix-toast-swipe-end-x)] data-[swipe=move]:translate-x-[var(--radix-toast-swipe-move-x)] data-[swipe=move]:transition-none data-[state=open]:animate-in data-[state=closed]:animate-out data-[swipe=end]:animate-out data-[state=closed]:fade-out-80 data-[state=closed]:slide-out-to-right-full data-[state=open]:slide-in-from-top-full data-[state=open]:sm:slide-in-from-bottom-full',
  {
    variants: {
      variant: {
        default: 'border bg-background text-foreground',
        destructive:
          'destructive group border-destructive bg-destructive text-destructive-foreground',
      },
    },
    defaultVariants: {
      variant: 'default',
    },
  },
);

const Toast = React.forwardRef<
  React.ElementRef<typeof ToastPrimitives.Root>,
  React.ComponentPropsWithoutRef<typeof ToastPrimitives.Root> &
    VariantProps<typeof toastVariants>
>(({ className, variant, ...props }, ref) => {
  return (
    <ToastPrimitives.Root
      ref={ref}
      className={cn(toastVariants({ variant }), className)}
      {...props}
    />
  );
});
Toast.displayName = ToastPrimitives.Root.displayName;

const ToastAction = React.forwardRef<
  React.ElementRef<typeof ToastPrimitives.Action>,
  React.ComponentPropsWithoutRef<typeof ToastPrimitives.Action>
>(({ className, ...props }, ref) => (
  <ToastPrimitives.Action
    ref={ref}
    className={cn(
      'inline-flex h-8 shrink-0 items-center justify-center rounded-md border bg-transparent px-3 text-sm font-medium ring-offset-background transition-colors hover:bg-secondary focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:pointer-events-none disabled:opacity-50 group-[.destructive]:border-muted/40 group-[.destructive]:hover:border-destructive/30 group-[.destructive]:hover:bg-destructive group-[.destructive]:hover:text-destructive-foreground group-[.destructive]:focus:ring-destructive',
      className,
    )}
    {...props}
  />
));
ToastAction.displayName = ToastPrimitives.Action.displayName;

const ToastClose = React.forwardRef<
  React.ElementRef<typeof ToastPrimitives.Close>,
  React.ComponentPropsWithoutRef<typeof ToastPrimitives.Close>
>(({ className, ...props }, ref) => (
  <ToastPrimitives.Close
    ref={ref}
    className={cn(
      'absolute right-2 top-2 rounded-md p-1 text-foreground/50 opacity-0 transition-opacity hover:text-foreground focus:opacity-100 focus:outline-none focus:ring-2 group-hover:opacity-100 group-[.destructive]:text-red-300 group-[.destructive]:hover:text-red-50 group-[.destructive]:focus:ring-red-400 group-[.destructive]:focus:ring-offset-red-600',
      className,
    )}
    toast-close=""
    {...props}
  >
    <X className="h-4 w-4" />
  </ToastPrimitives.Close>
));
ToastClose.displayName = ToastPrimitives.Close.displayName;

const ToastTitle = React.forwardRef<
  React.ElementRef<typeof ToastPrimitives.Title>,
  React.ComponentPropsWithoutRef<typeof ToastPrimitives.Title>
>(({ className, ...props }, ref) => (
  <ToastPrimitives.Title
    ref={ref}
    className={cn('text-sm font-semibold', className)}
    {...props}
  />
));
ToastTitle.displayName = ToastPrimitives.Title.displayName;

const ToastDescription = React.forwardRef<
  React.ElementRef<typeof ToastPrimitives.Description>,
  React.ComponentPropsWithoutRef<typeof ToastPrimitives.Description>
>(({ className, ...props }, ref) => (
  <ToastPrimitives.Description
    ref={ref}
    className={cn('text-sm opacity-90', className)}
    {...props}
  />
));
ToastDescription.displayName = ToastPrimitives.Description.displayName;

type ToastProps = React.ComponentPropsWithoutRef<typeof Toast>;

type ToastActionElement = React.ReactElement<typeof ToastAction>;

export {
  type ToastProps,
  type ToastActionElement,
  ToastProvider,
  ToastViewport,
  Toast,
  ToastTitle,
  ToastDescription,
  ToastClose,
  ToastAction,
};

```

---

### `frontend/src/components/ui/toaster.tsx`

```tsx
import {
  Toast,
  ToastClose,
  ToastDescription,
  ToastProvider,
  ToastTitle,
  ToastViewport,
} from '@/components/ui/toast';
import { useToast } from '@/hooks/use-toast';

export function Toaster() {
  const { toasts } = useToast();

  return (
    <ToastProvider>
      {toasts.map(function ({ id, title, description, action, ...props }) {
        return (
          <Toast key={id} {...props}>
            <div className="grid gap-1">
              {title && <ToastTitle>{title}</ToastTitle>}
              {description && (
                <ToastDescription>{description}</ToastDescription>
              )}
            </div>
            {action}
            <ToastClose />
          </Toast>
        );
      })}
      <ToastViewport />
    </ToastProvider>
  );
}

```

---

### `frontend/src/components/ui/toggle-group.tsx`

```tsx
'use client';

import * as React from 'react';
import * as ToggleGroupPrimitive from '@radix-ui/react-toggle-group';
import { toggleVariants } from '@/components/ui/toggle';
import { cn } from '@/lib/utils';
import { type VariantProps } from 'class-variance-authority';

const ToggleGroupContext = React.createContext<
  VariantProps<typeof toggleVariants>
>({
  size: 'default',
  variant: 'default',
});

const ToggleGroup = React.forwardRef<
  React.ElementRef<typeof ToggleGroupPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof ToggleGroupPrimitive.Root> &
    VariantProps<typeof toggleVariants>
>(({ className, variant, size, children, ...props }, ref) => (
  <ToggleGroupPrimitive.Root
    ref={ref}
    className={cn('flex items-center justify-center gap-1', className)}
    {...props}
  >
    <ToggleGroupContext.Provider value={{ variant, size }}>
      {children}
    </ToggleGroupContext.Provider>
  </ToggleGroupPrimitive.Root>
));

ToggleGroup.displayName = ToggleGroupPrimitive.Root.displayName;

const ToggleGroupItem = React.forwardRef<
  React.ElementRef<typeof ToggleGroupPrimitive.Item>,
  React.ComponentPropsWithoutRef<typeof ToggleGroupPrimitive.Item> &
    VariantProps<typeof toggleVariants>
>(({ className, children, variant, size, ...props }, ref) => {
  const context = React.useContext(ToggleGroupContext);

  return (
    <ToggleGroupPrimitive.Item
      ref={ref}
      className={cn(
        toggleVariants({
          variant: context.variant || variant,
          size: context.size || size,
        }),
        className,
      )}
      {...props}
    >
      {children}
    </ToggleGroupPrimitive.Item>
  );
});

ToggleGroupItem.displayName = ToggleGroupPrimitive.Item.displayName;

export { ToggleGroup, ToggleGroupItem };

```

---

### `frontend/src/components/ui/toggle.tsx`

```tsx
import * as React from 'react';
import * as TogglePrimitive from '@radix-ui/react-toggle';
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

const toggleVariants = cva(
  'inline-flex items-center justify-center gap-2 rounded-md text-sm font-medium transition-colors hover:bg-muted hover:text-muted-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 data-[state=on]:bg-accent data-[state=on]:text-accent-foreground [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0',
  {
    variants: {
      variant: {
        default: 'bg-transparent',
        outline:
          'border border-input bg-transparent shadow-sm hover:bg-accent hover:text-accent-foreground',
      },
      size: {
        default: 'h-9 px-2 min-w-9',
        sm: 'h-8 px-1.5 min-w-8',
        lg: 'h-10 px-2.5 min-w-10',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  },
);

const Toggle = React.forwardRef<
  React.ElementRef<typeof TogglePrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof TogglePrimitive.Root> &
    VariantProps<typeof toggleVariants>
>(({ className, variant, size, ...props }, ref) => (
  <TogglePrimitive.Root
    ref={ref}
    className={cn(toggleVariants({ variant, size, className }))}
    {...props}
  />
));

Toggle.displayName = TogglePrimitive.Root.displayName;

export { Toggle, toggleVariants };

```

---

### `frontend/src/components/ui/tooltip.tsx`

```tsx
'use client';

import * as React from 'react';
import * as TooltipPrimitive from '@radix-ui/react-tooltip';
import { cn } from '@/lib/utils';

const TooltipProvider = TooltipPrimitive.Provider;

const Tooltip = TooltipPrimitive.Root;

const TooltipTrigger = TooltipPrimitive.Trigger;

const TooltipContent = React.forwardRef<
  React.ElementRef<typeof TooltipPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof TooltipPrimitive.Content>
>(({ className, sideOffset = 4, ...props }, ref) => (
  <TooltipPrimitive.Portal>
    <TooltipPrimitive.Content
      ref={ref}
      sideOffset={sideOffset}
      className={cn(
        'z-50 overflow-hidden rounded-md bg-primary px-3 py-1.5 text-xs text-primary-foreground animate-in fade-in-0 zoom-in-95 data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=closed]:zoom-out-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-tooltip-content-transform-origin]',
        className,
      )}
      {...props}
    />
  </TooltipPrimitive.Portal>
));
TooltipContent.displayName = TooltipPrimitive.Content.displayName;

export { Tooltip, TooltipTrigger, TooltipContent, TooltipProvider };

```

---

### `frontend/src/hooks/use-mobile.tsx`

```tsx
import * as React from 'react';

const MOBILE_BREAKPOINT = 768;

export function useIsMobile() {
  const [isMobile, setIsMobile] = React.useState<boolean | undefined>(
    undefined,
  );

  React.useEffect(() => {
    const mql = window.matchMedia(`(max-width: ${MOBILE_BREAKPOINT - 1}px)`);
    const onChange = () => {
      setIsMobile(window.innerWidth < MOBILE_BREAKPOINT);
    };
    mql.addEventListener('change', onChange);
    setIsMobile(window.innerWidth < MOBILE_BREAKPOINT);
    return () => mql.removeEventListener('change', onChange);
  }, []);

  return !!isMobile;
}

```

---

### `frontend/src/hooks/use-toast.ts`

```typescript
import * as React from 'react';
import type { ToastActionElement, ToastProps } from '@/components/ui/toast';

const TOAST_LIMIT = 1;
const TOAST_REMOVE_DELAY = 1000000;

type ToasterToast = ToastProps & {
  id: string;
  title?: React.ReactNode;
  description?: React.ReactNode;
  action?: ToastActionElement;
};

const actionTypes = {
  ADD_TOAST: 'ADD_TOAST',
  UPDATE_TOAST: 'UPDATE_TOAST',
  DISMISS_TOAST: 'DISMISS_TOAST',
  REMOVE_TOAST: 'REMOVE_TOAST',
} as const;

let count = 0;

function genId() {
  count = (count + 1) % Number.MAX_SAFE_INTEGER;
  return count.toString();
}

type ActionType = typeof actionTypes;

type Action =
  | {
      type: ActionType['ADD_TOAST'];
      toast: ToasterToast;
    }
  | {
      type: ActionType['UPDATE_TOAST'];
      toast: Partial<ToasterToast>;
    }
  | {
      type: ActionType['DISMISS_TOAST'];
      toastId?: ToasterToast['id'];
    }
  | {
      type: ActionType['REMOVE_TOAST'];
      toastId?: ToasterToast['id'];
    };

interface State {
  toasts: ToasterToast[];
}

const toastTimeouts = new Map<string, ReturnType<typeof setTimeout>>();

const addToRemoveQueue = (toastId: string) => {
  if (toastTimeouts.has(toastId)) {
    return;
  }

  const timeout = setTimeout(() => {
    toastTimeouts.delete(toastId);
    dispatch({
      type: 'REMOVE_TOAST',
      toastId: toastId,
    });
  }, TOAST_REMOVE_DELAY);

  toastTimeouts.set(toastId, timeout);
};

export const reducer = (state: State, action: Action): State => {
  switch (action.type) {
    case 'ADD_TOAST':
      return {
        ...state,
        toasts: [action.toast, ...state.toasts].slice(0, TOAST_LIMIT),
      };

    case 'UPDATE_TOAST':
      return {
        ...state,
        toasts: state.toasts.map((t) =>
          t.id === action.toast.id ? { ...t, ...action.toast } : t,
        ),
      };

    case 'DISMISS_TOAST': {
      const { toastId } = action;

      // ! Side effects ! - This could be extracted into a dismissToast() action,
      // but I'll keep it here for simplicity
      if (toastId) {
        addToRemoveQueue(toastId);
      } else {
        state.toasts.forEach((toast) => {
          addToRemoveQueue(toast.id);
        });
      }

      return {
        ...state,
        toasts: state.toasts.map((t) =>
          t.id === toastId || toastId === undefined
            ? {
                ...t,
                open: false,
              }
            : t,
        ),
      };
    }
    case 'REMOVE_TOAST':
      if (action.toastId === undefined) {
        return {
          ...state,
          toasts: [],
        };
      }
      return {
        ...state,
        toasts: state.toasts.filter((t) => t.id !== action.toastId),
      };
  }
};

const listeners: Array<(state: State) => void> = [];

let memoryState: State = { toasts: [] };

function dispatch(action: Action) {
  memoryState = reducer(memoryState, action);
  listeners.forEach((listener) => {
    listener(memoryState);
  });
}

type Toast = Omit<ToasterToast, 'id'>;

function toast({ ...props }: Toast) {
  const id = genId();

  const update = (props: ToasterToast) =>
    dispatch({
      type: 'UPDATE_TOAST',
      toast: { ...props, id },
    });
  const dismiss = () => dispatch({ type: 'DISMISS_TOAST', toastId: id });

  dispatch({
    type: 'ADD_TOAST',
    toast: {
      ...props,
      id,
      open: true,
      onOpenChange: (open) => {
        if (!open) dismiss();
      },
    },
  });

  return {
    id: id,
    dismiss,
    update,
  };
}

function useToast() {
  const [state, setState] = React.useState<State>(memoryState);

  React.useEffect(() => {
    listeners.push(setState);
    return () => {
      const index = listeners.indexOf(setState);
      if (index > -1) {
        listeners.splice(index, 1);
      }
    };
  }, [state]);

  return {
    ...state,
    toast,
    dismiss: (toastId?: string) => dispatch({ type: 'DISMISS_TOAST', toastId }),
  };
}

export { useToast, toast };

```

---

### `frontend/src/lib/utils.ts`

```typescript
import { twMerge } from 'tailwind-merge';

import { clsx, type ClassValue } from 'clsx';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

```

---

### `frontend/src/pages/Analytics.jsx`

```jsx
import { useState, useEffect, useCallback, useMemo } from "react";
import { motion } from "framer-motion";
import {
  BarChart3,
  Activity,
  Target,
  ShieldAlert,
  RefreshCw,
  AlertCircle,
} from "lucide-react";
import StatCard from "../components/StatCard";
import { getStatistics, getCameras } from "../api/api";

export default function Analytics() {
  const [statsData, setStatsData]   = useState(null);
  const [camerasData, setCamerasData] = useState([]);
  const [loading, setLoading]       = useState(true);
  const [error, setError]           = useState(null);

  const loadAnalytics = useCallback(async () => {
    setLoading(true);
    try {
      const [stats, cameras] = await Promise.all([
        getStatistics(),
        getCameras(),
      ]);
      setStatsData(stats);
      setCamerasData(cameras);
      setError(null);
    } catch {
      setError("Failed to load analytics data from backend.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadAnalytics();
  }, [loadAnalytics]);

  // ── Top stat cards ──────────────────────────────────────────────────────────
  const stats = useMemo(() => {
    if (!statsData) return [];
    const totalEvents     = statsData.total_events ?? 0;
    const onlineCount     = camerasData.filter((c) => c.status === "online").length;
    const totalCameras    = camerasData.length;
    const threatsDetected = (statsData.critical ?? 0) + (statsData.high ?? 0);
    const resolved =
      totalEvents > 0
        ? Math.round(((totalEvents - threatsDetected) / totalEvents) * 100 * 10) / 10
        : 100;

    return [
      { label: "Total Events", value: totalEvents.toLocaleString(), icon: Activity, color: "text-primary", delay: 0 },
      { label: "Active Cameras", value: `${onlineCount} / ${totalCameras}`, icon: BarChart3, color: "text-green-400", delay: 0.1 },
      { label: "Threats Detected", value: String(threatsDetected), icon: ShieldAlert, color: "text-red-400", delay: 0.2 },
      { label: "Resolution Rate", value: `${resolved}%`, icon: Target, color: "text-yellow-400", delay: 0.3 },
    ];
  }, [statsData, camerasData]);

  // ── Threats by Hour ─────────────────────────────────────────────────────────
  // Uses the hourly array from statistics (today's events, full 24h breakdown)
  const { hourly, maxVal } = useMemo(() => {
    // statsData.hourly = [{ hour: 0, count: N }, ...]
    const raw = statsData?.hourly ?? [];

    // Group into 4-hour buckets for a cleaner bar chart (6 bars)
    const buckets = [0, 4, 8, 12, 16, 20].map((start) => ({
      hour: `${String(start).padStart(2, "0")}:00`,
      val: raw
        .filter((d) => d.hour >= start && d.hour < start + 4)
        .reduce((sum, d) => sum + d.count, 0),
    }));

    const maxValComputed = Math.max(...buckets.map((d) => d.val), 1);
    return { hourly: buckets, maxVal: maxValComputed };
  }, [statsData]);

  // ── Camera Activity Score ───────────────────────────────────────────────────
  // Uses camera_activity from statistics (already computed from ALL events)
  // Merges with current camera list so every registered camera appears
  const camActivity = useMemo(() => {
    // Build a count map from all events (keyed by camera name)
    const countMap = {};
    (statsData?.camera_activity ?? []).forEach(({ name, count }) => {
      countMap[name] = count ?? 0;
    });

    // Only include currently registered cameras — ignore stale historic names
    const result = camerasData.map((cam) => ({
      name: cam.name,
      count: countMap[cam.name] ?? 0,
    }));

    // Normalize relative to the most active camera so bars are meaningful
    const maxCount = Math.max(...result.map((c) => c.count), 1);
    return result
      .map((c) => ({ ...c, act: Math.round((c.count / maxCount) * 100) }))
      .sort((a, b) => b.act - a.act)
      .slice(0, 5);
  }, [statsData, camerasData]);

  // ── Detected Classes breakdown ──────────────────────────────────────────────
  const classBreakdown = useMemo(() => {
    if (!statsData?.classes) return [];
    return Object.entries(statsData.classes)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 6);
  }, [statsData]);

  return (
    <div className="flex flex-col h-full gap-6">
      {/* Header */}
      <div className="shrink-0 flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold font-mono tracking-widest uppercase">
            System Analytics
          </h1>
          <p className="text-muted-foreground text-sm mt-1">
            Real-time metrics and historical threat analysis.
          </p>
        </div>
        <button
          onClick={loadAnalytics}
          className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground cursor-pointer"
          title="Refresh analytics"
        >
          <RefreshCw className={`w-5 h-5 ${loading ? "animate-spin" : ""}`} />
        </button>
      </div>

      {/* Error banner */}
      {error && (
        <div className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shrink-0">
          <AlertCircle className="w-4 h-4 shrink-0" />
          <span className="flex-1">{error}</span>
          <button
            onClick={loadAnalytics}
            className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs cursor-pointer"
          >
            <RefreshCw className="w-3 h-3" /> Retry
          </button>
        </div>
      )}

      {/* Loading */}
      {loading && (
        <div className="flex items-center justify-center h-40 text-muted-foreground gap-3">
          <RefreshCw className="w-6 h-6 animate-spin text-primary" />
          <span className="font-mono text-xs uppercase tracking-widest">
            Loading analytics…
          </span>
        </div>
      )}

      {!loading && (
        <>
          {/* Stat cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 shrink-0">
            {stats.map((s) => (
              <StatCard
                key={s.label}
                label={s.label}
                value={s.value}
                icon={s.icon}
                color={s.color}
                delay={s.delay}
              />
            ))}
          </div>

          {/* Charts row */}
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 flex-1 min-h-[360px]">

            {/* ── Threats by Hour bar chart ── */}
            <div className="lg:col-span-2 bg-card border border-border rounded-xl p-6 flex flex-col">
              <div className="flex items-center justify-between mb-6">
                <h3 className="text-sm font-mono uppercase tracking-widest text-foreground">
                  Threats by Hour
                </h3>
                <span className="text-[10px] font-mono text-muted-foreground">
                  Today's detections
                </span>
              </div>

              {/* Chart area — fixed height so bar % resolves correctly */}
              {(() => {
                const CHART_H = 192; // px — matches h-48
                return (
                  <div className="relative h-48 mt-2">
                    {/* Y-axis labels */}
                    <div className="absolute left-0 top-0 bottom-6 w-8 flex flex-col justify-between text-[10px] text-muted-foreground font-mono pointer-events-none">
                      <span>{maxVal}</span>
                      <span>{Math.round(maxVal / 2)}</span>
                      <span>0</span>
                    </div>

                    {/* Horizontal grid lines */}
                    <div className="absolute left-10 right-0 top-0 bottom-6 flex flex-col justify-between pointer-events-none">
                      <div className="w-full h-[1px] bg-border opacity-60" />
                      <div className="w-full h-[1px] bg-border opacity-40" />
                      <div className="w-full h-[1px] bg-border" />
                    </div>

                    {/* Bars */}
                    <div className="absolute left-10 right-0 top-0 bottom-6 flex items-end justify-around">
                      {hourly.map((d, i) => {
                        const barH = Math.max(
                          Math.round((d.val / maxVal) * (CHART_H - 24)),
                          d.val > 0 ? 6 : 0
                        );
                        return (
                          <div key={i} className="flex flex-col items-center group relative" style={{ width: "13%" }}>
                            <motion.div
                              initial={{ height: 0 }}
                              animate={{ height: barH }}
                              transition={{ duration: 0.8, delay: i * 0.08, ease: "easeOut" }}
                              className="w-full bg-primary/30 border border-primary/50 rounded-t-sm group-hover:bg-primary transition-colors cursor-pointer relative"
                            >
                              {/* Tooltip */}
                              <div className="absolute -top-7 left-1/2 -translate-x-1/2 bg-foreground text-background text-[10px] font-bold px-2 py-0.5 rounded opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap z-20 pointer-events-none">
                                {d.val} event{d.val !== 1 ? "s" : ""}
                              </div>
                            </motion.div>
                          </div>
                        );
                      })}
                    </div>

                    {/* X-axis labels */}
                    <div className="absolute left-10 right-0 bottom-0 flex justify-around">
                      {hourly.map((d, i) => (
                        <div key={i} className="flex flex-col items-center" style={{ width: "13%" }}>
                          <span className="text-[10px] font-mono text-muted-foreground whitespace-nowrap">{d.hour}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                );
              })()}
            </div>

            {/* Right column */}
            <div className="flex flex-col gap-6">

              {/* ── Camera Activity Score ── */}
              <div className="bg-card border border-border rounded-xl p-6 flex flex-col flex-1">
                <div className="flex items-center justify-between mb-6">
                  <h3 className="text-sm font-mono uppercase tracking-widest text-foreground">
                    Camera Activity Score
                  </h3>
                  <span className="text-[10px] font-mono text-muted-foreground">
                    Relative activity
                  </span>
                </div>
                <div className="flex-1 flex flex-col justify-between gap-4">
                  {camActivity.length === 0 && (
                    <p className="text-xs text-muted-foreground font-mono uppercase tracking-widest text-center py-4">
                      No data
                    </p>
                  )}
                  {camActivity.map((cam, i) => (
                    <div key={i} className="space-y-1.5">
                      <div className="flex justify-between text-xs">
                        <span className="font-medium text-foreground truncate pr-2">
                          {cam.name}
                        </span>
                        <span className="font-mono text-muted-foreground shrink-0">
                          {cam.count} event{cam.count !== 1 ? "s" : ""}
                        </span>
                      </div>
                      <div className="h-2 w-full bg-background rounded-full overflow-hidden border border-border">
                        <motion.div
                          initial={{ width: 0 }}
                          animate={{ width: `${cam.act}%` }}
                          transition={{ duration: 1, delay: i * 0.1, ease: "easeOut" }}
                          className={`h-full rounded-full ${
                            cam.act > 60
                              ? "bg-primary"
                              : cam.act > 30
                              ? "bg-yellow-400"
                              : cam.act > 0
                              ? "bg-muted-foreground"
                              : "bg-muted/30"
                          }`}
                        />
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* ── Detected Classes ── */}
              {classBreakdown.length > 0 && (
                <div className="bg-card border border-border rounded-xl p-6 flex flex-col">
                  <h3 className="text-sm font-mono uppercase tracking-widest text-foreground mb-4">
                    Detected Classes
                  </h3>
                  <div className="space-y-2">
                    {classBreakdown.map(([cls, count]) => (
                      <div
                        key={cls}
                        className="flex justify-between items-center text-xs"
                      >
                        <span className="font-medium text-foreground truncate pr-2">
                          {cls}
                        </span>
                        <span className="font-mono text-muted-foreground shrink-0">
                          {count} event{count !== 1 ? "s" : ""}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>

        </>
      )}
    </div>
  );
}

```

---

### `frontend/src/pages/Cameras.jsx`

```jsx
import { useEffect, useState, useCallback, useMemo, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  RefreshCw, AlertCircle, PlusCircle,
  Wifi, WifiOff, Camera,
} from "lucide-react";

import CameraCard from "../components/CameraCard";
import CameraDialog from "../components/CameraDialog";
import DeleteConfirmDialog from "../components/DeleteConfirmDialog";
import {
  getCameras,
  addCamera,
  updateCamera,
  deleteCamera,
  toggleCamera,
} from "../api/api";

const FILTERS = ["all", "online", "offline"];
const POLL_INTERVAL = 10_000; // 10 s health poll

// -----------------------------------------------
// Summary stat chip
// -----------------------------------------------
function StatChip({ icon: Icon, value, label, color }) {
  return (
    <div className={`flex items-center gap-2 px-3 py-1.5 rounded-lg border ${color} text-xs font-mono`}>
      <Icon className="w-3.5 h-3.5" />
      <span className="font-bold">{value}</span>
      <span className="text-current/70">{label}</span>
    </div>
  );
}

// -----------------------------------------------
// Cameras Page
// -----------------------------------------------
export default function Cameras() {
  const [filter, setFilter] = useState("all");
  const [cameras, setCameras] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState(null);

  // Dialogs
  const [addOpen, setAddOpen] = useState(false);
  const [editCamera, setEditCamera] = useState(null);   // camera obj or null
  const [deleteTarget, setDeleteTarget] = useState(null); // camera obj or null

  const pollTimer = useRef(null);

  // ------------------------------------------------------------------
  // Data loading
  // ------------------------------------------------------------------
  const loadCameras = useCallback(async (silent = false) => {
    if (!silent) setRefreshing(true);
    try {
      const data = await getCameras();
      setCameras(data);
      setError(null);
    } catch {
      setError("Failed to reach the backend. Is the server running?");
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }, []);

  useEffect(() => {
    loadCameras();
    // Background health poll
    pollTimer.current = setInterval(() => loadCameras(true), POLL_INTERVAL);
    return () => clearInterval(pollTimer.current);
  }, [loadCameras]);

  // ------------------------------------------------------------------
  // CRUD handlers
  // ------------------------------------------------------------------
  const handleAdd = async (payload) => {
    const cam = await addCamera(payload);
    setCameras((prev) => [...prev, cam]);
  };

  const handleUpdate = async (payload) => {
    const cam = await updateCamera(editCamera.id, payload);
    setCameras((prev) => prev.map((c) => (c.id === cam.id ? cam : c)));
  };

  const handleDelete = async () => {
    const id = deleteTarget?.id;
    if (!id) return;
    await deleteCamera(id);
    setCameras((prev) => prev.filter((c) => c.id !== id));
  };

  const handleToggle = async (camera) => {
    const cam = await toggleCamera(camera.id);
    setCameras((prev) => prev.map((c) => (c.id === cam.id ? cam : c)));
  };

  // ------------------------------------------------------------------
  // Filtered list + stats
  // ------------------------------------------------------------------
  const filtered = useMemo(
    () =>
      cameras.filter((cam) => {
        if (filter === "all") return true;
        if (filter === "online") return cam.status === "online" && cam.enabled;
        if (filter === "offline") return cam.status !== "online" || !cam.enabled;
        return true;
      }),
    [cameras, filter]
  );

  const onlineCount = cameras.filter((c) => c.status === "online" && c.enabled).length;
  const offlineCount = cameras.length - onlineCount;

  return (
    <>
      {/* Dialogs */}
      <CameraDialog
        open={addOpen}
        camera={null}
        onSave={handleAdd}
        onClose={() => setAddOpen(false)}
      />
      <CameraDialog
        open={editCamera !== null}
        camera={editCamera}
        onSave={handleUpdate}
        onClose={() => setEditCamera(null)}
      />
      <DeleteConfirmDialog
        open={deleteTarget !== null}
        cameraName={deleteTarget?.name ?? ""}
        onConfirm={handleDelete}
        onClose={() => setDeleteTarget(null)}
      />

      {/* Page */}
      <div className="flex flex-col h-full gap-6">
        {/* Header */}
        <div className="flex flex-wrap items-start justify-between gap-4 shrink-0">
          <div>
            <h1 className="text-2xl font-bold font-mono tracking-widest uppercase">
              Live Cameras
            </h1>
            <p className="text-muted-foreground text-sm mt-1">
              Monitoring {cameras.length} stream{cameras.length !== 1 ? "s" : ""} across all sectors.
            </p>
            {/* Stats */}
            {!loading && cameras.length > 0 && (
              <div className="flex gap-2 mt-3">
                <StatChip
                  icon={Wifi}
                  value={onlineCount}
                  label="online"
                  color="border-green-500/30 bg-green-950/30 text-green-400"
                />
                <StatChip
                  icon={WifiOff}
                  value={offlineCount}
                  label="offline"
                  color="border-zinc-600/40 bg-zinc-900/40 text-zinc-400"
                />
              </div>
            )}
          </div>

          {/* Controls */}
          <div className="flex items-center gap-3 flex-wrap">
            {/* Filter tabs */}
            <div className="flex bg-card border border-border rounded-lg p-1">
              {FILTERS.map((f) => (
                <button
                  key={f}
                  onClick={() => setFilter(f)}
                  className={`px-4 py-1.5 text-xs font-mono uppercase rounded-md transition-colors cursor-pointer ${
                    filter === f
                      ? "bg-primary text-primary-foreground"
                      : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                  }`}
                >
                  {f}
                </button>
              ))}
            </div>

            {/* Refresh */}
            <button
              onClick={() => loadCameras()}
              title="Refresh cameras"
              className="p-2 bg-card border border-border rounded-lg hover:border-primary/50 hover:text-primary transition-colors text-muted-foreground cursor-pointer"
            >
              <RefreshCw className={`w-4 h-4 ${refreshing ? "animate-spin" : ""}`} />
            </button>

            {/* Add Camera */}
            <button
              id="add-camera-btn"
              onClick={() => setAddOpen(true)}
              className="flex items-center gap-2 bg-primary text-primary-foreground hover:bg-primary/90 transition-colors px-4 py-2 rounded-lg text-sm font-medium shadow-[0_0_14px_rgba(229,9,20,0.2)] cursor-pointer"
            >
              <PlusCircle className="w-4 h-4" />
              Add Camera
            </button>
          </div>
        </div>

        {/* Error banner */}
        <AnimatePresence>
          {error && (
            <motion.div
              initial={{ opacity: 0, y: -8 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -8 }}
              className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono"
            >
              <AlertCircle className="w-4 h-4 shrink-0" />
              <span className="flex-1">{error}</span>
              <button
                onClick={() => loadCameras()}
                className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs cursor-pointer"
              >
                <RefreshCw className="w-3 h-3" /> Retry
              </button>
            </motion.div>
          )}
        </AnimatePresence>

        {/* Skeleton loading */}
        {loading && (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5">
            {[1, 2, 3].map((i) => (
              <div
                key={i}
                className="aspect-video bg-card border border-border rounded-xl animate-pulse"
              />
            ))}
          </div>
        )}

        {/* Camera grid */}
        {!loading && (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5 flex-1 auto-rows-max overflow-y-auto pb-4">
            <AnimatePresence>
              {filtered.map((cam, i) => (
                <motion.div
                  key={cam.id}
                  initial={{ opacity: 0, scale: 0.95 }}
                  animate={{ opacity: 1, scale: 1 }}
                  exit={{ opacity: 0, scale: 0.9 }}
                  transition={{ delay: i * 0.04 }}
                  className="aspect-video"
                >
                  <CameraCard
                    camera={cam}
                    onEdit={() => setEditCamera(cam)}
                    onDelete={() => setDeleteTarget(cam)}
                    onToggle={() => handleToggle(cam)}
                  />
                </motion.div>
              ))}
            </AnimatePresence>

            {/* Empty state */}
            {filtered.length === 0 && (
              <div className="col-span-4 flex flex-col items-center justify-center h-48 text-muted-foreground gap-3">
                <Camera className="w-10 h-10 opacity-20" />
                <span className="font-mono text-xs uppercase tracking-widest">
                  {cameras.length === 0
                    ? "No cameras configured yet"
                    : `No cameras match "${filter}"`}
                </span>
                {cameras.length === 0 && (
                  <button
                    onClick={() => setAddOpen(true)}
                    className="mt-2 flex items-center gap-2 text-xs font-mono text-primary hover:text-primary/80 transition-colors cursor-pointer"
                  >
                    <PlusCircle className="w-3.5 h-3.5" />
                    Add your first camera
                  </button>
                )}
              </div>
            )}
          </div>
        )}
      </div>
    </>
  );
}
```

---

### `frontend/src/pages/Dashboard.jsx`

```jsx
import { useState, useEffect, useCallback, useMemo } from "react";
import { motion } from "framer-motion";
import { useLocation } from "wouter";
import { Camera, RefreshCw, AlertCircle, LayoutDashboard, Zap, Image, ShieldAlert } from "lucide-react";

import CameraCard from "../components/CameraCard";
import ThreatBadge from "../components/ThreatBadge";
import SystemStatusPanel from "../components/SystemStatusPanel";
import AIPerformancePanel from "../components/AIPerformancePanel";
import ActivityFeed from "../components/ActivityFeed";

import { getEvents, getFilteredEvents, getLatestThreat, getCameras, getStorage } from "../api/api";

const CIRCUMFERENCE = 2 * Math.PI * 52;
const POLL_INTERVAL_MS = 2000;

const SEVERITY_SCORE = {
  critical: 100, high: 75, medium: 45, low: 20, safe: 0,
};
const SEVERITY_RING_COLOR = {
  critical: "hsl(356 89% 47%)",
  high:     "hsl(25 95% 53%)",
  medium:   "hsl(45 96% 51%)",
  low:      "hsl(145 80% 42%)",
  safe:     "hsl(145 80% 42%)",
};
const THREAT_COLOR = {
  critical: "text-red-400", high: "text-orange-400", medium: "text-yellow-400",
  safe: "text-green-400", low: "text-green-400",
};

function ClickableStatCard({ value, label, sublabel, onClick, accentClass = "text-primary", icon: Icon }) {
  return (
    <motion.button
      whileHover={{ scale: 1.03 }}
      whileTap={{ scale: 0.98 }}
      onClick={onClick}
      className="bg-card border border-border rounded-xl p-4 flex flex-col items-start gap-1 cursor-pointer hover:border-primary/40 transition-colors text-left w-full"
    >
      <div className="flex items-center justify-between w-full">
        <span className={`text-2xl font-bold font-mono ${accentClass}`}>{value}</span>
        {Icon && <Icon className={`w-5 h-5 ${accentClass} opacity-60`} />}
      </div>
      <span className="text-xs font-mono uppercase tracking-wider text-foreground">{label}</span>
      {sublabel && <span className="text-[10px] text-muted-foreground font-mono">{sublabel}</span>}
    </motion.button>
  );
}

export default function Dashboard() {
  const [cameras,      setCameras]      = useState([]);
  const [events,       setEvents]       = useState([]);
  const [latestThreat, setLatestThreat] = useState(null);
  const [storage,      setStorage]      = useState(null);
  const [loading,      setLoading]      = useState(true);
  const [error,        setError]        = useState(null);
  const [retryCount,   setRetryCount]   = useState(0);
  const [lastUpdated,  setLastUpdated]  = useState(null);
  const [, navigate] = useLocation();

  const derivedThreatLevel = useMemo(() => {
    if (!latestThreat || !latestThreat.rawTimestamp) return "safe";
    const threatTime = new Date(
      latestThreat.rawTimestamp.includes("T")
        ? latestThreat.rawTimestamp
        : latestThreat.rawTimestamp.replace(" ", "T")
    ).getTime();
    const diff = Math.abs(Date.now() - threatTime) / 1000;
    return diff <= 10 ? (latestThreat.level ?? "safe") : "safe";
  }, [latestThreat]);

  const score  = useMemo(() => SEVERITY_SCORE[derivedThreatLevel] ?? 0, [derivedThreatLevel]);
  const offset = useMemo(() => CIRCUMFERENCE - (score / 100) * CIRCUMFERENCE, [score]);
  const ringColor = useMemo(
    () => SEVERITY_RING_COLOR[derivedThreatLevel] ?? SEVERITY_RING_COLOR.safe,
    [derivedThreatLevel]
  );

  const criticalCount = useMemo(() => events.filter((e) => e.severity === "critical").length, [events]);
  const highCount     = useMemo(() => events.filter((e) => e.severity === "high").length, [events]);

  const loadDashboard = useCallback(async () => {
    try {
      const today = new Date().toISOString().slice(0, 10);
      const [camerasData, eventsRes, threatData, storageData] = await Promise.all([
        getCameras(),
        getFilteredEvents({ date_from: today, date_to: today, per_page: 500 }),
        getLatestThreat(),
        getStorage(),
      ]);
      setCameras(camerasData);
      setEvents(eventsRes.events ?? []);
      setLatestThreat(threatData);
      setStorage(storageData);
      setError(null);
      setLoading(false);
      setLastUpdated(new Date());
    } catch {
      setError("Failed to connect to backend. Retrying…");
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadDashboard();
    const id = setInterval(loadDashboard, POLL_INTERVAL_MS);
    return () => clearInterval(id);
  }, [loadDashboard, retryCount]);

  const handleRetry = useCallback(() => {
    setLoading(true);
    setError(null);
    setRetryCount((c) => c + 1);
  }, []);

  const onlineCount  = useMemo(() => cameras.filter((c) => c.status === "online").length, [cameras]);
  const warningCount = useMemo(() => cameras.filter((c) => c.status === "warning").length, [cameras]);
  const offlineCount = useMemo(() => cameras.filter((c) => c.status === "offline").length, [cameras]);

  const lastUpdatedStr = lastUpdated
    ? lastUpdated.toLocaleTimeString("en-US", { hour12: false })
    : null;

  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      className="flex h-full gap-5"
    >
      {/* Error banner */}
      {error && (
        <div className="fixed top-20 right-6 z-50 flex items-center gap-3 bg-red-950/90 border border-red-500/50 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shadow-lg">
          <AlertCircle className="w-4 h-4 shrink-0" />
          <span>{error}</span>
          <button
            onClick={handleRetry}
            className="ml-2 flex items-center gap-1 text-red-200 hover:text-white transition-colors cursor-pointer"
          >
            <RefreshCw className="w-3.5 h-3.5" /> Retry
          </button>
        </div>
      )}

      {/* Loading overlay */}
      {loading && (
        <div className="absolute inset-0 z-40 flex items-center justify-center bg-background/60 backdrop-blur-sm">
          <div className="flex flex-col items-center gap-3 text-muted-foreground">
            <RefreshCw className="w-8 h-8 animate-spin text-primary" />
            <span className="font-mono text-xs uppercase tracking-widest">Loading surveillance data…</span>
          </div>
        </div>
      )}

      {/* ── LEFT COLUMN — Camera grid + Timeline ── */}
      <div className="flex-[7] flex flex-col gap-5 min-w-0">
        {/* Stat cards row */}
        <div className="grid grid-cols-4 gap-3 shrink-0">
          <ClickableStatCard
            value={criticalCount}
            label="Critical Alerts"
            sublabel="Click to view"
            accentClass="text-red-400"
            icon={ShieldAlert}
            onClick={() => navigate("/events")}
          />
          <ClickableStatCard
            value={cameras.length}
            label="Total Cameras"
            sublabel={`${onlineCount} online`}
            accentClass="text-blue-400"
            icon={Camera}
            onClick={() => navigate("/cameras")}
          />
          <ClickableStatCard
            value={events.length}
            label="Events Today"
            sublabel={`${highCount} high severity`}
            accentClass="text-primary"
            icon={Zap}
            onClick={() => navigate("/events")}
          />
          <ClickableStatCard
            value={storage?.snapshot_count ?? "—"}
            label="Snapshots"
            sublabel={storage ? `${storage.used_mb} MB used` : ""}
            accentClass="text-green-400"
            icon={Image}
            onClick={() => navigate("/snapshots")}
          />
        </div>

        {/* Camera header */}
        <div className="flex items-center justify-between shrink-0">
          <div className="flex items-center gap-3">
            <h2 className="text-xl font-bold font-mono tracking-widest uppercase">Live Surveillance</h2>
            {lastUpdatedStr && (
              <span className="text-[10px] font-mono text-muted-foreground/60">· {lastUpdatedStr}</span>
            )}
          </div>
          <div className="flex gap-4 text-xs font-mono">
            <span className="flex items-center gap-1.5">
              <div className="w-2 h-2 rounded-full bg-green-500" />
              Online ({onlineCount})
            </span>
            <span className="flex items-center gap-1.5">
              <div className="w-2 h-2 rounded-full bg-yellow-400" />
              Warning ({warningCount})
            </span>
            <span className="flex items-center gap-1.5">
              <div className="w-2 h-2 rounded-full bg-red-500" />
              Offline ({offlineCount})
            </span>
          </div>
        </div>

        {/* Camera grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 flex-1">
          {cameras.slice(0, 6).map((cam) => (
            <CameraCard key={cam.id} camera={cam} />
          ))}
          {cameras.length === 0 && !loading && (
            <div className="col-span-3 flex items-center justify-center h-40 text-muted-foreground font-mono text-xs uppercase tracking-widest">
              No cameras available
            </div>
          )}
        </div>

        {/* Timeline */}
        <div className="bg-card border border-border rounded-xl p-4 shrink-0" style={{ height: '7rem' }}>
          <div className="flex items-center justify-between mb-2">
            <h3 className="text-[11px] font-mono uppercase text-muted-foreground tracking-widest">
              Event Timeline (Today)
            </h3>
            <span className="text-[10px] font-mono text-primary">{events.length} events</span>
          </div>
          <div className="relative" style={{ height: '3.5rem' }}>
            {/* Baseline */}
            <div className="absolute left-0 right-0 h-[1px] bg-border" style={{ top: '40%' }} />
            {/* Hour ticks */}
            {[0, 4, 8, 12, 16, 20, 24].map((h) => (
              <div
                key={h}
                className="absolute flex flex-col items-center"
                style={{ left: `${(h / 24) * 100}%`, transform: "translateX(-50%)", top: '40%' }}
              >
                <div className="w-[1px] h-2 bg-muted-foreground/40" />
                <span className="text-[9px] font-mono text-muted-foreground mt-0.5">
                  {String(h === 24 ? 0 : h).padStart(2, "0")}
                </span>
              </div>
            ))}
            {/* Event markers */}
            {events.map((evt) => {
              const parts = (evt.time || "").split(":").map(Number);
              const h = isNaN(parts[0]) ? 0 : parts[0];
              const m = isNaN(parts[1]) ? 0 : parts[1];
              const pos = Math.min(((h + m / 60) / 24) * 100, 99.5);
              const color =
                evt.severity === "critical"
                  ? "bg-red-500 shadow-[0_0_6px_rgba(255,59,48,0.9)]"
                  : evt.severity === "high"
                  ? "bg-orange-400"
                  : evt.severity === "medium"
                  ? "bg-yellow-400"
                  : "bg-green-500";
              return (
                <div
                  key={evt.id}
                  title={`${evt.time} — ${evt.threat} [${evt.camera}]`}
                  className={`absolute rounded-full cursor-pointer hover:scale-150 transition-transform ${color}`}
                  style={{
                    left: `${pos}%`,
                    top: 'calc(40% - 6px)',
                    width: '7px',
                    height: '14px',
                    transform: 'translateX(-50%)',
                  }}
                />
              );
            })}
          </div>
        </div>
      </div>

      {/* ── RIGHT COLUMN — Threat + Panels ── */}
      <div className="flex-[3] flex flex-col gap-4 min-w-0 overflow-y-auto">
        {/* Threat Ring */}
        <div className="bg-card border border-border rounded-xl p-5 flex flex-col items-center justify-center relative overflow-hidden shrink-0">
          <div
            className={`absolute inset-0 pointer-events-none ${
              derivedThreatLevel === "critical"
                ? "bg-gradient-to-b from-red-950/30 to-transparent"
                : derivedThreatLevel === "high"
                ? "bg-gradient-to-b from-orange-950/25 to-transparent"
                : "bg-gradient-to-b from-green-950/10 to-transparent"
            }`}
          />
          <h3 className="text-[11px] font-mono tracking-widest text-muted-foreground uppercase mb-4 z-10">
            System Threat Level
          </h3>
          <div className="relative w-28 h-28 flex items-center justify-center z-10">
            <svg className="absolute inset-0 w-full h-full -rotate-90">
              <circle cx="56" cy="56" r="52" className="stroke-muted/30" strokeWidth="8" fill="none" />
              <motion.circle
                cx="56" cy="56" r="52"
                stroke={ringColor} strokeWidth="8" fill="none"
                strokeLinecap="round"
                strokeDasharray={CIRCUMFERENCE}
                animate={{ strokeDashoffset: offset, stroke: ringColor }}
                transition={{ duration: 1.2, ease: "easeOut" }}
              />
            </svg>
            <div className="flex flex-col items-center">
              <span className={`text-xl font-bold font-mono uppercase tracking-widest ${THREAT_COLOR[derivedThreatLevel] ?? "text-muted-foreground"}`}>
                {derivedThreatLevel === "safe" ? "SAFE" : derivedThreatLevel.toUpperCase()}
              </span>
              {latestThreat && (
                <span className="text-[10px] font-mono text-muted-foreground mt-0.5">
                  {latestThreat.confidence}%
                </span>
              )}
            </div>
          </div>
        </div>

        {/* System Status Panel */}
        <SystemStatusPanel />

        {/* AI Performance Panel */}
        <AIPerformancePanel />

        {/* Activity Feed */}
        <div className="flex-1 min-h-[200px]">
          <ActivityFeed maxItems={10} />
        </div>
      </div>
    </motion.div>
  );
}

```

---

### `frontend/src/pages/Events.jsx`

```jsx
import { useSearch } from 'wouter';
import EventTable from '../components/EventTable';

export default function Events() {
  const search = useSearch();
  const params = new URLSearchParams(search);
  const filter = params.get('filter') ?? 'all';
  const status = params.get('status') ?? 'all';

  return <EventTable initialFilter={filter} initialStatus={status} />;
}

```

---

### `frontend/src/pages/Settings.jsx`

```jsx
import { useState, useEffect, useCallback } from "react";
import {
  Settings as SettingsIcon,
  SlidersHorizontal,
  Bell,
  Monitor,
  RotateCcw,
  Save,
  CheckCircle2,
  XCircle,
  Loader2,
  ChevronRight,
} from "lucide-react";
import { getSettings, updateSettings, resetSettings } from "../api/api";

// ─── Tabs ────────────────────────────────────────────────────────────────────
const TABS = [
  { id: "detection",     label: "Detection",      icon: SlidersHorizontal },
  { id: "system",        label: "System",          icon: SettingsIcon },
  { id: "notifications", label: "Notifications",   icon: Bell },
  { id: "display",       label: "Display",          icon: Monitor },
];

// ─── Helpers ─────────────────────────────────────────────────────────────────
function Toggle({ checked, onChange }) {
  return (
    <label className="relative inline-flex items-center cursor-pointer">
      <input
        type="checkbox"
        checked={checked}
        onChange={(e) => onChange(e.target.checked)}
        className="sr-only peer"
      />
      <div className="w-11 h-6 bg-muted rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-primary transition-colors" />
    </label>
  );
}

function FieldRow({ label, hint, children }) {
  return (
    <div className="flex items-center justify-between gap-6 py-3.5 border-b border-border last:border-0">
      <div className="min-w-0">
        <p className="text-sm font-medium text-foreground leading-snug">{label}</p>
        {hint && <p className="text-xs text-muted-foreground mt-0.5">{hint}</p>}
      </div>
      <div className="shrink-0">{children}</div>
    </div>
  );
}

function SectionHeading({ children }) {
  return (
    <h3 className="text-xs font-bold font-mono uppercase tracking-widest text-primary mb-1 mt-6 first:mt-0 flex items-center gap-2">
      <ChevronRight className="w-3 h-3" />
      {children}
    </h3>
  );
}

function inputCls() {
  return "bg-background border border-border rounded-md px-3 py-2 text-sm text-foreground focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/50 transition-all w-44";
}

function selectCls() {
  return "bg-background border border-border rounded-md px-3 py-2 text-sm text-foreground focus:border-primary focus:outline-none transition-all w-44";
}

// ─── Tab panels ──────────────────────────────────────────────────────────────
function DetectionTab({ s, set }) {
  const pct = Math.round((s.confidence_threshold ?? 0.6) * 100);
  return (
    <div>
      <SectionHeading>AI Detection</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Confidence Threshold"
          hint={`Only detections ≥ ${pct}% confidence are recorded`}
        >
          <div className="flex items-center gap-3 w-44">
            <input
              type="range"
              min="0.10"
              max="0.99"
              step="0.01"
              value={s.confidence_threshold ?? 0.6}
              onChange={(e) => set("confidence_threshold", parseFloat(e.target.value))}
              className="flex-1 accent-primary h-1.5"
            />
            <span className="text-sm font-mono text-primary w-10 text-right">
              {pct}%
            </span>
          </div>
        </FieldRow>

        <FieldRow
          label="Compute Mode"
          hint="Where to run the neural network inference"
        >
          <select
            value={s.compute_mode ?? "auto"}
            onChange={(e) => set("compute_mode", e.target.value)}
            className={selectCls()}
          >
            <option value="auto">Auto (recommended)</option>
            <option value="cuda">Force CUDA (GPU)</option>
            <option value="cpu">Force CPU</option>
          </select>
        </FieldRow>
      </div>

      <SectionHeading>Snapshots</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Snapshot Capture"
          hint="Save a JPEG frame for every detection event"
        >
          <Toggle
            checked={Boolean(s.snapshot_enabled)}
            onChange={(v) => set("snapshot_enabled", v)}
          />
        </FieldRow>

        <FieldRow
          label="Max Snapshot Storage"
          hint="Oldest snapshots are pruned when this limit is reached"
        >
          <div className="flex items-center gap-2 w-44">
            <input
              type="number"
              min="50"
              max="10000"
              step="50"
              value={s.max_snapshot_storage ?? 500}
              onChange={(e) => set("max_snapshot_storage", parseInt(e.target.value, 10))}
              className={inputCls()}
            />
            <span className="text-xs text-muted-foreground">MB</span>
          </div>
        </FieldRow>
      </div>

      <SectionHeading>Auto Cleanup</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Enable Auto Cleanup"
          hint="Automatically delete snapshots older than the retention period"
        >
          <Toggle
            checked={s.snapshot_cleanup_enabled === "true" || s.snapshot_cleanup_enabled === true}
            onChange={(v) => set("snapshot_cleanup_enabled", v ? "true" : "false")}
          />
        </FieldRow>

        <FieldRow
          label="Snapshot Retention Period"
          hint="Snapshots older than this will be purged automatically"
        >
          <div className="flex gap-2 w-44">
            {[7, 30, 90].map((d) => (
              <button
                key={d}
                onClick={() => set("snapshot_cleanup_days", String(d))}
                className={`flex-1 px-2 py-2 rounded-lg text-xs font-mono uppercase tracking-wider border transition-all cursor-pointer ${
                  String(s.snapshot_cleanup_days ?? "90") === String(d)
                    ? "bg-primary text-primary-foreground border-primary"
                    : "bg-background text-muted-foreground border-border hover:border-primary/50"
                }`}
              >
                {d}d
              </button>
            ))}
          </div>
        </FieldRow>
      </div>
    </div>
  );
}

function SystemTab({ s, set }) {
  return (
    <div>
      <SectionHeading>Facility</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow label="Facility Name" hint="Displayed in headers and exports">
          <input
            type="text"
            value={s.facility_name ?? ""}
            onChange={(e) => set("facility_name", e.target.value)}
            className={inputCls()}
            maxLength={64}
          />
        </FieldRow>

        <FieldRow
          label="Data Retention Period"
          hint="Detection events older than this are purged"
        >
          <div className="flex items-center gap-2 w-44">
            <input
              type="number"
              min="1"
              max="3650"
              value={s.data_retention_days ?? 90}
              onChange={(e) => set("data_retention_days", parseInt(e.target.value, 10))}
              className={inputCls()}
            />
            <span className="text-xs text-muted-foreground">days</span>
          </div>
        </FieldRow>
      </div>

      <SectionHeading>Performance</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Dashboard Auto-Refresh"
          hint="How often the dashboard polls the backend"
        >
          <div className="flex items-center gap-2 w-44">
            <input
              type="number"
              min="1"
              max="60"
              value={s.auto_refresh_interval ?? 5}
              onChange={(e) => set("auto_refresh_interval", parseInt(e.target.value, 10))}
              className={inputCls()}
            />
            <span className="text-xs text-muted-foreground">sec</span>
          </div>
        </FieldRow>

        <FieldRow
          label="Camera Reconnect Delay"
          hint="Seconds to wait before retrying a dropped stream"
        >
          <div className="flex items-center gap-2 w-44">
            <input
              type="number"
              min="1"
              max="120"
              value={s.camera_reconnect_delay ?? 5}
              onChange={(e) => set("camera_reconnect_delay", parseInt(e.target.value, 10))}
              className={inputCls()}
            />
            <span className="text-xs text-muted-foreground">sec</span>
          </div>
        </FieldRow>

        <FieldRow
          label="Logging Level"
          hint="Verbosity of the backend log output"
        >
          <select
            value={s.logging_level ?? "INFO"}
            onChange={(e) => set("logging_level", e.target.value)}
            className={selectCls()}
          >
            <option value="DEBUG">DEBUG</option>
            <option value="INFO">INFO</option>
            <option value="WARNING">WARNING</option>
            <option value="ERROR">ERROR</option>
          </select>
        </FieldRow>
      </div>
    </div>
  );
}

function NotificationsTab({ s, set }) {
  return (
    <div>
      <SectionHeading>Alert Settings</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Browser Notifications"
          hint="Show system notification popups for critical events"
        >
          <Toggle
            checked={Boolean(s.notifications_enabled)}
            onChange={(v) => set("notifications_enabled", v)}
          />
        </FieldRow>

        <FieldRow
          label="Critical Alert Audio"
          hint="Play an alert sound when threat level is CRITICAL"
        >
          <Toggle
            checked={Boolean(s.audio_alerts_enabled ?? true)}
            onChange={(v) => set("audio_alerts_enabled", v)}
          />
        </FieldRow>

        <FieldRow
          label="Auto-Resolve Low Confidence Alerts"
          hint="Automatically close alerts with confidence < 40%"
        >
          <Toggle
            checked={Boolean(s.auto_resolve_low_confidence ?? true)}
            onChange={(v) => set("auto_resolve_low_confidence", v)}
          />
        </FieldRow>
      </div>
    </div>
  );
}

function DisplayTab({ s, set }) {
  return (
    <div>
      <SectionHeading>Appearance</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow label="Theme" hint="UI color scheme preference">
          <div className="flex gap-2 w-44">
            {["dark", "light"].map((t) => (
              <button
                key={t}
                onClick={() => set("theme", t)}
                className={`flex-1 px-3 py-2 rounded-lg text-xs font-mono uppercase tracking-wider border transition-all cursor-pointer ${
                  s.theme === t
                    ? "bg-primary text-primary-foreground border-primary shadow-[0_0_12px_rgba(229,9,20,0.35)]"
                    : "bg-background text-muted-foreground border-border hover:border-primary/50"
                }`}
              >
                {t}
              </button>
            ))}
          </div>
        </FieldRow>
      </div>
    </div>
  );
}

// ─── Main Page ───────────────────────────────────────────────────────────────
export default function Settings() {
  const [activeTab, setActiveTab] = useState("detection");
  const [settings,  setSettingsState] = useState({});
  const [loading,   setLoading]   = useState(true);
  const [saving,    setSaving]    = useState(false);
  const [toast,     setToast]     = useState(null); // {type: 'ok'|'err', msg}

  // ── Load settings on mount ──────────────────────────────────────────────
  const loadSettings = useCallback(async () => {
    try {
      setLoading(true);
      const data = await getSettings();
      setSettingsState(data);
    } catch {
      showToast("err", "Failed to load settings from server.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { loadSettings(); }, [loadSettings]);

  // ── Toast helper ────────────────────────────────────────────────────────
  function showToast(type, msg) {
    setToast({ type, msg });
    setTimeout(() => setToast(null), 3000);
  }

  // ── Update a single key in local state ─────────────────────────────────
  function set(key, value) {
    setSettingsState((prev) => ({ ...prev, [key]: value }));
  }

  // ── Save ────────────────────────────────────────────────────────────────
  async function handleSave() {
    try {
      setSaving(true);
      await updateSettings(settings);
      showToast("ok", "Configuration saved successfully.");
    } catch (err) {
      const msg = err?.response?.data?.error ?? "Save failed. Check the backend.";
      showToast("err", msg);
    } finally {
      setSaving(false);
    }
  }

  // ── Reset ───────────────────────────────────────────────────────────────
  async function handleReset() {
    if (!confirm("Reset ALL settings to factory defaults?")) return;
    try {
      setSaving(true);
      const defaults = await resetSettings();
      setSettingsState(defaults);
      showToast("ok", "Settings reset to defaults.");
    } catch {
      showToast("err", "Reset failed.");
    } finally {
      setSaving(false);
    }
  }

  // ── Render ───────────────────────────────────────────────────────────────
  const ActivePanel =
    activeTab === "detection"     ? DetectionTab :
    activeTab === "system"        ? SystemTab     :
    activeTab === "notifications" ? NotificationsTab :
                                    DisplayTab;

  return (
    <div className="flex flex-col h-full max-w-5xl mx-auto">
      {/* Header */}
      <div className="shrink-0 mb-8">
        <h1 className="text-2xl font-bold font-mono tracking-widest uppercase flex items-center gap-3">
          <SettingsIcon className="w-7 h-7 text-primary" />
          System Configuration
        </h1>
        <p className="text-muted-foreground text-sm mt-1">
          Persistent settings — changes apply live without restarting the server.
        </p>
      </div>

      <div className="flex flex-1 gap-8 overflow-hidden">
        {/* Sidebar nav */}
        <div className="w-52 shrink-0 space-y-1.5">
          {TABS.map((tab) => {
            const Icon = tab.icon;
            const active = activeTab === tab.id;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-all cursor-pointer ${
                  active
                    ? "bg-primary text-primary-foreground shadow-[0_0_15px_rgba(229,9,20,0.3)]"
                    : "bg-card text-muted-foreground border border-border hover:bg-muted/50 hover:text-foreground"
                }`}
              >
                <Icon className="w-4 h-4 shrink-0" />
                {tab.label}
              </button>
            );
          })}

          {/* Reset button in sidebar */}
          <button
            onClick={handleReset}
            disabled={saving || loading}
            className="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-all cursor-pointer mt-4 border border-border text-muted-foreground hover:border-destructive hover:text-destructive disabled:opacity-40"
          >
            <RotateCcw className="w-4 h-4 shrink-0" />
            Reset Defaults
          </button>
        </div>

        {/* Panel */}
        <div className="flex-1 flex flex-col overflow-hidden">
          <div className="flex-1 bg-card border border-border rounded-xl p-6 overflow-y-auto">
            {loading ? (
              <div className="flex flex-col items-center justify-center h-40 gap-3 text-muted-foreground">
                <Loader2 className="w-8 h-8 animate-spin text-primary" />
                <span className="text-xs font-mono uppercase tracking-widest">
                  Loading configuration…
                </span>
              </div>
            ) : (
              <ActivePanel s={settings} set={set} />
            )}
          </div>

          {/* Footer: toast + save button */}
          <div className="shrink-0 pt-4 flex items-center justify-between gap-4">
            {/* Toast */}
            <div className="flex-1">
              {toast?.type === "ok" && (
                <span className="inline-flex items-center gap-2 text-xs font-mono text-emerald-400 uppercase tracking-widest animate-pulse">
                  <CheckCircle2 className="w-4 h-4" />
                  {toast.msg}
                </span>
              )}
              {toast?.type === "err" && (
                <span className="inline-flex items-center gap-2 text-xs font-mono text-destructive uppercase tracking-widest">
                  <XCircle className="w-4 h-4" />
                  {toast.msg}
                </span>
              )}
            </div>

            {/* Save */}
            <button
              onClick={handleSave}
              disabled={saving || loading}
              className="inline-flex items-center gap-2 bg-primary hover:bg-primary/90 text-primary-foreground px-6 py-2.5 rounded-lg text-sm font-bold font-mono uppercase tracking-wider transition-colors shadow-[0_0_15px_rgba(229,9,20,0.3)] cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {saving ? (
                <Loader2 className="w-4 h-4 animate-spin" />
              ) : (
                <Save className="w-4 h-4" />
              )}
              {saving ? "Saving…" : "Save Configuration"}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

```

---

### `frontend/src/pages/Snapshots.jsx`

```jsx
import { useState, useEffect, useCallback, useMemo } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  Image, RefreshCw, AlertCircle, Download, X, Search,
  Trash2, HardDrive, ChevronLeft, ChevronRight, ZoomIn, ZoomOut,
} from "lucide-react";
import ThreatBadge from "../components/ThreatBadge";
import { getFilteredSnapshots, deleteSnapshot, bulkDeleteSnapshots, getStorage } from "../api/api";

const SNAP_BASE = "http://127.0.0.1:5000/api/snapshots";

function snapUrl(imagePath) {
  if (!imagePath) return null;
  return `${SNAP_BASE}/${encodeURIComponent(imagePath.split(/[/\\]/).pop())}`;
}

const DATE_FILTERS = [
  { label: "All",        value: null },
  { label: "Today",      value: "today" },
  { label: "Yesterday",  value: "yesterday" },
  { label: "This Week",  value: "week" },
  { label: "This Month", value: "month" },
];
const THREAT_FILTERS = ["All", "CRITICAL", "HIGH", "MEDIUM", "LOW"];
const PER_PAGE_OPTIONS = [12, 24, 48];

function dateRangeFor(preset) {
  const now = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  const fmt = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  if (!preset) return { date_from: null, date_to: null };
  if (preset === "today") {
    const s = fmt(now);
    return { date_from: s, date_to: s };
  }
  if (preset === "yesterday") {
    const d = new Date(now); d.setDate(d.getDate() - 1);
    const s = fmt(d);
    return { date_from: s, date_to: s };
  }
  if (preset === "week") {
    const d = new Date(now); d.setDate(d.getDate() - 6);
    return { date_from: fmt(d), date_to: fmt(now) };
  }
  if (preset === "month") {
    const d = new Date(now); d.setDate(1);
    return { date_from: fmt(d), date_to: fmt(now) };
  }
  return { date_from: null, date_to: null };
}

// ── Confirm dialog ───────────────────────────────────────────────────────────
function ConfirmDialog({ title, message, onConfirm, onCancel }) {
  return (
    <div className="fixed inset-0 z-[80] flex items-center justify-center">
      <div className="absolute inset-0 bg-black/60 backdrop-blur-sm" onClick={onCancel} />
      <motion.div
        initial={{ opacity: 0, scale: 0.92 }}
        animate={{ opacity: 1, scale: 1 }}
        className="relative bg-card border border-border rounded-xl p-6 w-80 shadow-2xl z-10"
      >
        <h3 className="text-sm font-bold font-mono uppercase tracking-widest text-foreground mb-2">{title}</h3>
        <p className="text-sm text-muted-foreground mb-5">{message}</p>
        <div className="flex gap-3">
          <button onClick={onCancel} className="flex-1 py-2 text-xs font-mono uppercase border border-border rounded-lg hover:bg-muted/40 transition-colors text-muted-foreground">Cancel</button>
          <button onClick={onConfirm} className="flex-1 py-2 text-xs font-mono uppercase bg-destructive text-destructive-foreground rounded-lg hover:opacity-90">Confirm</button>
        </div>
      </motion.div>
    </div>
  );
}

// ── Lightbox ─────────────────────────────────────────────────────────────────
function Lightbox({ snap, onClose, onDelete, onDownload }) {
  const [zoom, setZoom] = useState(1);
  const url = snapUrl(snap?.imagePath);

  useEffect(() => setZoom(1), [snap?.id]);

  if (!snap) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/90 backdrop-blur-sm" onClick={onClose}>
      <motion.div
        initial={{ opacity: 0, scale: 0.9 }}
        animate={{ opacity: 1, scale: 1 }}
        className="max-w-4xl w-full mx-4 relative"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="bg-card border border-border rounded-xl overflow-hidden shadow-2xl">
          {/* Header */}
          <div className="flex justify-between items-center px-4 py-3 border-b border-border bg-black/40">
            <span className="font-mono text-xs text-white uppercase tracking-wider">
              Snapshot #{snap.id} · {snap.camera}
            </span>
            <div className="flex items-center gap-2">
              <button onClick={() => setZoom((z) => Math.max(0.5, z - 0.25))} className="p-1 rounded hover:bg-white/10 text-white/70 hover:text-white transition-colors">
                <ZoomOut className="w-4 h-4" />
              </button>
              <span className="text-[10px] font-mono text-white/60 w-10 text-center">{Math.round(zoom * 100)}%</span>
              <button onClick={() => setZoom((z) => Math.min(3, z + 0.25))} className="p-1 rounded hover:bg-white/10 text-white/70 hover:text-white transition-colors">
                <ZoomIn className="w-4 h-4" />
              </button>
              <button onClick={onClose} className="p-1 rounded hover:bg-white/10 text-white/70 hover:text-white transition-colors ml-2">
                <X className="w-4 h-4" />
              </button>
            </div>
          </div>

          {/* Image */}
          <div className="overflow-auto bg-black" style={{ maxHeight: "70vh" }}>
            {url ? (
              <img
                src={url}
                alt={`Snapshot ${snap.id}`}
                style={{ transform: `scale(${zoom})`, transformOrigin: "top left", transition: "transform 0.2s" }}
                className="block"
                onError={(e) => { e.currentTarget.style.display = "none"; }}
              />
            ) : (
              <div className="flex items-center justify-center h-48 text-muted-foreground">
                <Image className="w-12 h-12 opacity-20" />
              </div>
            )}
          </div>

          {/* Footer */}
          <div className="p-4 flex justify-between items-center">
            <div>
              <div className="font-bold text-sm text-foreground">{snap.threat}</div>
              <div className="text-xs text-muted-foreground font-mono mt-0.5">
                {snap.time} · CONF: {snap.confidence}%
                {snap.fileSizeBytes > 0 && ` · ${(snap.fileSizeBytes / 1024).toFixed(1)} KB`}
              </div>
            </div>
            <div className="flex items-center gap-3">
              <ThreatBadge level={snap.severity} />
              <button onClick={() => onDownload(snap)} className="p-2 bg-muted rounded-lg hover:bg-primary/20 hover:text-primary transition-colors cursor-pointer">
                <Download className="w-4 h-4" />
              </button>
              <button onClick={() => onDelete(snap.id)} className="p-2 bg-muted rounded-lg hover:bg-red-500/20 hover:text-red-400 transition-colors cursor-pointer">
                <Trash2 className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>
      </motion.div>
    </div>
  );
}

// ── Main page ─────────────────────────────────────────────────────────────────
export default function Snapshots() {
  const [snapshots, setSnapshots]     = useState([]);
  const [total,     setTotal]         = useState(0);
  const [loading,   setLoading]       = useState(true);
  const [error,     setError]         = useState(null);
  const [selected,  setSelected]      = useState(null);    // lightbox
  const [selected2, setSelected2]     = useState(new Set()); // multi-select
  const [storage,   setStorage]       = useState(null);
  const [confirmDelete, setConfirmDelete] = useState(null);

  // Filters
  const [searchQuery, setSearchQuery]   = useState("");
  const [datePreset,  setDatePreset]    = useState(null);
  const [threatFilter,setThreatFilter]  = useState("All");
  const [perPage,     setPerPage]       = useState(24);
  const [page,        setPage]          = useState(1);

  const totalPages = Math.max(1, Math.ceil(total / perPage));

  const load = useCallback(async () => {
    setLoading(true);
    try {
      const { date_from, date_to } = dateRangeFor(datePreset);
      const params = { page, per_page: perPage };
      if (searchQuery) params.filename = searchQuery;
      if (threatFilter !== "All") params.threat = threatFilter;
      if (date_from) params.date_from = date_from;
      if (date_to)   params.date_to   = date_to;

      const [{ snapshots: data, total: t }, storageData] = await Promise.all([
        getFilteredSnapshots(params),
        getStorage(),
      ]);
      setSnapshots(data);
      setTotal(t);
      setStorage(storageData);
      setError(null);
    } catch {
      setError("Failed to load snapshots from backend.");
    } finally {
      setLoading(false);
    }
  }, [searchQuery, datePreset, threatFilter, page, perPage]);

  useEffect(() => {
    setPage(1);
  }, [searchQuery, datePreset, threatFilter, perPage]);

  useEffect(() => {
    load();
    const id = setInterval(load, 10000);
    return () => clearInterval(id);
  }, [load]);

  const handleDownload = (snap) => {
    const url = snapUrl(snap.imagePath);
    if (!url) return;
    const a = document.createElement("a");
    a.href = url;
    a.download = `snapshot_${snap.id}.jpg`;
    a.target = "_blank";
    a.click();
  };

  const handleDelete = (id) => {
    setConfirmDelete({ ids: [id], isBulk: false });
  };

  const handleBulkDelete = () => {
    if (selected2.size === 0) return;
    setConfirmDelete({ ids: [...selected2], isBulk: true });
  };

  const confirmDeleteAction = async () => {
    const { ids, isBulk } = confirmDelete;
    if (ids.length === 1 && !isBulk) {
      await deleteSnapshot(ids[0]);
      if (selected?.id === ids[0]) setSelected(null);
    } else {
      await bulkDeleteSnapshots(ids);
      setSelected2(new Set());
    }
    setConfirmDelete(null);
    load();
  };

  const toggleSelect2 = (id) => {
    setSelected2((prev) => {
      const next = new Set(prev);
      next.has(id) ? next.delete(id) : next.add(id);
      return next;
    });
  };

  const storageUsedMB   = storage?.used_mb ?? 0;
  const storageFreeMB   = storage?.free_mb ?? 0;
  const storageTotalGB  = storage?.disk_total_gb ?? 0;
  const storagePct      = storageTotalGB > 0 ? ((storageUsedMB / 1024) / storageTotalGB) * 100 : 0;

  return (
    <>
      {selected && (
        <Lightbox
          snap={selected}
          onClose={() => setSelected(null)}
          onDelete={(id) => { setSelected(null); handleDelete(id); }}
          onDownload={handleDownload}
        />
      )}
      {confirmDelete && (
        <ConfirmDialog
          title={confirmDelete.isBulk ? "Bulk Delete Snapshots" : "Delete Snapshot"}
          message={confirmDelete.isBulk ? `Delete ${confirmDelete.ids.length} snapshot(s)?` : `Delete snapshot #${confirmDelete.ids[0]}?`}
          onConfirm={confirmDeleteAction}
          onCancel={() => setConfirmDelete(null)}
        />
      )}

      <div className="flex flex-col h-full gap-5">
        {/* ── Header ── */}
        <div className="flex items-center justify-between shrink-0 flex-wrap gap-3">
          <div>
            <h1 className="text-2xl font-bold font-mono tracking-widest uppercase flex items-center gap-3">
              <Image className="w-7 h-7 text-primary" />
              Snapshot Gallery
            </h1>
            <p className="text-muted-foreground text-xs mt-1 font-mono">
              {total} snapshot{total !== 1 ? "s" : ""}
            </p>
          </div>
          <div className="flex items-center gap-2">
            {selected2.size > 0 && (
              <button
                onClick={handleBulkDelete}
                className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono uppercase bg-red-950/40 border border-red-500/40 text-red-400 rounded-lg hover:bg-red-950/60 transition-colors"
              >
                <Trash2 className="w-3.5 h-3.5" /> Delete {selected2.size}
              </button>
            )}
            <button onClick={load} className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground cursor-pointer">
              <RefreshCw className={`w-5 h-5 ${loading ? "animate-spin" : ""}`} />
            </button>
          </div>
        </div>

        {/* ── Storage Info ── */}
        {storage && (
          <div className="bg-card border border-border rounded-xl p-4 shrink-0">
            <div className="flex items-center justify-between mb-2">
              <div className="flex items-center gap-2 text-xs font-mono text-muted-foreground uppercase tracking-wider">
                <HardDrive className="w-3.5 h-3.5" />
                Storage
              </div>
              <div className="flex items-center gap-4 text-xs font-mono">
                <span><span className="text-foreground font-medium">{storage.snapshot_count}</span> snapshots</span>
                <span><span className="text-foreground font-medium">{storageUsedMB.toFixed(1)} MB</span> used</span>
                <span><span className="text-foreground font-medium">{storageFreeMB.toFixed(0)} MB</span> free</span>
              </div>
            </div>
            <div className="w-full h-1.5 bg-muted rounded-full overflow-hidden">
              <motion.div
                className={`h-full rounded-full ${storagePct > 85 ? "bg-red-500" : storagePct > 60 ? "bg-yellow-400" : "bg-green-500"}`}
                initial={{ width: 0 }}
                animate={{ width: `${Math.min(100, storagePct)}%` }}
                transition={{ duration: 0.6 }}
              />
            </div>
          </div>
        )}

        {/* ── Search + Filters ── */}
        <div className="flex flex-wrap items-center gap-3 shrink-0">
          {/* Search */}
          <div className="relative group">
            <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground group-focus-within:text-primary transition-colors" />
            <input
              type="search"
              placeholder="Search by filename…"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="bg-card border border-border rounded-lg pl-9 pr-4 py-2 text-xs w-48 outline-none focus:border-primary text-foreground placeholder:text-muted-foreground transition-all"
            />
          </div>

          {/* Date presets */}
          <div className="flex bg-card border border-border rounded-lg p-1 gap-0.5">
            {DATE_FILTERS.map((f) => (
              <button
                key={f.label}
                onClick={() => setDatePreset(f.value)}
                className={`px-2.5 py-1 text-xs font-mono uppercase rounded-md transition-colors ${
                  datePreset === f.value
                    ? "bg-primary text-primary-foreground"
                    : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                }`}
              >
                {f.label}
              </button>
            ))}
          </div>

          {/* Threat filter */}
          <div className="flex bg-card border border-border rounded-lg p-1 gap-0.5">
            {THREAT_FILTERS.map((f) => (
              <button
                key={f}
                onClick={() => setThreatFilter(f)}
                className={`px-2.5 py-1 text-xs font-mono uppercase rounded-md transition-colors ${
                  threatFilter === f
                    ? "bg-primary text-primary-foreground"
                    : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                }`}
              >
                {f}
              </button>
            ))}
          </div>

          {/* Per page */}
          <div className="flex bg-card border border-border rounded-lg p-1 gap-0.5">
            {PER_PAGE_OPTIONS.map((n) => (
              <button
                key={n}
                onClick={() => setPerPage(n)}
                className={`px-2.5 py-1 text-xs font-mono rounded-md transition-colors ${
                  perPage === n
                    ? "bg-primary text-primary-foreground"
                    : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                }`}
              >
                {n}
              </button>
            ))}
          </div>
        </div>

        {/* ── Error ── */}
        {error && (
          <div className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shrink-0">
            <AlertCircle className="w-4 h-4 shrink-0" />
            <span className="flex-1">{error}</span>
            <button onClick={load} className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs">
              <RefreshCw className="w-3 h-3" /> Retry
            </button>
          </div>
        )}

        {/* ── Grid ── */}
        <div className="flex-1 overflow-y-auto">
          {loading && (
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-6 gap-4">
              {Array.from({ length: perPage }).map((_, i) => (
                <div key={i} className="aspect-video bg-card border border-border rounded-xl animate-pulse" />
              ))}
            </div>
          )}

          {!loading && (
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-6 gap-4">
              {snapshots.map((snap, i) => {
                const imgUrl = snap.imageUrl;
                const isSelected = selected2.has(snap.id);
                return (
                  <motion.div
                    key={snap.id}
                    initial={{ opacity: 0, scale: 0.95 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: i * 0.02 }}
                    className={`cursor-pointer group relative aspect-video bg-black rounded-xl overflow-hidden border transition-all ${
                      isSelected
                        ? "border-primary ring-1 ring-primary"
                        : "border-border hover:border-primary/50"
                    }`}
                  >
                    {/* Click to open lightbox */}
                    <div className="absolute inset-0" onClick={() => setSelected(snap)} />

                    {imgUrl && (
                      <img
                        src={imgUrl}
                        alt={`Detection: ${snap.threat}`}
                        className="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                        onError={(e) => { e.currentTarget.style.display = "none"; }}
                      />
                    )}
                    {!imgUrl && (
                      <div className="absolute inset-0 flex items-center justify-center text-muted-foreground">
                        <Image className="w-8 h-8 opacity-20" />
                      </div>
                    )}

                    <div className="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent pointer-events-none" />

                    {/* Multi-select checkbox */}
                    <button
                      onClick={(e) => { e.stopPropagation(); toggleSelect2(snap.id); }}
                      className={`absolute top-2 left-2 w-5 h-5 rounded border flex items-center justify-center transition-all z-10 ${
                        isSelected
                          ? "bg-primary border-primary"
                          : "bg-black/40 border-white/30 opacity-0 group-hover:opacity-100"
                      }`}
                    >
                      {isSelected && <span className="text-white text-[9px] font-bold">✓</span>}
                    </button>

                    {/* Quick delete */}
                    <button
                      onClick={(e) => { e.stopPropagation(); handleDelete(snap.id); }}
                      className="absolute top-2 right-2 p-1 rounded bg-black/40 border border-white/20 text-white/60 hover:text-red-400 hover:bg-red-950/60 transition-colors opacity-0 group-hover:opacity-100 z-10"
                    >
                      <Trash2 className="w-3 h-3" />
                    </button>

                    <div className="absolute bottom-2 left-2 right-2 z-10">
                      <div className="font-bold text-xs text-white truncate">{snap.threat}</div>
                      <div className="flex justify-between items-center mt-1">
                        <ThreatBadge level={snap.severity} className="scale-90 origin-left" />
                        <span className="text-[10px] font-mono text-white/60">{snap.time}</span>
                      </div>
                    </div>
                  </motion.div>
                );
              })}

              {snapshots.length === 0 && (
                <div className="col-span-6 flex flex-col items-center justify-center h-40 text-muted-foreground gap-2">
                  <Image className="w-10 h-10 opacity-20" />
                  <span className="font-mono text-xs uppercase tracking-widest">No snapshots found</span>
                </div>
              )}
            </div>
          )}
        </div>

        {/* ── Pagination ── */}
        {totalPages > 1 && (
          <div className="flex items-center justify-between shrink-0">
            <span className="text-xs font-mono text-muted-foreground">
              Page {page} of {totalPages} · {total} total
            </span>
            <div className="flex items-center gap-2">
              <button
                onClick={() => setPage((p) => Math.max(1, p - 1))}
                disabled={page === 1}
                className="p-1.5 rounded-lg border border-border hover:bg-muted/40 disabled:opacity-30 disabled:cursor-not-allowed transition-colors"
              >
                <ChevronLeft className="w-4 h-4" />
              </button>
              {Array.from({ length: Math.min(5, totalPages) }, (_, i) => {
                const start = Math.max(1, Math.min(page - 2, totalPages - 4));
                const p = start + i;
                return p <= totalPages ? (
                  <button
                    key={p}
                    onClick={() => setPage(p)}
                    className={`w-7 h-7 text-xs font-mono rounded-lg border transition-colors ${
                      p === page
                        ? "bg-primary text-primary-foreground border-primary"
                        : "border-border text-muted-foreground hover:text-foreground hover:bg-muted/40"
                    }`}
                  >
                    {p}
                  </button>
                ) : null;
              })}
              <button
                onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
                disabled={page >= totalPages}
                className="p-1.5 rounded-lg border border-border hover:bg-muted/40 disabled:opacity-30 disabled:cursor-not-allowed transition-colors"
              >
                <ChevronRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        )}
      </div>
    </>
  );
}

```

---

### `logs/errors.log`

```

```

---

### `logs/surveillance.log`

```
2026-07-11 11:44:03,473 | INFO | smoke | 0.63 | 22.5 ms
2026-07-11 11:49:51,895 | INFO | smoke | 0.72 | 20.9 ms
2026-07-11 11:49:51,912 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-11 11:49:51,949 | INFO | smoke | 0.68 | 6.9 ms
2026-07-11 11:49:52,120 | INFO | smoke | 0.73 | 14.4 ms
2026-07-11 11:49:52,125 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-11 11:49:52,164 | INFO | smoke | 0.76 | 9.8 ms
2026-07-11 11:49:52,205 | INFO | smoke | 0.66 | 13.8 ms
2026-07-11 11:49:52,244 | INFO | smoke | 0.60 | 8.6 ms
2026-07-11 11:49:54,549 | INFO | smoke | 0.69 | 9.0 ms
2026-07-11 11:49:54,555 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-11 11:49:54,596 | INFO | smoke | 0.70 | 10.9 ms
2026-07-11 11:49:54,626 | INFO | smoke | 0.70 | 7.6 ms
2026-07-11 11:49:54,652 | INFO | smoke | 0.65 | 6.4 ms
2026-07-11 11:49:54,695 | INFO | smoke | 0.65 | 10.8 ms
2026-07-11 11:49:56,065 | INFO | smoke | 0.66 | 12.1 ms
2026-07-11 11:49:56,069 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-11 11:49:56,115 | INFO | smoke | 0.73 | 13.5 ms
2026-07-11 11:49:56,161 | INFO | smoke | 0.73 | 13.3 ms
2026-07-11 11:49:56,197 | INFO | smoke | 0.66 | 8.4 ms
2026-07-11 11:49:58,606 | INFO | smoke | 0.74 | 13.7 ms
2026-07-11 11:49:58,622 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.74 | Camera=Camera 1
2026-07-11 11:49:58,657 | INFO | smoke | 0.76 | 6.9 ms
2026-07-11 11:49:58,689 | INFO | smoke | 0.65 | 7.5 ms
2026-07-11 11:49:58,845 | INFO | smoke | 0.69 | 7.3 ms
2026-07-11 11:49:58,941 | INFO | smoke | 0.63 | 7.1 ms
2026-07-11 11:59:42,747 | INFO | ============================================================
2026-07-11 11:59:42,747 | INFO | AI SURVEILLANCE PLATFORM
2026-07-11 11:59:42,747 | INFO | ============================================================
2026-07-11 11:59:42,748 | INFO | Device : CUDA
2026-07-11 11:59:42,748 | INFO | Model  : C:\AI-Surveillance\models\weapon.pt
2026-07-11 11:59:56,061 | INFO | smoke | 0.75 | 18.4 ms
2026-07-11 11:59:56,068 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-07-11 11:59:56,096 | INFO | smoke | 0.62 | 7.9 ms
2026-07-11 11:59:57,858 | INFO | smoke | 0.62 | 10.6 ms
2026-07-11 11:59:57,876 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-11 11:59:58,155 | INFO | smoke | 0.67 | 10.7 ms
2026-07-11 11:59:58,172 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-11 12:18:32,442 | INFO | ============================================================
2026-07-11 12:18:32,442 | INFO | AI SURVEILLANCE PLATFORM
2026-07-11 12:18:32,443 | INFO | ============================================================
2026-07-11 12:18:32,443 | INFO | Device : CUDA
2026-07-11 12:18:32,443 | INFO | Model  : C:\AI-Surveillance\models\weapon.pt
2026-07-11 12:18:51,841 | INFO | smoke | 0.62 | 15.2 ms
2026-07-11 12:18:51,847 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-11 15:51:31,173 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-11 15:51:32,106 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-11 15:51:33,094 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.91 | Camera=Camera 1
2026-07-11 15:51:34,129 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.85 | Camera=Camera 1
2026-07-11 15:51:35,150 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.88 | Camera=Camera 1
2026-07-11 15:51:36,117 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.90 | Camera=Camera 1
2026-07-11 15:51:37,104 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-11 15:51:38,122 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.82 | Camera=Camera 1
2026-07-11 15:51:39,102 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.79 | Camera=Camera 1
2026-07-11 15:51:40,013 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-11 15:51:41,066 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-11 15:51:42,065 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.80 | Camera=Camera 1
2026-07-11 15:51:43,054 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.86 | Camera=Camera 1
2026-07-11 15:51:44,034 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.87 | Camera=Camera 1
2026-07-11 15:51:48,065 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.61 | Camera=Camera 1
2026-07-11 15:51:49,104 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.84 | Camera=Camera 1
2026-07-11 15:51:50,321 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.64 | Camera=Camera 1
2026-07-11 15:51:51,099 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.79 | Camera=Camera 1
2026-07-11 15:52:01,006 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-11 15:52:01,393 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.68 | Camera=Camera 1
2026-07-11 15:52:02,148 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.71 | Camera=Camera 1
2026-07-11 15:52:03,466 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-11 15:53:14,565 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.71 | Camera=Camera 1
2026-07-11 19:41:07,328 | INFO | ============================================================
2026-07-11 19:41:07,329 | INFO | AI SURVEILLANCE PLATFORM
2026-07-11 19:41:07,329 | INFO | ============================================================
2026-07-11 19:41:07,329 | INFO | Device : CUDA
2026-07-11 19:41:07,329 | INFO | Model  : c:\AI-Surveillance\models\weapon.pt
2026-07-11 19:43:29,465 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.78 | Camera=Camera 1
2026-07-11 19:43:30,103 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.77 | Camera=Camera 1
2026-07-11 19:43:31,094 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-11 19:43:32,102 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.75 | Camera=Camera 1
2026-07-11 19:43:37,884 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.60 | Camera=Camera 1
2026-07-11 19:43:38,132 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.73 | Camera=Camera 1
2026-07-11 19:43:39,106 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.78 | Camera=Camera 1
2026-07-11 19:43:40,095 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.78 | Camera=Camera 1
2026-07-11 19:43:41,052 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.78 | Camera=Camera 1
2026-07-11 19:43:42,116 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.74 | Camera=Camera 1
2026-07-11 19:43:43,057 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.73 | Camera=Camera 1
2026-07-11 19:43:44,131 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.80 | Camera=Camera 1
2026-07-11 19:43:45,111 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.79 | Camera=Camera 1
2026-07-11 19:43:46,076 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.79 | Camera=Camera 1
2026-07-11 19:43:47,131 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.82 | Camera=Camera 1
2026-07-11 19:43:48,018 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-11 19:43:49,074 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.80 | Camera=Camera 1
2026-07-11 19:43:50,108 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.81 | Camera=Camera 1
2026-07-11 19:43:51,114 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.83 | Camera=Camera 1
2026-07-11 19:43:52,065 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.83 | Camera=Camera 1
2026-07-11 19:43:53,109 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.75 | Camera=Camera 1
2026-07-11 19:43:54,162 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-11 19:44:03,463 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.64 | Camera=Camera 1
2026-07-11 19:44:04,035 | INFO | EVENT SAVED | Threat=CRITICAL | Object=Handgun | Confidence=0.67 | Camera=Camera 1
2026-07-11 19:47:25,539 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.76 | Camera=Camera 1
2026-07-11 19:47:26,075 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.73 | Camera=Camera 1
2026-07-11 19:47:27,261 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-11 19:47:40,611 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.76 | Camera=Camera 1
2026-07-11 19:47:41,025 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.75 | Camera=Camera 1
2026-07-11 19:47:42,038 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-11 19:49:41,117 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-11 19:49:42,128 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-11 19:49:43,405 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-11 19:49:44,067 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-11 19:49:45,047 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.63 | Camera=Camera 1
2026-07-11 19:50:03,060 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-11 19:50:05,865 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-11 19:50:06,065 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-11 19:50:07,475 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-11 19:50:09,012 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-11 19:50:09,151 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.61 | Camera=Camera 1
2026-07-11 19:50:10,391 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-11 19:50:11,048 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.75 | Camera=Camera 1
2026-07-11 19:50:13,117 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-11 19:50:14,044 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-11 19:50:15,079 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-11 19:50:16,048 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-11 19:50:17,026 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-11 19:50:18,076 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.73 | Camera=Camera 1
2026-07-11 19:50:19,055 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.79 | Camera=Camera 1
2026-07-11 19:50:20,045 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-11 19:50:21,087 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.66 | Camera=Camera 1
2026-07-11 19:50:22,200 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.64 | Camera=Camera 1
2026-07-11 19:51:22,497 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1
2026-07-11 19:51:23,094 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.60 | Camera=Camera 1
2026-07-11 19:51:24,054 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.66 | Camera=Camera 1
2026-07-11 19:51:25,019 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-11 19:51:26,028 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.72 | Camera=Camera 1
2026-07-11 19:51:36,752 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.64 | Camera=Camera 1
2026-07-11 19:51:37,041 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-11 19:51:39,558 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-11 19:51:40,038 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-11 19:51:41,257 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.69 | Camera=Camera 1
2026-07-11 19:51:42,734 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-11 19:51:43,070 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-11 19:51:44,058 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.63 | Camera=Camera 1
2026-07-11 19:51:45,028 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.67 | Camera=Camera 1
2026-07-11 19:51:46,891 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-11 19:51:47,034 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.70 | Camera=Camera 1
2026-07-11 19:51:48,064 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.69 | Camera=Camera 1
2026-07-11 19:51:49,067 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-07-11 19:51:50,025 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.75 | Camera=Camera 1
2026-07-11 19:51:51,051 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.77 | Camera=Camera 1
2026-07-11 19:51:52,027 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.72 | Camera=Camera 1
2026-07-11 19:51:53,039 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-11 19:51:54,038 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.67 | Camera=Camera 1
2026-07-11 19:51:55,099 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-11 19:51:56,699 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.62 | Camera=Camera 1
2026-07-11 19:52:00,249 | INFO | EVENT SAVED | Threat=HIGH | Object=smoke | Confidence=0.60 | Camera=Camera 1
2026-07-11 19:52:06,611 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.61 | Camera=Camera 1
2026-07-11 19:52:07,164 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.65 | Camera=Camera 1
2026-07-11 19:52:09,336 | INFO | EVENT SAVED | Threat=CRITICAL | Object=fire | Confidence=0.62 | Camera=Camera 1

```

---

### `renderer/__init__.py`

```python

```

---

### `renderer/renderer.py`

```python
"""
Renderer Module

Responsible for drawing bounding boxes, threat overlays, and FPS metrics on OpenCV frames.
"""

import cv2
import config


class Renderer:

    def draw_detection(self, frame, detection):
        """Draw bounding box and class label on frame."""
        x1, y1, x2, y2 = detection.x1, detection.y1, detection.x2, detection.y2

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            config.BOX_COLOR,
            config.BOX_THICKNESS,
        )

        label = f"{detection.class_name} {detection.confidence:.2f}"
        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            config.FONT_SCALE,
            config.TEXT_COLOR,
            config.FONT_THICKNESS,
        )

    def draw_fps(self, frame, fps):
        """Draw FPS counter on top-left of frame."""
        cv2.putText(
            frame,
            f"FPS : {fps}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2,
        )

    def draw_device(self, frame):
        """Draw device hardware accelerator name (CUDA/CPU)."""
        cv2.putText(
            frame,
            f"Device : {config.DEVICE.upper()}",
            (20, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 0),
            2,
        )

    def draw_camera_name(self, frame, name="Camera 1"):
        """Draw camera identifier name."""
        cv2.putText(
            frame,
            name,
            (20, 105),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2,
        )

    def draw_threat(self, frame, threat):
        """Draw threat level badge and warning text overlay."""
        if threat is None:
            return

        if threat.level == "CRITICAL":
            color = (0, 0, 255)
        elif threat.level == "HIGH":
            color = (0, 140, 255)
        elif threat.level == "MEDIUM":
            color = (0, 255, 255)
        else:
            color = (0, 255, 0)

        cv2.putText(
            frame,
            f"Threat : {threat.level}",
            (20, 140),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            color,
            2,
        )

        cv2.putText(
            frame,
            threat.reason,
            (20, 170),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2,
        )

    def show(self, frame):
        """Display image frame in OpenCV desktop GUI window."""
        cv2.imshow(config.WINDOW_NAME, frame)
```

---

### `storage/__init__.py`

```python

```

---

### `storage/snapshot_manager.py`

```python
"""
Snapshot Manager Module

Saves threat detection snapshot images to storage folder.
"""

from datetime import datetime
import os
import cv2

import config


class SnapshotManager:

    def __init__(self):
        self.folder = config.SNAPSHOT_FOLDER

    def save(self, frame):
        """Save frame to disk as timestamped JPG image and return absolute or relative path."""
        filename = datetime.now().strftime("%Y%m%d_%H%M%S.jpg")
        path = os.path.join(self.folder, filename)
        cv2.imwrite(path, frame)
        return path
```

---

### `threat_engine/__init__.py`

```python

```

---

### `threat_engine/engine.py`

```python
"""
Threat Assessment Engine Module

Converts raw detections into classified security threats and assigns risk scores.
"""

from dataclasses import dataclass


@dataclass
class Threat:
    level: str
    score: int
    reason: str


class ThreatEngine:

    def __init__(self):
        self.rules = {
            "Handgun": Threat(
                level="CRITICAL", score=100, reason="Handgun detected"
            ),
            "heavy-weapon": Threat(
                level="CRITICAL", score=100, reason="Heavy weapon detected"
            ),
            "fire": Threat(
                level="CRITICAL", score=100, reason="Fire detected"
            ),
            "smoke": Threat(
                level="HIGH", score=80, reason="Smoke detected"
            ),
        }

    def evaluate(self, detections):
        """Evaluate a list of detections and return the highest severity Threat."""
        if not detections:
            return None

        highest = None
        for detection in detections:
            threat = self.rules.get(detection.class_name)
            if threat is None:
                continue

            if highest is None or threat.score > highest.score:
                highest = threat

        return highest
```

---

### `utils/__init__.py`

```python

```

---

### `utils/fps.py`

```python
"""
FPS Counter Utility
"""

import time


class FPSCounter:

    def __init__(self):
        self.prev_time = time.time()
        self.fps = 0

    def update(self):
        """Calculate and return smoothed integer FPS."""
        current = time.time()
        delta = current - self.prev_time
        self.fps = 1 / delta if delta > 0 else 0
        self.prev_time = current
        return int(self.fps)
```

---

### `utils/logger.py`

```python
"""
Logging Utility Module

Configures file handlers for info logs, error logs, and stdout streaming.
"""

import logging
import os

# Create logs directory if needed
os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("AI-Surveillance")
logger.setLevel(logging.INFO)

# Prevent duplicate handlers if re-imported
if not logger.handlers:
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    # General Log File Handler
    info_handler = logging.FileHandler("logs/surveillance.log")
    info_handler.setLevel(logging.INFO)
    info_handler.setFormatter(formatter)

    # Error Log File Handler
    error_handler = logging.FileHandler("logs/errors.log")
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)

    # Console Output Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    logger.addHandler(info_handler)
    logger.addHandler(error_handler)
    logger.addHandler(console_handler)
```

---

