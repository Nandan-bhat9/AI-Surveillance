import cv2
import threading
import time
import sys
import os
from flask import Blueprint, jsonify, Response, send_from_directory

# Add project root to Python path for config access
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import config
from services.database_service import DatabaseService
from services.system_service import SystemService

api = Blueprint(
    "api",
    __name__,
    url_prefix="/api"
)

database = DatabaseService()
system = SystemService()


# =====================================================
# SYSTEM STATUS
# =====================================================

@api.route("/status")
def status():

    return jsonify(
        system.get_status()
    )


# =====================================================
# EVENTS
# =====================================================

@api.route("/events")
def events():

    return jsonify(
        database.get_latest_events()
    )


# =====================================================
# STATISTICS
# =====================================================

@api.route("/statistics")
def statistics():

    events = database.get_all_events()

    stats = {
        "total_events": len(events),
        "critical": 0,
        "high": 0,
        "medium": 0,
        "low": 0,
        "classes": {}
    }

    for event in events:

        class_name = event["class_name"]

        # Count each detected class
        stats["classes"][class_name] = (
            stats["classes"].get(class_name, 0) + 1
        )

        # Threat classification
        if class_name in ["Handgun", "heavy-weapon", "fire"]:
            stats["critical"] += 1

        elif class_name == "smoke":
            stats["high"] += 1

        else:
            stats["low"] += 1

    return jsonify(stats)

@api.route("/latest-threat")
def latest_threat():

    detection = database.get_latest_detection()

    if detection is None:

        return jsonify({
            "status": "No Threat"
        })

    level = "LOW"

    if detection["class_name"] in [
        "Handgun",
        "heavy-weapon",
        "fire"
    ]:
        level = "CRITICAL"

    elif detection["class_name"] == "smoke":
        level = "HIGH"

    return jsonify({

        "level": level,

        "object": detection["class_name"],

        "confidence": round(
            detection["confidence"] * 100,
            2
        ),

        "camera": "Camera 1",

        "timestamp": detection["timestamp"],

        "snapshot": detection["image_path"]

    })


@api.route("/snapshots")
def snapshots():

    snapshots = database.get_snapshots(limit=20)

    return jsonify(snapshots)

@api.route("/cameras")
def cameras():

    return jsonify([

        {

            "id": 1,

            "name": "Camera 1",

            "type": "Webcam",

            "status": "Online"

        }

    ])


# =====================================================
# SERVE SNAPSHOT IMAGES
# =====================================================

@api.route("/snapshots/<filename>")
def serve_snapshot(filename):
    snapshot_dir = config.SNAPSHOT_FOLDER
    return send_from_directory(snapshot_dir, filename)



# =====================================================
# VIDEO FEED (MJPEG Stream with AI Detection)
# =====================================================

from detection.detection_manager import DetectionManager
from renderer.renderer import Renderer
from threat_engine.engine import ThreatEngine
from database.db import DatabaseManager
from storage.snapshot_manager import SnapshotManager
from event_manager.event_manager import EventManager


class VideoCamera:
    """Thread-safe webcam with AI detection pipeline."""

    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False
            return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True

        self.cap = cv2.VideoCapture(config.VIDEO_SOURCE)
        self.frame = None
        self.frame_lock = threading.Lock()
        self.running = True

        # AI pipeline
        self.detection_manager = DetectionManager()
        self.renderer = Renderer()
        self.threat_engine = ThreatEngine()
        self.db = DatabaseManager()
        self.snapshot_manager = SnapshotManager()
        self.event_manager = EventManager(
            self.db,
            self.snapshot_manager
        )

        # Background thread to read + process frames
        self.thread = threading.Thread(target=self._update, daemon=True)
        self.thread.start()

    def _update(self):
        while self.running:
            success, frame = self.cap.read()
            if not success:
                time.sleep(0.1)
                continue

            # Run AI detection
            detections = self.detection_manager.detect(frame)

            # Evaluate threat level
            threat = self.threat_engine.evaluate(detections)

            # Draw bounding boxes on frame
            for detection in detections:
                self.renderer.draw_detection(frame, detection)

            # Draw threat level overlay
            self.renderer.draw_threat(frame, threat)

            # Save events to database
            self.event_manager.process(frame, detections)

            with self.frame_lock:
                self.frame = frame

            time.sleep(0.03)

    def get_frame(self):
        with self.frame_lock:
            if self.frame is None:
                return None
            _, jpeg = cv2.imencode('.jpg', self.frame)
            return jpeg.tobytes()


def generate_frames():
    camera = VideoCamera()
    while True:
        frame = camera.get_frame()
        if frame is not None:
            yield (
                b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' +
                frame +
                b'\r\n'
            )
        time.sleep(0.03)


@api.route("/video-feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )
