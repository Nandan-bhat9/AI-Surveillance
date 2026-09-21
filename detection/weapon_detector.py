"""
Weapon Detector Module

Enhanced with multi-layer false-positive reduction:
  1. Per-class confidence thresholds (Handgun: 0.65, Heavy-weapon: 0.60)
  2. Bounding-box size filter (reject noise dust & full-frame ghosts)
"""

import time
import config
from detection.base_detector import BaseDetector
from detection.detection import Detection


# ── Per-class confidence thresholds ──────────────────────────────────────────
# Phones/wallets/dark objects can score up to 0.70+ as "Handgun".
# Only accept very high-confidence weapon detections.
_HANDGUN_CONF       = 0.80   # raised from 0.72 — aggressive FP filtering
_HEAVY_WEAPON_CONF  = 0.75   # raised from 0.68 — aggressive FP filtering

# ── Bounding-box sanity filter ───────────────────────────────────────────────
# A real weapon at 3-10m typically produces a box of ~80-200px per side.
# Reject dust-sized noise (< MIN_BOX_AREA) and full-frame ghosts (> MAX_RATIO).
_MIN_BOX_AREA   = 1500    # px² — roughly 40×40; anything smaller is noise
_MAX_BOX_RATIO  = 0.40    # reject detections covering >40% of frame area


class WeaponDetector(BaseDetector):

    def __init__(self):
        super().__init__(config.MODEL_PATH, name="Weapon Detector")

    def detect(self, frame):
        """Run YOLO weapon inference with per-class thresholds and box-size filtering."""
        start = time.perf_counter()

        # Use the lower threshold so the model returns all candidates —
        # per-class filtering is applied below.
        results = self.model.predict(
            source=frame,
            conf=_HEAVY_WEAPON_CONF,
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
                threshold = _HANDGUN_CONF if class_name == "Handgun" else _HEAVY_WEAPON_CONF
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