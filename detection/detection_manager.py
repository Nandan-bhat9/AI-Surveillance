import glob
import os
import time
from typing import Optional

from utils.logger import logger
from detection.base_detector import BaseDetector
from detection.fire_detector import FireDetector
from detection.weapon_detector import WeaponDetector


# ─────────────────────────────────────────────────────────────────────────────
# Temporal Confirmation Filter
# ─────────────────────────────────────────────────────────────────────────────
# Random false positives flicker for 1-2 frames.  A real threat persists for
# many frames.  This filter requires a class to be detected in at least
# CONFIRMATION_FRAMES within CONFIRMATION_WINDOW seconds before the detection
# is passed downstream to EventManager.
#
# Violence detections are EXCLUDED because ViolenceDetector already runs its
# own temporal logic (2-second rolling buffer + cooldown).
# ─────────────────────────────────────────────────────────────────────────────

_CONFIRMATION_FRAMES     = 3     # require 3 hits before confirming
_CONFIRMATION_WINDOW_SEC = 2.0   # within a 2-second sliding window
_BYPASS_CLASSES          = {"violence"}  # classes that skip confirmation


class _TemporalConfirmationFilter:
    """Sliding-window persistence filter keyed by class_name."""

    def __init__(self, required_hits=_CONFIRMATION_FRAMES, window_sec=_CONFIRMATION_WINDOW_SEC):
        self._required = required_hits
        self._window   = window_sec
        self._history: dict[str, list[float]] = {}   # class_name → [timestamps]

    def check(self, class_name: str) -> bool:
        """Record a detection and return True if the class is confirmed (persistent)."""
        now = time.monotonic()

        # Get or create the timestamp list for this class
        timestamps = self._history.setdefault(class_name, [])
        timestamps.append(now)

        # Prune timestamps older than the window
        cutoff = now - self._window
        self._history[class_name] = [t for t in timestamps if t >= cutoff]

        return len(self._history[class_name]) >= self._required

    def reset(self, class_name: str | None = None):
        """Clear history for one class or all classes."""
        if class_name is None:
            self._history.clear()
        else:
            self._history.pop(class_name, None)


class DetectionManager:

    def __init__(self, auto_discover=True, violence_detector=None):
        """
        Parameters
        ----------
        auto_discover : bool
            Scan the models/ directory for additional .pt files.
        violence_detector : ViolenceDetector | None
            A pre-constructed per-camera ViolenceDetector instance.  When
            supplied, its rolling-buffer update() is called on every frame so
            temporal violence detection runs alongside YOLO frame detectors.
        """
        self.detectors = []
        self._loaded_paths = set()
        self._violence_detector = violence_detector   # per-camera instance
        self._temporal_filter = _TemporalConfirmationFilter()
        self._load_default_detectors()

        if auto_discover:
            self._auto_discover_models()

    def _load_default_detectors(self):
        """Instantiate standard detectors (WeaponDetector, FireDetector) if available."""
        try:
            wd = WeaponDetector()
            self.detectors.append(wd)
            if hasattr(wd, "model_path") and wd.model_path:
                self._loaded_paths.add(os.path.abspath(wd.model_path))
        except Exception as e:
            logger.warning(f"[DetectionManager] WeaponDetector load failed: {e}")

        try:
            fd = FireDetector()
            self.detectors.append(fd)
            if hasattr(fd, "model_path") and fd.model_path:
                self._loaded_paths.add(os.path.abspath(fd.model_path))
        except Exception as e:
            logger.warning(f"[DetectionManager] FireDetector load failed: {e}")

    def _auto_discover_models(self):
        """Discover and load any additional *.pt files placed inside the models/ folder."""
        models_dir = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "models"
        )
        if not os.path.exists(models_dir):
            return

        pt_files = glob.glob(os.path.join(models_dir, "*.pt"))
        for pt_file in pt_files:
            fname = os.path.basename(pt_file).lower()
            if fname.startswith("backup_") or "backup" in fname:
                continue
            abs_path = os.path.abspath(pt_file)
            if abs_path not in self._loaded_paths:
                try:
                    detector = BaseDetector(pt_file)
                    self.detectors.append(detector)
                    self._loaded_paths.add(abs_path)
                    logger.info(f"[DetectionManager] Auto-discovered & loaded model: {detector.name} ({os.path.basename(pt_file)})")
                except Exception as e:
                    logger.error(f"[DetectionManager] Failed to auto-load model {pt_file}: {e}")

    def detect(self, frame):
        """Run all active detectors on frame, apply temporal confirmation, and aggregate results."""
        raw_detections = []

        # ── Frame-level YOLO detectors ────────────────────────────────────
        for detector in self.detectors:
            try:
                raw_detections.extend(detector.detect(frame))
            except Exception as e:
                logger.error(f"[DetectionManager] Error running detector {getattr(detector, 'name', 'Unknown')}: {e}")

        # ── Temporal confirmation gate ────────────────────────────────────
        # Only pass detections that have been seen persistently.
        # Violence detections bypass this (they have their own temporal logic).
        confirmed = []
        for det in raw_detections:
            if det.class_name in _BYPASS_CLASSES:
                confirmed.append(det)
            elif self._temporal_filter.check(det.class_name):
                confirmed.append(det)

        # ── Temporal violence detector ─────────────────────────────────────
        if self._violence_detector is not None:
            try:
                violence_det = self._violence_detector.update(frame)
                if violence_det is not None:
                    confirmed.append(violence_det)
            except Exception as e:
                logger.error(f"[DetectionManager] Violence detector error: {e}")

        return confirmed

    def add_detector(self, detector):
        """Register a new detector instance into the pipeline."""
        self.detectors.append(detector)
        if hasattr(detector, "model_path") and detector.model_path:
            self._loaded_paths.add(os.path.abspath(detector.model_path))

    def add_model_by_path(self, model_path, name=None):
        """Load a YOLO model from a file path dynamically."""
        abs_path = os.path.abspath(model_path)
        if abs_path in self._loaded_paths:
            logger.info(f"[DetectionManager] Model already loaded: {model_path}")
            return False

        detector = BaseDetector(model_path, name=name)
        self.detectors.append(detector)
        self._loaded_paths.add(abs_path)
        logger.info(f"[DetectionManager] Successfully registered new model: {detector.name}")
        return True

    def get_loaded_models(self):
        """Return information about all currently loaded models."""
        info = []
        for detector in self.detectors:
            name = getattr(detector, "name", detector.__class__.__name__)
            path = getattr(detector, "model_path", "Unknown")
            class_names = getattr(detector, "class_names", {})
            labels = list(class_names.values()) if isinstance(class_names, dict) else list(class_names)
            info.append({
                "name": name,
                "path": path,
                "filename": os.path.basename(path) if path != "Unknown" else "Unknown",
                "classes": labels,
            })
        return info