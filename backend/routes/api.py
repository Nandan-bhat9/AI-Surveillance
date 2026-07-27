"""
Backend REST API & MJPEG Stream Routes

Phase 2: Camera CRUD  — GET/POST/PUT/DELETE /api/cameras
Phase 3: RTSP support — handled inside CameraStream / CameraRegistry
Phase 4: MJPEG feeds  — GET /api/video_feed/<camera_id>
"""

import io
import os
import sys
import time

import cv2
import numpy as np
from flask import Blueprint, Response, jsonify, request, send_from_directory

# Ensure project root is available for imports
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import config
from camera.camera_manager import registry
from services.camera_service import CameraService
from services.database_service import DatabaseService
from services.settings_service import SettingsService
from services.system_service import SystemService

api = Blueprint("api", __name__, url_prefix="/api")

database = DatabaseService()
system = SystemService()
cameras_svc = CameraService()
settings_svc = SettingsService()

# =====================================================
# SYSTEM STATUS
# =====================================================
@api.route("/status")
def status():
    return jsonify(system.get_status())


# =====================================================
# EVENTS
# =====================================================
@api.route("/events")
def events():
    return jsonify(database.get_latest_events())


# =====================================================
# STATISTICS
# =====================================================
@api.route("/statistics")
def statistics():
    all_events = database.get_all_events()

    stats = {
        "total_events": len(all_events),
        "critical": 0,
        "high": 0,
        "medium": 0,
        "low": 0,
        "classes": {},
    }

    for event in all_events:
        class_name = event["class_name"]

        # Count each detected class
        stats["classes"][class_name] = stats["classes"].get(class_name, 0) + 1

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
        return jsonify({"status": "No Threat"})

    level = "LOW"
    if detection["class_name"] in ["Handgun", "heavy-weapon", "fire"]:
        level = "CRITICAL"
    elif detection["class_name"] == "smoke":
        level = "HIGH"

    return jsonify(
        {
            "level": level,
            "object": detection["class_name"],
            "confidence": round(detection["confidence"] * 100, 2),
            "camera": "Camera 1",
            "timestamp": detection["timestamp"],
            "snapshot": detection["image_path"],
        }
    )


@api.route("/snapshots")
def snapshots():
    items = database.get_snapshots(limit=20)
    return jsonify(items)


# =====================================================
# SETTINGS — Phase 5
# =====================================================

@api.route("/settings", methods=["GET"])
def get_settings():
    """Return all current settings as a {key: value} JSON object."""
    return jsonify(settings_svc.get_all())


@api.route("/settings", methods=["PUT"])
def update_settings():
    """Bulk-update settings. Body: {key: value, ...}"""
    payload = request.get_json(silent=True) or {}
    if not payload:
        return jsonify({"error": "Empty payload"}), 400

    results = settings_svc.bulk_update(payload)
    unknown = [k for k, ok in results.items() if not ok]
    if unknown:
        return jsonify({"error": f"Unknown settings key(s): {unknown}"}), 400

    return jsonify({"success": True, "updated": list(results.keys())})


@api.route("/settings/<string:key>", methods=["GET"])
def get_setting(key):
    """Return a single setting value."""
    value = settings_svc.get(key)
    if value is None:
        return jsonify({"error": f"Unknown setting: {key}"}), 404
    return jsonify({"key": key, "value": value})


@api.route("/settings/<string:key>", methods=["PUT"])
def update_setting(key):
    """Update a single setting. Body: {"value": <new_value>}"""
    body = request.get_json(silent=True) or {}
    if "value" not in body:
        return jsonify({"error": "'value' field is required"}), 400

    ok = settings_svc.update(key, body["value"])
    if not ok:
        return jsonify({"error": f"Unknown setting: {key}"}), 404

    return jsonify({"key": key, "value": settings_svc.get(key)})


@api.route("/settings/reset", methods=["POST"])
def reset_settings():
    """Reset all settings to their factory defaults."""
    settings_svc.reset()
    return jsonify({"success": True, "settings": settings_svc.get_all()})


# =====================================================
# SERVE SNAPSHOT IMAGES
# =====================================================
@api.route("/snapshots/<path:filename>")
def serve_snapshot(filename):
    snapshot_dir = config.SNAPSHOT_FOLDER
    return send_from_directory(snapshot_dir, filename)


# =====================================================
# CAMERA MANAGEMENT — Phase 2
# =====================================================

@api.route("/cameras", methods=["GET"])
def get_cameras():
    """List all cameras with live runtime state merged in."""
    return jsonify(cameras_svc.list_cameras())


@api.route("/cameras", methods=["POST"])
def add_camera():
    """Create a new camera and start its stream."""
    body = request.get_json(silent=True) or {}

    name = body.get("name", "").strip()
    source = body.get("source", "").strip()

    if not name:
        return jsonify({"error": "name is required"}), 400
    if source == "":
        return jsonify({"error": "source is required"}), 400

    cam = cameras_svc.add_camera(
        name=name,
        source=source,
        cam_type=body.get("type", "Webcam"),
        fps=int(body.get("fps", 30)),
        resolution=body.get("resolution", "Unknown"),
    )
    return jsonify(cam), 201


@api.route("/cameras/<int:camera_id>", methods=["PUT"])
def update_camera(camera_id):
    """Update camera fields. Restarts stream when source changes."""
    body = request.get_json(silent=True) or {}

    allowed = {"name", "source", "type", "fps", "resolution", "enabled"}
    fields = {k: v for k, v in body.items() if k in allowed}

    if not fields:
        return jsonify({"error": "No updatable fields provided"}), 400

    # Coerce types
    if "fps" in fields:
        fields["fps"] = int(fields["fps"])
    if "enabled" in fields:
        fields["enabled"] = int(bool(fields["enabled"]))

    cam = cameras_svc.update_camera(camera_id, **fields)
    if cam is None:
        return jsonify({"error": "Camera not found"}), 404
    return jsonify(cam)


@api.route("/cameras/<int:camera_id>", methods=["DELETE"])
def delete_camera(camera_id):
    """Stop stream and remove camera from the database."""
    deleted = cameras_svc.delete_camera(camera_id)
    if not deleted:
        return jsonify({"error": "Camera not found"}), 404
    return jsonify({"success": True, "id": camera_id})


@api.route("/cameras/<int:camera_id>/toggle", methods=["PATCH"])
def toggle_camera(camera_id):
    """Flip enabled / disabled state of a camera."""
    cam = cameras_svc.toggle_camera(camera_id)
    if cam is None:
        return jsonify({"error": "Camera not found"}), 404
    return jsonify(cam)


# =====================================================
# VIDEO FEEDS — Phase 4 (per-camera MJPEG streaming)
# =====================================================

# Cache the "offline" placeholder JPEG so we don't regenerate it every frame
_OFFLINE_JPEG: bytes | None = None


def _make_offline_frame() -> bytes:
    """Generate a dark 'Signal Lost' placeholder JPEG frame."""
    global _OFFLINE_JPEG
    if _OFFLINE_JPEG is not None:
        return _OFFLINE_JPEG

    img = np.zeros((360, 640, 3), dtype=np.uint8)
    img[:] = (18, 18, 24)  # dark background

    # Draw signal-lost icon area
    cx, cy = 320, 160
    cv2.circle(img, (cx, cy), 40, (60, 60, 70), 2)
    cv2.line(img, (cx - 28, cy - 28), (cx + 28, cy + 28), (80, 80, 90), 2)

    cv2.putText(
        img, "SIGNAL LOST",
        (220, 240),
        cv2.FONT_HERSHEY_DUPLEX, 0.8, (100, 100, 110), 1, cv2.LINE_AA,
    )
    cv2.putText(
        img, "Stream offline — reconnecting...",
        (165, 280),
        cv2.FONT_HERSHEY_PLAIN, 1.0, (60, 60, 70), 1, cv2.LINE_AA,
    )

    _, jpeg = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 75])
    _OFFLINE_JPEG = jpeg.tobytes()
    return _OFFLINE_JPEG


def _generate_mjpeg(camera_id: int):
    """Generator that yields MJPEG boundary frames for a single camera."""
    BOUNDARY = b"--frame\r\nContent-Type: image/jpeg\r\n\r\n"
    TAIL = b"\r\n"

    while True:
        # Re-fetch stream every iteration so newly added cameras are picked up
        stream = registry.get_stream(camera_id)
        frame_bytes = None

        if stream is not None:
            frame_bytes = stream.get_frame()

        if frame_bytes is None:
            frame_bytes = _make_offline_frame()

        yield BOUNDARY + frame_bytes + TAIL
        time.sleep(0.033)  # ~30 fps cap


@api.route("/video_feed/<int:camera_id>")
def video_feed(camera_id):
    """Per-camera MJPEG stream with AI detection overlays."""
    return Response(
        _generate_mjpeg(camera_id),
        mimetype="multipart/x-mixed-replace; boundary=frame",
    )


# Legacy alias: keep /api/video-feed pointing to camera id=1
@api.route("/video-feed")
def video_feed_legacy():
    return Response(
        _generate_mjpeg(1),
        mimetype="multipart/x-mixed-replace; boundary=frame",
    )
