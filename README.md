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

```text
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
```

---

## ⚙️ System Configuration (`config.py`)

You can customize the platform's execution inside `config.py`:

```python
# Video Input Source: 0 for Webcam, or a path string "video.mp4", or "rtsp://..."
VIDEO_SOURCE = 0

# Inference Device: "cuda" (if GPU is available) or "cpu"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# Confidence threshold for saving detection events
CONFIDENCE_THRESHOLD = 0.60
```

---

## 🚦 Getting Started

Follow these steps to run both the Python AI Backend and Vite React Frontend.

### Step 1: Run the Backend Server
1. Navigate to the project root directory.
2. (Optional) Create and activate a python virtual environment:
   ```bash
   python -m venv venv
   # Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # macOS / Linux:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the backend:
   ```bash
   cd backend
   python app.py
   ```
   *The backend runs locally on `http://127.0.0.1:5000`.*

### Step 2: Run the Frontend Application
1. Open a new terminal and navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install npm packages:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   *The client web app will load on `http://localhost:5173/`.*

---

## 🗺️ Working Schema & Architectural Workflow

This section outlines how the backend files interact, the roles of specific modules, the APIs exposed by the Flask server, and the sequential execution pipeline.

```mermaid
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
```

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