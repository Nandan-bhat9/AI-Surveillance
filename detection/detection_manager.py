"""
Detection Manager

Runs every detector and combines the results.
"""

from detection.weapon_detector import WeaponDetector
from detection.fire_detector import FireDetector


class DetectionManager:

    def __init__(self):

        self.detectors = [

            WeaponDetector(),

            FireDetector()

        ]

    def detect(self, frame):

        detections = []

        for detector in self.detectors:

            detections.extend(
                detector.detect(frame)
            )

        return detections

    def add_detector(self, detector):

        self.detectors.append(detector)