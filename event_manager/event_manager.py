"""
Event Manager

Responsible for handling all events generated
by the AI detection pipeline.
"""

from datetime import datetime
import config
from utils.logger import logger


class EventManager:

    def __init__(
        self,
        database,
        snapshot_manager
    ):

        self.database = database
        self.snapshot_manager = snapshot_manager
        self.last_saved = None

    def process(self, frame, detections):

        for detection in detections:

            if detection.confidence < config.CONFIDENCE_THRESHOLD:
                continue

            current = datetime.now().strftime("%Y%m%d_%H%M%S")

            if current == self.last_saved:
                continue

            image_path = self.snapshot_manager.save(frame)

            # Determine threat level
            threat = "LOW"

            if detection.class_name in [
                "Handgun",
                "heavy-weapon",
                "fire"
            ]:
                threat = "CRITICAL"

            elif detection.class_name == "smoke":
                threat = "HIGH"

            # Save detection
            self.database.add_detection(
                detection=detection,
                image_path=image_path,
                camera_name="Camera 1",
                detector_name="AI Detector",
                threat_level=threat
            )
            logger.info(

                f"EVENT SAVED | "

                f"Threat={threat} | "

                f"Object={detection.class_name} | "

                f"Confidence={detection.confidence:.2f} | "

                f"Camera=Camera 1"
                )

            self.last_saved = current

            self.last_saved = current