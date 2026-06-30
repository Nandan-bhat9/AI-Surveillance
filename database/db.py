"""
SQLite Database Manager
"""

import sqlite3
from datetime import datetime
import os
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

            class_name TEXT,

            confidence REAL,

            x1 INTEGER,
            y1 INTEGER,
            x2 INTEGER,
            y2 INTEGER,

            image_path TEXT
        )
        """)

        self.connection.commit()

    def add_detection(self, detection, image_path):

        self.cursor.execute("""

        INSERT INTO detections(

            timestamp,

            class_name,

            confidence,

            x1,
            y1,
            x2,
            y2,

            image_path

        )

        VALUES(?,?,?,?,?,?,?,?)

        """, (

            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

            detection.class_name,

            detection.confidence,

            detection.x1,
            detection.y1,
            detection.x2,
            detection.y2,

            image_path

        ))

        self.connection.commit()

    def close(self):

        self.connection.close()