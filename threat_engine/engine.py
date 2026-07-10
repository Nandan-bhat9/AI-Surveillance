"""
Threat Assessment Engine

Converts raw detections into security threats.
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
                level="CRITICAL",
                score=100,
                reason="Handgun detected"
            ),

            "heavy-weapon": Threat(
                level="CRITICAL",
                score=100,
                reason="Heavy weapon detected"
    ),

    "fire": Threat(
        level="CRITICAL",
        score=100,
        reason="Fire detected"
    ),

    "smoke": Threat(
        level="HIGH",
        score=80,
        reason="Smoke detected"
    )

}

    def evaluate(self, detections):

        if not detections:
            return None

        highest = None

        for detection in detections:

            threat = self.rules.get(
                detection.class_name
            )

            if threat is None:
                continue

            if highest is None:
                highest = threat

            elif threat.score > highest.score:
                highest = threat

        return highest