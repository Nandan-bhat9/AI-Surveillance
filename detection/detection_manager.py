"""
Detection Manager Module

Runs all registered AI detectors (Weapon, Fire, etc.) and aggregates detections.
"""

from detection.fire_detector import FireDetector
from detection.weapon_detector import WeaponDetector


class DetectionManager:

    def __init__(self):
        self.detectors = [WeaponDetector(), FireDetector()]

    def detect(self, frame):
        """Run all active detectors on frame and aggregate results."""
        detections = []
        for detector in self.detectors:
            detections.extend(detector.detect(frame))
        return detections

    def add_detector(self, detector):
        """Register a new detector into the pipeline."""
        self.detectors.append(detector)