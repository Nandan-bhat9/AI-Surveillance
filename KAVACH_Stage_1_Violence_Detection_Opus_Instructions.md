# KAVACH — Stage 1 Violence Detection Standalone Prototype

## Objective

Implement and validate a **standalone violence/fight detection prototype** for KAVACH.

This is **Stage 1 only**. Do not integrate the violence detector into the main KAVACH surveillance pipeline yet.

Goal:

```text
Video
  ↓
16-frame temporal windows
  ↓
X3D-M
  ↓
VIOLENCE / NON-VIOLENCE
  ↓
confidence + latency + FPS
```

---

## 1. Existing Environment

Already verified:

```text
Python              3.12
PyTorch             2.5.1+cu121
TorchVision         0.20.1+cu121
OpenCV              4.13.0
PyTorchVideo        0.1.5
PyYAML              6.0.3
CUDA                True
GPU                 NVIDIA GeForce RTX 4050 Laptop GPU
```

Do not reinstall or replace PyTorch/CUDA unless a demonstrated compatibility problem exists.

On Windows, prefer:

```powershell
python -m pip install <package>
```

instead of bare `pip`.

---

## 2. Project Structure

```text
C:\AI-Surveillance\violence_detection\
│
├── requirements.txt
├── violence_test.py
│
├── models/
│   ├── .cache/
│   └── final/
│       └── final_x3d_realtime.pt
│
├── videos/
│   ├── fight video
│   └── normal video
│
└── results/
```

Checkpoint:

```text
C:\AI-Surveillance\violence_detection\models\final\final_x3d_realtime.pt
```

Do not move or rename it.

---

## 3. Exact Checkpoint Information

Loading the checkpoint with:

```python
torch.load(path, map_location="cpu", weights_only=False)
```

returns:

```text
model
chosen_config
training_history
best_epoch
epochs_run
final_metrics
strategy
hyper_params
```

The `model` entry is an `OrderedDict` with 563 parameters/buffers.

Actual configuration:

```text
name: x3d_realtime
model: x3d_m
frames: 16
threshold: 0.4
smoothing_k: 1
threshold_recalibrated: 0.4
threshold_pre_retrain: 0.7
```

Hyperparameters:

```text
epochs: 30
lr: 0.0001
weight_decay: 0.01
dropout: 0.3
label_smoothing: 0.1
mixup_alpha: 0.2
warmup_epochs: 3
early_stop_patience: 7
early_stop_min_delta: 0.001
grad_clip: 1.0
num_frames: 16
frame_size: 224
```

Stored validation metrics:

```text
accuracy: 0.93
precision: 0.93
recall: 0.93
F1: 0.93
TP: 186
TN: 186
FP: 14
FN: 14
validation samples: 400
reported GPU latency: ~3.77 ms
```

These are checkpoint/training validation metrics, not guaranteed KAVACH performance.

---

## 4. Checkpoint Architecture

Checkpoint keys use:

```text
backbone.blocks....
```

The X3D model expects:

```text
blocks....
```

Therefore remove the `backbone.` prefix before loading:

```python
clean_state_dict = {}

for key, value in state_dict.items():
    if key.startswith("backbone."):
        key = key[len("backbone."):]
    clean_state_dict[key] = value
```

Load with:

```python
model.load_state_dict(clean_state_dict, strict=True)
```

The final implementation must have:

```text
0 missing keys
0 unexpected keys
```

---

## 5. Exact Classifier

The checkpoint's final tensors are:

```text
backbone.blocks.5.pool.pre_conv.weight       (432, 192, 1, 1, 1)
backbone.blocks.5.pool.pre_norm.weight       (432,)
backbone.blocks.5.pool.pre_norm.bias         (432,)
backbone.blocks.5.pool.post_conv.weight      (2048, 432, 1, 1, 1)
backbone.blocks.5.proj.1.weight              (2, 2048)
backbone.blocks.5.proj.1.bias                (2,)
```

Therefore it is a 2-class classifier with a 2048 → 2 final projection.

The working architecture construction is:

```python
model = x3d_m(pretrained=False)

model.blocks[5].proj = nn.Sequential(
    nn.Identity(),
    nn.Linear(2048, 2)
)
```

Then remove the `backbone.` prefix and load strictly.

Do not replace the head with a bare `nn.Linear`.

---

## 6. Verified Model Loading

The model has already successfully loaded:

```text
✓ Checkpoint loaded successfully
```

with zero missing/unexpected keys.

Input shape:

```text
(1, 3, 16, 224, 224)
```

CUDA device:

```text
NVIDIA GeForce RTX 4050 Laptop GPU
```

---

## 7. Current Benchmark

Random-tensor model benchmark:

```text
Average latency : ~13.41 ms
Model inference : ~74.55 FPS
GPU allocated   : ~28.9 MB
GPU reserved    : ~198 MB
```

This is **model inference throughput only**, not end-to-end CCTV FPS.

Do not claim KAVACH can process 74 FPS CCTV streams from this benchmark.

End-to-end performance must include:

- decoding
- frame acquisition
- sampling
- resizing
- normalization
- buffering
- inference
- event processing
- rendering if used

---

## 8. Random Tensor Test

Random input produced:

```text
NON-VIOLENCE: 85.58%
VIOLENCE: 14.42%
Prediction: NON-VIOLENCE
```

This does **not** validate the model's accuracy. It only verifies inference.

Do not use this as evidence of detection performance.

---

## 9. Real Video Test Already Performed

Two videos are in:

```text
C:\AI-Surveillance\violence_detection\videos\
```

Current temporal configuration:

```text
frames per window: 16
stride: 8 frames
threshold: 0.40
input size: 224 × 224
```

At 30 FPS:

```text
16 frames ≈ 0.53 seconds
```

At 25 FPS:

```text
16 frames ≈ 0.64 seconds
```

### Video 1

```text
Resolution: 478x854
FPS: 30
Frames: 331
Duration: 11.03 seconds
Windows: 40
Maximum violence probability: 1.24%
```

All windows were classified NON-VIOLENCE.

### Video 2

```text
Resolution: 1280x720
FPS: 25
Frames: 341
Duration: 13.64 seconds
Windows: 41
Maximum violence probability: 1.61%
```

All windows were classified NON-VIOLENCE.

Inference latency was generally about 11–20 ms after the first inference.

---

## 10. Current Problem

The actual identity of the two videos must be established:

```text
Video 1 = fight or normal?
Video 2 = fight or normal?
```

If the fight video is producing only ~1–2% violence probability, this is a serious false negative.

Do **not** immediately change:

```python
THRESHOLD = 0.40
```

to a very low value.

Do not use 0.01, 0.02, 0.05, etc. just to force the fight video positive.

Threshold calibration must be based on a larger validation set.

---

## 11. Diagnostic Work Required

If the fight video is currently classified as NON-VIOLENCE:

### A. Identify the fight interval

Determine exactly when the fight occurs.

Example:

```text
fight: 8.2s → 10.1s
```

### B. Test clips around the fight

Run targeted windows such as:

```text
7.5–8.0s
8.0–8.5s
8.5–9.0s
9.0–9.5s
9.5–10.0s
10.0–10.5s
```

### C. Verify preprocessing

Confirm that inference preprocessing exactly matches the model's training preprocessing.

Do not assume a preprocessing scheme if the training implementation/configuration can be inspected.

### D. Investigate spatial distortion

One test video is:

```text
478 × 854
```

and is currently resized directly to:

```text
224 × 224
```

This can distort people/actions.

Determine the training resize/crop strategy before changing preprocessing.

### E. Investigate temporal sampling

The current method uses:

```text
16 frames
stride 8
```

Determine whether the violent action is being adequately represented.

---

## 12. Build a Better Diagnostic Tester

The next standalone tester should:

- print the video filename
- show resolution/FPS/frame count/duration
- sample 16-frame windows
- show timestamps
- show violence probability
- show prediction
- record inference latency
- calculate average latency
- calculate P50 latency
- calculate P95 latency
- calculate model inference FPS
- calculate maximum violence score
- calculate average violence score
- calculate percentage of violent windows
- save JSON/CSV results to `violence_detection/results/`

Example output:

```text
Video: fight.mp4

Window 001
Timestamp: 0.00 s
Violence: 0.02
Prediction: NON-VIOLENCE

Window 002
Timestamp: 0.27 s
Violence: 0.08
Prediction: NON-VIOLENCE
```

---

## 13. Do Not Integrate Yet

Do not modify the main KAVACH code.

Do not connect this to:

- ThreatEngine
- EventManager
- CameraManager
- RTSP
- NVR/DVR
- database
- snapshots
- dashboard
- alerts

until standalone validation is successful.

Correct order:

```text
Standalone model
      ↓
Real video validation
      ↓
False-positive / false-negative analysis
      ↓
Preprocessing validation
      ↓
Threshold validation
      ↓
Performance benchmark
      ↓
Only then KAVACH integration
```

---

## 14. Future Architecture

After validation, the intended eventual architecture is:

```text
RTSP / NVR / DVR
        │
        ▼
Camera Manager
        │
        ├─────────────────┐
        ▼                 ▼
YOLO Object          Frame Buffer
Detection                  │
        │                  ▼
        │            X3D Violence
        │                  │
        └──────────┬───────┘
                   ▼
              Threat Engine
                   │
                   ▼
              Event Manager
                   │
          ┌────────┼────────┐
          ▼        ▼        ▼
      Database  Snapshot  Alert Hub
```

Do not implement this yet.

---

## 15. Stage 1 Status

### Complete

- [x] X3D-M architecture loads
- [x] Checkpoint loads
- [x] Zero missing keys
- [x] Zero unexpected keys
- [x] CUDA works
- [x] RTX 4050 works
- [x] 16-frame inference works
- [x] 224×224 input works
- [x] MP4 input works
- [x] Multiple temporal windows work
- [x] Confidence is reported
- [x] Latency is reported

### Not complete

- [ ] Confirm fight-video result
- [ ] Confirm normal-video result
- [ ] Correctly detect fight video
- [ ] Establish false-positive rate
- [ ] Establish false-negative rate
- [ ] Test multiple unseen videos
- [ ] Verify exact preprocessing
- [ ] Validate threshold
- [ ] Benchmark end-to-end processing
- [ ] Integrate into KAVACH

---

## 16. Rules for Opus

Act as a senior ML/computer-vision engineer.

Do not blindly modify code.

First inspect the existing `violence_detection` files and checkpoint metadata.

Use the actual checkpoint information above as the source of truth.

The immediate objective is:

> Diagnose why the current X3D-M violence checkpoint produces extremely low violence probabilities (~1–2%) on the two test videos, determine whether the fight video is actually being evaluated correctly, verify preprocessing and temporal sampling against the trained model, and produce a reliable standalone video-validation pipeline.

Rules:

1. Explain why each change is needed.
2. Make the smallest necessary change.
3. Test every change.
4. Report actual results.
5. Do not hide failed experiments.
6. Do not lower the threshold just to force positive predictions.
7. Do not replace the checkpoint.
8. Do not change the model architecture without evidence.
9. Do not integrate with KAVACH yet.
10. Do not claim the checkpoint's 93% validation F1 is KAVACH accuracy.
11. Do not claim 74.55 FPS as end-to-end CCTV performance.
12. Preserve CUDA support.
13. Use strict checkpoint loading.
14. Keep the standalone prototype isolated.

The priority is **correctness and measurable validation**, not simply producing a `VIOLENCE` label.
