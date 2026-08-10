"""
Fire & Smoke Detector Module
"""

import os
from detection.base_detector import BaseDetector


class FireDetector(BaseDetector):

    def __init__(self):
        model_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "models",
            "fire.pt"
        )
        super().__init__(model_path, name="Fire Detector")