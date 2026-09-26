"""
Helper script to register or update the 5 RTSP CCTV simulator cameras
into KAVACH's SQLite database (events.db).

Usage:
    python add_simulator_cameras.py <SIMULATOR_IP>
    python add_simulator_cameras.py 172.17.6.102
"""

import sys
import os
import sqlite3

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(ROOT_DIR, "events.db")

CAMERAS_DATA = [
    {
        "stream_path": "camera1",
        "name": "Entrance Camera (Sim)",
        "location": "Main Entrance & Lobby",
        "fps": 30,
    },
    {
        "stream_path": "camera2",
        "name": "Parking Camera (Sim)",
        "location": "Perimeter Parking Area",
        "fps": 30,
    },
    {
        "stream_path": "camera3",
        "name": "Building Camera (Sim)",
        "location": "East Wing Corridor",
        "fps": 30,
    },
    {
        "stream_path": "camera4",
        "name": "Hall Camera (Sim)",
        "location": "Central Assembly Hall",
        "fps": 30,
    },
    {
        "stream_path": "camera5",
        "name": "Gate Camera (Sim)",
        "location": "North Security Gate",
        "fps": 30,
    },
]


def register_simulator_cameras(host: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    print(f"Connecting to KAVACH database: {DB_PATH}")
    print(f"Configuring 5 simulated CCTV feeds pointing to: {host}:8554\n")

    for cam in CAMERAS_DATA:
        url = f"rtsp://{host}:8554/{cam['stream_path']}"
        name = cam["name"]
        location = cam["location"]
        fps = cam["fps"]

        # Check if already present by name or stream path
        cur.execute(
            "SELECT id, name, source FROM cameras WHERE name = ? OR source LIKE ?",
            (name, f"%/{cam['stream_path']}"),
        )
        existing = cur.fetchone()

        if existing:
            cam_id, old_name, old_source = existing
            cur.execute(
                """
                UPDATE cameras
                SET source = ?, type = 'RTSP Stream', enabled = 1, fps = ?, location = ?, status = 'Online'
                WHERE id = ?
                """,
                (url, fps, location, cam_id),
            )
            print(f"[UPDATED] Camera ID {cam_id}: {name} -> {url}")
        else:
            cur.execute(
                """
                INSERT INTO cameras (name, source, type, status, enabled, fps, resolution, location)
                VALUES (?, ?, 'RTSP Stream', 'Online', 1, ?, 'Unknown', ?)
                """,
                (name, url, fps, location),
            )
            print(f"[ADDED] Camera ID {cur.lastrowid}: {name} -> {url}")

    conn.commit()
    conn.close()
    print("\nAll 5 simulator cameras successfully registered in KAVACH!")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        host = "172.17.6.102"
    else:
        host = sys.argv[1].strip()

    register_simulator_cameras(host)
