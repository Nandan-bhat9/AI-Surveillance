import cv2
from datetime import datetime

import config

from camera.stream import CameraStream
from detection.weapon_detector import WeaponDetector
from database.db import DatabaseManager
from renderer.renderer import Renderer
from storage.snapshot_manager import SnapshotManager
from utils.fps import FPSCounter


def main():

    print("=" * 60)
    print("AI SURVEILLANCE PLATFORM")
    print("=" * 60)

    print(f"Device : {config.DEVICE.upper()}")
    print(f"Model  : {config.MODEL_PATH}")

    camera = CameraStream(config.VIDEO_SOURCE)

    detector = WeaponDetector()

    renderer = Renderer()

    database = DatabaseManager()

    snapshot_manager = SnapshotManager()

    fps_counter = FPSCounter()

    last_saved = None

    while True:

        frame = camera.read()

        if frame is None:
            continue

        detections = detector.detect(frame)

        fps = fps_counter.update()

        for detection in detections:

            renderer.draw_detection(frame, detection)

            image_path = ""

            if detection.confidence >= config.CONFIDENCE_THRESHOLD:

                current = datetime.now().strftime("%Y%m%d_%H%M%S")

                if current != last_saved:

                    image_path = snapshot_manager.save(frame)

                    last_saved = current

                    database.add_detection(
                        detection,
                        image_path
                    )

            print(
                f"{detection.class_name:<15}"
                f"{detection.confidence:.2f}   "
                f"{detection.inference_time:.1f} ms"
            )

        renderer.draw_fps(frame, fps)

        renderer.draw_device(frame)

        renderer.draw_camera_name(frame, "Camera 1")

        renderer.show(frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    database.close()

    camera.release()

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()