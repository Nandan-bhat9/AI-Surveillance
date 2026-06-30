import cv2
import os
from datetime import datetime

import config

from camera.stream import CameraStream
from detection.weapon_detector import WeaponDetector
from database.db import DatabaseManager
from utils.fps import FPSCounter


def draw_detection(frame, detection):

    x1, y1, x2, y2 = detection.bbox

    cv2.rectangle(
        frame,
        (x1, y1),
        (x2, y2),
        config.BOX_COLOR,
        config.BOX_THICKNESS
    )

    label = f"{detection.class_name} {detection.confidence:.2f}"

    cv2.putText(
        frame,
        label,
        (x1, y1 - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        config.FONT_SCALE,
        config.TEXT_COLOR,
        config.FONT_THICKNESS
    )


def save_snapshot(frame):

    filename = datetime.now().strftime("%Y%m%d_%H%M%S.jpg")

    path = os.path.join(
        config.SNAPSHOT_FOLDER,
        filename
    )

    cv2.imwrite(path, frame)

    return path


def main():

    print("=" * 50)
    print("AI SURVEILLANCE PLATFORM")
    print("=" * 50)

    print(f"Device : {config.DEVICE}")
    print(f"Model  : {config.MODEL_PATH}")

    camera = CameraStream(config.VIDEO_SOURCE)

    detector = WeaponDetector()

    database = DatabaseManager()

    fps_counter = FPSCounter()

    last_saved = None

    while True:

        frame = camera.read()

        if frame is None:
            continue

        detections = detector.detect(frame)

        fps = fps_counter.update()

        for detection in detections:

            draw_detection(frame, detection)

            image_path = ""

            if detection.confidence >= config.CONFIDENCE_THRESHOLD:

                current = datetime.now().strftime("%Y%m%d_%H%M%S")

                if current != last_saved:

                    image_path = save_snapshot(frame)

                    last_saved = current

                    database.add_detection(
                        detection,
                        image_path
                    )

            print(
                f"{detection.class_name} | "
                f"{detection.confidence:.2f} | "
                f"{detection.inference_time:.1f} ms"
            )

        cv2.putText(
            frame,
            f"FPS : {fps}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        cv2.imshow(
            config.WINDOW_NAME,
            frame
        )

        key = cv2.waitKey(1)

        if key == ord("q"):
            break

    database.close()

    camera.release()

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()