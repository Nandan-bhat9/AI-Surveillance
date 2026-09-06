"""
Threat Assessment Engine Module

Converts raw detections into classified security threats and assigns risk scores.
"""

from dataclasses import dataclass


@dataclass
class Threat:
    level: str
    score: int
    reason: str


class ThreatEngine:

    def __init__(self):
        self.rules = {
            "Handgun": Threat(
                level="CRITICAL", score=100, reason="Handgun detected"
            ),
            "heavy-weapon": Threat(
                level="CRITICAL", score=100, reason="Heavy weapon detected"
            ),
            "fire": Threat(
                level="CRITICAL", score=100, reason="Fire detected"
            ),
            # New Subh775 Firearm model uses unified 'Gun' class
            "Gun": Threat(
                level="CRITICAL", score=100, reason="Firearm detected"
            ),
            "smoke": Threat(
                level="LOW", score=30, reason="Smoke detected"
            ),
            # Violence / fight detection (X3D-M temporal classifier — Stage 2)
            "violence": Threat(
                level="HIGH", score=85, reason="Violence/fight detected"
            ),
        }

    def evaluate(self, detections):
        """Evaluate a list of detections and return the highest severity Threat."""
        if not detections:
            return None

        highest = None
        for detection in detections:
            threat = self._get_threat_for_class(detection.class_name)
            if threat is None:
                continue

            if highest is None or threat.score > highest.score:
                highest = threat

        return highest

    def _get_threat_for_class(self, class_name):
        """Retrieve exact threat rule or infer severity based on class name heuristics."""
        if class_name in self.rules:
            return self.rules[class_name]

        # Dynamic fallback rules for classes from newly added custom models
        name_lower = class_name.lower()

        # Critical threat patterns
        critical_kw = ["gun", "weapon", "rifle", "pistol", "fire", "knife", "blade", "bomb", "explosive", "sword"]
        if any(kw in name_lower for kw in critical_kw):
            return Threat(level="CRITICAL", score=100, reason=f"{class_name} detected")

        # High threat patterns
        high_kw = ["fight", "intrusion", "accident", "hazard", "threat", "violence"]
        if any(kw in name_lower for kw in high_kw):
            return Threat(level="HIGH", score=80, reason=f"{class_name} detected")

        # Medium / default fallback for any other custom detected class
        return Threat(level="MEDIUM", score=50, reason=f"{class_name} detected")