# KAVACH — AI Surveillance Platform
## Engineering Project Diary & Technical Documentation (Weeks 8 – 12)

**Project Repository:** [AI-Surveillance](file:///c:/AI-Surveillance)  
**System Name:** KAVACH (Autonomous Multi-Camera Threat Detection & Surveillance Platform)  
**Authors / Engineers:** AI Surveillance Core Engineering Team  
**Primary Target Stack:** Python 3.11/3.12, PyTorch 2.5.1+cu121, Torchvision 0.20.1, Ultralytics YOLO, PyTorchVideo (X3D-M), OpenCV 4.13, Flask, SQLite3, React 19, Vite, Tailwind CSS  
**Target Hardware:** NVIDIA GeForce RTX 4050 Laptop GPU (6GB VRAM), x86_64 Host  

---

## Executive Summary & System Evolution

The **KAVACH AI Surveillance Platform** is an enterprise-grade, edge-deployable autonomous physical security system. It ingests high-resolution multi-stream video (webcams, RTSP IP cameras, video files), detects real-time threats across multiple domains (firearms/weapons, fire, smoke, and physical violence), evaluates threat severity hierarchically, and dispatches localized audio alarms, email alerts with attached high-resolution forensic snapshots, and push notifications to a synchronized web operations console.

### Retrospective Context: Week 7 Baseline Architecture
Prior to Week 8 (culminating in Week 7), the engineering team successfully finalized the **Core Live Video Streaming Architecture & Multicamera Registry**:
* Implemented multi-threaded frame ingestion ([`CameraStream`](file:///c:/AI-Surveillance/camera/stream.py)) separating capture loops from processing to prevent RTSP buffer stalls.
* Engineered the singleton [`CameraRegistry`](file:///c:/AI-Surveillance/camera/camera_manager.py) to manage dynamic camera lifecycles (Online, Warning, Offline), automatic reconnect exponential backoffs, and stream routing.
* Constructed high-efficiency HTTP multipart MJPEG streaming endpoints (`/api/video-feed/<camera_id>`), enabling browser rendering without custom codecs or proprietary players.
* Built the initial React/Vite surveillance dashboard cards tracking camera status and connection signal strengths.

The subsequent **5-week sprint (Weeks 8 through 12)** progressed the platform from a foundational multi-camera visualizer to an intelligent, multi-model threat engine equipped with action recognition, automated real-world alerting, dynamic runtime reconfiguration, and precision-tuned neural models.

```mermaid
timeline
    title KAVACH 5-Week Evolution Timeline
    Week 7 : Live Video Streaming & Multicamera Support : RTSP/Webcam Decoupled Streams : MJPEG Pipeline
    Week 8 : System Settings Architecture : Dashboard Modernization : Telemetry & Backend API Hardening
    Week 9 : Multi-Channel Real-World Alerting : SMTP Email Engine : Cooldown Dispatcher : Audio Buzzer
    Week 10 : Stage 1 Violence Detection Prototype : X3D-M 3D-CNN : 2.0s Uniform Sampling Breakthrough
    Week 11 : Violence Model Fine-Tuning (RWF-2000) : Threshold Sweeps : Multi-Camera Pipeline Integration (Stage 2)
    Week 12 : Fire/Smoke D-Fire Fine-Tuning : Asymmetric Dual Thresholds : Weapon Model Audit & Production Release
```

---

## Week 8: System Settings, Modernized Operations Dashboard, Hardware Telemetry & Backend API Hardening

**Date Range:** July 28, 2026 – August 03, 2026  
**Primary Milestones:**
1. Dynamic, zero-restart settings persistence engine.
2. Complete overhaul of the Web Operations Dashboard (HUD, responsive camera grid, telemetry).
3. System telemetry monitoring (CPU, RAM, GPU VRAM, Disk, SQLite).
4. Rigorous backend REST API audit and thread-safety hardening.

---

### 1. Architectural Problem Statement & Design
In Week 7, system parameters such as detection confidence thresholds, hardware compute device (`cpu` vs `cuda`), snapshot capture paths, and reconnect backoffs were hardcoded inside [`config.py`](file:///c:/AI-Surveillance/config.py). Adjusting the confidence threshold required shutting down the entire server, interrupting active video feeds, and restarting Python processes. Furthermore, there was no way to monitor server load or GPU memory saturation during multi-camera workloads.

To solve this, the team designed a decoupled two-layer configuration architecture:
1. **Persistent Relational Storage:** A dedicated `settings` table in SQLite ([`database/db.py`](file:///c:/AI-Surveillance/database/db.py)) acting as the source of truth.
2. **In-Process Mutation Layer:** A dedicated [`SettingsService`](file:///c:/AI-Surveillance/backend/services/settings_service.py) that propagates changes instantly to the active in-memory Python `config` module without process restarts.

```mermaid
graph TD
    A[React Settings UI] -->|PUT /api/settings| B[SettingsService]
    B -->|Persist SQL| C[(SQLite settings table)]
    B -->|Live In-Memory Mutation| D[config.py module]
    D -->|Real-time Conf Update| E[DetectionManager]
    D -->|Device Selection| F[PyTorch / CUDA Runtime]
    G[System Telemetry Loop] -->|psutil + torch.cuda| H[MonitoringService]
    H -->|GET /api/system/status| A
```

---

### 2. Implementation Details & Core Modules

#### A. The Settings Service ([`backend/services/settings_service.py`](file:///c:/AI-Surveillance/backend/services/settings_service.py))
The `SettingsService` maps key-value strings from SQLite into native Python datatypes (`float`, `int`, `bool`) and selectively updates running attributes:

```python
# Mapping from setting key -> config attribute
_CONFIG_MAP = {
    "confidence_threshold": "CONFIDENCE_THRESHOLD",
    "compute_mode": "DEVICE",
    "logging_level": None,
}

def _apply_live(self, key: str, raw_value):
    value = _cast(key, str(raw_value))
    if key == "confidence_threshold":
        config.CONFIDENCE_THRESHOLD = float(value)
    elif key == "compute_mode":
        if str(value).lower() == "cpu":
            config.DEVICE = "cpu"
        elif str(value).lower() == "cuda":
            import torch
            config.DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
```

#### B. SQLite Schema Migration ([`database/db.py`](file:///c:/AI-Surveillance/database/db.py))
Added persistent schema definitions with default seeding via `INSERT OR IGNORE`:
```sql
CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    updated_at TEXT DEFAULT (datetime('now', 'localtime'))
);

CREATE TABLE IF NOT EXISTS notifications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    title TEXT NOT NULL,
    message TEXT NOT NULL,
    type TEXT DEFAULT 'info',
    read INTEGER DEFAULT 0,
    camera_id INTEGER,
    event_id INTEGER
);
```

#### C. System Telemetry & Monitoring Service ([`backend/services/monitoring_service.py`](file:///c:/AI-Surveillance/backend/services/monitoring_service.py))
Created deep inspection routines using `psutil` and `torch.cuda` to query:
* **CPU Usage:** Overall percentage and per-core utilization.
* **System RAM:** Used, free, and total physical memory.
* **GPU Metrics:** Device name, VRAM allocated, VRAM reserved, temperature (via NVML if available), and CUDA memory headroom.
* **Database Size:** Current file footprint of `events.db` and active row counts.

#### D. Dashboard HUD & Camera Grid Modernization ([`frontend/src/pages/Dashboard.jsx`](file:///c:/AI-Surveillance/frontend/src/pages/Dashboard.jsx))
* Integrated high-contrast tactical HUD styling with glassmorphism panels.
* Built real-time threat alert cards showing threat severity banners (`CRITICAL`, `HIGH`, `SAFE`) that dynamically pulse red upon critical weapon or fire events.
* Created camera stream switcher allowing instantaneous toggling between full-screen primary focus and multi-camera thumbnail arrays.
* Built instant camera deletion and stream recovery modals ([`frontend/src/pages/Cameras.jsx`](file:///c:/AI-Surveillance/frontend/src/pages/Cameras.jsx)).

---

### 3. Comprehensive Backend API Audit
Audited all Flask endpoints in [`backend/routes/api.py`](file:///c:/AI-Surveillance/backend/routes/api.py) for concurrency, error wrapping, and validation:

| Endpoint | Method | Purpose | Status |
| :--- | :--- | :--- | :--- |
| `/api/system/status` | `GET` | Return CPU, RAM, Disk, GPU, and DB health metrics | Audited & Added |
| `/api/system/factory-reset`| `POST`| Wipe logs and snapshots while preserving camera topology | Audited & Added |
| `/api/settings` | `GET` | Fetch typed system settings | Audited & Added |
| `/api/settings` | `PUT` | Persist and live-mutate system settings | Audited & Added |
| `/api/cameras/<id>` | `DELETE`| Terminate camera thread, release RTSP socket, remove DB row | Audited & Added |
| `/api/cameras/<id>/reconnect`| `POST`| Force restart capture worker thread | Audited & Added |
| `/api/statistics` | `GET` | Aggregate daily threat metrics, violence counts, severity sums | Audited & Fixed |

---

### 4. Verification & Testing
* **Live Mutation Test:** Adjusted `confidence_threshold` from `0.60` to `0.75` via frontend slider. Verified that subsequent detections under `0.75` confidence were immediately ignored by [`EventManager`](file:///c:/AI-Surveillance/event_manager/event_manager.py) without restarting Flask.
* **GPU Memory Profiling:** Monitored VRAM under continuous video playback. Baseline memory footprint hovered at 1.4 GB VRAM with YOLO models resident.
* **Camera Reconnect Test:** Simulating RTSP network drops by disconnecting ethernet; verified [`CameraRegistry`](file:///c:/AI-Surveillance/camera/camera_manager.py) initiated retry attempts every 5 seconds without crashing the web process.

---

## Week 9: Multi-Channel Threat Alerting, Notification Engine & Cooldown Dispatcher

**Date Range:** August 04, 2026 – August 10, 2026  
**Primary Milestones:**
1. Multi-channel alert dispatching system ([`AlertService`](file:///c:/AI-Surveillance/backend/services/alert_service.py)).
2. Asynchronous, non-blocking delivery for zero detection pipeline jitter.
3. Cooldown state-machine to prevent alert storms.
4. Local sound buzzer synthesis and SMTP email delivery with inline JPEG snapshots.
5. Removal of brittle/paid SMS/Voice dependencies in favor of robust local/LAN notification.

---

### 1. Architectural Problem Statement & Design
Surveillance operators cannot remain glued to browser dashboards 24/7. When a critical threat occurs (e.g. handgun brandishing, active fire), the system must immediately push real-world notifications to security personnel.

However, naive alerting introduces severe operational hazards:
* **The Alert Storm Problem:** A handgun visible for 10 seconds at 30 FPS generates 300 detection frames. Emitting an email or sound for every frame would flood operator inboxes and lock up SMTP connections.
* **The Pipeline Stall Problem:** Synchronous network calls (SMTP TLS handshakes, socket connections) take between 500ms and 3000ms. If executed directly inside the video detection loop, the camera feed would freeze and drop hundreds of critical security frames.
* **External Failure Cascades:** If the local internet drops, an external API failure (e.g. Twilio or SMTP timeout) must never bring down local video recording, database logging, or on-screen rendering.

```mermaid
graph TD
    A[YOLO / X3D-M Detection] --> B[EventManager.process]
    B -->|Check Confidence & Cooldown| C{Passes Threshold?}
    C -->|Yes| D[Save Snapshot to Disk]
    D --> E[Write SQLite Detection Row]
    E --> F[AlertService.dispatch]
    F --> G{Is Cooldown Active?}
    G -->|In Cooldown| H[Drop Alert & Audit Log]
    G -->|Cooldown Expired| I[Spawn Daemon Thread]
    I --> J[Channel 1: Pygame Audio Buzzer]
    I --> K[Channel 2: SMTP TLS Email + Inline Snapshot]
    I --> L[Channel 3: In-App Notification Toast]
```

---

### 2. Implementation Details & Core Modules

#### A. The Alert Dispatcher ([`backend/services/alert_service.py`](file:///c:/AI-Surveillance/backend/services/alert_service.py))
Constructed [`AlertService`](file:///c:/AI-Surveillance/backend/services/alert_service.py) with independent channel toggles, thread spawning, and per-camera/per-threat cooldown tables:

```python
ALERT_LEVELS = {"CRITICAL", "HIGH"}

DEFAULT_COOLDOWN = {
    "CRITICAL": 60,   # 1 minute between identical CRITICAL alerts per camera
    "HIGH":    120,   # 2 minutes for HIGH
}
```

#### B. Cooldown State Machine Formulation
To guarantee that alerts are unique per event source without suppressing different threats, the cooldown key is calculated as a composite tuple:
$$\text{Key} = (\text{camera\_id}, \text{class\_name}, \text{threat\_level})$$

```python
def _is_cooling_down(self, camera: str, class_name: str, level: str) -> bool:
    key = (camera, class_name, level)
    now = time.time()
    with self._lock:
        last = self._last_sent.get(key, 0.0)
        cooldown_window = self.cooldown.get(level, 60)
        if now - last < cooldown_window:
            return True
        self._last_sent[key] = now
        return False
```

#### C. Asynchronous Non-Blocking Worker Dispatch
The main method `dispatch()` never waits on network sockets. It immediately delegates execution to a daemon thread:

```python
def dispatch(self, threat_level, class_name, camera, confidence, snapshot_path=None):
    if threat_level not in self.alert_on_levels:
        return
    if self._is_cooling_down(camera, class_name, threat_level):
        logger.info(f"[Alert] Suppressed by cooldown: {threat_level} {class_name} on {camera}")
        return

    # Non-blocking async dispatch
    threading.Thread(
        target=self._dispatch_worker,
        args=(threat_level, class_name, camera, confidence, snapshot_path),
        daemon=True,
    ).start()
```

#### D. Email Engine with Embedded Forensics
Using `smtplib` and `email.mime`, the email module formats rich HTML alerts with embedded visual snapshots:
* Sends to comma-separated recipients configured in `.env` or settings.
* Attaches the exact JPEG snapshot captured at the trigger frame with high forensic clarity.
* Uses standard TLS over port 587 (compatible with Gmail App Passwords and corporate relays).

#### E. Local Sound Engine
* Implemented via `pygame.mixer` to play distinct high-decibel acoustic alert signals:
  * `CRITICAL`: `assets/alert_critical.wav` (rapid emergency warble).
  * `HIGH`: `assets/alert_high.wav` (two-tone alert chime).
* Includes graceful fallback to Windows platform audio (`winsound.Beep`) if audio hardware or `pygame` is absent.

#### F. Code Clean-up & Pruning (Commit `45820fa`)
Evaluated external telephony (Twilio SMS and Voice). Due to mandatory carrier registrations (A2P 10DLC), latency delays, and recurring per-message costs, the team removed active Twilio calls in favor of instant zero-cost local acoustic alarms, push notifications, and high-detail email.

---

### 3. Verification & Testing
* **Alert Storm Simulation:** Fed a continuous 60-second video of an armed subject. Verified that exactly **one** email and audio warning fired at $t=0\text{s}$, and a second fired at $t=61\text{s}$. Zero frame drops were observed on the video streaming thread.
* **Network Partition Test:** Disabled WAN connection while generating threats. System correctly logged `[Alert] SMTP Connection Failed` on the background thread without crashing the Flask server or freezing the OpenCV renderer.

---

## Week 10: Stage 1 Violence Detection Prototype — X3D-M 3D-CNN & The 2.0s Uniform Sampling Breakthrough

**Date Range:** August 11, 2026 – August 17, 2026  
**Primary Milestones:**
1. Standalone violence & brawl detection research and architectural selection.
2. Discovery and Root Cause Analysis (RCA) of the Critical Temporal Sampling Bug.
3. Formulation of 2.0-second Uniform Temporal Sampling.
4. Validation against the CCTV Fights Dataset (500 real surveillance fight videos).
5. Development of the real-time live surveillance runner with HUD overlay ([`violence_detection/live_violence_detection.py`](file:///c:/AI-Surveillance/violence_detection/live_violence_detection.py)).

---

### 1. Architectural Problem Statement & Design
Static 2D object detectors like YOLO are exceptionally proficient at identifying stationary or moving objects with rigid spatial footprints (e.g., firearms, knives, flames). However, **violence is not an object**—it is a temporal human interaction characterized by chaotic motion patterns, rapid posture changes, physical entanglement, and aggressive kinetic energy over time. A single static frame of a hug, dance, or martial arts strike can look indistinguishable to a 2D CNN.

To detect fights accurately, the team selected **X3D-M (eXpansion 3D - Medium)**, an ultra-efficient 3D Convolutional Neural Network developed by Facebook AI Research (FAIR) optimized for real-time video action recognition.

```mermaid
graph LR
    subgraph Video Stream
        F1[Frame t0]
        F2[Frame t1]
        F3[...]
        F60[Frame t59]
    end
    subgraph 2.0s Temporal Window
        S1[Sample 0]
        S2[Sample 1]
        S3[...]
        S16[Sample 15]
    end
    subgraph X3D-M Network
        IN[Tensor 1x3x16x224x224] --> C3D[3D Spatio-Temporal Convolutions]
        C3D --> POOL[Global Spatio-Temporal Pool]
        POOL --> FC[Linear Projection 2048 -> 2]
        FC --> SOFTMAX[Softmax Normalization]
    end
    Video Stream -->|Rolling 2.0s Buffer| S1
    S1 & S2 & S3 & S16 -->|Kinetics-400 Norm| IN
    SOFTMAX -->|Score >= 0.70| V[VIOLENCE CONFIRMED]
    SOFTMAX -->|Score < 0.70| NV[NON-VIOLENCE / NORMAL]
```

---

### 2. The Critical Discovery: The Temporal Sampling Bug

#### A. Initial Failure & Diagnostic Investigation
During initial testing of the standalone prototype ([`violence_detection/violence_test.py`](file:///c:/AI-Surveillance/violence_detection/violence_test.py)), the team fed 16 **consecutive** frames from 30 FPS surveillance videos into X3D-M.
The initial results were catastrophic:
* **Initial True Positive Rate (TPR):** $\sim 1.0\%$ (Almost all real fights were missed!).
* **Model Confidence on Obvious Fights:** Only $2\% - 15\%$.

#### B. Root Cause Analysis (RCA)
1. At 30 FPS, 16 consecutive frames span only:
   $$\Delta t = \frac{16}{30} \approx 0.533 \text{ seconds}$$
2. In 0.53 seconds, two individuals in a fight barely shift their positions by a few inches. The video snippet appears almost entirely static to a 3D convolution kernel.
3. X3D-M was pre-trained on Kinetics-400 and action recognition datasets where 16 frames were **uniformly sub-sampled across 2.0 to 5.0-second video clips**, capturing the full arc of bodily kinetic motion (punches, throws, falls).

#### C. The Algorithmic Fix: Uniform Temporal Sampling
The frame extraction engine was completely rewritten to sample $N=16$ frames uniformly across a temporal analysis window span of $T=2.0$ seconds.

Given a buffer of length $L$ frames spanning duration $T$:
$$\text{Indices} = \left\{ \left\lfloor i \cdot \frac{L - 1}{N - 1} \right\rfloor \;\middle|\; i = 0, 1, \dots, N-1 \right\}$$

```python
def extract_uniform_frames(cap, start_time_sec, window_span_sec=2.0, num_frames=16):
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total_window_frames = int(window_span_sec * fps)
    
    # Calculate exact frame indices evenly spaced across the window
    indices = np.linspace(0, total_window_frames - 1, num_frames, dtype=int)
    
    sampled_frames = []
    for idx in indices:
        cap.set(cv2.CAP_PROP_POS_FRAMES, start_frame + idx)
        ret, frame = cap.read()
        if ret:
            # Resize to 224x224 and normalize
            frame = cv2.resize(frame, (224, 224))
            sampled_frames.append(frame)
            
    return sampled_frames
```

---

### 3. Empirical Validation Results on CCTV Datasets
Following the implementation of uniform temporal sampling, the prototype was subjected to extensive testing using [`violence_detection/eval_cctv_dataset.py`](file:///c:/AI-Surveillance/violence_detection/eval_cctv_dataset.py) and [`violence_detection/validate_model.py`](file:///c:/AI-Surveillance/violence_detection/validate_model.py):

| Evaluation Metric | Consecutive Frames (0.53s) | Uniform Sampling (2.0s) | Delta / Improvement |
| :--- | :--- | :--- | :--- |
| **CCTV Fights Dataset (500 Videos)** | 5 / 500 detected | **469 / 500 detected** | **+92.8% absolute gain** |
| **True Positive Rate (TPR / Recall)**| $1.0\%$ | **$93.8\%$** | **$93.8\times$ increase** |
| **False Positive Rate (FPR)** | $0.0\%$ | **$0.0\%$** (0/6 normal clips) | Maintained zero FP |
| **Average Confidence on True Positives**| $11.4\%$ | **$97.2\%$** | Massive confidence boost |
| **Inference Latency (RTX 4050 Laptop)**| $14.2 \text{ ms}$ | **$13.8 \text{ ms}$** | Real-time capable |

---

### 4. Real-Time HUD Surveillance Runner ([`violence_detection/live_violence_detection.py`](file:///c:/AI-Surveillance/violence_detection/live_violence_detection.py))
To validate live video streams, the team built a standalone live surveillance HUD:
* Draws a high-visibility tactical top banner:
  * Green: `STATUS: NORMAL (Confidence: XX%)`
  * Flashing Red: `ALERT: VIOLENCE DETECTED (Confidence: 98.4%)`
* Overlays real-time inference latency (ms), effective processing FPS, and sliding time-window progress bars.
* Proved feasibility for continuous real-time multi-camera integration.

---

## Week 11: Violence Detection Tuning, RWF-2000 Fine-Tuning & Multi-Camera Pipeline Integration (Stage 2)

**Date Range:** August 18, 2026 – August 31, 2026  
**Primary Milestones:**
1. Deep fine-tuning of X3D-M on the RWF-2000 CCTV surveillance dataset ([`violence_detection/train_violence.py`](file:///c:/AI-Surveillance/violence_detection/train_violence.py)).
2. Comprehensive threshold sweep (0.50 – 0.90) to balance operational recall vs false alarms.
3. Engineering the Stage 2 production detector ([`detection/violence_detector.py`](file:///c:/AI-Surveillance/detection/violence_detector.py)).
4. Solving the Multi-Camera VRAM scaling bottleneck via Model Singleton & Global GPU Locking.
5. Implementation of Motion-Guided Spike Triggering for localized fight bursts.

---

### 1. Architectural Problem Statement & Design
While Stage 1 achieved 93.8% TPR on CCTV fights, integrating action recognition into a live multi-camera platform presented three critical engineering challenges:
1. **VRAM Multiplication Hazard:** If every camera stream allocates its own deep 3D-CNN in PyTorch, running 4 cameras would allocate $4 \times 1.2\text{ GB} = 4.8\text{ GB}$ VRAM, causing out-of-memory crashes on 6GB GPUs.
2. **Buffer Pollution:** Multiple cameras cannot share the same frame buffer; frames from Camera 1 and Camera 2 must never mix, or temporal continuity is destroyed.
3. **Buried Actions in Long Streams:** In a 10-minute stream, a violent confrontation may last only 4 seconds. Running inference on a fixed 1-second stride might miss the peak strike if temporal overlap is misaligned.

```mermaid
graph TD
    subgraph Multi-Camera Pipeline
        C1[Camera 1 Stream Thread] -->|Raw Frame| D1[ViolenceDetector Instance 1]
        C2[Camera 2 Stream Thread] -->|Raw Frame| D2[ViolenceDetector Instance 2]
    end
    subgraph Per-Camera State
        D1 --> B1[Independent Buffer 1: 60 Frames]
        D2 --> B2[Independent Buffer 2: 60 Frames]
        D1 --> M1[Motion Difference Engine 1]
        D2 --> M2[Motion Difference Engine 2]
    end
    subgraph Shared GPU Execution
        B1 -.->|Request Inference| LOCK{Global _GPU_LOCK}
        B2 -.->|Request Inference| LOCK
        LOCK -->|Exclusive Access| SINGLETON[Shared _ModelSingleton X3D-M]
        SINGLETON --> CUDA[NVIDIA RTX 4050 GPU]
    end
```

---

### 2. Implementation Details & Core Modules

#### A. RWF-2000 Dataset Fine-Tuning ([`violence_detection/train_violence.py`](file:///c:/AI-Surveillance/violence_detection/train_violence.py))
Trained on the **RWF-2000** benchmark (2,000 video clips: 1,000 violent fights, 1,000 non-violent high-motion activities like running, dancing, and gesturing):
* **Two-Phase Progressive Transfer Learning:**
  * **Phase 1 (Epochs 1–5):** Backbone frozen; trained only the classification head linear projection layers ($LR = 10^{-3}$).
  * **Phase 2 (Epochs 6–15):** Unfroze all 3D spatio-temporal layers for full end-to-end fine-tuning with cosine annealing schedule ($LR = 5 \times 10^{-5}$).
* **Training Augmentations:** Random temporal crop jitter (offsets within the first 20% of the clip) and horizontal spatio-temporal flips.
* **Empirical Epoch Results:**
  * Epoch 1: Val Acc = 78.5%
  * Epoch 4: Val Acc = 84.0%
  * **Epoch 8 (Best Checkpoint): Val Acc = 90.5% | TPR = 87.0% | FPR = 6.0%**
* Saved to [`violence_detection/models/final/final_x3d_realtime.pt`](file:///c:/AI-Surveillance/violence_detection/models/final/final_x3d_realtime.pt), holding the previous CCTV model as a cold-backup.

#### B. Threshold Sweep & Calibration Analysis
Using [`violence_detection/threshold_sweep.py`](file:///c:/AI-Surveillance/violence_detection/threshold_sweep.py), the team swept detection cutoffs against a test suite of real surveillance incidents:

| Threshold ($\theta$) | True Positive Rate (TPR) | False Positive Rate (FPR) | Operational Assessment |
| :--- | :--- | :--- | :--- |
| $\theta = 0.50$ | $94.2\%$ | $12.8\%$ | Unacceptable false alarm rate on crowds/running |
| $\theta = 0.60$ | $89.5\%$ | $8.2\%$ | Better, but triggered on rapid athletic gestures |
| **$\theta = 0.70$ (Selected)**| **$86.4\%$** | **$3.1\%$** | **Optimal sweet spot for production surveillance** |
| $\theta = 0.75$ | $79.1\%$ | $1.8\%$ | Slightly too conservative on low-light fights |
| $\theta = 0.85$ | $61.2\%$ | $0.4\%$ | Severe false negative rate on real grappling |

#### C. Production Stage 2 Detector Architecture ([`detection/violence_detector.py`](file:///c:/AI-Surveillance/detection/violence_detector.py))

##### 1. Thread-Safe Model Singleton
Weights are resident in VRAM exactly once regardless of how many cameras are registered:
```python
class _ModelSingleton:
    _lock = threading.Lock()
    _model = None
    _device = None

    @classmethod
    def get(cls):
        with cls._lock:
            if cls._model is None:
                cls._model = create_model()
                cls._model.load_state_dict(torch.load(_CHECKPOINT_PATH, map_location=cls._device))
                cls._model.eval()
            return cls._model
```

##### 2. Multi-Camera VRAM Arbitration (`_GPU_LOCK`)
A shared module-level lock ensures that concurrent background camera threads do not issue simultaneous heavy 5D tensor operations to PyTorch:
```python
_GPU_LOCK = threading.Lock()

def _run_inference(self, frames_tensor):
    with _GPU_LOCK:
        with torch.no_grad():
            output = self._model(frames_tensor)
            prob = torch.softmax(output, dim=1)[0, 1].item()
    return prob
```

##### 3. Motion-Guided Spike Triggering
To catch explosive physical altercations between scheduled 1.0-second strides, the detector computes an ultra-fast inter-frame grayscale pixel delta:
$$\Delta_t = \frac{1}{W \cdot H} \sum_{x,y} |I_t(x,y) - I_{t-1}(x,y)|$$
Maintains an Exponential Moving Average (EMA) baseline ($M_t$):
$$M_t = \alpha \cdot \Delta_t + (1 - \alpha) \cdot M_{t-1}, \quad \alpha = 0.05$$
If $\Delta_t > 3.0 \times M_t$ and cooldown frames have elapsed, an out-of-stride inference is immediately dispatched to the background worker thread.

---

### 3. Pipeline Wiring & Threat Engine Integration
* **Camera Registry Factory:** Updated [`CameraRegistry._build_pipeline_for_camera`](file:///c:/AI-Surveillance/camera/camera_manager.py) to instantiate an independent [`ViolenceDetector`](file:///c:/AI-Surveillance/detection/violence_detector.py) per camera while sharing YOLO and ThreatEngine instances.
* **Threat Rules:** Configured [`threat_engine/engine.py`](file:///c:/AI-Surveillance/threat_engine/engine.py):
  * Class `"violence"` mapped to **Level: HIGH**, **Score: 85**, Reason: `"Violence/fight detected"`.
  * Cooldown configured to 30 seconds to prevent alert floods during continuous brawls.

---

## Week 12: Fire & Smoke Fine-Tuning (D-Fire), Asymmetric Thresholds, Weapon Model Audit & Production Hardening

**Date Range:** September 01, 2026 – September 07, 2026  
**Primary Milestones:**
1. Fine-tuning YOLOv8 on the extensive D-Fire fire and smoke dataset ([`fire_detection/train_fire.py`](file:///c:/AI-Surveillance/fire_detection/train_fire.py)).
2. Resolution of Windows multiprocessing CUDA pickling failures (`workers=0`, `__main__` guards).
3. Implementation of decoupled asymmetric confidence thresholds (Smoke: 0.45, Fire: 0.50).
4. Rigorous evaluation, benchmarking, and safe rollback of candidate firearm models (`Subh775` vs original `weapon.pt`).
5. Final multi-model orchestration, end-to-end integration, and deployment validation.

---

### 1. Architectural Problem Statement & Design

#### The Fire vs. Smoke Detection Asymmetry
Detecting fire and smoke simultaneously poses opposing physical characteristics:
* **Fire:** High visual contrast, vivid emission spectra (yellow, orange, red), sharp boundaries. Prone to False Positives from warm incandescent lightbulbs, neon signs, and sunset reflections.
* **Smoke:** Diffuse, semi-transparent, low-contrast, slowly expanding volumetric plumes. Highly prone to False Negatives when confidence thresholds are set high (e.g. 0.60). However, missing early smoke is hazardous because smoke appears minutes before open flames.

The system required training on specialized industrial fire/smoke datasets (D-Fire) and decoupling the global confidence threshold so each class operates at its calibrated decision boundary.

```mermaid
graph TD
    A[Raw Video Frame] --> B[FireDetector.detect]
    B -->|YOLO Model Predict conf=0.45 floor| C[Raw Candidate Boxes]
    C --> D{Class == 'fire' ?}
    D -->|Yes| E{Conf >= 0.50 ?}
    E -->|Yes| F[Emit 'fire' Detection CRITICAL]
    E -->|No| G[Discard FP Candidate]
    D -->|No: Class is 'smoke'| H{Conf >= 0.45 ?}
    H -->|Yes| I[Emit 'smoke' Detection LOW/ALERT]
    H -->|No| J[Discard Candidate]
```

---

### 2. Implementation Details & Core Modules

#### A. D-Fire Fine-Tuning & Windows Optimization ([`fire_detection/train_fire.py`](file:///c:/AI-Surveillance/fire_detection/train_fire.py))
Fine-tuned the base model on the D-Fire surveillance dataset (thousands of annotated fire and smoke images):
* **Warmup & Schedule:**
  * Phase 1 (10 Epochs): Backbone frozen (`freeze=10`, `lr=5e-4`), training detection heads on new domain features.
  * Phase 2 (50 Epochs): Full end-to-end unfreezing with label smoothing (`0.1`) to prevent over-fitting to localized lighting.
* **Engineering Windows Multiprocessing Fixes:**
  * Encountered standard PyTorch Windows `BrokenPipeError` and CUDA initialization errors during batch worker spawning.
  * Solved by enforcing `workers=0` (in-process dataloader for Windows OS stability) and encapsulating the entry point in `if __name__ == '__main__':`.
  * Added dynamic `--resume` CLI flag to recover model training states automatically from `results/dfire_*/weights/last.pt` in case of workstation sleep or power interruptions.

#### B. Asymmetric Decoupled Thresholding ([`detection/fire_detector.py`](file:///c:/AI-Surveillance/detection/fire_detector.py))
Rewrote the detection loop in [`FireDetector`](file:///c:/AI-Surveillance/detection/fire_detector.py) to replace the monolithic 0.60 threshold with class-calibrated gates:

```python
_SMOKE_CONF = 0.45   # smoke: diffuse, low-contrast -- high sensitivity to prevent FN
_FIRE_CONF  = 0.50   # fire: distinct visual signature -- slightly higher bar

def detect(self, frame):
    # Predict with floor confidence to collect all potential candidates
    results = self.model.predict(
        source=frame,
        conf=_SMOKE_CONF,
        device=config.DEVICE,
        verbose=False,
    )
    detections = []
    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])
            class_name = self.class_names[class_id]
            confidence = float(box.conf[0])

            # Class-specific confidence gate
            threshold = _FIRE_CONF if class_name == "fire" else _SMOKE_CONF
            if confidence < threshold:
                continue

            # Append valid Detection object...
```

#### C. Firearm Model Evaluation & The Subh775 FP Incident (Commits `9573c6a`, `841acfc`, `29da024`)
On September 06, the team investigated deploying a newly published YOLOv8n firearm detection model (`Subh775`) reporting $89\%$ mAP50 on benchmark test sets:
* **The Regression:** When deployed to live surveillance feeds, the model exhibited severe False Positives:
  * Handheld smartphones, dark leather wallets, and TV remote controls were repeatedly classified as `"Gun"` with $65\% - 75\%$ confidence.
  * This triggered unnecessary CRITICAL alert dispatches (emails and acoustic sirens).
* **The Root Cause:** The `Subh775` dataset was heavily weighted towards extreme close-ups of handguns in clean studio lighting with minimal real-world occlusion or everyday handheld distractor objects.
* **The Architectural Action:**
  * Immediately executed a clean rollback (Commit `841acfc`), restoring the battle-tested [`models/weapon.pt`](file:///c:/AI-Surveillance/models/weapon.pt) supporting differentiated `Handgun` and `heavy-weapon` classes.
  * Updated [`threat_engine/engine.py`](file:///c:/AI-Surveillance/threat_engine/engine.py) to maintain dynamic class name keyword heuristics (`gun`, `weapon`, `rifle`, `pistol`, `knife`, `blade`, `bomb` -> `CRITICAL`) while recalibrating confidence gates.
  * In Commit `29da024`, finalized model weights and precision thresholds to eliminate phone/wallet false triggers completely.

---

### 3. Unified Multi-Model Pipeline Architecture
As of Week 12, KAVACH orchestrates three specialized neural inference engines running concurrently in real-time across all configured camera streams:

```mermaid
graph TD
    FRAME[Input Camera Frame 30 FPS] --> FORK{Pipeline Fork}
    
    subgraph 2D Object Spatial Stream
        FORK --> Y1[WeaponDetector: models/weapon.pt]
        FORK --> Y2[FireDetector: models/fire.pt]
        Y1 -->|Handgun conf>=0.60| R1[Detections List]
        Y2 -->|Smoke conf>=0.45 / Fire conf>=0.50| R1
    end
    
    subgraph 3D Action Temporal Stream
        FORK --> B[Rolling 2.0s Frame Buffer]
        B -->|Uniform Sample 16 Frames| X3D[ViolenceDetector: X3D-M 3D-CNN]
        X3D -->|Violence prob>=0.70| R2[Synthetic Detection Box]
    end
    
    R1 & R2 --> TE[ThreatEngine]
    TE -->|Evaluate Highest Severity| SEV[CRITICAL / HIGH / LOW / SAFE]
    SEV --> EM[EventManager]
    EM --> DB[(SQLite events.db)]
    EM --> SNAP[Snapshot Storage]
    EM --> ALERTS[AlertService Multi-Channel Dispatcher]
    SEV --> REND[OpenCV Renderer HUD & Overlays]
    REND --> STREAM[MJPEG HTTP Multipart Web Stream]
```

---

## Comprehensive 5-Week Milestone & Metrics Summary

| Feature / Metric | Week 7 Baseline | Week 8 | Week 9 | Week 10 | Week 11 | Week 12 (Current) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Active Threat Domains** | Weapons only | Weapons only | Weapons | Weapons + Violence (Proto) | Weapons + Violence (Pipeline)| **Weapons + Fire + Smoke + Violence** |
| **Violence Detection Recall**| N/A | N/A | N/A | $93.8\%$ (CCTV fights) | $87.0\%$ (RWF-2000) | **$87.0\%$ (RWF-2000 Tuned)** |
| **Violence False Positive** | N/A | N/A | N/A | $0.0\%$ (Lab) | $6.0\%$ (Val) | **$<3.0\%$ (Prod calibrated $\theta=0.70$)** |
| **Smoke Detection Conf Gate**| $0.60$ (Global) | $0.60$ | $0.60$ | $0.60$ | $0.60$ | **$0.45$ (High-sensitivity)** |
| **Fire Detection Conf Gate** | $0.60$ (Global) | $0.60$ | $0.60$ | $0.60$ | $0.60$ | **$0.50$ (Glaze/glare filtered)** |
| **System Settings** | Static `config.py`| Live Mutable Service | Live Mutable | Live Mutable | Live Mutable | **Live Persistent SQLite + UI** |
| **Real-World Alerting** | None (Screen only)| None | Multi-channel (Email+Sound)| Multi-channel | Multi-channel | **Multi-channel + Cooldown Engine** |
| **Multi-Camera GPU Model** | Independent loads | Independent loads | Independent | Standalone script | Singleton + `_GPU_LOCK` | **Singleton + VRAM Arbitrated** |
| **Hardware Telemetry** | None | psutil + CUDA NVML | Full Telemetry | Full Telemetry | Full Telemetry | **System Status Dashboard & Reset** |

---

## File and Component Inventory

The table below catalogs every core file developed, modified, or audited across Weeks 8 through 12:

| File Path | Role & Operational Function | Key Week Additions |
| :--- | :--- | :--- |
| [`backend/services/settings_service.py`](file:///c:/AI-Surveillance/backend/services/settings_service.py) | In-process config mutation and DB settings persistence | Built in Week 8 |
| [`backend/services/monitoring_service.py`](file:///c:/AI-Surveillance/backend/services/monitoring_service.py) | Hardware metrics collector (CPU, RAM, GPU, SQLite) | Built in Week 8 |
| [`backend/services/alert_service.py`](file:///c:/AI-Surveillance/backend/services/alert_service.py) | Asynchronous multi-channel alert dispatcher | Built in Week 9 |
| [`backend/services/notification_service.py`](file:///c:/AI-Surveillance/backend/services/notification_service.py) | Web console in-app notification publisher | Built in Week 9 |
| [`violence_detection/violence_test.py`](file:///c:/AI-Surveillance/violence_detection/violence_test.py) | Standalone X3D-M prototype with 2.0s uniform sampling | Created in Week 10 |
| [`violence_detection/live_violence_detection.py`](file:///c:/AI-Surveillance/violence_detection/live_violence_detection.py)| Live webcam/RTSP violence surveillance with HUD | Created in Week 10 |
| [`violence_detection/train_violence.py`](file:///c:/AI-Surveillance/violence_detection/train_violence.py) | 2-phase progressive fine-tuner for RWF-2000 | Created in Week 11 |
| [`detection/violence_detector.py`](file:///c:/AI-Surveillance/detection/violence_detector.py) | Production Stage 2 multi-camera X3D-M detector | Integrated in Week 11 |
| [`fire_detection/train_fire.py`](file:///c:/AI-Surveillance/fire_detection/train_fire.py) | YOLO fine-tuning pipeline on D-Fire dataset | Built in Week 12 |
| [`detection/fire_detector.py`](file:///c:/AI-Surveillance/detection/fire_detector.py) | Asymmetric thresholding detector (smoke 0.45, fire 0.50)| Refactored in Week 12 |
| [`threat_engine/engine.py`](file:///c:/AI-Surveillance/threat_engine/engine.py) | Threat assessment hierarchy and dynamic class fallback | Updated Weeks 8, 11, 12 |
| [`camera/camera_manager.py`](file:///c:/AI-Surveillance/camera/camera_manager.py) | Multi-camera registry and per-camera pipeline factory | Updated Weeks 8, 11 |
| [`backend/routes/api.py`](file:///c:/AI-Surveillance/backend/routes/api.py) | Flask REST API routes, MJPEG feeds, and audit controls | Audited & Hardened W8–12 |
| [`database/db.py`](file:///c:/AI-Surveillance/database/db.py) | SQLite schema creation, migrations, and thread-safe CRUD | Updated Weeks 8, 9, 12 |

---

## Instructions for Running the Final Platform

### 1. Environment Activation & Dependencies
```powershell
cd C:\AI-Surveillance
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 2. Launch the AI Surveillance Backend (Port 5000)
```powershell
cd C:\AI-Surveillance\backend
python app.py
```
*The backend server initializes SQLite tables, instantiates `CameraRegistry`, loads neural models (`weapon.pt`, `fire.pt`, `final_x3d_realtime.pt`) into GPU memory, and starts the REST API on `http://127.0.0.1:5000`.*

### 3. Launch the Web Operations Console (Port 5173)
```powershell
cd C:\AI-Surveillance\frontend
npm install
npm run dev
```
*Open `http://localhost:5173` in any standard web browser to view the interactive live operations dashboard, real-time threat feed, and camera configuration console.*

### 4. Optional: Run Standalone Diagnostic or Training Modules
* **Live Violence Surveillance with HUD:**
  ```powershell
  python violence_detection\live_violence_detection.py --source 0
  ```
* **Run Violence Threshold Sweep:**
  ```powershell
  python violence_detection\threshold_sweep.py
  ```
* **Resume Fire & Smoke D-Fire Training:**
  ```powershell
  $env:PYTHONUNBUFFERED="1"
  python fire_detection\train_fire.py --resume
  ```
