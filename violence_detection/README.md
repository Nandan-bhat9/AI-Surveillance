# KAVACH — Stage 1: Violence Detection

Standalone violence detection prototype using a fine-tuned **X3D-M** video classification model.

## Performance (as of Aug 2026)

| Metric | Value | Dataset |
|---|---|---|
| **TPR (True Positive Rate)** | **93.8%** | 500 fight videos — CCTV Fights Dataset |
| **FPR (False Positive Rate)** | **0%** | 6 normal/edge-case videos |
| CCTV-specific TPR | **94.3%** | 140 real surveillance fight videos |
| Avg confidence when detected | **97.2%** | — |
| Threshold | **0.40** | Robust from 0.10–0.90 |
| P50 inference latency | **~12–15 ms/window** | RTX 4050 |

## Architecture

- **Backbone**: X3D-M (pretrained on Kinetics-400, fine-tuned for 2-class violence detection)
- **Head**: `nn.Sequential(nn.Identity(), nn.Linear(2048, 2))` + Softmax
- **Input**: 16 frames × 224×224 × 3 channels, uniformly sampled from a 2.0s window
- **Preprocessing**: Kinetics-400 normalization (mean=[0.45, 0.45, 0.45], std=[0.225, 0.225, 0.225])

## Key Finding: Temporal Sampling

The model **requires uniform temporal sampling** across a multi-second window (2s recommended). Feeding 16 *consecutive* frames (~0.53s at 30fps) causes false negatives — the model sees insufficient temporal context and scores near 0% violence.

```python
# WRONG — consecutive frames (only 0.53s at 30fps)
clip = frames[start : start + 16]

# CORRECT — uniform sampling across 2.0s
indices = np.linspace(0, span_frames - 1, 16, dtype=int)
clip = [frames[start + i] for i in indices]
```

## Scripts

| Script | Purpose |
|---|---|
| `live_violence_detection.py` | **Live real-time detection** (Webcam / RTSP stream / video file) with HUD overlay |
| `violence_test.py` | Main inference script — run on a folder of videos |
| `violence_diagnostic.py` | Comprehensive per-window diagnostic with CSV/JSON/keyframe export |
| `validate_model.py` | Multi-video validation with FPR/FNR and threshold sweep |
| `eval_cctv_dataset.py` | Batch evaluator for the CCTV Fights Dataset (seek-based decoding) |
| `test_model_sensitivity.py` | Sensitivity tests (identified the temporal sampling root cause) |
| `diagnose_checkpoint.py` | Checkpoint inspector and architecture verification |
| `download_test_videos.py` | Download additional validation videos from Pexels |

## Setup

```bash
pip install -r requirements.txt
```

**Requirements**: Python 3.12, CUDA 12.1, PyTorch ≥ 2.5.1, pytorchvideo ≥ 0.1.5, OpenCV ≥ 4.13

## Usage

```bash
# Run on videos in violence_detection/videos/
python violence_test.py

# Full diagnostic (per-window, keyframes, CSV/JSON)
python violence_diagnostic.py

# Validate with ground-truth labels + threshold sweep
python validate_model.py

# Batch evaluate the CCTV Fights Dataset
python eval_cctv_dataset.py
```

## Model

Place the checkpoint at:
```
models/final/final_x3d_realtime.pt
```

The checkpoint must contain `{"model": state_dict}` where keys use a `backbone.` prefix.

## Videos

Place test videos in:
```
videos/fight.mp4      ← example violence
videos/normal.mp4     ← example non-violence
videos/validation/    ← additional test videos
```

OpenCV supports: `.mp4`, `.avi`, `.mpeg`, `.mov`, `.mkv`, `.webm`

## Results

Generated results are saved to `results/`:
- `validation_*.json` — FPR/FNR/threshold sweep
- `cctv_dataset_eval_*.json` — per-video results for CCTV dataset
- `fight_keyframes/`, `normal_keyframes/` — extracted peak-violence frames
- `*.csv` — per-window timeseries data
