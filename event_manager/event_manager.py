"""
Event Manager

Responsible for handling all events generated
by the AI detection pipeline.
"""

from datetime import datetime

import config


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

            self.database.add_detection(
                detection,
                image_path
            )

            self.last_saved = current