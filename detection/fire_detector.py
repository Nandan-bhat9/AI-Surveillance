"""
Fire & Smoke Detector Module

False-positive reduction:
  1. Per-class confidence thresholds (smoke: 0.60, fire: 0.40)
  2. Bounding-box size filter (reject noise dust & full-frame ghosts)
"""

import os
import time

import config
from detection.base_detector import BaseDetector
from detection.detection import Detection


# ── Per-class confidence thresholds ──────────────────────────────────────────
_SMOKE_CONF = 0.60   # raised — reduces steam/fog/haze false positives
_FIRE_CONF  = 0.40   # lowered — model often scores real fire low, don't miss it

# ── Bounding-box sanity filter ───────────────────────────────────────────────
_MIN_BOX_AREA   = 800     # px² — ~28×28; fire/smoke can appear small
_MAX_BOX_RATIO  = 0.50    # reject detections covering >50% of frame area

# D-Fire labels are numeric: 0 = smoke and 1 = fire. The v2 checkpoint was
# trained with these labels but accidentally saved the display names in reverse.
# Keep this mapping explicit so production labels and per-class thresholds match.
_DFIRE_CLASS_NAMES = {0: "smoke", 1: "fire"}


class FireDetector(BaseDetector):

    def __init__(self):
        model_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "models",
            "fire.pt"
        )
        super().__init__(model_path, name="Fire Detector")
        self.class_names = _DFIRE_CLASS_NAMES.copy()

    def detect(self, frame):
        """Run inference with per-class thresholds and box-size filtering."""
        start = time.perf_counter()

        # Use the lowest threshold so the model returns all candidates —
        # per-class filtering is applied below.
        min_conf = min(_SMOKE_CONF, _FIRE_CONF)
        results = self.model.predict(
            source=frame,
            conf=min_conf,
            device=config.DEVICE,
            verbose=False,
        )

        inference_time = (time.perf_counter() - start) * 1000
        frame_h, frame_w = frame.shape[:2]
        frame_area = frame_h * frame_w
        detections = []

        for result in results:
            for box in result.boxes:
                class_id   = int(box.cls[0])
                class_name = self.class_names[class_id]
                confidence = float(box.conf[0])

                # ── Per-class confidence gate ────────────────────────────
                threshold = _FIRE_CONF if class_name == "fire" else _SMOKE_CONF
                if confidence < threshold:
                    continue

                x1, y1, x2, y2 = map(int, box.xyxy[0])
                box_area = (x2 - x1) * (y2 - y1)

                # ── Box-size sanity check ────────────────────────────────
                if box_area < _MIN_BOX_AREA:
                    continue
                if box_area / frame_area > _MAX_BOX_RATIO:
                    continue

                detections.append(
                    Detection(
                        class_id=class_id,
                        class_name=class_name,
                        confidence=confidence,
                        x1=x1, y1=y1, x2=x2, y2=y2,
                        inference_time=inference_time,
                    )
                )

        return detections
