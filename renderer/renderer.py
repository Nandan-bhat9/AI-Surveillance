"""
Renderer Module
Responsible only for drawing on frames.
"""

import cv2
import config


class Renderer:

    def __init__(self):
        pass

    def draw_detection(self, frame, detection):

        x1 = detection.x1
        y1 = detection.y1
        x2 = detection.x2
        y2 = detection.y2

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

    def draw_fps(self, frame, fps):

        cv2.putText(
            frame,
            f"FPS : {fps}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

    def draw_device(self, frame):

        cv2.putText(
            frame,
            f"Device : {config.DEVICE.upper()}",
            (20, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 0),
            2
        )

    def draw_camera_name(self, frame, name="Camera 1"):

        cv2.putText(
            frame,
            name,
            (20, 105),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

    def show(self, frame):

        cv2.imshow(
            config.WINDOW_NAME,
            frame
        )