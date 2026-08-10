# Adding Custom AI Models to KAVACH

The KAVACH AI Surveillance Platform supports multi-model detection powered by Ultralytics YOLO (`.pt` files).

---

## 🚀 3 Ways to Add a New Model

### Method 1: Drop & Play (Automatic Model Discovery — Recommended)
Simply drop your trained PyTorch/YOLO model file (`.pt`) into the `models/` directory:

```
c:\AI-Surveillance\models\
├── weapon.pt
├── fire.pt
├── knife.pt          <-- your new model
└── helmet_detector.pt <-- your new model
```

* **No code changes required!**
* `DetectionManager` automatically scans `models/*.pt` on application startup and registers all models in the detection pipeline.

---

### Method 2: Create a Custom Detector Class
If your model requires custom pre-processing or post-processing, create a new file in `detection/`:

Example: `detection/helmet_detector.py`
```python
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

Then register it in `detection/detection_manager.py`:
```python
from detection.helmet_detector import HelmetDetector

# In _load_default_detectors():
self.detectors.append(HelmetDetector())
```

---

### Method 3: Dynamically Load Models at Runtime
You can dynamically register any YOLO model via code:

```python
from detection.detection_manager import DetectionManager

detection_manager = DetectionManager()
detection_manager.add_model_by_path("C:/path/to/custom_model.pt", name="Custom Model")
```

---

## ⚡ Threat Level Assignment
When a new model detects an object:
1. `ThreatEngine` checks for exact class matches (e.g. `Handgun`, `fire`, `smoke`).
2. If the class name contains weapon/fire keywords (`gun`, `weapon`, `rifle`, `pistol`, `knife`, `blade`, `bomb`), it is automatically assigned `CRITICAL` severity.
3. If it contains hazard keywords (`smoke`, `fight`, `intrusion`, `accident`), it is assigned `HIGH` severity.
4. Other detected objects default to `MEDIUM` severity.

To add explicit rules for your new model classes, update `threat_engine/engine.py`:
```python
self.rules["no-helmet"] = Threat(level="HIGH", score=75, reason="No safety helmet detected")
```

---

## 📊 Verifying Loaded Models
* **API Endpoint:** `GET /api/models` lists all loaded models, file sizes, device (CPU/CUDA), and detected class names.
* **CLI Test:** Run `python test_model.py` to test model inference directly.
