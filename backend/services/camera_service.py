"""
Camera Service

Thin service layer wrapping CameraRegistry and DatabaseManager for use by
Flask route handlers.  Keeps route files clean and business logic testable.
"""

import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from camera.camera_manager import registry
from database.db import DatabaseManager


class CameraService:

    def __init__(self):
        self.db = DatabaseManager()

    # ------------------------------------------------------------------
    # Query
    # ------------------------------------------------------------------

    def list_cameras(self):
        """Return all cameras from DB, enriched with live runtime state."""
        cameras = self.db.get_all_cameras()

        # Fetch last violence detection per camera (last 5 min)
        try:
            violence_map = self.db.get_last_violence_per_camera(lookback_seconds=300)
        except Exception:
            violence_map = {}

        result = []
        for cam in cameras:
            stream = registry.get_stream(cam["id"])
            # Override status and fps with live values when stream is active
            if stream is not None:
                cam["status"] = "Online" if stream.is_online else "Offline"
                cam["fps"] = stream.fps_actual or cam["fps"]
                if stream.resolution != "Unknown":
                    cam["resolution"] = stream.resolution

            # Attach last violence detection (keyed by camera name)
            cam["last_violence"] = violence_map.get(cam["name"], None)

            result.append(cam)
        return result

    def get_camera(self, camera_id: int):
        return self.db.get_camera(camera_id)

    # ------------------------------------------------------------------
    # Mutations
    # ------------------------------------------------------------------

    def add_camera(self, name: str, source: str, cam_type: str = "Webcam",
                   fps: int = 30, resolution: str = "Unknown", location: str = "",
                   latitude: float | None = None, longitude: float | None = None) -> dict:
        """Insert camera into DB and start its stream."""
        camera_id = self.db.add_camera(
            name=name,
            source=source,
            cam_type=cam_type,
            fps=fps,
            resolution=resolution,
            location=location,
            latitude=latitude,
            longitude=longitude,
        )
        # Start stream only if a source is provided
        if source.strip():
            registry.add_stream(camera_id, source)
        return self.db.get_camera(camera_id)

    def update_camera(self, camera_id: int, **fields) -> dict | None:
        """Update camera fields and restart stream if source changed."""
        cam = self.db.get_camera(camera_id)
        if cam is None:
            return None

        source_changed = "source" in fields and fields["source"] != cam["source"]
        enabled_changed = "enabled" in fields

        self.db.update_camera(camera_id, **fields)

        # Determine new enabled state
        new_enabled = fields.get("enabled", cam["enabled"])
        new_source = fields.get("source", cam["source"])

        if not new_enabled:
            registry.stop_stream(camera_id)
        elif source_changed or (enabled_changed and new_enabled):
            registry.restart_stream(camera_id, new_source)

        return self.db.get_camera(camera_id)

    def delete_camera(self, camera_id: int) -> bool:
        """Stop stream and remove camera from DB."""
        registry.stop_stream(camera_id)
        return self.db.delete_camera(camera_id)

    def toggle_camera(self, camera_id: int) -> dict | None:
        """Flip enabled state and start/stop stream accordingly."""
        cam = self.db.get_camera(camera_id)
        if cam is None:
            return None
        new_enabled = not bool(cam["enabled"])
        return self.update_camera(camera_id, enabled=int(new_enabled))
