"""
Fire & Smoke Detector Module

Uses a lower confidence threshold than the global default (0.60) because:
  - Smoke is diffuse, low-contrast and hard to detect at high confidence
  - Early smoke detection is critical — missing it is more dangerous than a
    false positive

Per-class thresholds:
  smoke : 0.45  (was 0.60 global — catches early/diffuse smoke)
  fire  : 0.50  (slightly higher — fire is more visually distinct)
"""

import os
import time
import config
from detection.base_detector import BaseDetector
from detection.detection import Detection


# Per-class confidence thresholds (lower = more sensitive, fewer false negatives)
_SMOKE_CONF = 0.45   # smoke: diffuse, low-contrast — needs more sensitivity
_FIRE_CONF  = 0.50   # fire: more visually distinct, slightly higher bar


class FireDetector(BaseDetector):

    def __init__(self):
        model_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "models",
            "fire.pt"
        )
        super().__init__(model_path, name="Fire Detector")

    def detect(self, frame):
        """Run inference with a lower confidence threshold to reduce smoke false negatives."""
        start = time.perf_counter()

        # Use the lowest threshold so the model returns all candidates —
        # per-class filtering is applied below.
        results = self.model.predict(
            source=frame,
            conf=_SMOKE_CONF,
            device=config.DEVICE,
            verbose=False,
        )

        inference_time = (time.perf_counter() - start) * 1000
        detections = []

        for result in results:
            for box in result.boxes:
                class_id   = int(box.cls[0])
                class_name = self.class_names[class_id]
                confidence = float(box.conf[0])

                # Per-class threshold gate
                threshold = _FIRE_CONF if class_name == "fire" else _SMOKE_CONF
                if confidence < threshold:
                    continue

                x1, y1, x2, y2 = map(int, box.xyxy[0])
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