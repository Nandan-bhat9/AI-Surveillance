"""
Notification Service — Phase 6

Thin service layer wrapping DatabaseManager notification methods,
with convenience helpers for creating typed notifications.
"""

import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from database.db import DatabaseManager


NOTIF_TYPES = {"detection", "camera_offline", "snapshot", "backend", "settings", "info", "warning"}


class NotificationService:

    def __init__(self):
        self.db = DatabaseManager()

    def get_notifications(self, limit=50):
        """Return list of recent notifications."""
        return self.db.get_notifications(limit=limit)

    def get_unread_count(self):
        """Return unread notification count (for badge)."""
        return self.db.get_unread_count()

    def create(self, title, message="", notif_type="info"):
        """Create a notification with the given type."""
        if notif_type not in NOTIF_TYPES:
            notif_type = "info"
        return self.db.add_notification(title=title, message=message, notif_type=notif_type)

    # Typed convenience creators
    def notify_detection(self, class_name, camera, confidence):
        return self.create(
            title=f"{class_name} Detected",
            message=f"{class_name} detected on {camera} with {confidence:.0%} confidence.",
            notif_type="detection",
        )

    def notify_camera_offline(self, camera_name):
        return self.create(
            title=f"Camera Offline: {camera_name}",
            message=f"{camera_name} has gone offline.",
            notif_type="camera_offline",
        )

    def notify_snapshot_saved(self, path):
        return self.create(
            title="Snapshot Saved",
            message=f"Snapshot saved to {path}",
            notif_type="snapshot",
        )

    def notify_backend_restart(self):
        return self.create(
            title="Backend Restarted",
            message="The AI surveillance backend was restarted.",
            notif_type="backend",
        )

    def notify_settings_changed(self, changed_keys):
        keys_str = ", ".join(changed_keys) if changed_keys else "unknown"
        return self.create(
            title="Settings Updated",
            message=f"Settings changed: {keys_str}",
            notif_type="settings",
        )

    def mark_read(self, notif_id):
        return self.db.mark_notification_read(notif_id)

    def mark_all_read(self):
        return self.db.mark_all_notifications_read()
