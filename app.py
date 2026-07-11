import cv2

import config

from camera.stream import CameraStream
from detection.detection_manager import DetectionManager
from database.db import DatabaseManager
from renderer.renderer import Renderer
from storage.snapshot_manager import SnapshotManager
from utils.fps import FPSCounter
from event_manager.event_manager import EventManager
from threat_engine.engine import ThreatEngine
from utils.logger import logger

def main():

    logger.info("=" * 60)
    logger.info("AI SURVEILLANCE PLATFORM")
    logger.info("=" * 60)

    logger.info(f"Device : {config.DEVICE.upper()}")
    logger.info(f"Model  : {config.MODEL_PATH}")

    camera = CameraStream(config.VIDEO_SOURCE)

    detection_manager = DetectionManager()

    renderer = Renderer()

    database = DatabaseManager()

    snapshot_manager = SnapshotManager()

    event_manager = EventManager(
        database,
        snapshot_manager
    )

    threat_engine = ThreatEngine()

    fps_counter = FPSCounter()

    while True:

        try:

            frame = camera.read()

        except Exception as e:

            logger.exception(f"Camera read failed: {e}")

            continue

        if frame is None:

            logger.warning("No frame received from camera.")

            continue

        detections = detection_manager.detect(frame)

        threat = threat_engine.evaluate(detections)

        fps = fps_counter.update()

        # Draw detections
        for detection in detections:

            renderer.draw_detection(
                frame,
                detection
            )

            logger.info(
                f"{detection.class_name} | "
                f"{detection.confidence:.2f} | "
                f"{detection.inference_time:.1f} ms")

        # Process events (database + snapshot)
        event_manager.process(
            frame,
            detections
        )

        # Draw UI
        renderer.draw_fps(frame, fps)
        renderer.draw_device(frame)
        renderer.draw_camera_name(frame, "Camera 1")
        renderer.draw_threat(frame,threat)

        renderer.show(frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    database.close()
    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()