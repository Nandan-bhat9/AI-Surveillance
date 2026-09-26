"""
Backend REST API & MJPEG Stream Routes

Phase 2: Camera CRUD  — GET/POST/PUT/DELETE /api/cameras
Phase 3: RTSP support — handled inside CameraStream / CameraRegistry
Phase 4: MJPEG feeds  — GET /api/video_feed/<camera_id>
Phase 5: Settings     — GET/PUT /api/settings
Phase 6: Monitoring, Event Management, Snapshot Management,
         Notifications, Global Search, Camera Diagnostics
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
from services.monitoring_service import MonitoringService
from services.notification_service import NotificationService

api = Blueprint("api", __name__, url_prefix="/api")

database = DatabaseService()
system = SystemService()
cameras_svc = CameraService()
settings_svc = SettingsService()
monitoring_svc = MonitoringService()
notif_svc = NotificationService()

# =====================================================
# SYSTEM STATUS (legacy)
# =====================================================
@api.route("/status")
def status():
    return jsonify(system.get_status())


# =====================================================
# SYSTEM STATUS PANEL — Phase 6
# GET /api/system/status
# =====================================================
@api.route("/system/status")
def system_status():
    """Full system status: CPU, RAM, Disk, GPU, DB, AI model, backend."""
    return jsonify(monitoring_svc.get_system_status())


# =====================================================
# FACTORY RESET — wipe all events, snapshots, notifs
# POST /api/system/factory-reset
# =====================================================

@api.route("/system/factory-reset", methods=["POST"])
def factory_reset():
    """
    POST /api/system/factory-reset
    Deletes ALL detection events, snapshot files, and notifications.
    Camera list and settings are preserved.
    """
    try:
        snapshot_folder = getattr(config, "SNAPSHOT_FOLDER", None)
        summary = database.db.factory_reset(snapshot_folder=snapshot_folder)
        notif_svc.notify_settings_changed(["factory_reset"])
        return jsonify({"success": True, **summary})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


# =====================================================
# AI MODELS MANAGEMENT
# GET /api/models
# =====================================================

@api.route("/models", methods=["GET"])
def get_models():
    """List all AI models available in the models/ folder and active in pipeline."""
    models_dir = os.path.join(ROOT_DIR, "models")
    models_info = []

    # Get active detectors from detection manager if available
    pipeline_models = []
    try:
        from detection.detection_manager import DetectionManager
        dm = DetectionManager(auto_discover=True)
        pipeline_models = dm.get_loaded_models()
    except Exception:
        pass

    if os.path.exists(models_dir):
        for fname in os.listdir(models_dir):
            if fname.endswith(".pt") and not fname.lower().startswith("backup_"):
                fpath = os.path.join(models_dir, fname)
                size_mb = round(os.path.getsize(fpath) / (1024 * 1024), 2)
                name = os.path.splitext(fname)[0].replace("_", " ").title() + " Model"

                # Match with pipeline models if available
                classes = []
                for pm in pipeline_models:
                    if pm.get("filename") == fname:
                        classes = pm.get("classes", [])
                        break

                models_info.append({
                    "name": name,
                    "filename": fname,
                    "path": fpath,
                    "size_mb": size_mb,
                    "classes": classes,
                    "device": config.DEVICE,
                    "status": "Active"
                })

    return jsonify({"models": models_info, "count": len(models_info)})


# =====================================================
# PERFORMANCE METRICS — Phase 6
# GET /api/performance
# =====================================================
@api.route("/performance")
def performance():
    """AI performance metrics: FPS, inference time, detections today, etc."""
    return jsonify(monitoring_svc.get_performance_metrics(registry=registry))


# =====================================================
# STORAGE — Phase 6
# GET /api/storage
# =====================================================
@api.route("/storage")
def storage():
    """Snapshot storage info: count, used MB, free MB."""
    snapshot_folder = getattr(config, "SNAPSHOT_FOLDER", None)
    return jsonify(monitoring_svc.get_storage_info(snapshot_folder=snapshot_folder))


# =====================================================
# EVENTS (legacy)
# =====================================================
@api.route("/events", methods=["GET"])
def events():
    """
    GET /api/events
    Supports optional query params for Phase 6 filtering/sorting/pagination:
      camera, threat, confidence_min, confidence_max,
      date_from (YYYY-MM-DD), date_to (YYYY-MM-DD),
      status, class, sort, page, per_page
    Falls back to simple list when no params given.
    """
    args = request.args

    # Check if any filter params are present
    filter_keys = {"camera", "threat", "confidence_min", "confidence_max",
                   "date_from", "date_to", "status", "class", "sort", "page", "per_page"}
    if any(k in args for k in filter_keys):
        rows, total = database.db.get_events_filtered(
            camera=args.get("camera"),
            threat=args.get("threat"),
            confidence_min=args.get("confidence_min"),
            confidence_max=args.get("confidence_max"),
            date_from=args.get("date_from"),
            date_to=args.get("date_to"),
            status=args.get("status"),
            class_name=args.get("class"),
            sort=args.get("sort", "newest"),
            page=int(args.get("page", 1)),
            per_page=int(args.get("per_page", 25)),
        )
        return jsonify({"events": rows, "total": total})

    return jsonify(database.get_latest_events())


# =====================================================
# EVENT MANAGEMENT — Phase 6
# =====================================================

@api.route("/events/<int:event_id>", methods=["GET"])
def get_event(event_id):
    """GET /api/events/<id> — retrieve single event."""
    event = database.db.get_event(event_id)
    if event is None:
        return jsonify({"error": "Event not found"}), 404
    return jsonify(event)


@api.route("/events/<int:event_id>/acknowledge", methods=["POST"])
def acknowledge_event(event_id):
    """POST /api/events/<id>/acknowledge — set status to acknowledged."""
    ok = database.db.acknowledge_event(event_id)
    if not ok:
        return jsonify({"error": "Event not found"}), 404
    return jsonify({"success": True, "id": event_id, "status": "acknowledged"})


@api.route("/events/<int:event_id>/close", methods=["POST"])
def close_event(event_id):
    """POST /api/events/<id>/close — set status to closed."""
    ok = database.db.close_event(event_id)
    if not ok:
        return jsonify({"error": "Event not found"}), 404
    return jsonify({"success": True, "id": event_id, "status": "closed"})


@api.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    """DELETE /api/events/<id> — soft-delete event."""
    ok = database.db.delete_event(event_id)
    if not ok:
        return jsonify({"error": "Event not found"}), 404
    return jsonify({"success": True, "id": event_id})


@api.route("/events/bulk-delete", methods=["DELETE"])
def bulk_delete_events():
    """DELETE /api/events/bulk-delete — soft-delete multiple events.
    Body: {"ids": [1, 2, 3]}
    """
    body = request.get_json(silent=True) or {}
    ids = body.get("ids", [])
    if not ids or not isinstance(ids, list):
        return jsonify({"error": "'ids' list is required"}), 400
    count = database.db.bulk_delete_events([int(i) for i in ids])
    return jsonify({"success": True, "deleted": count})


@api.route("/events/<int:event_id>/notes", methods=["PATCH"])
def update_event_notes(event_id):
    """PATCH /api/events/<id>/notes — save operator notes.
    Body: {"notes": "..."}
    """
    body = request.get_json(silent=True) or {}
    notes = body.get("notes", "")
    ok = database.db.update_event_notes(event_id, notes)
    if not ok:
        return jsonify({"error": "Event not found"}), 404
    return jsonify({"success": True, "id": event_id, "notes": notes})


# =====================================================
# STATISTICS
# =====================================================
@api.route("/statistics")
def statistics():
    from datetime import datetime as _dt
    all_events = database.get_all_events()

    # Initialize 24-hour buckets (one per hour 0-23)
    hourly         = {h: 0 for h in range(24)}
    hourly_violence = {h: 0 for h in range(24)}
    camera_counts  = {}

    stats = {
        "total_events": len(all_events),
        "critical": 0,
        "high": 0,
        "medium": 0,
        "low": 0,
        "violence": 0,           # total all-time violence events
        "violence_today": 0,     # today only
        "classes": {},
        "hourly": [],
        "hourly_violence": [],   # violence events per hour (today)
        "camera_activity": [],
    }

    today_str = _dt.now().strftime("%Y-%m-%d")

    for event in all_events:
        class_name = event.get("class_name") or "unknown"
        timestamp  = event.get("timestamp") or ""
        cam_name   = event.get("camera_name") or "Unknown"
        is_today   = timestamp.startswith(today_str)

        # Count each detected class
        stats["classes"][class_name] = stats["classes"].get(class_name, 0) + 1

        # Violence-specific counters
        if class_name == "violence":
            stats["violence"] += 1
            if is_today:
                stats["violence_today"] += 1

        # Threat severity classification
        if class_name in ["Handgun", "heavy-weapon", "fire"]:
            stats["critical"] += 1
        elif class_name in ["violence"]:
            stats["high"] += 1
        else:
            stats["low"] += 1

        # Hourly bucketing — only count today's events
        if is_today:
            try:
                time_part = timestamp.split(" ")[-1] if " " in timestamp else timestamp.split("T")[-1]
                hour = int(time_part.split(":")[0])
                if 0 <= hour <= 23:
                    hourly[hour] += 1
                    if class_name == "violence":
                        hourly_violence[hour] += 1
            except (ValueError, IndexError):
                pass

        # Camera activity counts (all events, not just today)
        camera_counts[cam_name] = camera_counts.get(cam_name, 0) + 1

    # Build hourly lists
    stats["hourly"]          = [{"hour": h, "count": hourly[h]}          for h in range(24)]
    stats["hourly_violence"] = [{"hour": h, "count": hourly_violence[h]} for h in range(24)]

    # Build camera activity (percentage of total events)
    total = len(all_events) or 1
    stats["camera_activity"] = sorted(
        [{"name": name, "count": count, "pct": round((count / total) * 100, 1)}
         for name, count in camera_counts.items()],
        key=lambda x: x["count"],
        reverse=True,
    )

    return jsonify(stats)



@api.route("/latest-threat")
def latest_threat():
    detection = database.get_latest_detection()

    if detection is None:
        return jsonify({"status": "No Threat"})

    level = "LOW"
    if detection["class_name"] in ["Handgun", "heavy-weapon", "fire"]:
        level = "CRITICAL"
    elif detection["class_name"] in ["violence"]:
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


# =====================================================
# SNAPSHOTS — Phase 6 enhanced
# =====================================================

@api.route("/snapshots", methods=["GET"])
def snapshots():
    """
    GET /api/snapshots
    Optional query params: camera, threat, filename, date_from, date_to, page, per_page
    """
    args = request.args
    filter_keys = {"camera", "threat", "filename", "date_from", "date_to", "page", "per_page"}

    if any(k in args for k in filter_keys):
        rows, total = database.db.get_snapshots_filtered(
            camera=args.get("camera"),
            threat=args.get("threat"),
            filename=args.get("filename"),
            date_from=args.get("date_from"),
            date_to=args.get("date_to"),
            page=int(args.get("page", 1)),
            per_page=int(args.get("per_page", 24)),
        )
        return jsonify({"snapshots": rows, "total": total})

    items = database.get_snapshots(limit=int(args.get("limit", 50)))
    return jsonify(items)


@api.route("/snapshots/<int:snapshot_id>", methods=["DELETE"])
def delete_snapshot(snapshot_id):
    """DELETE /api/snapshots/<id> — soft-delete snapshot."""
    ok = database.db.delete_snapshot(snapshot_id)
    if not ok:
        return jsonify({"error": "Snapshot not found"}), 404
    return jsonify({"success": True, "id": snapshot_id})


@api.route("/snapshots/bulk-delete", methods=["DELETE"])
def bulk_delete_snapshots():
    """DELETE /api/snapshots/bulk-delete — bulk soft-delete.
    Body: {"ids": [1, 2, 3]}
    """
    body = request.get_json(silent=True) or {}
    ids = body.get("ids", [])
    if not ids or not isinstance(ids, list):
        return jsonify({"error": "'ids' list is required"}), 400
    count = database.db.bulk_delete_snapshots([int(i) for i in ids])
    return jsonify({"success": True, "deleted": count})


# =====================================================
# SERVE SNAPSHOT IMAGES — dedicated endpoint to avoid
# ambiguity with /snapshots/<int:id> DELETE routes.
# GET /api/snapshot-image/<filename>
# =====================================================
@api.route("/snapshot-image/<path:filename>", methods=["GET"])
def serve_snapshot(filename):
    """
    Serve a snapshot JPEG by bare filename.
    Separated from /snapshots/* routes to avoid Flask routing
    conflicts between GET /<path> and DELETE /<int:id> patterns.
    """
    # Strip any path traversal attempts — use only the basename
    safe_name = os.path.basename(filename)
    snapshot_dir = os.path.abspath(config.SNAPSHOT_FOLDER)
    file_path = os.path.join(snapshot_dir, safe_name)

    if not os.path.isfile(file_path):
        # Return a tiny 1x1 transparent placeholder so the browser
        # doesn't show a broken-image icon
        return Response(status=404)

    return send_from_directory(snapshot_dir, safe_name, mimetype="image/jpeg")


# =====================================================
# NOTIFICATIONS — Phase 6
# =====================================================

@api.route("/notifications", methods=["GET"])
def get_notifications():
    """GET /api/notifications — return recent notifications with unread count."""
    limit = int(request.args.get("limit", 50))
    notifs = notif_svc.get_notifications(limit=limit)
    unread = notif_svc.get_unread_count()
    return jsonify({"notifications": notifs, "unread_count": unread})


@api.route("/notifications/read-all", methods=["POST"])
def mark_all_notifications_read():
    """POST /api/notifications/read-all — mark all notifications as read."""
    count = notif_svc.mark_all_read()
    return jsonify({"success": True, "marked": count})


@api.route("/notifications/<int:notif_id>/read", methods=["PATCH"])
def mark_notification_read(notif_id):
    """PATCH /api/notifications/<id>/read — mark single notification read."""
    ok = notif_svc.mark_read(notif_id)
    if not ok:
        return jsonify({"error": "Notification not found"}), 404
    return jsonify({"success": True, "id": notif_id})


# =====================================================
# GLOBAL SEARCH — Phase 6
# GET /api/search?q=<query>
# =====================================================

@api.route("/search")
def global_search():
    """GET /api/search?q=query — search events and cameras."""
    q = request.args.get("q", "").strip()
    if not q or len(q) < 2:
        return jsonify({"events": [], "cameras": [], "snapshots": []})
    results = database.db.global_search(q, limit=15)
    return jsonify(results)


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

    # Fire settings notification
    notif_svc.notify_settings_changed(list(results.keys()))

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
        location=body.get("location", "").strip(),
        latitude=body.get("latitude"),
        longitude=body.get("longitude"),
    )
    return jsonify(cam), 201


@api.route("/cameras/<int:camera_id>", methods=["PUT"])
def update_camera(camera_id):
    """Update camera fields. Restarts stream when source changes."""
    body = request.get_json(silent=True) or {}

    allowed = {"name", "source", "type", "fps", "resolution", "enabled", "location", "latitude", "longitude"}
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
# CAMERA DIAGNOSTICS — Phase 6
# GET /api/camera/<id>/diagnostics
# =====================================================

@api.route("/camera/<int:camera_id>/diagnostics")
def camera_diagnostics(camera_id):
    """GET /api/camera/<id>/diagnostics — detailed camera health."""
    cam = cameras_svc.get_camera(camera_id)
    if cam is None:
        return jsonify({"error": "Camera not found"}), 404
    diag = monitoring_svc.get_camera_diagnostics(camera_id, registry=registry)
    return jsonify({**cam, "diagnostics": diag})


# =====================================================
# CAMERA RESTART — Phase 6
# POST /api/camera/<id>/restart
# =====================================================

@api.route("/camera/<int:camera_id>/restart", methods=["POST"])
def restart_camera(camera_id):
    """POST /api/camera/<id>/restart — restart camera stream."""
    cam = cameras_svc.get_camera(camera_id)
    if cam is None:
        return jsonify({"error": "Camera not found"}), 404
    try:
        registry.restart_stream(camera_id, cam["source"])
        return jsonify({"success": True, "id": camera_id})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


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
    """Generator that yields MJPEG boundary frames for a single camera.

    Uses adaptive rate limiting (~12 fps) so the backend thread doesn't
    busy-loop and inflate CPU usage.  The stream capture thread runs at its
    own (configurable) rate independently; we just serve the latest frame.
    """
    BOUNDARY = b"--frame\r\nContent-Type: image/jpeg\r\n\r\n"
    TAIL = b"\r\n"
    # Target: ~12 fps to the browser — enough for smooth surveillance video
    # without unnecessary JPEG encodes.  Raise to 0.033 for 30 fps if needed.
    TARGET_INTERVAL = 1.0 / 12.0

    last_sent = 0.0

    while True:
        now = time.time()
        elapsed = now - last_sent
        if elapsed < TARGET_INTERVAL:
            time.sleep(TARGET_INTERVAL - elapsed)

        # Re-fetch stream every iteration so newly added cameras are picked up
        stream = registry.get_stream(camera_id)
        frame_bytes = None

        if stream is not None:
            frame_bytes = stream.get_frame()

        if frame_bytes is None:
            frame_bytes = _make_offline_frame()

        last_sent = time.time()
        yield BOUNDARY + frame_bytes + TAIL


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
