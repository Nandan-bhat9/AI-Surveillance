"""
Standalone CLI Runner for AI Surveillance Platform (Multi-Camera)
"""

import cv2

import config
from camera.camera_manager import CameraManager
from database.db import DatabaseManager
from detection.detection_manager import DetectionManager
from event_manager.event_manager import EventManager
from renderer.renderer import Renderer
from storage.snapshot_manager import SnapshotManager
from threat_engine.engine import ThreatEngine
from utils.fps import FPSCounter
from utils.logger import logger


def main():
    logger.info("=" * 60)
    logger.info("AI SURVEILLANCE PLATFORM (MULTI-CAMERA)")
    logger.info("=" * 60)

    logger.info(f"Device : {config.DEVICE.upper()}")
    logger.info(f"Model  : {config.MODEL_PATH}")

    camera_manager = CameraManager()
    camera_manager.add_camera("Camera 1", config.VIDEO_SOURCE)

    detection_manager = DetectionManager()
    renderer = Renderer()
    database = DatabaseManager()
    snapshot_manager = SnapshotManager()
    event_manager = EventManager(database, snapshot_manager)
    threat_engine = ThreatEngine()
    fps_counter = FPSCounter()

    while True:
        try:
            frames = camera_manager.read_all()
            if len(frames) == 0:
                continue
            camera_name, frame = frames[0]
        except Exception as e:
            logger.exception(f"Camera read failed: {e}")
            continue

        detections = detection_manager.detect(frame)
        threat = threat_engine.evaluate(detections)
        fps = fps_counter.update()

        for detection in detections:
            renderer.draw_detection(frame, detection)
            logger.info(
                f"{detection.class_name} | "
                f"{detection.confidence:.2f} | "
                f"{detection.inference_time:.1f} ms"
            )

        event_manager.process(frame, detections)

        renderer.draw_fps(frame, fps)
        renderer.draw_device(frame)
        renderer.draw_camera_name(frame, camera_name)
        renderer.draw_threat(frame, threat)

        renderer.show(frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    database.close()
    camera_manager.release_all()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()