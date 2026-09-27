# KAVACH AI Surveillance Platform — Master Technical Documentation & System Deep Dive 🛡️

**Document Version:** 2.0 (Comprehensive Architecture & Engineering Reference)  
**Target Audience:** Systems Architects, Computer Vision Engineers, Security Operators, and Backend Developers  
**Repository:** [AI-Surveillance](file:///c:/AI-Surveillance)  
**Primary Stack:** Python 3.10–3.12, PyTorch 2.5.1+cu121, Torchvision 0.20.1, Ultralytics YOLO, FAIR X3D-M, OpenCV 4.10+, Flask 3.0+, SQLite3, React 19, Vite, Tailwind CSS v4  

---

## 📑 Table of Contents

1. [Executive Summary & Core Engineering Philosophy](#1-executive-summary--core-engineering-philosophy)
2. [End-to-End System Architecture & High-Resolution Dataflows](#2-end-to-end-system-architecture--high-resolution-dataflows)
3. [Deep Dive: Computer Vision & AI Inference Subsystems](#3-deep-dive-computer-vision--ai-inference-subsystems)
   - [3.1 2D Spatial Object Detection (Weapons & Firearms)](#31-2d-spatial-object-detection-weapons--firearms)
   - [3.2 2D Spatial Object Detection (Fire & Smoke with Asymmetric Gating)](#32-2d-spatial-object-detection-fire--smoke-with-asymmetric-gating)
   - [3.3 3D Spatio-Temporal Action Recognition (Violence & Fight Detection)](#33-3d-spatio-temporal-action-recognition-violence--fight-detection)
   - [3.4 The 2.0-Second Uniform Temporal Sampling Discovery & RCA](#34-the-20-second-uniform-temporal-sampling-discovery--rca)
   - [3.5 Motion-Guided Spike Triggering Algorithm](#35-motion-guided-spike-triggering-algorithm)
   - [3.6 Multi-Camera VRAM Arbitration & Thread Safety](#36-multi-camera-vram-arbitration--thread-safety)
   - [3.7 Dynamic Model Discovery & Model Backup Isolation](#37-dynamic-model-discovery--model-backup-isolation)
   - [3.8 Temporal Confirmation Filter (False Positive Flicker Suppression)](#38-temporal-confirmation-filter-false-positive-flicker-suppression)
4. [Deep Dive: Video Ingestion & Multi-Camera Streaming Subsystem](#4-deep-dive-video-ingestion--multi-camera-streaming-subsystem)
   - [4.1 Threaded Ingestion & Ring Buffering (`camera/stream.py`)](#41-threaded-ingestion--ring-buffering-camerastreampy)
   - [4.2 Singleton Camera Registry & Stream Lifecycle (`camera/camera_manager.py`)](#42-singleton-camera-registry--stream-lifecycle-cameracamera_managerpy)
   - [4.3 High-Efficiency MJPEG Video Streaming Engine & Adaptive Rate Limiter](#43-high-efficiency-mjpeg-video-streaming-engine--adaptive-rate-limiter)
   - [4.4 RTSP Ingestion Performance Controls & CCTV Simulator Setup](#44-rtsp-ingestion-performance-controls--cctv-simulator-setup)
5. [Deep Dive: Threat Assessment & Scoring Engine (`threat_engine/engine.py`)](#5-deep-dive-threat-assessment--scoring-engine-threat_engineenginepy)
6. [Deep Dive: Event Management, Deduplication & Forensic Storage](#6-deep-dive-event-management-deduplication--forensic-storage)
   - [6.1 Event Processing & Deduplication State Machine (`event_manager/event_manager.py`)](#61-event-processing--deduplication-state-machine-event_managerevent_managerpy)
   - [6.2 Snapshot Storage & Artifact Management (`storage/snapshot_manager.py`)](#62-snapshot-storage--artifact-management-storagesnapshot_managerpy)
7. [Deep Dive: Multi-Channel Real-World Alerting System (`backend/services/alert_service.py`)](#7-deep-dive-multi-channel-real-world-alerting-system-backendservicesalert_servicepy)
   - [7.1 Cooldown State Machine Formulation](#71-cooldown-state-machine-formulation)
   - [7.2 Asynchronous Worker Dispatching](#72-asynchronous-worker-dispatching)
   - [7.3 Rich HTML SMTP Email Dispatcher with Location Cards](#73-rich-html-smtp-email-dispatcher-with-location-cards)
   - [7.4 Acoustic Audio Siren Engine](#74-acoustic-audio-siren-engine)
   - [7.5 Telephony & External Notification Analysis](#75-telephony--external-notification-analysis)
8. [Deep Dive: Relational Database Architecture & Schema (`database/db.py`)](#8-deep-dive-relational-database-architecture--schema-databasedbpy)
9. [Deep Dive: Hardware Telemetry & Zero-Downtime Dynamic Settings](#9-deep-dive-hardware-telemetry--zero-downtime-dynamic-settings)
   - [9.1 Hardware Telemetry Collector (`backend/services/monitoring_service.py`)](#91-hardware-telemetry-collector-backendservicesmonitoring_servicepy)
   - [9.2 Live Dynamic Configuration Mutator (`backend/services/settings_service.py`)](#92-live-dynamic-configuration-mutator-backendservicessettings_servicepy)
10. [Deep Dive: Backend REST API Architecture & Complete Route Catalog](#10-deep-dive-backend-rest-api-architecture--complete-route-catalog)
11. [Deep Dive: Frontend Tactical Web Operations Console](#11-deep-dive-frontend-tactical-web-operations-console)
12. [Operational Runbook, Production Hardening & Troubleshooting](#12-operational-runbook-production-hardening--troubleshooting)
13. [Chronological Engineering Project Diary (Weeks 7 – 12 Evolution)](#13-chronological-engineering-project-diary-weeks-7--12-evolution)
14. [Empirical Research, False Negative Investigation & Benchmark Reports](#14-empirical-research-false-negative-investigation--benchmark-reports)
15. [Developer Extension Manual & Custom Model Integration Guide](#15-developer-extension-manual--custom-model-integration-guide)
16. [Telephony Alerting Reference & Twilio Integration](#16-telephony-alerting-reference--twilio-integration)
17. [Operations & Dashboard PRD Specification (Phase 6)](#17-operations--dashboard-prd-specification-phase-6)

---

## 1. Executive Summary & Core Engineering Philosophy

The **KAVACH AI Surveillance Platform** is designed to transform conventional CCTV security infrastructure into an autonomous, proactive threat-detection and real-time response network. Modern physical security operations face significant challenges: human operator vigilance drops significantly within 20 minutes of continuous monitor observation, and distributed multi-camera facilities generate overwhelming volumes of unindexed video data.

To solve these challenges, KAVACH adheres to five fundamental architectural principles:

```mermaid
graph LR
    P1[1. Zero-Stall Ingestion] --- P2[2. Unified VRAM Scaling]
    P2 --- P3[3. Asymmetric Decision Gating]
    P3 --- P4[4. Fail-Safe Alerting]
    P4 --- P5[5. Zero-Downtime Mutation]
```

1. **Zero-Stall Video Ingestion:** Capture loops run on dedicated, non-blocking background threads. Video frames are decoupled from downstream neural inference; slow inferences or transient network lag never block incoming RTSP sockets or cause frame queue buffer overflows.
2. **Unified VRAM Footprint Scaling:** Regardless of whether 1 or 16 camera streams are active, heavy deep neural models (such as 3D-CNNs) are loaded into GPU VRAM **exactly once** using thread-safe Singletons and concurrency locks (`_GPU_LOCK`), preventing out-of-memory crashes on consumer/edge GPUs (e.g. 6GB VRAM).
3. **Calibrated Multi-Layer Decision Gating:** Different physical phenomena and threats require dedicated confidence and spatial criteria. Open flames utilize a sensitive gate ($\theta=0.40$) so faint early fires are never missed, while diffuse smoke uses a higher gate ($\theta=0.60$) combined with bounding-box size sanity filtering ($\ge 800\text{ px}^2, \le 50\%$ frame area) to reject steam, dust, and environmental haze. Weapons similarly deploy dual high-confidence thresholds (Handgun: $0.80$, Heavy-weapon: $0.75$) alongside area bounds ($\ge 1500\text{ px}^2, \le 40\%$ frame area) to eliminate cell phone and wallet false positives. Downstream, a temporal confirmation sliding window requires 3 detections within 2.0s before alert dispatch.
4. **Fail-Safe, Non-Blocking Alert Dispatch:** Real-world notifications (SMTP network handshakes, local audio synthesis) are strictly delegated to daemonized background worker threads. External network dropouts never freeze camera rendering, video recording, or local database writes.
5. **Zero-Downtime Runtime Mutation:** Operational thresholds, compute devices (`cpu` vs `cuda`), and logging modes can be altered dynamically through the web console and persisted in SQLite, propagating in-memory to running models without restarting Python processes.

---

## 2. End-to-End System Architecture & High-Resolution Dataflows

The system operates across three synchronized processing planes: the **Ingestion & Computer Vision Plane**, the **Business Logic & Persistence Plane**, and the **Presentation & Alerting Plane**.

```mermaid
sequenceDiagram
    autonumber
    participant CAM as Camera Source (RTSP/Webcam)
    participant STREAM as CameraStream Thread
    participant REG as CameraRegistry
    participant CV as AI Detection Fork (YOLO & X3D-M)
    participant TE as ThreatEngine
    participant EM as EventManager
    participant DB as SQLite (events.db)
    participant DISK as Storage (/snapshots)
    participant ALERT as AlertService (Daemon Worker)
    participant REND as OpenCV Renderer
    participant WEB as React Web Console

    CAM->>STREAM: Ingest raw H.264/RGB frame
    STREAM->>STREAM: Update rolling FPS & timestamp
    STREAM->>REG: Pass frame to per-camera pipeline
    REG->>CV: Execute 2D Spatial & 3D Temporal Inference
    CV-->>REG: Return candidate bounding boxes & action scores
    REG->>TE: Evaluate threat level (CRITICAL, HIGH, LOW, SAFE)
    TE-->>REG: Return highest Threat object
    REG->>REND: Overlay bounding boxes, threat banner & HUD
    REND-->>STREAM: Store annotated frame in double-buffer
    REG->>EM: Trigger event evaluation (frame, detections)
    
    alt Threat Confirmed & Exceeds Threshold
        EM->>EM: Check deduplication timestamp (1 event/sec)
        EM->>DISK: Write high-res JPEG snapshot
        EM->>DB: Insert detection record (status: 'new')
        EM->>DB: Query camera location metadata
        EM->>ALERT: Dispatch alert context (non-blocking)
        ALERT->>ALERT: Verify composite cooldown key
        par Async Channel 1: Email
            ALERT-->>ALERT: Send SMTP HTML email + inline CID snapshot + Location
        and Async Channel 2: Audio
            ALERT-->>ALERT: Play Pygame acoustic alert tone
        and Async Channel 3: Console
            ALERT->>DB: Insert unread in-app notification
        end
    end

    loop Every Frame (30 FPS)
        WEB->>STREAM: GET /api/video_feed/<camera_id> (MJPEG)
        STREAM-->>WEB: Stream multipart boundary JPEG frame
    end

    loop Every 2 Seconds
        WEB->>DB: GET /api/system/status & /api/statistics
        DB-->>WEB: JSON Telemetry & active threat status
    end
```

---

## 3. Deep Dive: Computer Vision & AI Inference Subsystems

The computer vision architecture combines 2D Spatial Object Detection with 3D Spatio-Temporal Action Recognition to detect both objects and temporal interactions simultaneously.

```mermaid
graph TD
    INPUT[Input Frame: 1920x1080 @ 30 FPS] --> FORK{Vision Pipeline Fork}

    subgraph Spatial 2D Domain
        FORK --> WD[WeaponDetector: YOLOv8]
        FORK --> FD[FireDetector: YOLOv8 D-Fire]
        WD -->|Conf >= 0.60| DET_LIST[Candidate Detections List]
        FD -->|Smoke Conf >= 0.45 / Fire Conf >= 0.50| DET_LIST
    end

    subgraph Temporal 3D Domain
        FORK --> BUF[Per-Camera 2.0s Rolling Buffer: 60 Frames]
        BUF --> SAMPLER[Uniform Temporal Sampler: 16 Frames]
        SAMPLER --> TENSOR[Input Tensor: 1x3x16x224x224]
        TENSOR --> LOCK{_GPU_LOCK Synchronization}
        LOCK --> X3D[FAIR X3D-M 3D-CNN Model Singleton]
        X3D --> SOFTMAX[Softmax Output Layer]
        SOFTMAX -->|Violence Prob >= 0.70| SYNTH[Synthetic Detection: 'violence']
        SYNTH --> DET_LIST
    end

    DET_LIST --> TE[Threat Engine Assessment]
```

---

### 3.1 2D Spatial Object Detection (Weapons & Firearms)

* **Source File:** [`detection/weapon_detector.py`](file:///c:/AI-Surveillance/detection/weapon_detector.py) & [`detection/base_detector.py`](file:///c:/AI-Surveillance/detection/base_detector.py)
* **Model Checkpoint:** `models/weapon.pt` (PyTorch state dictionary, ~6.2 MB)
* **Underlying Architecture:** Ultralytics YOLOv8 Nano architecture optimized for low-latency inference on edge tensor cores.
* **Target Classes:** `Handgun` (ID: 0), `heavy-weapon` (ID: 1).
* **Multi-Layer False-Positive Elimination:**
  1. **Per-Class Confidence Thresholds:** High-confidence gates (`_HANDGUN_CONF = 0.80`, `_HEAVY_WEAPON_CONF = 0.75`) prevent rectangular handheld consumer items (smartphones, wallets, vape pens, spectacles cases) from triggering false alarms.
  2. **Bounding-Box Sanity Checks:** Discards noise dust candidates with box area smaller than `_MIN_BOX_AREA = 1500 px²` (~40×40 px) and ghost bounding boxes covering more than `_MAX_BOX_RATIO = 0.40` (40% of the entire frame).
* **Inference Pipeline:**
  1. Frames are resized to standard $640 \times 640$ pixels preserving aspect ratio via letterboxing.
  2. Tensor is transferred to the configured hardware device (`cuda` or `cpu`).
  3. YOLO candidate generation is run with a floor threshold of `_HEAVY_WEAPON_CONF` ($0.75$).
  4. Class-specific threshold gating is applied (`Handgun` requires $\ge 0.80$, `heavy-weapon` requires $\ge 0.75$).
  5. Bounding box area and frame ratio bounds are verified before instantiating [`Detection`](file:///c:/AI-Surveillance/detection/detection.py) objects.

```python
# detection/weapon_detector.py
_HANDGUN_CONF      = 0.80   # Aggressive FP filtering against phones and wallets
_HEAVY_WEAPON_CONF = 0.75   # High-confidence threshold for rifles/shotguns
_MIN_BOX_AREA      = 1500   # px² — roughly 40×40; anything smaller is noise
_MAX_BOX_RATIO     = 0.40   # Reject detections covering >40% of frame area
```

#### The Subh775 False Positive Regression & Model Rollback Case Study
During development, an experimental firearm checkpoint (`Subh775`) was evaluated, claiming 89% mAP50. However, when deployed to live surveillance feeds, the model exhibited severe **false positive regressions**:
* **Distractor Confusion:** Everyday handheld rectangular objects—smartphones, black leather wallets, TV remotes, and spectacles cases—were classified as `"Gun"` with 65%–75% confidence.
* **Root Cause Analysis:** The experimental dataset was overfitted to studio-lit close-ups of firearms against neutral backgrounds, lacking training representations of handheld consumer objects in typical indoor postures.
* **Resolution:** The team safely rolled back to the battle-tested `models/weapon.pt` (supporting distinct `Handgun` and `heavy-weapon` classes), implemented dedicated high-confidence per-class gates (`0.80` / `0.75`), and introduced spatial bounding-box size sanity filtering to eliminate spurious alert triggering.

---

### 3.2 2D Spatial Object Detection (Fire & Smoke with Asymmetric Gating)

* **Source File:** [`detection/fire_detector.py`](file:///c:/AI-Surveillance/detection/fire_detector.py)
* **Model Checkpoint:** `models/fire.pt` (Upgraded to YOLOv8s fine-tuned on D-Fire industrial surveillance dataset with `train_fire_v2.py`, ~22.5 MB)
* **Target Classes:** `smoke` (ID: 0), `fire` (ID: 1) with explicit mapping `_DFIRE_CLASS_NAMES = {0: "smoke", 1: "fire"}`.

#### The Asymmetric Confidence Gating Architecture
In physical surveillance, fire and smoke present opposing visual and temporal characteristics:

$$\text{Decision Gate} = \begin{cases} \text{Valid Detection}, & \text{if } \text{class} = \text{'fire'} \land \text{conf} \ge 0.40 \land \text{BoxArea} \in [800, 0.50 \cdot A_{\text{frame}}] \\ \text{Valid Detection}, & \text{if } \text{class} = \text{'smoke'} \land \text{conf} \ge 0.60 \land \text{BoxArea} \in [800, 0.50 \cdot A_{\text{frame}}] \\ \text{Discard Candidate}, & \text{otherwise} \end{cases}$$

```python
# detection/fire_detector.py
_SMOKE_CONF    = 0.60   # Raised — reduces steam/fog/haze false positives
_FIRE_CONF     = 0.40   # Lowered — model often scores real fire low; prevents missed fires
_MIN_BOX_AREA  = 800    # px² — ~28×28; fire/smoke can appear small in wide FOV
_MAX_BOX_RATIO = 0.50   # Reject detections covering >50% of frame area

_DFIRE_CLASS_NAMES = {0: "smoke", 1: "fire"}

def detect(self, frame):
    min_conf = min(_SMOKE_CONF, _FIRE_CONF)
    results = self.model.predict(
        source=frame,
        conf=min_conf,
        device=config.DEVICE,
        verbose=False,
    )
    frame_h, frame_w = frame.shape[:2]
    frame_area = frame_h * frame_w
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

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            box_area = (x2 - x1) * (y2 - y1)

            # Box-size sanity check
            if box_area < _MIN_BOX_AREA or (box_area / frame_area) > _MAX_BOX_RATIO:
                continue

            detections.append(Detection(class_id, class_name, confidence, x1, y1, x2, y2))
    return detections
```

* **Smoke Discrimination ($\theta=0.60$):** White clouds of steam, bathroom condensation, morning fog, and ambient dust plumes often trigger low-confidence smoke predictions (typically in the 0.45–0.55 range). Raising the threshold to $0.60$ filters out ambient aerosols while preserving detection of dense, expanding combustion plumes.
* **Fire Sensitivity ($\theta=0.40$):** Incipient flames and distant fire sources can yield conservative prediction confidence scores from deep convolutional backbones. Setting the fire gate to $0.40$ ensures that true fires are promptly flagged.
* **Spatial Box Filters:** Minimum box area ($800\text{ px}^2$) rejects pixel noise artifacts, and maximum ratio ($50\%$) rejects full-frame optical flares.

---

### 3.3 3D Spatio-Temporal Action Recognition (Violence & Fight Detection)

* **Source File:** [`detection/violence_detector.py`](file:///c:/AI-Surveillance/detection/violence_detector.py)
* **Model Checkpoint:** `violence_detection/models/final/final_x3d_realtime.pt` (~12.2 MB)
* **Underlying Architecture:** FAIR X3D-M (eXpansion 3D - Medium)
* **Target Output:** Binary classification: `Non-Violence / Normal` vs `Violence / Fight`.

Static 2D CNNs cannot distinguish physical violence from non-violent physical contact (such as hugging, high-fives, or helping someone up) because violence is defined by **spatio-temporal dynamics**—the rate of posture displacement, aggressive physical entanglement, and rapid changes in kinetic velocity over time. 

X3D-M applies 3D convolutional kernels across both spatial dimensions $(H, W)$ and the temporal dimension $(T)$:
$$\text{Kernel Shape} = [K_t \times K_h \times K_w]$$

The input to the network is a 5-dimensional tensor:
$$\mathbf{X} \in \mathbb{R}^{B \times C \times T \times H \times W} = \mathbb{R}^{1 \times 3 \times 16 \times 224 \times 224}$$
Normalized using Kinetics-400 mean and standard deviation:
$$\mu = [0.45, 0.45, 0.45], \quad \sigma = [0.225, 0.225, 0.225]$$

---

### 3.4 The 2.0-Second Uniform Temporal Sampling Discovery & RCA

During early prototyping ([`violence_detection/violence_test.py`](file:///c:/AI-Surveillance/violence_detection/violence_test.py)), feeding 16 **consecutive** video frames into X3D-M produced poor results:
* **Initial True Positive Rate (TPR):** $1.0\%$ (495 out of 500 real CCTV surveillance fights were missed!).
* **Confidence on Clear Fights:** Less than $15\%$.

#### Root Cause Analysis (RCA)
1. At 30 FPS, 16 consecutive frames span only:
   $$\Delta t = \frac{16 \text{ frames}}{30 \text{ frames/sec}} \approx 0.533 \text{ seconds}$$
2. In $0.533$ seconds, two people engaged in a physical altercation move only a fraction of an inch. To a 3D convolutional kernel, consecutive frames appeared almost static.
3. 3D action recognition architectures are pre-trained on datasets where clips span $2.0$ to $5.0$ seconds, capturing the full trajectory of kinetic actions (punches, throws, and falls).

#### The Algorithmic Solution: Uniform Temporal Sampling
The frame buffer was redesigned to maintain a rolling window of duration $T = 2.0\text{ seconds}$ ($L = 60\text{ frames}$ at $30\text{ FPS}$). From this buffer, $N = 16$ frames are extracted using uniform temporal spacing:

$$\text{Frame Index}(i) = \left\lfloor i \cdot \frac{L - 1}{N - 1} \right\rfloor \quad \text{for } i \in \{0, 1, \dots, 15\}$$

```python
# detection/violence_detector.py
def _extract_frames_tensor(self) -> torch.Tensor:
    with self._buffer_lock:
        buf_list = list(self._buffer)
    n = len(buf_list)
    # Uniform linspace extraction across the full 2.0-second window
    indices = [int(round(i * (n - 1) / (_NUM_FRAMES - 1))) for i in range(_NUM_FRAMES)]
    selected = [buf_list[i] for i in indices]
    
    # Transform and assemble 5D tensor [1, 3, 16, 224, 224]
    # ...
```

#### Empirical Validation on CCTV Fights Benchmark (500 Videos)

| Metric | 16 Consecutive Frames (0.53s) | 16 Uniform Frames (2.0s) | Improvement Factor |
| :--- | :--- | :--- | :--- |
| **Detections on CCTV Fights (500 clips)** | 5 / 500 | **469 / 500** | **+92.8% absolute gain** |
| **True Positive Rate (Recall)** | $1.0\%$ | **$93.8\%$** | **$93.8\times$ boost** |
| **False Positive Rate (Normal clips)** | $0.0\%$ | **$0.0\%$** | Zero false alarms maintained |
| **Mean Confidence on True Positives** | $11.4\%$ | **$97.2\%$** | Clear separation boundary |
| **Inference Latency (RTX 4050)** | $14.2\text{ ms}$ | **$13.8\text{ ms}$** | Real-time capable |

---

### 3.5 Motion-Guided Spike Triggering Algorithm

Surveillance streams run continuously, while physical altercations may last only 3–5 seconds. If inference runs on a fixed stride (e.g. every $1.0\text{s}$), the peak punch or tackle could fall between sampling windows.

To address this, [`ViolenceDetector`](file:///c:/AI-Surveillance/detection/violence_detector.py) implements a **Motion-Guided Spike Triggering** mechanism that runs on every frame:

```mermaid
graph LR
    F1[Current Frame] & F0[Previous Frame] --> DIFF[Grayscale Delta: |I_t - I_t-1|]
    DIFF --> MEAN[Mean Motion Magnitude Delta_t]
    MEAN --> EMA[Update Baseline: M_t = alpha*Delta_t + (1-alpha)*M_t-1]
    MEAN & EMA --> SPIKE{Delta_t > 3.0 * M_t ?}
    SPIKE -->|Yes & Cooldown Ready| INFER[Trigger Immediate Out-of-Stride Inference]
    SPIKE -->|No| REGULAR[Wait for 1.0s Stride]
```

1. Compute mean absolute difference between consecutive grayscale frames:
   $$\Delta_t = \frac{1}{W \cdot H} \sum_{x=1}^{W} \sum_{y=1}^{H} |I_t(x, y) - I_{t-1}(x, y)|$$
2. Maintain an Exponential Moving Average (EMA) baseline ($M_t$ with smoothing $\alpha = 0.05$):
   $$M_t = \alpha \cdot \Delta_t + (1 - \alpha) \cdot M_{t-1}$$
3. If $\Delta_t > 3.0 \times M_t$ (a kinetic energy surge $3\times$ higher than ambient scene motion) and frame cooldown criteria are satisfied, an out-of-stride inference is scheduled immediately.

---

### 3.6 Multi-Camera VRAM Arbitration & Thread Safety

Deploying deep 3D-CNN models across multi-camera streams can lead to memory exhaustion:
$$\text{Naive Allocation} = N_{\text{cameras}} \times \text{VRAM}(\text{X3D-M}) \approx 4 \times 1.2\text{ GB} = 4.8\text{ GB VRAM}$$
This leaves insufficient headroom on 6GB GPUs for YOLO models, display framebuffers, and operating system overhead.

KAVACH resolves this through a **Decoupled State / Shared Model** pattern:

```mermaid
graph TD
    subgraph Camera Stream Threads
        CAM1[Camera 1 Capture Thread] -->|Synchronous update| VD1[ViolenceDetector Instance 1]
        CAM2[Camera 2 Capture Thread] -->|Synchronous update| VD2[ViolenceDetector Instance 2]
    end

    subgraph Independent State Isolation
        VD1 --> BUF1[Rolling Frame Buffer 1: 60 Frames]
        VD2 --> BUF2[Rolling Frame Buffer 2: 60 Frames]
        VD1 --> CD1[Per-Camera Cooldown Timer 1]
        CD2 --> CD2[Per-Camera Cooldown Timer 2]
    end

    subgraph GPU Access Arbitration
        BUF1 -.->|Request Inference| LOCK{Global _GPU_LOCK}
        BUF2 -.->|Request Inference| LOCK
        LOCK -->|Exclusive Access| SINGLETON[_ModelSingleton X3D-M Weights]
        SINGLETON --> CUDA[NVIDIA CUDA Device 0]
    end
```

1. **State Isolation:** Each camera owns an independent frame buffer (`collections.deque(maxlen=60)`). Frames from Camera 1 are never mixed with Camera 2.
2. **Model Singleton:** The X3D-M weights are initialized in GPU memory only once by `_ModelSingleton.get()`.
3. **Hardware Arbitration:** A module-level mutex `_GPU_LOCK = threading.Lock()` guarantees that concurrent camera threads execute PyTorch forward passes sequentially. Since inference takes only $\sim 13.8\text{ ms}$, sequential execution easily handles multiple 30 FPS streams without latency degradation.

---

### 3.7 Dynamic Model Discovery & Model Backup Isolation

The [`DetectionManager`](file:///c:/AI-Surveillance/detection/detection_manager.py) class acts as the central inference orchestrator:
* **Automatic Discovery:** On startup, `DetectionManager._auto_discover_models()` scans `models/*.pt`. Any newly placed YOLO model is automatically initialized and loaded onto `config.DEVICE`.
* **Backup Checkpoint Isolation:** Checkpoints with filename prefix `backup_` or containing `"backup"` (e.g. `models/backups/`) are intentionally excluded from automatic discovery, preventing duplicate or rollback weights from running concurrently.
* **Dynamic Pipeline Insertion:** Models can be registered at runtime via `add_model_by_path(path)`.
* **Telemetry Reporting:** Exposes loaded models, class dictionaries, and GPU allocations to the REST API via `GET /api/models`.

---

### 3.8 Temporal Confirmation Filter (False Positive Flicker Suppression)

Single-frame optical artifacts or specular reflections can intermittently spike above neural detection thresholds for 1–2 frames ($33\text{–}66\text{ ms}$). To guarantee that transient flickers never escalate into operator alarms, `DetectionManager` integrates an in-memory **`_TemporalConfirmationFilter`**:

```mermaid
graph LR
    DET[Raw YOLO Detections] --> BYPASS{Class == 'violence'?}
    BYPASS -->|Yes| OUT[Pass Immediately to EventManager]
    BYPASS -->|No| FILTER[TemporalConfirmationFilter]
    FILTER --> HIST[Sliding Window History: 2.0s]
    HIST --> COUNT{Detection Count >= 3?}
    COUNT -->|Yes| OUT
    COUNT -->|No| DROP[Drop Transient Candidate]
```

* **Persistence Requirement:** A candidate class must be detected in at least $N_{\text{hits}} = 3$ distinct frames within a sliding time window of $\Delta t = 2.0\text{ seconds}$.
* **Temporal Rolling Window:** Old detection timestamps are pruned on each frame evaluation ($t < t_{\text{current}} - 2.0$).
* **Exempted Classes:** The `violence` action recognition class bypasses this filter (`_BYPASS_CLASSES = {"violence"}`) because [`ViolenceDetector`](file:///c:/AI-Surveillance/detection/violence_detector.py) already maintains an independent 2-second uniform temporal sampling buffer and internal cooldown.

---

## 4. Deep Dive: Video Ingestion & Multi-Camera Streaming Subsystem

Video capture from diverse hardware sources presents common synchronization challenges: network jitter, dropped RTSP packets, and frame buffer bloat.

### 4.1 Threaded Ingestion & Ring Buffering (`camera/stream.py`)

The [`CameraStream`](file:///c:/AI-Surveillance/camera/stream.py) class isolates hardware frame reading from application consumption:

```mermaid
graph LR
    HW[Hardware Source: RTSP / USB / MP4] -->|cv2.VideoCapture.read| THREAD[Dedicated Capture Thread]
    THREAD --> DROP{Double Buffer Swapping}
    DROP -->|Overwrites Old Frame| BUFFER[_frame Lock Protected]
    BUFFER --> CONSUME[Per-Camera AI Pipeline]
    CONSUME --> OUT[Annotated Frame Buffer]
    OUT --> CLIENTS[MJPEG HTTP Generator / GUI]
```

* **Non-Blocking Frame Ingestion:** `cv2.VideoCapture.read()` runs in its own thread loop. If the neural vision pipeline takes $25\text{ ms}$, incoming camera frames are not queued; the capture thread continuously updates `_frame`, discarding intermediate frames to prevent buffer bloat and display latency.
* **Exponential Backoff Reconnect Engine:** If an IP camera disconnects or the RTSP socket drops, the capture loop enters an automatic recovery state:
  $$\text{Backoff Interval} = \min(30.0, 1.0 \times 1.5^{\text{retry\_count}})$$
* **Automatic EOF Video Looping:** When reading local `.mp4` or `.avi` test files, `CameraStream` automatically resets frame position to zero upon reaching EOF, allowing continuous offline simulation.

---

### 4.2 Singleton Camera Registry & Stream Lifecycle (`camera/camera_manager.py`)

The [`CameraRegistry`](file:///c:/AI-Surveillance/camera/camera_manager.py) class is a thread-safe singleton managing the multi-camera fleet:

* **Lifecycle Orchestration:** Coordinates startup, dynamic addition, editing, stream pausing, and deletion of camera streams.
* **Per-Camera Pipeline Factory (`_build_pipeline_for_camera`):**
  When a camera is enabled, `CameraRegistry` constructs an isolated detection pipeline for that stream:
  * Creates an independent [`ViolenceDetector`](file:///c:/AI-Surveillance/detection/violence_detector.py) instance with its own rolling frame buffer and motion-delta state.
  * Creates an independent [`EventManager`](file:///c:/AI-Surveillance/event_manager/event_manager.py) tracking per-camera cooldowns and camera location metadata.
  * Shares singleton 2D YOLO detectors, the shared [`Renderer`](file:///c:/AI-Surveillance/renderer/renderer.py), and the shared [`ThreatEngine`](file:///c:/AI-Surveillance/threat_engine/engine.py).
* **Background Health Watchdog:** A dedicated daemon thread inspects active streams every 5 seconds, updating camera health status (`Online`, `Warning`, `Offline`), actual FPS, and resolution in the SQLite `cameras` table.

---

### 4.3 High-Efficiency MJPEG Video Streaming Engine & Adaptive Rate Limiter

Web browsers cannot natively render raw RTSP H.264 streams without proprietary browser extensions or complex WebRTC/transcoding infrastructure. KAVACH implements a clean, standards-compliant **HTTP Multipart MJPEG Streamer**:

* **Endpoint:** `GET /api/video_feed/<camera_id>`
* **MIME Content-Type:** `multipart/x-mixed-replace; boundary=frame`
* **Adaptive Rate Limiting (~12 FPS):** Rather than running an unconstrained busy-loop or a rigid 30 FPS sleep that inflates CPU usage, `_generate_mjpeg` utilizes an adaptive rate governor with a target interval of $\Delta t = \frac{1}{12.0}\text{s} \approx 83.3\text{ ms}$:
  ```python
  TARGET_INTERVAL = 1.0 / 12.0  # ~12 FPS browser delivery
  last_sent = 0.0

  while True:
      now = time.time()
      elapsed = now - last_sent
      if elapsed < TARGET_INTERVAL:
          time.sleep(TARGET_INTERVAL - elapsed)

      stream = registry.get_stream(camera_id)
      frame_bytes = stream.get_frame() if stream and stream.is_running else None
      if frame_bytes is None:
          frame_bytes = _make_offline_frame()

      last_sent = time.time()
      yield BOUNDARY + frame_bytes + TAIL
  ```
* Browsers render this directly within standard `<img>` tags (`<img src="/api/video_feed/1" />`) with minimal latency (~50ms) and zero client-side library dependencies.

---

### 4.4 RTSP Ingestion Performance Controls & CCTV Simulator Setup

To support multi-camera RTSP deployments on standard hardware without CPU saturation, KAVACH introduces three ingestion controls in `config.py` and `camera/stream.py`:

| Parameter | Default | Engineering Purpose |
| :--- | :--- | :--- |
| `STREAM_TARGET_FPS` | `15.0` | Caps the frame processing rate in `CameraStream`. Frames are drained continuously from OpenCV to prevent RTSP buffer bloat, but AI inference and double-buffer updates are throttled to 15 FPS, cutting inference CPU/GPU load by 50% on 30 FPS feeds. |
| `STREAM_SCALE` | `1.0` | Pre-inference downscale factor (e.g., `0.75` or `0.50`). Scaling 1080p frames to 720p reduces memory bandwidth and pixel tensor conversion overhead significantly. |
| `STREAM_JPEG_QUALITY` | `70` | JPEG compression quality for `get_frame()`. Quality 70 provides crisp surveillance detail at ~60% the byte size of quality 100, saving network bandwidth. |

#### Multi-Feed RTSP CCTV Simulator (`add_simulator_cameras.py`)
To validate multi-camera topology without requiring physical IP cameras, KAVACH includes [`add_simulator_cameras.py`](file:///c:/AI-Surveillance/add_simulator_cameras.py). This utility connects to an RTSP streaming server (such as MediaMTX or Docker RTSP simulator) and provisions 5 distinct feeds:
* Camera 1: Main Entrance & Lobby (`rtsp://<HOST>:8554/camera1`)
* Camera 2: Perimeter Parking Area (`rtsp://<HOST>:8554/camera2`)
* Camera 3: East Wing Corridor (`rtsp://<HOST>:8554/camera3`)
* Camera 4: Central Assembly Hall (`rtsp://<HOST>:8554/camera4`)
* Camera 5: North Security Gate (`rtsp://<HOST>:8554/camera5`)

Run via: `python add_simulator_cameras.py <SIMULATOR_HOST_IP>`.

---

## 5. Deep Dive: Threat Assessment & Scoring Engine (`threat_engine/engine.py`)

The [`ThreatEngine`](file:///c:/AI-Surveillance/threat_engine/engine.py) evaluates raw detections from all active models, determines situational risk, and maps events into a standardized severity hierarchy:

```mermaid
graph TD
    DET[List of Detections] --> ITER[Iterate Detected Objects]
    ITER --> EXACT{Exact Class Rule in Engine?}
    
    EXACT -->|Yes| RULE[Apply Explicit Rule]
    EXACT -->|No| HEURISTIC{Semantic Keyword Search}
    
    HEURISTIC -->|gun, weapon, rifle, fire, knife, bomb| CRIT[Assign CRITICAL: Score 100]
    HEURISTIC -->|fight, intrusion, violence, accident| HIGH[Assign HIGH: Score 80-85]
    HEURISTIC -->|smoke| LOW[Assign LOW: Score 30]
    HEURISTIC -->|Unrecognized novel class| MED[Assign MEDIUM: Score 50]
    
    RULE & CRIT & HIGH & LOW & MED --> REDUCE[Reduce to Highest Score Detected]
    REDUCE --> THREAT[Emit Final Threat Object]
```

### Threat Classification Matrix

| Threat Level | Risk Score | Pre-Configured Classes | Keyword Heuristic Triggers | Visual Indication | Real-World Action |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CRITICAL** | `100` | `Handgun`, `heavy-weapon`, `fire` | `gun`, `weapon`, `rifle`, `pistol`, `knife`, `blade`, `bomb`, `explosive` | Flashing Red HUD Banner | Urgent SMTP Email + Snapshot + Siren Audio |
| **HIGH** | `80 – 85` | `violence` | `fight`, `intrusion`, `accident`, `hazard`, `threat` | High-Contrast Orange Banner | Priority SMTP Email + High Chime Audio |
| **MEDIUM** | `50` | Newly loaded custom objects | Fallback for any non-critical custom model | Yellow Badge | In-app notification + SQLite audit record |
| **LOW** | `30` | `smoke` | Ambient warning indicators | Blue / Slate Badge | Background logging (suppressed audio/email) |
| **SAFE** | `0` | No threats detected | Clean camera frame | Tactical Green HUD Badge | Continuous frame passthrough |

---

## 6. Deep Dive: Event Management, Deduplication & Forensic Storage

### 6.1 Event Processing & Deduplication State Machine (`event_manager/event_manager.py`)

When objects are detected, raw frames are routed to [`EventManager.process(frame, detections)`](file:///c:/AI-Surveillance/event_manager/event_manager.py):

```mermaid
graph TD
    A[EventManager.process] --> B{Detection Conf >= CONFIDENCE_THRESHOLD?}
    B -->|No| DROP1[Drop Detection]
    B -->|Yes| C{Timestamp == last_saved?}
    C -->|Yes| DROP2[Drop: Deduplication Gate 1 sec]
    C -->|No| D[SnapshotManager: Save Frame to Disk]
    D --> E[Resolve Camera Location from SQLite]
    E --> F[DatabaseManager: Insert Detection Record]
    F --> G[AlertService: Asynchronous Dispatch]
    G --> H[Update last_saved Timestamp]
```

1. **Confidence Pre-Filtering:** Detections below the global `CONFIDENCE_THRESHOLD` are discarded immediately.
2. **Temporal Deduplication Gate:** In surveillance video at 30 FPS, an armed individual visible for 5 seconds generates 150 frames. Writing 150 identical snapshots and database rows would exhaust storage and flood system logs. `EventManager` enforces a 1-second timestamp resolution deduplication gate (`%Y%m%d_%H%M%S`).
3. **Snapshot Generation:** A high-resolution JPEG capture of the exact triggering frame is saved via [`SnapshotManager`](file:///c:/AI-Surveillance/storage/snapshot_manager.py).
4. **Metadata & Location Resolution:** `EventManager` queries the database to resolve the physical location and GPS coordinates (latitude/longitude) assigned to the triggering camera (e.g. `"Building B - Main Entrance"` at `12.8714, 74.8431`).
5. **Database Persistence:** Inserts an event record into the SQLite `detections` table with threat level, coordinates, confidence, and snapshot path.
6. **Asynchronous Alert Hand-off:** Hands the event context (including GPS coordinates for Google Maps links) to [`AlertService`](file:///c:/AI-Surveillance/backend/services/alert_service.py) inside an exception-shielded block, ensuring alert delivery issues never impact video capture or inference.

---

### 6.2 Snapshot Storage & Artifact Management (`storage/snapshot_manager.py`)

* **Storage Path:** Configured in `config.py` (defaults to `storage/snapshots/`). Automatically created if missing.
* **Filename Convention:** Standardized ISO timestamp: `YYYYMMDD_HHMMSS.jpg` (e.g., `20260919_181329.jpg`).
* **Disk Quota Governance:** Monitored via [`MonitoringService`](file:///c:/AI-Surveillance/backend/services/monitoring_service.py). Administrators can configure a maximum storage ceiling (e.g., $500\text{ MB}$) in settings. When cleanup is enabled, the oldest snapshots and corresponding database references are automatically pruned.

---

## 7. Deep Dive: Multi-Channel Real-World Alerting System (`backend/services/alert_service.py`)

Surveillance operators cannot continuously monitor video walls. The [`AlertService`](file:///c:/AI-Surveillance/backend/services/alert_service.py) provides multi-channel notifications while protecting operations from alert fatigue and network stalls.

```mermaid
graph TD
    DISPATCH[AlertService.dispatch] --> CHECK_LEVEL{Threat Level in {CRITICAL, HIGH}?}
    CHECK_LEVEL -->|No| IGNORE[Ignore / Suppress]
    CHECK_LEVEL -->|Yes| CHECK_COOL{Composite Key in Cooldown?}
    
    CHECK_COOL -->|Active Cooldown| LOG_SUPPRESS[Log Suppression & Return]
    CHECK_COOL -->|Cooldown Expired| SPAWN[Spawn Asynchronous Daemon Thread]
    
    SPAWN --> PARALLEL{Fork Active Channels}
    
    subgraph Channel 1: SMTP Email
        PARALLEL --> E_CHECK{ALERT_EMAIL_ENABLED?}
        E_CHECK -->|Yes| RESOLVE_LOC[Format 📍 Camera Location Card]
        RESOLVE_LOC --> ATTACH[Attach JPEG Snapshot Inline CID]
        ATTACH --> TLS[Establish SMTP Port 587 TLS Connection]
        TLS --> SEND[Deliver HTML Email to Recipients]
    end

    subgraph Channel 2: Acoustic Siren
        PARALLEL --> S_CHECK{ALERT_SOUND_ENABLED?}
        S_CHECK -->|Yes| AUDIO{Pygame Available?}
        AUDIO -->|Yes| PLAY_WAV[Play assets/alert_critical.wav]
        AUDIO -->|No| WINSOUND[Fallback: winsound.Beep Platform Siren]
    end

    subgraph Channel 3: In-App Console
        PARALLEL --> NOTIF[NotificationService: Write Unread Row]
    end
```

---

### 7.1 Cooldown State Machine Formulation

To prevent email storms during extended incidents without suppressing new, unrelated security events, `AlertService` tracks cooldowns using a **composite tuple key**:

$$\text{Cooldown Key} = (\text{camera\_name}, \text{class\_name}, \text{threat\_level})$$

```python
# backend/services/alert_service.py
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

* **Default Cooldown Windows:**
  * `CRITICAL`: 60 seconds (1 minute between identical firearm or fire alerts on the same camera).
  * `HIGH`: 120 seconds (2 minutes for repeated violence events).
* **Cross-Camera Independence:** A handgun on Camera 1 will not suppress an alert for a handgun on Camera 2.
* **Cross-Threat Independence:** A fire detected on Camera 1 will fire immediately even if a handgun alert was sent 10 seconds earlier on the same camera.

---

### 7.2 Asynchronous Worker Dispatching

Synchronous network operations (such as SMTP handshakes or TLS handshakes) take between $500\text{ ms}$ and $3000\text{ ms}$. Executing these directly in the detection pipeline would cause video feeds to freeze and drop hundreds of frames. 

`AlertService` delegates all dispatch execution to daemonized background threads:

```python
def dispatch(self, threat_level, class_name, camera, confidence, snapshot_path=None, location="", latitude=None, longitude=None):
    # Immediate non-blocking return
    threads = []
    if self.email_enabled:
        threads.append(threading.Thread(target=self._send_email, args=(ctx,), daemon=True))
    if self.sound_enabled:
        threads.append(threading.Thread(target=self._play_sound, args=(ctx,), daemon=True))
    for t in threads:
        t.start()
    return True
```

---

### 7.3 Rich HTML SMTP Email Dispatcher with Location Cards

When `ALERT_EMAIL_ENABLED=true`, `AlertService` connects via TLS to the configured SMTP relay (e.g. Gmail on port 587) and delivers a structured HTML email:

* **Forensic Inline Snapshot:** The JPEG snapshot is attached using MIME `Content-ID: <snapshot>`. Most modern email clients (Gmail, Outlook, iOS Mail) render the image directly within the message body without requiring manual attachment downloads.
* **Camera Location Card:** Displays an explicit, highlighted **📍 Camera Location Card** (`Building C - Server Room 2`) resolving the physical camera installation point, allowing security personnel to dispatch responders immediately.
* **Google Maps Link:** When GPS coordinates (latitude/longitude) are set on the camera, a clickable **"📍 VIEW ON GOOGLE MAPS"** button is embedded linking to `https://www.google.com/maps?q={lat},{lng}`. When only a text location is set (no GPS coordinates), the button links to a Google Maps search for the location name. This enables security responders to navigate to the exact camera location instantly.
* **Metadata Table:** Summarizes detected object, confidence percentage, camera identifier, and exact timestamp.

---

### 7.4 Acoustic Audio Siren Engine

* **Pygame Audio Synthesis:** Plays `.wav` or `.mp3` emergency alert files (`assets/alert_critical.wav` or `assets/alert_high.wav`).
* **Platform Fallback (`winsound`):** If Pygame is not installed or audio hardware is restricted, KAVACH falls back to the native Windows audio subsystem (`winsound.Beep(frequency=2500, duration=1000)`), ensuring operators receive an audible warning on the host server.

---

### 7.5 Telephony & External Notification Analysis

An earlier version evaluated external telephony integration (Twilio SMS and Voice calls). During production testing, SMS and voice alerts were retired in favor of local sirens and direct email dispatch:
* **Carrier Registration Overhead:** Regulatory frameworks (such as US A2P 10DLC) require formal organizational vetting and campaign registration for automated SMS delivery, introducing operational friction for on-premise deployments.
* **Delivery Latency:** Carrier network queues introduced $4 - 15\text{ second}$ delivery latencies, whereas local acoustic alerts and SMTP emails are dispatched in under $500\text{ ms}$.
* **Recurring Cost:** Removing per-SMS carrier fees allows KAVACH to operate as a self-contained, zero-subscription security platform.

---

## 8. Deep Dive: Relational Database Architecture & Schema (`database/db.py`)

KAVACH uses SQLite3 managed by [`DatabaseManager`](file:///c:/AI-Surveillance/database/db.py). The database uses Write-Ahead Logging (WAL) and thread-safe cursor allocation to handle concurrent access from camera ingestion threads, background health monitors, and Flask API workers.

```mermaid
erDiagram
    CAMERAS ||--o{ DETECTIONS : records
    CAMERAS {
        int id PK
        string name
        string source
        string type
        string status
        int enabled
        int fps
        string last_seen
        string resolution
        string location
    }
    DETECTIONS {
        int id PK
        string timestamp
        string camera_name
        string detector_name
        string threat_level
        string class_name
        real confidence
        real processing_time_ms
        int x1
        int y1
        int x2
        int y2
        string image_path
        string status
        string notes
        string reviewed_by
        string reviewed_at
        int deleted
        int file_size
        string snap_resolution
    }
    SETTINGS {
        string key PK
        string value
        string updated_at
    }
    NOTIFICATIONS {
        int id PK
        string title
        string message
        string type
        string timestamp
        int read
    }
```

### 1. `detections` Table Schema
Stores event logs and snapshot references generated by the vision pipeline:
* `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`): Unique identifier.
* `timestamp` (`TEXT`): Event occurrence time (`YYYY-MM-DD HH:MM:SS`).
* `camera_name` (`TEXT`): Camera identifier string.
* `detector_name` (`TEXT`): Responsible detection module (`AI Detector`, `Weapon Detector`, etc.).
* `threat_level` (`TEXT`): Severity rating (`CRITICAL`, `HIGH`, `MEDIUM`, `LOW`).
* `class_name` (`TEXT`): Detected class label (`Handgun`, `fire`, `violence`, `smoke`).
* `confidence` (`REAL`): Detection confidence score ($0.00 - 1.00$).
* `processing_time_ms` (`REAL`): Inference duration in milliseconds.
* `x1, y1, x2, y2` (`INTEGER`): Bounding box pixel coordinates on source frame.
* `image_path` (`TEXT`): Local filesystem path to forensic snapshot JPEG.
* `status` (`TEXT DEFAULT 'new'`): Event lifecycle state (`new`, `acknowledged`, `closed`).
* `notes` (`TEXT`): Security officer investigative commentary.
* `reviewed_by` (`TEXT`): Operator username who investigated the alert.
* `reviewed_at` (`TEXT`): Timestamp of review.
* `deleted` (`INTEGER DEFAULT 0`): Soft-delete flag preserving referential integrity.
* `file_size` (`INTEGER`): Size of saved JPEG snapshot in bytes.
* `snap_resolution` (`TEXT`): Snapshot image resolution (`1920x1080`).

### 2. `cameras` Table Schema
Maintains camera configuration and active health state:
* `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`): Camera stream ID.
* `name` (`TEXT NOT NULL`): Human-readable name (e.g., `Main Entrance Gate`).
* `source` (`TEXT NOT NULL`): Stream source (`0` for webcam, or `rtsp://...` URL).
* `type` (`TEXT DEFAULT 'Webcam'`): Hardware type (`Webcam`, `RTSP`, `File`).
* `status` (`TEXT DEFAULT 'Offline'`): Health status (`Online`, `Warning`, `Offline`).
* `enabled` (`INTEGER DEFAULT 1`): Stream enabled state flag.
* `fps` (`INTEGER DEFAULT 30`): Configured target FPS.
* `last_seen` (`TEXT`): Timestamp of the last frame successfully captured.
* `resolution` (`TEXT DEFAULT 'Unknown'`): Negotiated stream resolution.
* `location` (`TEXT DEFAULT ''`): Physical installation location string.
* `latitude` (`REAL DEFAULT NULL`): GPS latitude coordinate for Google Maps integration. When set, alert emails include a clickable map link.
* `longitude` (`REAL DEFAULT NULL`): GPS longitude coordinate for Google Maps integration.

### 3. `settings` Table Schema
Stores system configuration key-value pairs:
* `key` (`TEXT PRIMARY KEY`): Unique configuration identifier.
* `value` (`TEXT NOT NULL`): String-encoded setting value.
* `updated_at` (`TEXT`): Timestamp of last modification.

### 4. `notifications` Table Schema
Tracks in-app web notifications:
* `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`): Unique notification ID.
* `title` (`TEXT NOT NULL`): Notification header.
* `message` (`TEXT`): Detailed alert text.
* `type` (`TEXT DEFAULT 'info'`): Severity style (`info`, `warning`, `critical`).
* `timestamp` (`TEXT NOT NULL`): Creation timestamp.
* `read` (`INTEGER DEFAULT 0`): Boolean read indicator ($0 = \text{unread}, 1 = \text{read}$).

---

## 9. Deep Dive: Hardware Telemetry & Zero-Downtime Dynamic Settings

### 9.1 Hardware Telemetry Collector (`backend/services/monitoring_service.py`)

To ensure multi-camera workloads do not exhaust system memory or overheat hardware, [`MonitoringService`](file:///c:/AI-Surveillance/backend/services/monitoring_service.py) continuously samples system metrics in a background thread:

```mermaid
graph LR
    SAMPLER[Background Hardware Sampler Loop: 1s Interval] --> CPU[psutil.cpu_percent]
    SAMPLER --> RAM[psutil.virtual_memory]
    SAMPLER --> DISK[psutil.disk_usage]
    SAMPLER --> GPU[nvidia-smi / torch.cuda: VRAM & Compute Util]
    SAMPLER --> DB[os.path.getsize events.db]
    CPU & RAM & DISK & GPU & DB --> CACHE[Thread-Safe In-Memory Cache]
    CACHE --> API[GET /api/system/status: Non-Blocking Return]
```

* **Zero API Blocking:** Querying hardware metrics can introduce latency (e.g., executing `nvidia-smi` takes 50–150ms). A background sampling thread refreshes a local cache every second, allowing `/api/system/status` to return immediately without blocking Flask worker threads.
* **Telemetry Data Points:**
  * CPU utilization % (system-wide and per-core).
  * System RAM (used, free, and total).
  * GPU Name, VRAM allocated (MB), VRAM reserved (MB), and GPU Compute Utilization % (via `nvidia-smi`).
  * Database file footprint and active record counts.

---

### 9.2 Live Dynamic Configuration Mutator (`backend/services/settings_service.py`)

Traditional Python surveillance systems require process restarts to update thresholds, interrupting video recording and dropping RTSP feeds. KAVACH implements a **two-layer dynamic mutation architecture**:

```mermaid
graph TD
    UI[Frontend Settings UI] -->|PUT /api/settings| SS[SettingsService.update]
    SS -->|1. Persist SQL| SQL[(SQLite settings Table)]
    SS -->|2. In-Process Mutation| RUNTIME{Update Live Runtime Config}
    RUNTIME -->|CONFIDENCE_THRESHOLD| DM[Active DetectionManager]
    RUNTIME -->|DEVICE| PYTORCH[PyTorch CUDA/CPU Context]
    RUNTIME -->|LOGGING_LEVEL| LOG[Surveillance Logger]
```

1. **Persistent Relational Storage:** The updated value is written to SQLite `settings` table, ensuring settings survive system restarts.
2. **Live In-Memory Mutation:** `SettingsService._apply_live()` directly mutates the active `config` module in Python memory. Detection loops pick up modified thresholds on their very next iteration without restarting Flask or reconnecting camera sockets.

---

## 10. Deep Dive: Backend REST API Architecture & Complete Route Catalog

The backend API is implemented as a Flask Blueprint in [`backend/routes/api.py`](file:///c:/AI-Surveillance/backend/routes/api.py). All endpoints are prefixed with `/api`.

### Complete REST Route Specification

#### System & Telemetry Endpoints
* `GET /api/status`
  * **Description:** Health-check endpoint verifying backend operation.
  * **Response:** `{"status": "online", "model_loaded": true, "device": "cuda"}`
* `GET /api/system/status`
  * **Description:** Real-time hardware telemetry for dashboard status panels.
  * **Response:** `{"cpu_pct": 14.2, "ram_used_gb": 6.8, "ram_total_gb": 15.8, "gpu_name": "NVIDIA GeForce RTX 4050 Laptop GPU", "gpu_pct": 28.4, "gpu_util_pct": 18.0, "db_status": "Healthy (480 KB)"}`
* `GET /api/models`
  * **Description:** Lists all active neural networks and their detected classes.
  * **Response:** `{"models": [{"name": "Weapon Detector", "device": "cuda", "classes": ["Handgun", "heavy-weapon"], "size_mb": 5.9}, ...]}`
* `GET /api/performance`
  * **Description:** System throughput statistics.
  * **Response:** `{"fps_current": 29.8, "fps_avg": 29.4, "avg_inference_ms": 22.4, "frames_processed": 142850}`
* `GET /api/storage`
  * **Description:** Disk storage statistics for snapshots.
  * **Response:** `{"snapshot_count": 84, "storage_used_mb": 8.2, "max_storage_mb": 500}`
* `POST /api/system/factory-reset`
  * **Description:** Wipes historical detections, deletes snapshot files, and clears logs while preserving registered cameras.

#### Camera Management Endpoints
* `GET /api/cameras`
  * **Description:** Retrieves all cameras from the database along with live streaming health.
  * **Response:** `[{"id": 1, "name": "Main Entrance", "source": "0", "status": "Online", "fps": 30, "location": "Building A"}, ...]`
* `POST /api/cameras`
  * **Description:** Registers a new camera and starts its background capture thread.
  * **Payload:** `{"name": "South Fence", "source": "rtsp://192.168.1.120:554/live", "type": "RTSP", "location": "Perimeter South", "latitude": 12.8714, "longitude": 74.8431}`
  * GPS coordinates (`latitude`, `longitude`) are optional. When provided, alert emails include a clickable Google Maps link.
* `PUT /api/cameras/<id>`
  * **Description:** Updates camera parameters (name, source, location, GPS coordinates).
* `DELETE /api/cameras/<id>`
  * **Description:** Terminates the capture thread, closes RTSP sockets, and removes the camera record.
* `PATCH /api/cameras/<id>/toggle`
  * **Description:** Pauses or resumes streaming for the specified camera.
* `POST /api/camera/<id>/restart`
  * **Description:** Restarts the capture thread to recover from network drops.

#### Video Streaming Endpoints
* `GET /api/video_feed/<camera_id>`
  * **Description:** Continuous HTTP multipart stream (`multipart/x-mixed-replace`) of live annotated video frames.
* `GET /api/video-feed`
  * **Description:** Streaming feed for the default/primary camera stream.

#### Threat Events Endpoints
* `GET /api/events`
  * **Query Parameters:** `threat` (filter level), `camera` (filter name), `search` (keyword), `date` (YYYY-MM-DD), `page` (int), `limit` (int).
  * **Response:** Paginated event list with snapshot URLs, threat scores, and investigation status.
* `GET /api/events/<id>`
  * **Description:** Detailed view of a single threat event.
* `POST /api/events/<id>/acknowledge`
  * **Description:** Updates event status to `'acknowledged'`.
* `POST /api/events/<id>/close`
  * **Description:** Updates event status to `'closed'`.
* `PATCH /api/events/<id>/notes`
  * **Payload:** `{"notes": "False alarm: security guard with service holster."}`
* `DELETE /api/events/<id>`
  * **Description:** Soft-deletes a single event (`deleted = 1`).
* `DELETE /api/events/bulk-delete`
  * **Payload:** `{"ids": [101, 102, 103]}`

#### Snapshots & Gallery Endpoints
* `GET /api/snapshots`
  * **Query Parameters:** `camera, threat, page, per_page, date_from, date_to`
  * **Description:** Returns paginated metadata for saved threat snapshots.
* `GET /api/snapshot-image/<path:filename>`
  * **Description:** Serves raw JPEG forensic image directly from disk. Separated from `/snapshots/*` to avoid Flask routing conflicts between `GET /<path:filename>` and `DELETE /<int:id>`.
* `DELETE /api/snapshots/<id>`
  * **Description:** Deletes the database record and removes the image file from disk.
* `DELETE /api/snapshots/bulk-delete`
  * **Payload:** `{"ids": [12, 14, 15]}`
  * **Description:** Bulk deletes snapshot records and disk image files.

#### Settings & Notifications Endpoints
* `GET /api/settings`
  * **Description:** Returns all configuration key-values.
* `PUT /api/settings`
  * **Payload:** `{"confidence_threshold": 0.70, "compute_mode": "cuda"}`
* `POST /api/settings/reset`
  * **Description:** Resets settings to system defaults.
* `GET /api/notifications`
  * **Description:** Retrieves all in-app notifications.
* `POST /api/notifications/read-all`
  * **Description:** Marks all in-app notifications as read.
* `GET /api/search?q=<query>`
  * **Description:** Searches across camera names, event descriptions, and operator notes.

---

## 11. Deep Dive: Frontend Tactical Web Operations Console

The KAVACH frontend is built with React 19, Vite, and Tailwind CSS v4, styled as a tactical security operations center (SOC) dashboard:

```mermaid
graph TD
    APP[App.jsx: Wouter Router] --> LAYOUT[Application Shell: Navbar & Sidebar]
    
    LAYOUT --> P1[Dashboard.jsx: HUD, Stats, Live Feeds, Telemetry]
    LAYOUT --> P2[Cameras.jsx: Camera Grid, Add/Edit Dialog, Reconnect]
    LAYOUT --> P3[Events.jsx: Paginated Event Table, Lifecycle, Filters]
    LAYOUT --> P4[Snapshots.jsx: Forensic Gallery & Zoom Lightbox]
    LAYOUT --> P5[Analytics.jsx: Threat Severity & Temporal Charts]
    LAYOUT --> P6[Settings.jsx: System, Detection, Alerts, Data Purge]
```

### Component Architecture
* **Live Camera Card ([`CameraCard.jsx`](file:///c:/AI-Surveillance/frontend/src/components/CameraCard.jsx)):** Displays the live MJPEG stream with an overlay status badge (`ONLINE`, `WARNING`, `OFFLINE`), resolution indicator, and signal strength meter. Supports full-screen modal focus and quick stream restarting.
* **System Status Panel ([`SystemStatusPanel.jsx`](file:///c:/AI-Surveillance/frontend/src/components/SystemStatusPanel.jsx)):** Real-time dashboard panel displaying hardware meters (CPU, RAM, GPU, VRAM) and database status, refreshed every 2 seconds.
* **Event Table ([`EventTable.jsx`](file:///c:/AI-Surveillance/frontend/src/components/EventTable.jsx)):** Interactive event management table supporting multi-field filtering, severity badge styling, inline investigation note editing, and one-click incident status transitions (`New` $\to$ `Acknowledged` $\to$ `Closed`).
* **Snapshot Lightbox ([`Snapshots.jsx`](file:///c:/AI-Surveillance/frontend/src/pages/Snapshots.jsx)):** High-resolution forensic image viewer with interactive zoom, pan, EXIF metadata inspection, and one-click forensic image export.
* **Notification Center ([`NotificationCenter.jsx`](file:///c:/AI-Surveillance/frontend/src/components/NotificationCenter.jsx)):** Dropdown notification tray providing alerts for unacknowledged critical threats and stream disconnects.
* **Adaptive Theme System ([`ThemeContext.jsx`](file:///c:/AI-Surveillance/frontend/src/context/ThemeContext.jsx)):** Application-wide theme manager offering Dark and Light themes. Applies `.dark` or `.light` class directly to `document.documentElement` to eliminate render flicker, persisting preference in `localStorage` under `app-theme` with a Quick Toggle button in Settings.
* **Smart Coordinate Ingestion ([`CameraDialog.jsx`](file:///c:/AI-Surveillance/frontend/src/components/CameraDialog.jsx)):** Clipboard listener on the Latitude input detects composite `"lat, lng"` strings copied from Google Maps, auto-splitting and populating both Latitude and Longitude fields with range validation.

---

## 12. Operational Runbook, Production Hardening & Troubleshooting

### 1. Production Service Deployment
To run KAVACH as a persistent service on Windows, create a PowerShell script or install it via NSSM (Non-Sucking Service Manager):

```powershell
# Install Backend as a Windows Service
nssm install KavachBackend "C:\AI-Surveillance\venv\Scripts\python.exe" "C:\AI-Surveillance\backend\app.py"
nssm set KavachBackend AppDirectory "C:\AI-Surveillance\backend"
nssm set KavachBackend Start SERVICE_AUTO_START
nssm start KavachBackend
```

### 2. Log Inspection & Troubleshooting
KAVACH writes logs to both stdout and rotating disk files:
* `logs/surveillance.log`: Complete audit trail of system events, stream connections, detections, and alerts.
* `logs/errors.log`: Filtered error log capturing model exceptions, camera disconnects, and SMTP failures.

```powershell
# Follow live logs in PowerShell
Get-Content -Path C:\AI-Surveillance\logs\surveillance.log -Wait -Tail 50
```

### 3. Recommended Operational Thresholds

| Scene Profile | Recommended Weapon $\theta$ | Recommended Fire $\theta$ | Recommended Smoke $\theta$ | Recommended Violence $\theta$ |
| :--- | :--- | :--- | :--- | :--- |
| **Standard Indoor Office** | `0.80` (Handgun) / `0.75` | `0.40` | `0.60` | `0.70` |
| **Outdoor Perimeter (Night)**| `0.80` (Handgun) / `0.75` | `0.45` | `0.65` | `0.75` |
| **Crowded Public Space** | `0.85` (Handgun) / `0.80` | `0.40` | `0.65` | `0.70` |
| **Industrial / Factory** | `0.80` (Handgun) / `0.75` | `0.45` | `0.70` | `0.70` |

---

## 13. Chronological Engineering Project Diary (Weeks 7 – 12 Evolution)

This section provides the complete chronological engineering diary documenting the development, architectural decisions, failures, and solutions across the 5-week sprint from foundational streaming to production multi-threat intelligence.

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

### Week 7 Retrospective: Ingestion & Multicamera Foundation
* **Decoupled Capture Loops:** Engineered `CameraStream` with background thread isolation to prevent RTSP socket buffer stalls.
* **Singleton `CameraRegistry`:** Centralized multi-stream routing and automatic reconnect backoffs.
* **HTTP Multipart MJPEG Streaming:** Enabled native browser video feeds without proprietary plugins or transcoders.

### Week 8: Settings Architecture, Telemetry & API Hardening
* **Decoupled Dynamic Configuration:** Removed hardcoded parameters from `config.py`. Created SQLite `settings` table and in-process `SettingsService` for instant mutation without restarts.
* **Hardware Telemetry Engine:** Integrated `psutil` and `torch.cuda`/`nvidia-smi` into `MonitoringService` with 1-second cached background sampling.
* **REST API Concurrency Audit:** Audited all endpoints in `backend/routes/api.py` for thread safety, validation, and error wrapping.

### Week 9: Multi-Channel Alerting & Cooldown Dispatcher
* **Alert Storm Mitigation:** Formulated composite rate-limiting key $(\text{camera}, \text{class}, \text{threat})$ to prevent inbox floods during continuous incidents.
* **Asynchronous Non-Blocking Dispatch:** Separated network calls (SMTP TLS, audio playback) into daemon threads to protect frame rates.
* **Rich Forensic Email:** Implemented HTML email delivery with embedded inline CID snapshots, highlighted 📍 Camera Location cards, and clickable **🗺️ Google Maps links** (auto-generated from GPS coordinates or location name search).
* **Acoustic Warning Engine:** Built local siren playback with Pygame and platform `winsound.Beep` fallback.

### Week 10: Stage 1 Violence Detection & Uniform Sampling Breakthrough
* **3D-CNN Action Recognition:** Deployed FAIR X3D-M for spatio-temporal video classification.
* **The Sampling Bug Discovery:** Feeding 16 consecutive frames (0.53s) resulted in 1.0% recall on fights.
* **The Algorithmic Fix:** Uniform temporal sampling across 2.0-second windows boosted recall to 93.8% on 500 CCTV fight videos.

### Week 11: RWF-2000 Fine-Tuning & Multi-Camera Pipeline Integration (Stage 2)
* **Progressive Transfer Learning:** 2-phase fine-tuning on RWF-2000 CCTV benchmark: Phase 1 (frozen backbone, LR $10^{-3}$), Phase 2 (end-to-end unfreeze, LR $5 \times 10^{-5}$). Best checkpoint reached 90.5% validation accuracy.
* **Multi-Camera GPU Arbitration:** Solved VRAM multiplication hazard on 6GB GPUs via `_ModelSingleton` and module-level `_GPU_LOCK`.
* **Motion-Guided Spike Triggering:** Engineered grayscale pixel difference delta ($\Delta_t$) and EMA baseline ($M_t$) to catch brief bursts of violence out-of-stride.

### Week 12: D-Fire Fire/Smoke Tuning, Asymmetric Gates & Production Release
* **D-Fire YOLOv8 Fine-Tuning:** Trained on thousands of annotated industrial fire and smoke images. Fixed Windows multiprocessing dataloader issues (`workers=0`).
* **Asymmetric Decoupled Thresholds:** Implemented class-specific decision gates: Smoke at `0.45` for diffuse plumes; Fire at `0.50` to filter glare.
* **Firearm Model Audit:** Evaluated candidate model `Subh775` (89% mAP50), discovered severe false positives on phones/wallets, and executed a clean rollback to `models/weapon.pt`.

---

## 14. Empirical Research, False Negative Investigation & Benchmark Reports

### 14.1 CCTV Fights Dataset Benchmark (500 Videos)
The prototype was evaluated against 500 real-world surveillance fight clips from the CCTV Fights Dataset:

| Metric | Consecutive Frames (0.53s) | Uniform Sampling (2.0s) | Absolute Delta |
| :--- | :--- | :--- | :--- |
| **Detections (500 Videos)** | 5 / 500 | **469 / 500** | **+464 Detections** |
| **Recall / True Positive Rate** | $1.0\%$ | **$93.8\%$** | **$93.8\times$ Boost** |
| **False Positive Rate (Normal clips)**| $0.0\%$ | **$0.0\%$** | Zero False Alarms |
| **Average Detection Confidence** | $11.4\%$ | **$97.2\%$** | High Confidence Margin |
| **Inference Latency (RTX 4050)** | $14.2\text{ ms}$ | **$13.8\text{ ms}$** | Real-Time Capable |

### 14.2 False Negative Investigation Analysis (31 Misses / 500 Clips)
Analysis of the 31 false negatives revealed four distinct behavioral categories:

| Category | Count | Proportion | Characteristics & Operational Remediation |
| :--- | :--- | :--- | :--- |
| **LOW_SIGNAL** | 11 | 35.5% | Very subtle or brief altercation lasting <1 second. Resolved by motion-guided spike triggering. |
| **CLOSE_CALL** | 8 | 25.8% | Model scored $0.25 - 0.40$. Recoverable by lowering threshold to 0.30. |
| **HARD_MISS** | 7 | 22.6% | Extreme bird's-eye camera angles, severe compression, or black-and-white night vision. Requires domain-specific data augmentation. |
| **BORDERLINE** | 5 | 16.1% | Model scored $0.15 - 0.25$. Partial occlusion by vehicles or architectural pillars. |

### 14.3 Threshold Calibration Sweep Results

| Threshold ($\theta$) | True Positive Rate (TPR) | False Positive Rate (FPR) | F1-Proxy Score | Operational Recommendation |
| :--- | :--- | :--- | :--- | :--- |
| $\theta = 0.05$ | $98.6\%$ (493/500) | $0.0\%$ | $0.9930$ | Ultra-sensitive (lab testing only) |
| $\theta = 0.10$ | $96.8\%$ (484/500) | $0.0\%$ | $0.9837$ | High sensitivity |
| $\theta = 0.20$ | $95.8\%$ (479/500) | $0.0\%$ | $0.9785$ | Balanced research setting |
| $\theta = 0.30$ | $94.8\%$ (474/500) | $0.0\%$ | $0.9733$ | High recall surveillance |
| $\theta = 0.40$ | $93.8\%$ (469/500) | $0.0\%$ | $0.9680$ | Baseline prototype cutoff |
| **$\theta = 0.70$** | **$86.4\%$** | **$<3.0\%$** | **Optimal** | **Production Operational Choice (RWF-2000 Tuned)** |

#### Non-Violence Baseline Scores (FPR Validation)
* `normal.mp4`: `0.0047`
* `normal_traffic.mp4`: `0.0044`
* `normal_street_walk.mp4`: `0.0002`
* `normal_park.mp4`: `0.0146`
* `normal_crowd.mp4`: `0.0186`
* `edge_concert_crowd.mp4`: `0.0213` (Crowd dancing/jumping produced only 2.1% violence score).

---

## 15. Developer Extension Manual & Custom Model Integration Guide

KAVACH provides three developer patterns for integrating custom computer vision models:

### Method 1: Drop & Play (Automatic Scanning)
Place any trained Ultralytics YOLO checkpoint (`.pt`) into `c:\AI-Surveillance\models\`. `DetectionManager` automatically discovers, loads, and initializes inference during server startup.

### Method 2: Custom Detector Class (Advanced Logic)
Create a specialized subclass of `BaseDetector` in `detection/`:

```python
# detection/helmet_detector.py
import os
from detection.base_detector import BaseDetector

class HelmetDetector(BaseDetector):
    def __init__(self):
        model_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "models",
            "helmet_detector.pt"
        )
        super().__init__(model_path, name="Helmet & Safety Detector")
```

Register inside `detection/detection_manager.py`:
```python
from detection.helmet_detector import HelmetDetector

def _load_default_detectors(self):
    # Existing detectors...
    self.detectors.append(HelmetDetector())
```

### Method 3: Dynamic Runtime Registration via Python API
```python
from detection.detection_manager import DetectionManager

detection_manager = DetectionManager()
detection_manager.add_model_by_path("C:/models/custom_ppe.pt", name="PPE Inspector")
```

### Custom Threat Rule Definition
Define explicit threat behavior for new classes in `threat_engine/engine.py`:
```python
self.rules["no-helmet"] = Threat(level="HIGH", score=75, reason="No safety helmet detected")
self.rules["forklift"]  = Threat(level="MEDIUM", score=40, reason="Industrial vehicle detected")
```

---

## 16. Telephony Alerting Reference & Twilio Integration

Earlier development iterations included telephony alerting via Twilio SMS and Voice calls. While local sirens and SMTP email are the recommended zero-cost defaults, the platform architecture retains design compatibility:

### Telephony Architecture
* **Twilio SMS:** Dispatches text notifications with threat details, camera name, and timestamp.
* **Twilio Voice Call:** Initiates an automated phone call using TwiML text-to-speech:
  ```xml
  <Response>
    <Say voice="alice">Emergency security alert from KAVACH. Critical threat detected on Camera 1. Check dashboard immediately.</Say>
  </Response>
  ```

### Optional Telephony Configuration (.env)
```ini
ALERT_SMS_ENABLED=false
ALERT_CALL_ENABLED=false
TWILIO_ACCOUNT_SID=ACXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=+1234567890
ALERT_SMS_TO=+1987654321
ALERT_CALL_TO=+1987654321
```

---

## 17. Operations & Dashboard PRD Specification (Phase 6)

The Phase 6 platform enhancement transformed KAVACH from a camera viewer into an enterprise Security Operations Center (SOC) dashboard:

### Feature Matrix & Deliverables
1. **Interactive System Status Panel:** Live sampling of AI Model, GPU VRAM, CPU utilization, RAM usage, and SQLite status, refreshed every 2 seconds.
2. **AI Performance Panel:** Latency tracking, FPS rolling window, dropped frames counter, and cumulative detection counters.
3. **Camera Health Panel:** Online/Offline connection tracking, resolution detection, last seen timestamps, and one-click thread reconnection.
4. **Interactive Dashboard Cards:** Stat cards link directly to filtered views (e.g. clicking "Critical Threats" routes to `/events?threat=CRITICAL`).
5. **Event Lifecycle Management:** Security workflow enabling operators to transition incidents (`New` $\to$ `Acknowledged` $\to$ `Closed`), record investigative notes, and soft-delete resolved items.
6. **Storage Governance:** Configurable maximum snapshot quota with automatic purging of aged records and orphaned image files.

---

<div align="center">
  <b>KAVACH AI Surveillance Platform</b><br/>
  <i>Autonomous Multi-Model Threat Detection & Physical Security Intelligence</i>
</div>
