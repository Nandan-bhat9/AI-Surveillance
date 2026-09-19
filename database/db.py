"""
SQLite Database Manager Module

Provides persistent storage for AI detection logs, events, camera registry,
snapshot metadata, notifications, and persistent application settings.

Phase 6: Added event lifecycle (status/notes/acknowledge/close), snapshot
         management (soft-delete, file_size, resolution), notifications table,
         filtered/paginated queries, storage info, and auto-cleanup.
"""

import os
import sqlite3
from datetime import datetime, timedelta

import config

# ---------------------------------------------------------------------------
# Default settings — seeded once on first launch via INSERT OR IGNORE
# ---------------------------------------------------------------------------
DEFAULT_SETTINGS = {
    "confidence_threshold":  str(0.60),
    "snapshot_enabled":      "true",
    "auto_refresh_interval": "5",
    "compute_mode":          "auto",
    "logging_level":         "INFO",
    "camera_reconnect_delay":"5",
    "theme":                 "dark",
    "notifications_enabled": "true",
    "max_snapshot_storage":  "500",
    "facility_name":         "AI Surveillance Platform",
    "data_retention_days":   "90",
    # Phase 6 additions
    "snapshot_cleanup_enabled": "false",
    "snapshot_cleanup_days":    "90",
}


class DatabaseManager:

    def __init__(self, db_path=None):
        self.db_path = db_path or config.DATABASE_NAME
        self.connection = sqlite3.connect(self.db_path, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self._lock = __import__("threading").Lock()
        self.create_table()
        self._migrate()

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

            # Detections / events table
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
                    image_path TEXT,
                    -- Phase 6 additions
                    status TEXT DEFAULT 'new',
                    notes TEXT DEFAULT '',
                    reviewed_by TEXT DEFAULT '',
                    reviewed_at TEXT DEFAULT '',
                    deleted INTEGER DEFAULT 0,
                    file_size INTEGER DEFAULT 0,
                    snap_resolution TEXT DEFAULT ''
                )
                """
            )

            # Camera registry table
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
                    resolution TEXT DEFAULT 'Unknown',
                    location TEXT DEFAULT '',
                    latitude REAL DEFAULT NULL,
                    longitude REAL DEFAULT NULL
                )
                """
            )

            # Persistent settings table
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL,
                    updated_at TEXT
                )
                """
            )

            # Notifications table (Phase 6)
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS notifications (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    message TEXT DEFAULT '',
                    type TEXT DEFAULT 'info',
                    timestamp TEXT NOT NULL,
                    read INTEGER DEFAULT 0
                )
                """
            )

            self.connection.commit()

        # Auto-seed defaults on first launch
        self._seed_default_camera()
        self._seed_default_settings()

    def _migrate(self):
        """Add Phase 6 and later columns to existing databases."""
        phase6_columns = [
            ("detections", "status",         "TEXT DEFAULT 'new'"),
            ("detections", "notes",          "TEXT DEFAULT ''"),
            ("detections", "reviewed_by",    "TEXT DEFAULT ''"),
            ("detections", "reviewed_at",    "TEXT DEFAULT ''"),
            ("detections", "deleted",        "INTEGER DEFAULT 0"),
            ("detections", "file_size",      "INTEGER DEFAULT 0"),
            ("detections", "snap_resolution","TEXT DEFAULT ''"),
            # Camera location — added later
            ("cameras",    "location",       "TEXT DEFAULT ''"),
            # Camera GPS coordinates — added for Google Maps integration
            ("cameras",    "latitude",       "REAL DEFAULT NULL"),
            ("cameras",    "longitude",      "REAL DEFAULT NULL"),
        ]
        with self._lock:
            cur = self._cursor()
            # Migrate detections table
            cur.execute("PRAGMA table_info(detections)")
            existing_det = {row["name"] for row in cur.fetchall()}
            # Migrate cameras table
            cur.execute("PRAGMA table_info(cameras)")
            existing_cam = {row["name"] for row in cur.fetchall()}
            for table, col, coldef in phase6_columns:
                existing = existing_det if table == "detections" else existing_cam
                if col not in existing:
                    cur.execute(f"ALTER TABLE {table} ADD COLUMN {col} {coldef}")
            self.connection.commit()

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

    def _seed_default_settings(self):
        """Insert default settings rows — skips keys that already exist."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            for key, value in DEFAULT_SETTINGS.items():
                cur.execute(
                    "INSERT OR IGNORE INTO settings (key, value, updated_at) VALUES (?, ?, ?)",
                    (key, value, ts),
                )
            self.connection.commit()

    # =========================================================================
    # CAMERA CRUD
    # =========================================================================

    def add_camera(self, name, source, cam_type="Webcam", fps=30, resolution="Unknown", location="", latitude=None, longitude=None):
        """Insert a new camera and return its id."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                INSERT INTO cameras (name, source, type, status, enabled, fps, last_seen, resolution, location, latitude, longitude)
                VALUES (?, ?, ?, 'Offline', 1, ?, NULL, ?, ?, ?, ?)
                """,
                (name, source, cam_type, fps, resolution, location, latitude, longitude),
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
        allowed = {"name", "source", "type", "fps", "resolution", "enabled", "location", "latitude", "longitude"}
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

    def get_last_violence_per_camera(self, lookback_seconds: int = 300) -> dict:
        """
        Return the most recent violence detection confidence for each camera
        within the last *lookback_seconds* seconds (default 5 minutes).

        Returns a dict: {camera_name: {"confidence": float, "timestamp": str}}
        Used to show a live violence confidence badge on the camera card.
        """
        cutoff = (datetime.now() - timedelta(seconds=lookback_seconds)).strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                SELECT camera_name, confidence, timestamp
                FROM detections
                WHERE class_name = 'violence'
                  AND deleted = 0
                  AND timestamp >= ?
                ORDER BY timestamp DESC
                """,
                (cutoff,),
            )
            rows = cur.fetchall()

        # Keep only the most recent row per camera
        result: dict = {}
        for row in rows:
            cam = row["camera_name"]
            if cam not in result:
                result[cam] = {
                    "confidence": round(row["confidence"] * 100),
                    "timestamp": row["timestamp"],
                }
        return result

    # =========================================================================
    # SETTINGS CRUD
    # =========================================================================

    def get_all_settings(self):
        """Return all settings as a plain {key: value} dict."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT key, value FROM settings ORDER BY key ASC")
            rows = cur.fetchall()
        return {row["key"]: row["value"] for row in rows}

    def get_setting(self, key):
        """Return the value of a single setting, or None if missing."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT value FROM settings WHERE key = ?", (key,))
            row = cur.fetchone()
        return row["value"] if row else None

    def set_setting(self, key, value):
        """Upsert a setting. Returns True on success, False if key unknown."""
        if key not in DEFAULT_SETTINGS:
            return False
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                INSERT INTO settings (key, value, updated_at)
                VALUES (?, ?, ?)
                ON CONFLICT(key) DO UPDATE SET value = excluded.value,
                                               updated_at = excluded.updated_at
                """,
                (key, str(value), ts),
            )
            self.connection.commit()
        return True

    def reset_settings(self):
        """Delete all settings rows and re-seed defaults."""
        with self._lock:
            cur = self._cursor()
            cur.execute("DELETE FROM settings")
            self.connection.commit()
        self._seed_default_settings()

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
        # Measure file size if path exists
        file_size = 0
        if image_path and os.path.isfile(image_path):
            file_size = os.path.getsize(image_path)

        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                INSERT INTO detections (
                    timestamp, camera_name, detector_name, threat_level,
                    class_name, confidence, processing_time_ms,
                    x1, y1, x2, y2, image_path,
                    status, notes, file_size
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'new', '', ?)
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
                    file_size,
                ),
            )
            self.connection.commit()

    def get_all_events(self):
        """Retrieve all detection events ordered by latest (excludes soft-deleted)."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM detections WHERE deleted = 0 ORDER BY id DESC")
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_event(self, event_id):
        """Retrieve a single event by id."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM detections WHERE id = ? AND deleted = 0", (event_id,))
            row = cur.fetchone()
        return dict(row) if row else None

    def get_latest_events(self, limit=20):
        """Retrieve the N most recent events (excludes soft-deleted)."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "SELECT * FROM detections WHERE deleted = 0 ORDER BY id DESC LIMIT ?", (limit,)
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_events_filtered(
        self,
        camera=None,
        threat=None,
        confidence_min=None,
        confidence_max=None,
        date_from=None,
        date_to=None,
        status=None,
        class_name=None,
        sort="newest",
        page=1,
        per_page=25,
    ):
        """Filtered, sorted, paginated event query. Returns (rows, total_count)."""
        conditions = ["deleted = 0"]
        params = []

        if camera:
            conditions.append("camera_name LIKE ?")
            params.append(f"%{camera}%")
        if threat:
            conditions.append("threat_level = ?")
            params.append(threat.upper())
        if class_name:
            conditions.append("class_name LIKE ?")
            params.append(f"%{class_name}%")
        if confidence_min is not None:
            conditions.append("confidence >= ?")
            params.append(float(confidence_min) / 100)
        if confidence_max is not None:
            conditions.append("confidence <= ?")
            params.append(float(confidence_max) / 100)
        if date_from:
            conditions.append("timestamp >= ?")
            params.append(date_from)
        if date_to:
            conditions.append("timestamp <= ?")
            params.append(date_to + " 23:59:59")
        if status:
            conditions.append("status = ?")
            params.append(status.lower())

        where = " AND ".join(conditions)
        sort_map = {
            "newest":    "id DESC",
            "oldest":    "id ASC",
            "conf_high": "confidence DESC",
            "conf_low":  "confidence ASC",
            "threat":    "threat_level DESC",
        }
        order = sort_map.get(sort, "id DESC")
        offset = (page - 1) * per_page

        with self._lock:
            cur = self._cursor()
            cur.execute(f"SELECT COUNT(*) FROM detections WHERE {where}", params)
            total = cur.fetchone()[0]
            cur.execute(
                f"SELECT * FROM detections WHERE {where} ORDER BY {order} LIMIT ? OFFSET ?",
                params + [per_page, offset],
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows], total

    def acknowledge_event(self, event_id, reviewed_by="operator"):
        """Set event status to acknowledged."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "UPDATE detections SET status = 'acknowledged', reviewed_by = ?, reviewed_at = ? WHERE id = ?",
                (reviewed_by, ts, event_id),
            )
            self.connection.commit()
        return cur.rowcount > 0

    def close_event(self, event_id, reviewed_by="operator"):
        """Set event status to closed."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "UPDATE detections SET status = 'closed', reviewed_by = ?, reviewed_at = ? WHERE id = ?",
                (reviewed_by, ts, event_id),
            )
            self.connection.commit()
        return cur.rowcount > 0

    def delete_event(self, event_id):
        """Soft-delete a single event."""
        with self._lock:
            cur = self._cursor()
            cur.execute("UPDATE detections SET deleted = 1 WHERE id = ?", (event_id,))
            self.connection.commit()
        return cur.rowcount > 0

    def bulk_delete_events(self, event_ids):
        """Soft-delete multiple events. event_ids: list of int."""
        if not event_ids:
            return 0
        placeholders = ",".join("?" * len(event_ids))
        with self._lock:
            cur = self._cursor()
            cur.execute(
                f"UPDATE detections SET deleted = 1 WHERE id IN ({placeholders})",
                event_ids,
            )
            self.connection.commit()
        return cur.rowcount

    def update_event_notes(self, event_id, notes):
        """Save operator notes for an event."""
        with self._lock:
            cur = self._cursor()
            cur.execute("UPDATE detections SET notes = ? WHERE id = ?", (notes, event_id))
            self.connection.commit()
        return cur.rowcount > 0

    # =========================================================================
    # SNAPSHOTS
    # =========================================================================

    def get_latest_detection(self):
        """Retrieve the single most recent detection."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT * FROM detections WHERE deleted = 0 ORDER BY id DESC LIMIT 1")
            row = cur.fetchone()
        return dict(row) if row else None

    def get_snapshots(self, limit=20):
        """Retrieve the N most recent snapshot metadata records."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                SELECT id, timestamp, class_name, confidence, image_path,
                       threat_level, camera_name, file_size, snap_resolution
                FROM detections
                WHERE deleted = 0 AND image_path IS NOT NULL AND image_path != ''
                ORDER BY id DESC
                LIMIT ?
                """,
                (limit,),
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_snapshots_filtered(
        self,
        camera=None,
        threat=None,
        filename=None,
        date_from=None,
        date_to=None,
        page=1,
        per_page=24,
    ):
        """Filtered, paginated snapshot query. Returns (rows, total_count)."""
        conditions = ["deleted = 0", "image_path IS NOT NULL", "image_path != ''"]
        params = []

        if camera:
            conditions.append("camera_name LIKE ?")
            params.append(f"%{camera}%")
        if threat:
            conditions.append("threat_level = ?")
            params.append(threat.upper())
        if filename:
            conditions.append("image_path LIKE ?")
            params.append(f"%{filename}%")
        if date_from:
            conditions.append("timestamp >= ?")
            params.append(date_from)
        if date_to:
            conditions.append("timestamp <= ?")
            params.append(date_to + " 23:59:59")

        where = " AND ".join(conditions)
        offset = (page - 1) * per_page

        with self._lock:
            cur = self._cursor()
            cur.execute(f"SELECT COUNT(*) FROM detections WHERE {where}", params)
            total = cur.fetchone()[0]
            cur.execute(
                f"""
                SELECT id, timestamp, class_name, confidence, image_path,
                       threat_level, camera_name, file_size, snap_resolution
                FROM detections
                WHERE {where}
                ORDER BY id DESC
                LIMIT ? OFFSET ?
                """,
                params + [per_page, offset],
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows], total

    def delete_snapshot(self, snapshot_id):
        """Soft-delete a snapshot record."""
        with self._lock:
            cur = self._cursor()
            cur.execute("UPDATE detections SET deleted = 1 WHERE id = ?", (snapshot_id,))
            self.connection.commit()
        return cur.rowcount > 0

    def bulk_delete_snapshots(self, snapshot_ids):
        """Soft-delete multiple snapshots."""
        if not snapshot_ids:
            return 0
        placeholders = ",".join("?" * len(snapshot_ids))
        with self._lock:
            cur = self._cursor()
            cur.execute(
                f"UPDATE detections SET deleted = 1 WHERE id IN ({placeholders})",
                snapshot_ids,
            )
            self.connection.commit()
        return cur.rowcount

    def get_storage_info(self):
        """Return snapshot count and total file size in bytes."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                SELECT COUNT(*) as count, COALESCE(SUM(file_size), 0) as total_bytes
                FROM detections
                WHERE deleted = 0 AND image_path IS NOT NULL AND image_path != ''
                """
            )
            row = cur.fetchone()
        return {
            "snapshot_count": row["count"],
            "total_bytes": row["total_bytes"],
        }

    def cleanup_old_snapshots(self, days=90):
        """Soft-delete snapshots older than `days` days."""
        cutoff = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "UPDATE detections SET deleted = 1 WHERE timestamp < ? AND image_path IS NOT NULL",
                (cutoff,),
            )
            self.connection.commit()
        return cur.rowcount

    def get_detections_today_count(self):
        """Count detections recorded today."""
        today = datetime.now().strftime("%Y-%m-%d")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "SELECT COUNT(*) FROM detections WHERE timestamp LIKE ? AND deleted = 0",
                (f"{today}%",),
            )
            row = cur.fetchone()
        return row[0]

    # =========================================================================
    # NOTIFICATIONS
    # =========================================================================

    def add_notification(self, title, message="", notif_type="info"):
        """Insert a new notification."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "INSERT INTO notifications (title, message, type, timestamp, read) VALUES (?, ?, ?, ?, 0)",
                (title, message, notif_type, ts),
            )
            self.connection.commit()
            return cur.lastrowid

    def get_notifications(self, limit=50):
        """Return most recent notifications."""
        with self._lock:
            cur = self._cursor()
            cur.execute(
                "SELECT * FROM notifications ORDER BY id DESC LIMIT ?", (limit,)
            )
            rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_unread_count(self):
        """Return the count of unread notifications."""
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT COUNT(*) FROM notifications WHERE read = 0")
            row = cur.fetchone()
        return row[0]

    def mark_notification_read(self, notif_id):
        """Mark a single notification as read."""
        with self._lock:
            cur = self._cursor()
            cur.execute("UPDATE notifications SET read = 1 WHERE id = ?", (notif_id,))
            self.connection.commit()
        return cur.rowcount > 0

    def mark_all_notifications_read(self):
        """Mark all notifications as read."""
        with self._lock:
            cur = self._cursor()
            cur.execute("UPDATE notifications SET read = 1 WHERE read = 0")
            self.connection.commit()
        return cur.rowcount

    def global_search(self, query, limit=20):
        """Search across events and cameras by query string."""
        q = f"%{query}%"
        results = {"events": [], "cameras": []}
        with self._lock:
            cur = self._cursor()
            cur.execute(
                """
                SELECT id, timestamp, class_name, camera_name, threat_level, confidence
                FROM detections
                WHERE deleted = 0 AND (class_name LIKE ? OR camera_name LIKE ? OR threat_level LIKE ?)
                ORDER BY id DESC LIMIT ?
                """,
                (q, q, q, limit),
            )
            results["events"] = [dict(r) for r in cur.fetchall()]

            cur.execute(
                "SELECT id, name, source, type, status FROM cameras WHERE name LIKE ? OR source LIKE ?",
                (q, q),
            )
            results["cameras"] = [dict(r) for r in cur.fetchall()]

        return results

    def factory_reset(self, snapshot_folder: str | None = None) -> dict:
        """
        Wipe all detections, snapshots (DB rows + files on disk), and
        notifications, then re-seed the default camera and settings.

        Returns a summary dict with counts of what was deleted.
        """
        import shutil

        summary = {"events_deleted": 0, "snapshots_deleted": 0, "files_deleted": 0, "notifications_deleted": 0}

        # 1. Collect snapshot file paths before wiping
        file_paths = []
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT image_path FROM detections WHERE image_path IS NOT NULL AND image_path != ''")
            file_paths = [row[0] for row in cur.fetchall()]

        # 2. Wipe event/snapshot/notification rows
        with self._lock:
            cur = self._cursor()
            cur.execute("SELECT COUNT(*) FROM detections"); summary["events_deleted"] = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM detections WHERE image_path IS NOT NULL AND image_path != ''"); summary["snapshots_deleted"] = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM notifications"); summary["notifications_deleted"] = cur.fetchone()[0]

            cur.execute("DELETE FROM detections")
            cur.execute("DELETE FROM notifications")
            self.connection.commit()

        # 3. Delete snapshot image files from disk
        deleted_files = 0
        for fp in file_paths:
            if fp and os.path.isfile(fp):
                try:
                    os.remove(fp)
                    deleted_files += 1
                except OSError:
                    pass

        # Also wipe the entire snapshot folder if provided (catches orphaned files)
        if snapshot_folder and os.path.isdir(snapshot_folder):
            for fname in os.listdir(snapshot_folder):
                fpath = os.path.join(snapshot_folder, fname)
                if os.path.isfile(fpath):
                    try:
                        os.remove(fpath)
                        deleted_files += 1
                    except OSError:
                        pass

        summary["files_deleted"] = deleted_files
        return summary

    def close(self):
        """Close SQLite database connection."""
        self.connection.close()