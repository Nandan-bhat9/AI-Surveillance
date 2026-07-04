"""
Snapshot Manager
Handles saving detection snapshots.
"""

import os
import cv2
from datetime import datetime

import config


class SnapshotManager:

    def __init__(self):

        self.folder = config.SNAPSHOT_FOLDER

    def save(self, frame):

        filename = datetime.now().strftime("%Y%m%d_%H%M%S.jpg")

        path = os.path.join(
            self.folder,
            filename
        )

        cv2.imwrite(path, frame)

        return path