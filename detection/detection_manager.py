"""
Detection Manager

Runs every detector and combines the results.
"""

from detection.weapon_detector import WeaponDetector


class DetectionManager:

    def __init__(self):

        self.detectors = []

        # Register detectors here
        self.detectors.append(
            WeaponDetector()
        )

    def detect(self, frame):

        detections = []

        for detector in self.detectors:

            result = detector.detect(frame)

            detections.extend(result)

        return detections

    def add_detector(self, detector):

        self.detectors.append(detector)