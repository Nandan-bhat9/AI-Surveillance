import sqlite3
import os

BASE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        ".."
    )
)

DATABASE_PATH = os.path.join(BASE_DIR, "events.db")


class DatabaseService:

    def __init__(self):
        self.db = DATABASE_PATH

    def get_connection(self):

        return sqlite3.connect(self.db)

    def get_all_events(self):

        conn = self.get_connection()

        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM detections
            ORDER BY id DESC
        """)

        rows = cursor.fetchall()

        conn.close()

        return [dict(row) for row in rows]

    def get_latest_events(self, limit=20):

        conn = self.get_connection()

        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""

            SELECT *

            FROM detections

            ORDER BY id DESC

            LIMIT ?

        """, (limit,))

        rows = cursor.fetchall()

        conn.close()

        return [dict(row) for row in rows]