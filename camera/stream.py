"""
Camera Stream Module

Handles video capture from:
  - Webcam (integer index, e.g. 0)
  - Local video file (e.g. "video.mp4")
  - IP Camera / RTSP stream (e.g. "rtsp://user:pass@192.168.1.100/stream1")
  - NVR / DVR RTSP feeds

Features:
  - Non-blocking threaded capture loop
  - Automatic reconnect with exponential back-off
  - Configurable connection timeout
  - Frame skipping when consumer is slow (always serves latest frame)
  - Resolution and real-time FPS tracking
  - Online/offline status exposed for health checks
"""

import os
import threading
import time
from collections import deque

import cv2

from utils.logger import logger

# Force OpenCV FFmpeg backend to use TCP for RTSP (prevents packet loss & visual artifacts over Wi-Fi/LAN)
os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;tcp"

# RTSP-optimised OpenCV back-end flags
_RTSP_FLAGS = cv2.CAP_FFMPEG


class CameraStream:
    """
    Thread-safe camera stream that continuously captures frames in the
    background and exposes the latest processed frame for MJPEG streaming.

    Parameters
    ----------
    camera_id : int
        Database ID of the camera (used for logging).
    source : str | int
        Video source — integer for webcam, string URL for files / RTSP.
    detection_pipeline : callable | None
        Optional callable ``fn(frame) -> annotated_frame``.  When provided
        it is applied inside the capture thread so every frame carries live
        AI detections.
    timeout : float
        Seconds to wait for a successful frame before declaring the stream
        offline and initiating reconnect.
    max_retries : int
        Maximum reconnect attempts before the stream gives up permanently.
        Use -1 for unlimited retries.
    """

    def __init__(
        self,
        camera_id: int,
        source,
        detection_pipeline=None,
        timeout: float = 10.0,
        max_retries: int = -1,
    ):
        self.camera_id = camera_id
        self.source = self._normalize_source(source)
        self.detection_pipeline = detection_pipeline
        self.timeout = timeout
        self.max_retries = max_retries

        # True when source is a local video file (enables auto-loop at EOF)
        self._is_file = self._detect_is_file(self.source)

        # Public health state
        self.is_online: bool = False
        self.fps_actual: float = 0.0
        self.resolution: str = "Unknown"

        # Internal state
        self._cap: cv2.VideoCapture | None = None
        self._frame = None
        self._frame_lock = threading.Lock()
        self._running = False
        self._thread: threading.Thread | None = None
        self._retry_count = 0
        self._fps_times: deque = deque(maxlen=30)  # rolling FPS window

        self.start()

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def start(self):
        """Start the background capture thread."""
        if self._running:
            return
        self._running = True
        self._thread = threading.Thread(target=self._run, daemon=True, name=f"cam-{self.camera_id}")
        self._thread.start()
        logger.info(f"[Camera {self.camera_id}] Stream thread started — source: {self.source}")

    def stop(self):
        """Signal the capture thread to stop and release resources."""
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)
        self._release_cap()
        logger.info(f"[Camera {self.camera_id}] Stream stopped.")

    # ------------------------------------------------------------------
    # Frame access (consumer side)
    # ------------------------------------------------------------------

    def get_frame(self) -> bytes | None:
        """
        Return the latest JPEG-encoded frame as bytes, or None if no frame
        is available yet.
        """
        with self._frame_lock:
            if self._frame is None:
                return None
            ok, jpeg = cv2.imencode(
                ".jpg", self._frame, [cv2.IMWRITE_JPEG_QUALITY, 85]
            )
            return jpeg.tobytes() if ok else None

    # ------------------------------------------------------------------
    # Internal capture loop
    # ------------------------------------------------------------------

    def _run(self):
        while self._running:
            if not self._connect():
                # Exponential back-off before retrying
                wait = min(30, 2 ** min(self._retry_count, 5))
                logger.warning(
                    f"[Camera {self.camera_id}] Reconnect in {wait}s "
                    f"(attempt {self._retry_count})"
                )
                self._wait_interruptible(wait)
                continue

            self._retry_count = 0
            self.is_online = True
            logger.info(f"[Camera {self.camera_id}] Connected — {self.resolution}")

            last_frame_time = time.time()

            while self._running:
                ok, frame = self._cap.read()

                if not ok or frame is None:
                    # --- Video-file EOF: loop back to frame 0 instead of reconnecting ---
                    if self._is_file and self._cap is not None:
                        self._cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                        continue

                    # Check if timeout exceeded
                    if time.time() - last_frame_time > self.timeout:
                        logger.warning(
                            f"[Camera {self.camera_id}] Timeout — no frame for "
                            f"{self.timeout}s. Reconnecting…"
                        )
                        break
                    time.sleep(0.02)
                    continue

                last_frame_time = time.time()
                self._update_fps()

                # Run detection pipeline if wired up
                if self.detection_pipeline is not None:
                    try:
                        frame = self.detection_pipeline(frame)
                    except Exception as exc:
                        logger.error(
                            f"[Camera {self.camera_id}] Detection error: {exc}"
                        )

                with self._frame_lock:
                    self._frame = frame

            # Stream dropped — mark offline and reconnect
            self.is_online = False
            self._release_cap()

            if self.max_retries != -1:
                self._retry_count += 1
                if self._retry_count > self.max_retries:
                    logger.error(
                        f"[Camera {self.camera_id}] Max retries reached. Giving up."
                    )
                    break

    def _connect(self) -> bool:
        """Open the video capture. Returns True on success."""
        try:
            self._release_cap()

            is_rtsp = isinstance(self.source, str) and self.source.lower().startswith("rtsp")

            if is_rtsp:
                self._cap = cv2.VideoCapture(self.source, _RTSP_FLAGS)
                # Low-latency: keep only the most recent frame in buffer
                self._cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
            else:
                self._cap = cv2.VideoCapture(self.source)

            if not self._cap.isOpened():
                return False

            # Read actual properties
            w = int(self._cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            h = int(self._cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            if w and h:
                self.resolution = f"{w}x{h}"

            return True

        except Exception as exc:
            logger.error(f"[Camera {self.camera_id}] Connection error: {exc}")
            return False

    def _release_cap(self):
        if self._cap is not None:
            try:
                self._cap.release()
            except Exception:
                pass
            self._cap = None

    def _update_fps(self):
        now = time.time()
        self._fps_times.append(now)
        if len(self._fps_times) >= 2:
            elapsed = self._fps_times[-1] - self._fps_times[0]
            if elapsed > 0:
                self.fps_actual = round((len(self._fps_times) - 1) / elapsed, 1)

    def _wait_interruptible(self, seconds: float):
        """Sleep in short intervals so stop() is responsive."""
        deadline = time.time() + seconds
        while self._running and time.time() < deadline:
            time.sleep(0.5)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _normalize_source(source):
        """Convert source string to int if it represents a device index."""
        if isinstance(source, str) and source.strip().isdigit():
            return int(source.strip())
        return source

    @staticmethod
    def _detect_is_file(source) -> bool:
        """Return True when source looks like a local file path (not RTSP/HTTP/device)."""
        if isinstance(source, int):
            return False
        s = str(source).lower().strip()
        if s.startswith(("rtsp://", "rtmp://", "http://", "https://")):
            return False
        # Treat anything else (relative or absolute path) as a file
        return True

    def is_open(self) -> bool:
        """Legacy compatibility check."""
        return self.is_online

    def release(self):
        """Alias for stop()."""
        self.stop()