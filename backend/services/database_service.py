"""
Database Service Layer for Flask API

Delegates queries to DatabaseManager to ensure unified database access logic.
"""

import os
import sys

# Ensure project root is available on sys.path
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from database.db import DatabaseManager


class DatabaseService:

    def __init__(self):
        self.db = DatabaseManager()

    def get_all_events(self):
        return self.db.get_all_events()

    def get_latest_events(self, limit=20):
        return self.db.get_latest_events(limit=limit)

    def get_latest_detection(self):
        return self.db.get_latest_detection()

    def get_snapshots(self, limit=20):
        return self.db.get_snapshots(limit=limit)

    # Camera passthrough
    def get_all_cameras(self):
        return self.db.get_all_cameras()

    def get_camera(self, camera_id):
        return self.db.get_camera(camera_id)
