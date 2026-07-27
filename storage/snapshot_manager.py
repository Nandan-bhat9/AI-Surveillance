"""
Snapshot Manager Module

Saves threat detection snapshot images to storage folder.
"""

from datetime import datetime
import os
import cv2

import config


class SnapshotManager:

    def __init__(self):
        self.folder = config.SNAPSHOT_FOLDER

    def save(self, frame):
        """Save frame to disk as timestamped JPG image and return absolute or relative path."""
        filename = datetime.now().strftime("%Y%m%d_%H%M%S.jpg")
        path = os.path.join(self.folder, filename)
        cv2.imwrite(path, frame)
        return path