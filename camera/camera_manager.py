"""
Camera Registry

Singleton that owns all active CameraStream instances and keeps the SQLite
cameras table in sync with runtime health state.

Responsibilities:
  - Load all enabled cameras from the DB on startup and start their streams.
  - Provide get_stream(camera_id) for the MJPEG video-feed route.
  - Run a background health-check thread that updates status / last_seen.
  - Wire the AI detection pipeline into each stream so every frame carries
    bounding boxes and threat overlays before being served to the frontend.
  - Thread-safe CRUD operations so Flask routes can add/update/delete cameras
    while streams are running.
"""

import threading
import time
import os
import sys

# Ensure project root on path when this module is imported from backend/
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from utils.logger import logger
from camera.stream import CameraStream
import config


def _detect_source_fps(source) -> float:
    """
    Quick-open a video source, read its FPS property, then close it.
    Returns 30.0 as a safe default for webcams / RTSP streams where OpenCV
    may report 0 or NaN before the stream fully negotiates.
    """
    try:
        import cv2
        import numpy as np
        src = int(source) if str(source).strip().isdigit() else source
        cap = cv2.VideoCapture(src)
        fps = cap.get(cv2.CAP_PROP_FPS)
        cap.release()
        if fps and fps > 0 and not (isinstance(fps, float) and np.isnan(fps)):
            return float(fps)
    except Exception:
        pass
    return 30.0


class CameraRegistry:
    """Singleton registry managing all camera streams."""

    _instance = None
    _init_lock = threading.Lock()

    def __new__(cls):
        with cls._init_lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False
            return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True

        self._streams: dict[int, CameraStream] = {}
        self._lock = threading.Lock()

        # Lazy imports to avoid circular dependencies at module load time
        self._db = None
        self._pipeline = None

        self._start_health_check_thread()
        logger.info("[CameraRegistry] Initialized.")

    # ------------------------------------------------------------------
    # Lazy initializers (called once on first use from Flask context)
    # ------------------------------------------------------------------

    def _get_db(self):
        if self._db is None:
            from database.db import DatabaseManager
            self._db = DatabaseManager()
        return self._db

    def _get_pipeline(self):
        """Build and cache the AI detection pipeline callable.

        NOTE: This method returns a *factory* function rather than a single
        pipeline so each camera gets its own ViolenceDetector (and therefore
        its own independent rolling frame buffer).  YOLO models and the
        Renderer/ThreatEngine are still shared singletons.
        """
        if self._pipeline is None:
            try:
                from detection.detection_manager import DetectionManager
                from renderer.renderer import Renderer
                from threat_engine.engine import ThreatEngine
                from event_manager.event_manager import EventManager
                from storage.snapshot_manager import SnapshotManager

                # Shared components (stateless / thread-safe)
                self._shared_renderer        = Renderer()
                self._shared_threat_engine   = ThreatEngine()
                self._shared_snapshot_mgr    = SnapshotManager()

                # Store constructors for per-camera use
                self._DetectionManager = DetectionManager
                self._EventManager     = EventManager

                # Mark pipeline factory as ready
                self._pipeline = True
                logger.info("[CameraRegistry] AI pipeline components loaded.")
            except Exception as exc:
                logger.error(f"[CameraRegistry] Pipeline load failed: {exc}")
                self._pipeline = None  # run without AI if unavailable
        return self._pipeline

    def _build_pipeline_for_camera(self, camera_id: int, source) -> callable:
        """
        Return a per-camera pipeline callable ``fn(frame) -> annotated_frame``.

        Each camera gets its own:
          - DetectionManager (carries a per-camera ViolenceDetector)
          - EventManager     (owns last_saved / alert cooldown state)

        YOLO models, Renderer, ThreatEngine, and SnapshotManager are shared.
        """
        if not self._get_pipeline():
            return None  # no AI available

        try:
            from detection.violence_detector import ViolenceDetector

            # Detect FPS from stream source for accurate stride sizing
            fps = _detect_source_fps(source)

            violence_detector = ViolenceDetector(
                camera_id=camera_id,
                camera_fps=fps,
            )
        except Exception as exc:
            logger.warning(
                f"[CameraRegistry] Violence detector unavailable for camera {camera_id}: {exc}"
            )
            violence_detector = None

        try:
            detection_manager = self._DetectionManager(
                violence_detector=violence_detector
            )
            # Resolve real camera name from DB so EventManager logs and
            # location lookups use the correct name (not a hardcoded fallback)
            try:
                cam_record = self._get_db().get_camera(camera_id)
                cam_name = cam_record["name"] if cam_record else f"Camera {camera_id}"
            except Exception:
                cam_name = f"Camera {camera_id}"

            event_manager = self._EventManager(
                self._get_db(), self._shared_snapshot_mgr,
                camera_id=camera_id, camera_name=cam_name
            )

            renderer       = self._shared_renderer
            threat_engine  = self._shared_threat_engine

            def pipeline(frame):
                detections = detection_manager.detect(frame)
                threat = threat_engine.evaluate(detections)
                for det in detections:
                    renderer.draw_detection(frame, det)
                renderer.draw_threat(frame, threat)
                event_manager.process(frame, detections)
                return frame

            return pipeline

        except Exception as exc:
            logger.error(
                f"[CameraRegistry] Per-camera pipeline build failed for camera {camera_id}: {exc}"
            )
            return None


    # ------------------------------------------------------------------
    # Startup — load cameras from DB
    # ------------------------------------------------------------------

    def load_cameras(self):
        """Load all enabled cameras from DB and start their streams.
        Call this once after the Flask app context is ready."""
        cameras = self._get_db().get_all_cameras()
        for cam in cameras:
            if cam["enabled"]:
                pipeline = self._build_pipeline_for_camera(cam["id"], cam["source"])
                self._start_stream(cam["id"], cam["source"], pipeline)
        logger.info(f"[CameraRegistry] Loaded {len(cameras)} camera(s) from DB.")

    # ------------------------------------------------------------------
    # Stream lifecycle
    # ------------------------------------------------------------------

    def _start_stream(self, camera_id: int, source: str, pipeline=None):
        """Internal — create and register a CameraStream."""
        with self._lock:
            # Stop existing stream if present
            if camera_id in self._streams:
                self._streams[camera_id].stop()
            stream = CameraStream(
                camera_id=camera_id,
                source=source,
                detection_pipeline=pipeline,
                target_fps=getattr(config, "STREAM_TARGET_FPS", 15.0),
                scale=getattr(config, "STREAM_SCALE", 1.0),
                jpeg_quality=getattr(config, "STREAM_JPEG_QUALITY", 70),
            )
            self._streams[camera_id] = stream

    def add_stream(self, camera_id: int, source: str):
        """Start a stream for a newly added camera."""
        # Warn if another stream already owns this webcam index
        normalized = self._normalize_source_for_check(source)
        with self._lock:
            for existing_id, existing_stream in self._streams.items():
                if existing_id != camera_id and existing_stream.source == normalized:
                    logger.warning(
                        f"[CameraRegistry] Source '{source}' is already in use by "
                        f"camera {existing_id}. Camera {camera_id} may fail to open."
                    )
                    break
        pipeline = self._build_pipeline_for_camera(camera_id, source)
        self._start_stream(camera_id, source, pipeline)

    def stop_stream(self, camera_id: int):
        """Stop and remove a camera stream."""
        with self._lock:
            stream = self._streams.pop(camera_id, None)
        if stream:
            stream.stop()

    def restart_stream(self, camera_id: int, source: str):
        """Stop existing stream and start a fresh one (used after edit)."""
        self.stop_stream(camera_id)
        pipeline = self._build_pipeline_for_camera(camera_id, source)
        self._start_stream(camera_id, source, pipeline)

    # ------------------------------------------------------------------
    # Frame access (used by MJPEG route)
    # ------------------------------------------------------------------

    def get_stream(self, camera_id: int) -> CameraStream | None:
        with self._lock:
            return self._streams.get(camera_id)

    def get_frame(self, camera_id: int) -> bytes | None:
        stream = self.get_stream(camera_id)
        if stream is None:
            return None
        return stream.get_frame()

    # ------------------------------------------------------------------
    # Health-check background thread
    # ------------------------------------------------------------------

    def _start_health_check_thread(self):
        t = threading.Thread(
            target=self._health_check_loop,
            daemon=True,
            name="cam-health",
        )
        t.start()

    def _health_check_loop(self):
        """Every 5 s — sync stream online state into the cameras DB table."""
        while True:
            time.sleep(5)
            try:
                self._run_health_check()
            except Exception as exc:
                logger.error(f"[HealthCheck] Error: {exc}")

    def _run_health_check(self):
        with self._lock:
            streams_snapshot = dict(self._streams)

        db = self._get_db()
        for camera_id, stream in streams_snapshot.items():
            status = "Online" if stream.is_online else "Offline"
            resolution = stream.resolution if stream.resolution != "Unknown" else None
            db.set_camera_status(camera_id, status, resolution=resolution)

    @staticmethod
    def _normalize_source_for_check(source: str):
        """Normalize source the same way CameraStream does for comparison."""
        s = source.strip()
        if s.isdigit():
            return int(s)
        return s


# Module-level singleton accessor
registry = CameraRegistry()