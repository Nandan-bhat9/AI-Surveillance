"""
SQLite Database Manager Module

Provides persistent storage for AI detection logs, events, camera registry,
and snapshot metadata.
"""

import sqlite3
from datetime import datetime

import config


class DatabaseManager:

    def __init__(self, db_path=None):
        self.db_path = db_path or config.DATABASE_NAME
        self.connection = sqlite3.connect(self.db_path, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self._lock = __import__("threading").Lock()
        self.create_table()

    def _cursor(self):
        """Return a fresh cursor for each query to avoid cross-thread cursor reuse."""
        return self.connection.cursor()

    # =========================================================================
    # SCHEMA CREATION
    # =========================================================================

    def create_table(self):
        """Initialize all tables if not already created."""
        with self._lock:
            cur = self._cursor()

            # Detections / events table (existing)
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS detections (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    camera_name TEXT,
                    detector_name TEXT,
                    threat_level TEXT,
                    class_name TEXT,
                    confidence REAL,
                    processing_time_ms REAL,
                    x1 INTEGER,
                    y1 INTEGER,
                    x2 INTEGER,
                    y2 INTEGER,
                    image_path TEXT
                )
                """
            )

            # Camera registry table (new)
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS cameras (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    source TEXT NOT NULL,
                    type TEXT DEFAULT 'Webcam',
                    status TEXT DEFAULT 'Offline',
                    enabled INTEGER DEFAULT 1,
                    fps INTEGER DEFAULT 30,
                    last_seen TEXT,
                    resolution TEXT DEFAULT 'Unknown'
                )
                """
            )

            self.connection.commit()

        # Auto-seed a default webcam on first launch
        self._seed_default_camera()

    def _seed_default_camera(self):
        """Insert a default webcam entry if no cameras exist yet."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT COUNT(*) FROM cameras")
            count = cur.fetchone()[0]
        if count == 0:
            self.add_camera(
                name="Default Camera",
                source=str(config.VIDEO_SOURCE),
                cam_type="Webcam",
                fps=30,
            )

    # =========================================================================
    # CAMERA CRUD
    # =========================================================================

    def add_camera(self, name, source, cam_type="Webcam", fps=30, resolution="Unknown"):
        """Insert a new camera and return its id."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                INSERT INTO cameras (name, source, type, status, enabled, fps, last_seen, resolution)
                VALUES (?, ?, ?, 'Offline', 1, ?, NULL, ?)
                """,
                (name, source, cam_type, fps, resolution),
            )
            self.connection.commit()
            return cur.lastrowid

    def get_all_cameras(self):
        """Return all camera records as a list of dicts."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM cameras ORDER BY id ASC")
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_camera(self, camera_id):
        """Return a single camera record or None."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM cameras WHERE id = ?", (camera_id,))
            row = cur.fetchone()
        return dict(row) if row else None

    def update_camera(self, camera_id, **fields):
        """Update allowed fields on a camera record."""
        allowed = {"name", "source", "type", "fps", "resolution", "enabled"}
        updates = {k: v for k, v in fields.items() if k in allowed}
        if not updates:
            return False
        set_clause = ", ".join(f"{k} = ?" for k in updates)
        values = list(updates.values()) + [camera_id]
        with self._lock:
            cur = self._cursor()
            cur.execute(
                f"UPDATE cameras SET {set_clause} WHERE id = ?", values
            )
            self.connection.commit()
        return cur.rowcount > 0

    def set_camera_status(self, camera_id, status, last_seen=None, resolution=None):
        """Update runtime status fields (called by the health-check thread)."""
        ts = last_seen or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            if resolution:
                cur.execute(
                    "UPDATE cameras SET status = ?, last_seen = ?, resolution = ? WHERE id = ?",
                    (status, ts, resolution, camera_id),
                )
            else:
                cur.execute(
                    "UPDATE cameras SET status = ?, last_seen = ? WHERE id = ?",
                    (status, ts, camera_id),
                )
            self.connection.commit()

    def delete_camera(self, camera_id):
        """Remove a camera record. Returns True if a row was deleted."""
        with self._lock:
            cur = self._cursor()
            cur.execute("DELETE FROM cameras WHERE id = ?", (camera_id,))
            deleted = cur.rowcount > 0
            self.connection.commit()
        return deleted

    # =========================================================================
    # DETECTIONS / EVENTS
    # =========================================================================

    def add_detection(
        self,
        detection,
        image_path,
        camera_name="Camera 1",
        detector_name="Weapon Detector",
        threat_level="LOW",
    ):
        """Insert a detection event into the database."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                INSERT INTO detections (
                    timestamp, camera_name, detector_name, threat_level,
                    class_name, confidence, processing_time_ms,
                    x1, y1, x2, y2, image_path
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    camera_name,
                    detector_name,
                    threat_level,
                    detection.class_name,
                    detection.confidence,
                    detection.inference_time,
                    detection.x1,
                    detection.y1,
                    detection.x2,
                    detection.y2,
                    image_path,
                ),
            )
            self.connection.commit()

    def get_all_events(self):
        """Retrieve all detection events ordered by latest."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM detections ORDER BY id DESC")
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_latest_events(self, limit=20):
        """Retrieve the N most recent events."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "SELECT * FROM detections ORDER BY id DESC LIMIT ?", (limit,)
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_latest_detection(self):
        """Retrieve the single most recent detection."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM detections ORDER BY id DESC LIMIT 1")
            row = cur.fetchone()
        return dict(row) if row else None

    def get_snapshots(self, limit=20):
        """Retrieve the N most recent snapshot metadata records."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                SELECT id, timestamp, class_name, confidence, image_path
                FROM detections
                ORDER BY id DESC
                LIMIT ?
                """,
                (limit,),
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def close(self):
        """Close SQLite database connection."""
        self.connection.close()