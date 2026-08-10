"""
Weapon Detector Module
"""

import config
from detection.base_detector import BaseDetector


class WeaponDetector(BaseDetector):

    def __init__(self):
        super().__init__(config.MODEL_PATH, name="Weapon Detector")