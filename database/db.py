"""
SQLite Database Manager
"""

import sqlite3
from datetime import datetime
import config


class DatabaseManager:

    def __init__(self):

        self.db_path = config.DATABASE_NAME

        self.connection = sqlite3.connect(
            self.db_path,
            check_same_thread=False
        )

        self.cursor = self.connection.cursor()

        self.create_table()

    def create_table(self):

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS detections(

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
            image_path TEXT)""")

        self.connection.commit()

    def add_detection(self,

    detection,

    image_path,

    camera_name="Camera 1",

    detector_name="Weapon Detector",

    threat_level="LOW"

):

        self.cursor.execute("""

INSERT INTO detections(

    timestamp,

    camera_name,

    detector_name,

    threat_level,

    class_name,

    confidence,

    processing_time_ms,

    x1,
    y1,
    x2,
    y2,

    image_path

)

VALUES(?,?,?,?,?,?,?,?,?,?,?,?)

""", (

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

    image_path

))
        self.connection.commit()

    def get_latest_detection(self):

        self.cursor.execute("""
            SELECT *
            FROM detections
            ORDER BY id DESC
            LIMIT 1
        """)

        row = self.cursor.fetchone()

        if row is None:
            return None

        columns = [column[0] for column in self.cursor.description]

        return dict(zip(columns, row))

    def get_snapshots(self, limit=20):

        self.cursor.execute("""
            SELECT
                id,
                timestamp,
                class_name,
                confidence,
                image_path
            FROM detections
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))

        rows = self.cursor.fetchall()

        columns = [column[0] for column in self.cursor.description]

        return [
            dict(zip(columns, row))
            for row in rows
        ]

    def close(self):

        self.connection.close()