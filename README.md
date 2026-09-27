# KAVACH — Autonomous AI Surveillance & Threat Intelligence Platform 🛡️

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch 2.5+](https://img.shields.io/badge/PyTorch-2.5.1%2BCUDA-EE4C2C.svg?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Ultralytics YOLO](https://img.shields.io/badge/YOLO-Ultralytics-00FFFF.svg?logo=yolo&logoColor=black)](https://docs.ultralytics.com/)
[![React 19](https://img.shields.io/badge/React-19.1-61DAFB.svg?logo=react&logoColor=black)](https://react.dev/)
[![Flask 3.0](https://img.shields.io/badge/Flask-3.0-000000.svg?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Tailwind CSS 4](https://img.shields.io/badge/Tailwind-CSS%20v4-38B2AC.svg?logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![SQLite3](https://img.shields.io/badge/Database-SQLite3-003B57.svg?logo=sqlite&logoColor=white)](https://www.sqlite.org/)

**KAVACH** is an enterprise-grade, edge-deployable, autonomous physical security and real-time threat intelligence platform. Built for mission-critical facilities, perimeter security, and smart spaces, KAVACH ingests simultaneous multi-camera video streams (Webcams, RTSP IP cameras, NVR feeds, pre-recorded video files), processes each frame through a multi-model neural vision pipeline, assesses situational risk via a dynamic threat scoring engine, and immediately orchestrates multi-channel notifications (HTML emails with forensic snapshots and camera locations, local acoustic alarms, and live dashboard alerts).

---

## 📑 Table of Contents

1. [Key Features & Threat Domains](#-key-features--threat-domains)
2. [Architectural Overview](#-architectural-overview)
3. [Technology Stack](#-technology-stack)
4. [Repository Directory Structure](#-repository-directory-structure)
5. [Prerequisites & Hardware Requirements](#-prerequisites--hardware-requirements)
6. [Quickstart & Installation](#-quickstart--installation)
7. [Execution Modes](#-execution-modes)
   - [Mode 1: Full-Stack Web Surveillance Console (Recommended)](#mode-1-full-stack-web-surveillance-console-recommended)
   - [Mode 2: Single-Camera Standalone CLI](#mode-2-single-camera-standalone-cli)
   - [Mode 3: Multi-Camera Standalone CLI](#mode-3-multi-camera-standalone-cli)
   - [Mode 4: Standalone Live Violence Surveillance HUD](#mode-4-standalone-live-violence-surveillance-hud)
   - [Mode 5: Diagnostics & Calibration](#mode-5-diagnostics--calibration)
8. [Configuration & Environment Variables](#-configuration--environment-variables)
9. [REST API Reference](#-rest-api-reference)
10. [Custom AI Model Integration ("Drop & Play")](#-custom-ai-model-integration-drop--play)
11. [Troubleshooting & FAQs](#-troubleshooting--faqs)
12. [Detailed Technical Manual](#-detailed-technical-manual)

---

## 🚀 Key Features & Threat Domains

### 1. Multi-Threat Neural Detection Suite
* 🎯 **Firearms & Weapons Detection:** High-accuracy 2D spatial detection of handguns and heavy weapons (`models/weapon.pt`) with multi-layer false-positive mitigation (Handgun: `0.80`, Heavy-weapon: `0.75`, box sanity filters: `1500 px²` min area, `0.40` max frame ratio to eliminate phone/wallet confusion).
* 🔥 **Fire & Smoke Detection:** Fine-tuned on the industrial D-Fire surveillance dataset (`models/fire.pt`, upgraded to YOLOv8s v2) utilizing **asymmetric confidence thresholds** (Smoke: `0.60` to eliminate steam/fog/haze false positives; Fire: `0.40` to catch early lower-intensity flames) and box sanity filters (`800 px²` min area, `0.50` max frame ratio).
* 🥊 **Physical Violence & Brawl Detection:** Spatio-temporal action recognition using **FAIR X3D-M (3D-CNN)** with **2.0-second Uniform Temporal Sampling** and **Motion-Guided Spike Triggering** to catch rapid kinetic altercations without missing brief fight bursts.
* ⏱️ **Temporal Confirmation Filter:** Sliding-window persistence filter in `DetectionManager` requiring candidate threats to be verified across 3 hits in a 2.0-second window before escalating to `EventManager`, eliminating 1-2 frame transient flickers.

### 2. High-Performance Multi-Camera Pipeline
* 📹 **Multi-Source Ingestion:** Connect local USB webcams (`0`, `1`), network RTSP feeds (`rtsp://user:pass@ip:port/stream`), or video files (`.mp4`, `.avi`).
* 🔄 **Decoupled Architecture:** Thread-isolated capture rings separate frame reading from model inference, preventing RTSP buffer bloat and network lag.
* ⚡ **RTSP & Stream CPU Optimizations:** Target FPS limiting (`STREAM_TARGET_FPS = 15.0`), frame downscaling (`STREAM_SCALE`), configurable JPEG encoding quality (`STREAM_JPEG_QUALITY = 70`), and adaptive browser MJPEG rate limiting (~12 FPS) prevent CPU saturation across multi-camera deployments.
* 🛡️ **Auto-Reconnect & Failover:** Exponential reconnect backoff for network drops with persistent camera health state tracking (`Online`, `Warning`, `Offline`).
* ⚡ **Shared Model Singleton & `_GPU_LOCK`:** VRAM arbitration guarantees that all cameras share a single model instance in memory, allowing multi-camera execution on 6GB VRAM GPUs without out-of-memory errors.

### 3. Dynamic Threat Engine & Scoring
* ⚖️ **Hierarchical Risk Classification:** Categorizes live events into `CRITICAL` (score: 100), `HIGH` (score: 80–85), `MEDIUM` (score: 50), and `LOW` (score: 20–30).
* 🧠 **Keyword Heuristic Fallback:** Automatically scores newly added custom models based on class semantic naming (e.g., `knife`, `rifle`, `hazard`, `accident`).

### 4. Real-World Multi-Channel Alerting
* 📧 **SMTP Email Dispatch:** Delivers rich HTML security alerts featuring inline high-resolution forensic snapshots, an explicit **📍 Camera Location Card**, and a clickable **🗺️ Google Maps link** (auto-generated from GPS coordinates or location name).
* 🔊 **Local Acoustic Siren:** Plays high-decibel alert sounds (Pygame audio) with a graceful fallback to platform audio (`winsound.Beep`).
* ⏱️ **Cooldown State Machine:** Composite key rate-limiting `(camera_id, class_name, threat_level)` prevents alert storms during sustained incidents.
* 🧵 **Non-Blocking Execution:** Daemonized workers handle network I/O, ensuring video streaming and model inference never drop below 30 FPS.

### 5. Tactical Web Operations Console (React 19 + Tailwind CSS)
* 🎛️ **Live Surveillance Grid:** Responsive camera cards with full-screen focus switcher, signal strength indicators, and real-time bounding box overlays.
* 🌓 **Adaptive Theming Engine:** First-class Dark Mode and high-contrast Light Mode support via `ThemeContext` with instant settings toggle and localStorage persistence.
* 📍 **Smart Coordinate Ingestion:** Camera configuration modal supports smart clipboard pasting from Google Maps (auto-detects and splits `"lat, lng"` into coordinate fields).
* 📈 **Hardware Telemetry HUD:** Real-time telemetry monitoring CPU, RAM, Disk, and GPU VRAM/compute utilization via NVML/`nvidia-smi`.
* 📋 **Event Lifecycle Management:** Filter, inspect, add forensic operator notes, acknowledge, or close threat events.
* 🖼️ **Forensic Snapshots Lightbox:** High-resolution capture gallery with interactive zoom, inspection, and one-click download.
* ⚡ **Live Zero-Downtime Settings:** Mutate confidence thresholds, hardware compute modes, and retention policies in SQLite without server restarts.

---

## 🗺️ Architectural Overview

```mermaid
graph TD
    subgraph Video Ingestion Layer
        CAM1[Webcam 0] -->|Raw Frames| CS1[CameraStream Thread 1]
        CAM2[RTSP IP Camera] -->|RTSP H.264| CS2[CameraStream Thread 2]
        CAM3[Test Video .mp4] -->|Auto-Looping| CS3[CameraStream Thread 3]
    end

    subgraph Core AI Detection Engine
        CS1 & CS2 & CS3 --> REG[CameraRegistry Factory]
        REG --> FORK{Inference Fork}
        
        subgraph 2D Spatial Object Detectors
            FORK --> W_DET[WeaponDetector: models/weapon.pt]
            FORK --> F_DET[FireDetector: models/fire.pt]
        end
        
        subgraph 3D Spatio-Temporal Action Recognition
            FORK --> BUF[Per-Camera 2.0s Rolling Buffer]
            BUF --> SAMPLER[Uniform 16-Frame Sampler]
            SAMPLER --> GLOCK{_GPU_LOCK}
            GLOCK --> X3D[Shared X3D-M Singleton]
        end
    end

    subgraph Assessment & Orchestration
        W_DET & F_DET & X3D --> TE[ThreatEngine: Score & Severity]
        TE --> REND[Renderer: Tactical HUD Overlays]
        TE --> EM[EventManager: Deduplication & Gate]
    end

    subgraph Persistence & Dispatch
        EM --> DB[(SQLite: events.db)]
        EM --> DISK[Storage: /storage/snapshots/*.jpg]
        EM --> ALERTS[AlertService Asynchronous Dispatcher]
        ALERTS -->|SMTP TLS| EMAIL[HTML Email + Snapshot + Location]
        ALERTS -->|Pygame / winsound| AUDIO[Local Siren Warble]
        ALERTS -->|SQLite Push| TOAST[In-App Notification Center]
    end

    subgraph Client Presentation Layer
        REND -->|MJPEG Multipart Stream| API[Flask REST API :5000]
        DB & DISK --> API
        API --> WEB[React 19 Tactical Web Console :5173]
    end
```

---

## 🛠️ Technology Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Deep Learning & CV** | PyTorch 2.5.1+cu121, Torchvision 0.20.1 | Neural network execution, tensor operations, CUDA runtime |
| **Object Detection** | Ultralytics YOLOv8 / YOLO | 2D Spatial bounding box object detection (Weapons, Fire, Smoke) |
| **Action Recognition** | FAIR X3D-M (3D-CNN) | Spatio-temporal human action classification (Fights, Violence) |
| **Vision & Rendering** | OpenCV 4.10+ | Video capture, frame transforms, text rendering, MJPEG encoding |
| **Backend Framework** | Flask 3.0+, Flask-CORS 5.0+ | REST API routing, streaming endpoints, process orchestration |
| **Telemetry & System** | psutil 5.9+, nvidia-smi / NVML | CPU, RAM, Disk, and GPU hardware load monitoring |
| **Relational Database**| SQLite3 (WAL mode) | Persistent detections, camera registry, settings, and notifications |
| **Audio Engine** | Pygame 2.6+ / winsound | Low-latency local acoustic sirens and warning chimes |
| **Frontend Framework** | React 19.1+, Vite 7.1+ | Client-side reactive UI rendering and state management |
| **Styling & Icons** | Tailwind CSS v4, Lucide React | Tactical HUD aesthetic, responsive grids, iconography |
| **Animations & Routing**| Framer Motion 12+, Wouter 3.1+ | Micro-animations, alert pulse transitions, client-side routing |

---

## 📂 Repository Directory Structure

```text
c:/AI-Surveillance/
├── add_simulator_cameras.py       # Helper script to auto-register 5 RTSP CCTV simulator streams
├── backend/                       # Flask Web Server & API Layer
│   ├── routes/
│   │   ├── api.py                 # REST endpoints (/status, /cameras, /events, /snapshot-image, /settings, /video_feed)
│   │   └── pages.py               # Auxiliary Flask routes
│   ├── services/
│   │   ├── alert_service.py       # Asynchronous multi-channel alert dispatcher (Email, Audio)
│   │   ├── camera_service.py      # Camera health and status business logic
│   │   ├── database_service.py    # Database wrapper routines
│   │   ├── monitoring_service.py  # Hardware telemetry collector (CPU, RAM, GPU NVML, DB)
│   │   ├── notification_service.py# In-app notifications manager
│   │   ├── settings_service.py    # In-process config mutator & database settings synchronization
│   │   └── system_service.py      # Factory reset & system diagnostics
│   └── app.py                     # Flask server entry point (Port 5000)
│
├── camera/                        # Multi-Camera Streaming Subsystem
│   ├── camera_manager.py          # Singleton CameraRegistry, stream lifecycles, pipeline factory
│   └── stream.py                  # Threaded CameraStream capture loop, reconnect logic, FPS capping, downscaling
│
├── database/                      # Relational Storage Subsystem
│   └── db.py                      # DatabaseManager: schemas (detections, cameras, settings, notifications)
│
├── detection/                     # AI Vision & Model Inference
│   ├── base_detector.py           # Base YOLO wrapper for inference, confidence gating, and timing
│   ├── detection.py               # Detection dataclass container (coordinates, confidence, labels)
│   ├── detection_manager.py       # Multi-model orchestrator, models/ auto-discovery & temporal confirmation
│   ├── fire_detector.py           # Calibrated detector (Smoke: 0.60, Fire: 0.40, box sanity filter)
│   ├── violence_detector.py       # Stage 2 X3D-M 3D-CNN temporal violence detector & GPU lock
│   └── weapon_detector.py         # Specialized weapon detection wrapper (Handgun: 0.80, Heavy-weapon: 0.75)
│
├── event_manager/                 # Threat Event Coordination
│   └── event_manager.py           # Event deduplication, snapshot triggers, DB logging, alert dispatch
│
├── fire_detection/                # Fire Research & Model Training
│   ├── test_fire_model.py         # Multi-metric benchmark script on sample test datasets
│   ├── train_fire.py              # Initial YOLO fine-tuning pipeline on D-Fire surveillance dataset
│   └── train_fire_v2.py           # YOLOv8s fine-tuning pipeline for false-positive reduction
│
├── frontend/                      # React 19 + Tailwind CSS Tactical Operations Console
│   ├── src/
│   │   ├── api/api.js             # Axios API client bindings
│   │   ├── components/            # UI components (CameraCard, EventTable, SystemStatusPanel, Navbar, etc.)
│   │   ├── context/               # React Context providers (ThemeContext.jsx for Light/Dark mode)
│   │   ├── pages/                 # Full pages (Dashboard, Cameras, Events, Snapshots, Analytics, Settings)
│   │   ├── App.jsx                # Client application router
│   │   ├── index.css              # Global tokens and tactical theme styles (dark + light palettes)
│   │   └── main.jsx               # React DOM entry point
│   ├── package.json               # Node dependencies & Vite build scripts
│   └── vite.config.js             # Vite configuration
│
├── models/                        # Active Neural Weights Storage
│   ├── weapon.pt                  # YOLO weapon detection model (Handgun, Heavy Weapon)
│   ├── fire.pt                    # YOLO fire and smoke detection model (v2 fine-tuned, ~22.5 MB)
│   ├── backups/                   # Archived model checkpoints & rollback backups
│   └── test_models/               # CCTV validation and sample test images
│
├── renderer/                      # Video Frame Rendering
│   └── renderer.py                # OpenCV bounding boxes, confidence badges, tactical HUD overlays
│
├── storage/                       # Local Disk Artifact Storage
│   ├── snapshots/                 # High-resolution forensic JPEG threat captures
│   └── snapshot_manager.py        # Snapshot disk writing and path resolution
│
├── threat_engine/                 # Threat Evaluation & Classification
│   └── engine.py                  # Threat scoring rules (CRITICAL, HIGH, MEDIUM, LOW) & keyword fallback
│
├── utils/                         # Core Utilities
│   ├── fps.py                     # Real-time rolling FPS counter
│   └── logger.py                  # Dual-file and stdout logging configuration
│
├── violence_detection/            # Violence Research, Datasets & Standalone Runners
│   ├── models/final/              # X3D-M fine-tuned weights (final_x3d_realtime.pt)
│   ├── live_violence_detection.py # Standalone live surveillance runner with tactical HUD
│   └── train_violence.py          # 2-phase progressive transfer learning for RWF-2000
│   ├── threshold_sweep.py         # Precision-recall sweep tool for violence calibration
│   ├── eval_cctv_dataset.py       # CCTV Fights 500-video benchmark runner
│   └── violence_test.py           # Standalone prototype validator
│
├── app.py                         # Single-Camera Standalone CLI runner
├── app_multicamera.py             # Multi-Camera Standalone CLI runner
├── config.py                      # Global baseline system configuration
├── requirements.txt               # Complete Python dependencies specification
├── .env.example                   # Environment configuration template
├── README.md                      # This comprehensive documentation file
└── SYSTEM_DOCUMENTATION.md        # Master technical deep dive manual
```

---

## 💻 Prerequisites & Hardware Requirements

### System Requirements
* **Operating System:** Windows 10/11 (64-bit), Ubuntu 20.04/22.04 LTS, or macOS (Apple Silicon supported via MPS fallback).
* **Python:** Python 3.10, 3.11, or 3.12 (64-bit).
* **Node.js:** Node.js v18.x or v20.x (LTS) and `npm` v9+.
* **Hardware Compute:**
  * **GPU (Recommended):** NVIDIA GeForce GTX 1660 / RTX 3050 / RTX 4050 or higher with minimum **4 GB VRAM** (6 GB+ recommended for simultaneous multi-camera streams). CUDA 12.1+ installed.
  * **CPU Fallback:** Intel Core i5/i7 (8th Gen+) or AMD Ryzen 5/7. Will run in CPU mode automatically if no CUDA device is present.

---

## 🚦 Quickstart & Installation

Follow these steps to set up KAVACH on your machine from scratch.

### Step 1: Clone the Repository & Set Up Virtual Environment

```powershell
# Open terminal inside project directory
cd C:\AI-Surveillance

# Create a clean Python virtual environment
python -m venv venv

# Activate virtual environment
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1
# On Linux/macOS:
# source venv/bin/activate
```

### Step 2: Install Python Dependencies

```powershell
# Upgrade pip to latest version
python -m pip install --upgrade pip

# Install all backend, CV, and deep learning dependencies
pip install -r requirements.txt

# (Optional) Install real-world alert dependencies
pip install pygame python-dotenv
```

> [!TIP]
> If you have an NVIDIA GPU, verify that PyTorch detects CUDA by running:
> ```powershell
> python -c "import torch; print('CUDA Available:', torch.cuda.is_available(), '| Device:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'None')"
> ```

### Step 3: Configure Environment Variables

Create your local `.env` configuration file from the template:

```powershell
Copy-Item .env.example .env
```

Open `.env` in any text editor and configure your alert preferences:

```ini
# Enable or disable email notifications
ALERT_EMAIL_ENABLED=true
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_surveillance_email@gmail.com
SMTP_PASSWORD=your_16_digit_google_app_password
ALERT_EMAIL_FROM=your_surveillance_email@gmail.com
ALERT_EMAIL_TO=security_officer@example.com,admin@example.com

# Enable or disable local audio siren
ALERT_SOUND_ENABLED=true

# Cooldown to prevent alert storms (in seconds)
ALERT_COOLDOWN_CRITICAL=60
ALERT_COOLDOWN_HIGH=120
```

### Step 4: Install Frontend Dependencies

```powershell
cd C:\AI-Surveillance\frontend
npm install
cd ..
```

---

## 🎮 Execution Modes

KAVACH provides multiple operational modes tailored for development, headless deployment, or full-scale web monitoring.

### Mode 1: Full-Stack Web Surveillance Console (Recommended)

This is the primary production mode running both the Flask AI Backend and the React 19 Tactical Operations Dashboard.

**Terminal 1 — Launch Backend:**
```powershell
cd C:\AI-Surveillance\backend
python app.py
```
*Backend runs on `http://127.0.0.1:5000`. It initializes SQLite tables, boots `CameraRegistry`, loads neural weights into VRAM, and opens REST endpoints.*

**Terminal 2 — Launch Frontend Console:**
```powershell
cd C:\AI-Surveillance\frontend
npm run dev
```
*Frontend runs on `http://localhost:5173`. Open this URL in Chrome, Edge, or Firefox to access the dashboard.*

---

### Mode 2: Single-Camera Standalone CLI

Runs a standalone desktop OpenCV window using your default webcam (`source=0`) or configured video path. Bypasses the web server.

```powershell
cd C:\AI-Surveillance
python app.py
```
*Press `q` on the OpenCV video window to quit.*

---

### Mode 3: Multi-Camera Standalone CLI

Runs a multi-camera pipeline loop through `CameraManager`, printing live inferences to stdout and showing OpenCV windows.

```powershell
cd C:\AI-Surveillance
python app_multicamera.py
```

---

### Mode 4: Standalone Live Violence Surveillance HUD

Directly launches the calibrated X3D-M 3D-CNN violence detection pipeline with tactical top banner HUD and temporal window progress bar.

```powershell
cd C:\AI-Surveillance
# Run with default webcam
python violence_detection\live_violence_detection.py --source 0

# Or run with a video file
python violence_detection\live_violence_detection.py --source "path/to/test_fight.mp4"
```

---

### Mode 5: Diagnostics & Simulator Calibration

Verify individual models and configure multi-camera RTSP test environments:

```powershell
# Benchmark and validate the fine-tuned fire detection model
python fire_detection\test_fire_model.py

# Run violence detection threshold sweep (0.50 - 0.90)
python violence_detection\threshold_sweep.py

# Auto-register 5 RTSP CCTV simulator streams (e.g. MediaMTX) into SQLite
python add_simulator_cameras.py 172.17.6.102
```

---

## ⚙️ Configuration & Environment Variables

KAVACH employs a **decoupled three-layer configuration architecture**:

1. **Static Baseline (`config.py`):** Holds startup paths, default thresholds, font styles, and database location.
2. **Secrets & Real-World Alerts (`.env`):** Manages SMTP credentials, sender/recipient lists, audio paths, and cooldown timeouts.
3. **Dynamic In-Process Settings (`database/db.py` & `SettingsService`):** Persisted in SQLite `settings` table and mutated live at runtime via the Web Dashboard without requiring server restarts.

### Core Configuration Parameters

| Parameter | Configuration Location | Type | Default | Description |
| :--- | :--- | :--- | :--- | :--- |
| `VIDEO_SOURCE` | `config.py` / DB | int/str | `0` | Default camera input index or RTSP URL string. |
| `STREAM_TARGET_FPS` | `config.py` | float | `15.0` | Maximum capture thread processing rate (caps CPU usage on RTSP streams; 0 = uncapped). |
| `STREAM_SCALE` | `config.py` | float | `1.0` | Pre-inference resize factor (e.g. 0.75 halves pixel count for 1080p+ feeds). |
| `STREAM_JPEG_QUALITY` | `config.py` | int | `70` | JPEG compression quality (1–100) for MJPEG web streaming. |
| `CONFIDENCE_THRESHOLD` | `config.py` / Settings UI | float | `0.60` | Baseline confidence gate for custom models. |
| `_HANDGUN_CONF` | `detection/weapon_detector.py` | float | `0.80` | High-confidence gate to prevent phone/wallet misclassifications. |
| `_HEAVY_WEAPON_CONF` | `detection/weapon_detector.py` | float | `0.75` | Calibrated threshold for heavy weapon detections. |
| `_SMOKE_CONF` | `detection/fire_detector.py` | float | `0.60` | Raised threshold to filter steam, dust, fog, and haze false positives. |
| `_FIRE_CONF` | `detection/fire_detector.py` | float | `0.40` | Sensitive threshold ensuring low-scoring early flame detections are not missed. |
| `_THRESHOLD` (Violence)| `detection/violence_detector.py`| float | `0.70` | Softmax probability cutoff for confirmed brawl/violence. |
| `ALERT_EMAIL_ENABLED` | `.env` | bool | `false` | Master toggle for outgoing SMTP alert emails. |
| `ALERT_SOUND_ENABLED` | `.env` | bool | `true` | Master toggle for local acoustic buzzer. |
| `ALERT_COOLDOWN_CRITICAL`| `.env` / Settings UI | int | `60` | Cooldown period (seconds) for repeat CRITICAL threats. |
| `ALERT_COOLDOWN_HIGH` | `.env` / Settings UI | int | `120` | Cooldown period (seconds) for repeat HIGH threats. |
| `max_snapshot_storage`| Settings UI / DB | int | `500` | Maximum snapshot storage allocation (MB) before cleanup. |
| `data_retention_days` | Settings UI / DB | int | `90` | Automatic retention purge window for historical logs. |

---

## 📡 REST API Reference

All backend API routes are prefixed with `/api` and run on `http://127.0.0.1:5000`.

### 1. System & Telemetry Endpoints
| Endpoint | Method | Response | Description |
| :--- | :--- | :--- | :--- |
| `/api/status` | `GET` | JSON | Operational heartbeat of backend and active model. |
| `/api/system/status` | `GET` | JSON | Comprehensive CPU %, RAM, Disk, GPU VRAM, GPU compute %, and DB size. |
| `/api/models` | `GET` | JSON | Lists all active models, device (CUDA/CPU), file sizes, and class names (excludes `backup_*.pt`). |
| `/api/performance` | `GET` | JSON | Detection latency, FPS, dropped frames, and total frames processed. |
| `/api/storage` | `GET` | JSON | Snapshot storage usage, total disk capacity, and snapshot counts. |
| `/api/system/factory-reset`| `POST` | JSON | Wipes detections, snapshots, and logs while preserving camera topology. |

### 2. Camera Management Endpoints
| Endpoint | Method | Payload / Params | Description |
| :--- | :--- | :--- | :--- |
| `/api/cameras` | `GET` | None | Returns list of all registered cameras, status, FPS, resolution, and location. |
| `/api/cameras` | `POST` | `{name, source, type, location, latitude, longitude}` | Register and immediately start a new camera stream. GPS coords enable Google Maps link in alerts. |
| `/api/cameras/<id>` | `PUT` | `{name, source, type, location, latitude, longitude}` | Update camera details including GPS coordinates. |
| `/api/cameras/<id>` | `DELETE`| None | Stop capture thread, release RTSP socket, and remove camera. |
| `/api/cameras/<id>/toggle`| `PATCH`| None | Enable or disable a camera stream. |
| `/api/camera/<id>/restart`| `POST` | None | Force immediate capture thread restart and RTSP re-negotiation. |

### 3. Video Streaming Endpoints
| Endpoint | Method | Output | Description |
| :--- | :--- | :--- | :--- |
| `/api/video_feed/<camera_id>`| `GET` | `multipart/x-mixed-replace` | Live annotated MJPEG video stream for a specific camera. |
| `/api/video-feed` | `GET` | `multipart/x-mixed-replace` | Live stream for default/primary camera. |

### 4. Events & Threat Intelligence Endpoints
| Endpoint | Method | Query Parameters | Description |
| :--- | :--- | :--- | :--- |
| `/api/events` | `GET` | `threat, camera, search, date, page, limit` | Paginated and filtered threat event logs. |
| `/api/events/<id>` | `GET` | None | Detailed single event record. |
| `/api/events/<id>/acknowledge`| `POST` | None | Mark event as acknowledged by security operator. |
| `/api/events/<id>/close` | `POST` | None | Mark event as investigated and closed. |
| `/api/events/<id>/notes` | `PATCH` | `{notes: "..."}` | Save operator investigation notes to event record. |
| `/api/events/<id>` | `DELETE`| None | Soft-delete single event. |
| `/api/events/bulk-delete`| `DELETE`| `{ids: [...]}` | Bulk delete selected events. |
| `/api/statistics` | `GET` | None | Aggregate statistics (daily counts, severity distribution, threat breakdown). |
| `/api/latest-threat` | `GET` | None | Returns most recent active threat for dashboard warning banners. |

### 5. Snapshots & Notifications Endpoints
| Endpoint | Method | Parameters | Description |
| :--- | :--- | :--- | :--- |
| `/api/snapshots` | `GET` | `camera, threat, page, per_page, date_from, date_to` | Retrieve filtered and paginated list of captured forensic snapshots. |
| `/api/snapshot-image/<path:filename>`| `GET` | Path string | Dedicated endpoint serving raw JPEG snapshot image directly from disk. |
| `/api/snapshots/<id>` | `DELETE`| None | Delete snapshot record and associated image file from disk. |
| `/api/snapshots/bulk-delete` | `DELETE`| `{ids: [...]}` | Bulk delete snapshots by ID list. |
| `/api/notifications` | `GET` | None | Fetch unread and historical in-app notifications. |
| `/api/notifications/read-all`| `POST` | None | Mark all notifications as read. |
| `/api/search` | `GET` | `q=keyword` | Global search across events, cameras, and system logs. |

### 6. Dynamic Runtime Settings Endpoints
| Endpoint | Method | Payload | Description |
| :--- | :--- | :--- | :--- |
| `/api/settings` | `GET` | None | Fetch all typed persistent system settings. |
| `/api/settings` | `PUT` | `{key: value, ...}` | Persist and apply settings live to running models without restart. |
| `/api/settings/reset` | `POST` | None | Reset all settings to factory default values. |

---

## 🧩 Custom AI Model Integration ("Drop & Play")

KAVACH is architected with an open, dynamic model discovery subsystem. You can add new PyTorch YOLO models (`.pt`) with zero configuration:

### Method 1: Drop & Play (Automatic Model Discovery)
Simply drop your trained YOLO model file into the `models/` directory:

```text
c:/AI-Surveillance/models/
├── weapon.pt
├── fire.pt
└── knife_detector.pt    <-- Newly added model
```

* **Zero Code Changes:** `DetectionManager` automatically scans the `models/` folder upon startup, registers the model weights, moves them to the active compute device (`cuda` or `cpu`), and runs them on incoming video frames.
* **Automatic Threat Classification:** `ThreatEngine` matches detected class names against keyword heuristics:
  * Classes containing `gun`, `weapon`, `rifle`, `pistol`, `knife`, `blade`, `bomb`, `explosive` are scored **CRITICAL (100)**.
  * Classes containing `fight`, `intrusion`, `hazard`, `threat`, `smoke` are scored **HIGH (80)**.
  * Any other novel class defaults to **MEDIUM (50)**.

### Method 2: Custom Detector Class (Advanced Pre/Post Processing)
To implement custom confidence thresholds or multi-class filters, inherit from `BaseDetector`:

```python
# detection/custom_detector.py
from detection.base_detector import BaseDetector

class CustomDetector(BaseDetector):
    def __init__(self):
        super().__init__("models/custom_model.pt", name="Custom Industrial Detector")
```

---

## ❓ Troubleshooting & FAQs

### 1. Video stream is black or fails to connect
* **Webcam:** Ensure no other application (Zoom, Teams, Camera App) has an active lock on the webcam index `0`. Try setting `VIDEO_SOURCE = 1` in `config.py` or via the Settings dashboard.
* **RTSP IP Camera:** Verify that the RTSP URL is reachable via VLC Media Player (`Media -> Open Network Stream`). Ensure credentials (`rtsp://admin:password@ip:port/h264`) and firewall rules allow port `554`.

### 2. High GPU VRAM usage or Out of Memory (OOM)
* KAVACH uses a shared `_ModelSingleton` and module-level `_GPU_LOCK` for X3D-M. If you are adding multiple custom `.pt` models, consider using smaller YOLO variants (e.g., `yolov8n.pt` instead of `yolov8x.pt`).
* You can switch compute mode to `cpu` live via the Settings page (`Settings -> System -> Compute Device -> CPU`).

### 3. Email alerts are not sending
* Check `logs/surveillance.log` or `logs/errors.log` for SMTP errors.
* **Gmail Users:** You cannot use your regular account password. You must generate an **App Password** from [Google App Passwords](https://myaccount.google.com/apppasswords) and set it as `SMTP_PASSWORD` in `.env`.
* Ensure `ALERT_EMAIL_ENABLED=true` in `.env`.

### 4. Violence detector reports low confidence on obvious fights
* Ensure video is not played at $10\times$ fast-forward or extreme slow motion. The temporal sampling engine is calibrated for standard real-time surveillance video ($20 - 30\text{ FPS}$).

---

## 📖 Detailed Technical Manual

For deep architectural analyses, mathematical formulations of the temporal sampling breakthrough, GPU arbitration logic, full database schemas, and developer extensions, refer to the master technical documentation:

👉 **[SYSTEM_DOCUMENTATION.md](file:///c:/AI-Surveillance/SYSTEM_DOCUMENTATION.md)**

---

<div align="center">
  <b>KAVACH AI Surveillance Platform</b> — Autonomous Real-Time Threat Intelligence<br/>
  <i>Engineered for Reliability, Performance, and Physical Safety.</i>
</div>