"""
Base Detector Abstract Wrapper

Encapsulates YOLO model inference, hardware acceleration, and output formatting.
"""

import os
import time
from ultralytics import YOLO

import config
from detection.detection import Detection


class BaseDetector:

    def __init__(self, model_path, name=None):
        self.model_path = model_path
        if name:
            self.name = name
        else:
            filename = os.path.basename(model_path)
            base_name = os.path.splitext(filename)[0]
            self.name = base_name.replace("_", " ").title() + " Detector"

        self.model = YOLO(model_path)
        self.model.to(config.DEVICE)
        self.class_names = self.model.names

    def detect(self, frame):
        """Run YOLO model inference on input frame and return formatted Detections."""
        start = time.perf_counter()

        results = self.model.predict(
            source=frame,
            conf=config.CONFIDENCE_THRESHOLD,
            device=config.DEVICE,
            verbose=False,
        )

        inference_time = (time.perf_counter() - start) * 1000
        detections = []

        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                confidence = float(box.conf[0])
                class_id = int(box.cls[0])

                detections.append(
                    Detection(
                        class_id=class_id,
                        class_name=self.class_names[class_id],
                        confidence=confidence,
                        x1=x1,
                        y1=y1,
                        x2=x2,
                        y2=y2,
                        inference_time=inference_time,
                    )
                )

        return detections