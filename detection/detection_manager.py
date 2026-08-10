import glob
import os

from utils.logger import logger
from detection.base_detector import BaseDetector
from detection.fire_detector import FireDetector
from detection.weapon_detector import WeaponDetector


class DetectionManager:

    def __init__(self, auto_discover=True):
        self.detectors = []
        self._loaded_paths = set()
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
        """Run all active detectors on frame and aggregate results."""
        detections = []
        for detector in self.detectors:
            try:
                detections.extend(detector.detect(frame))
            except Exception as e:
                logger.error(f"[DetectionManager] Error running detector {getattr(detector, 'name', 'Unknown')}: {e}")
        return detections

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