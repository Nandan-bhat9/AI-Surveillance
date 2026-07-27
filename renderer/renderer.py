"""
Renderer Module

Responsible for drawing bounding boxes, threat overlays, and FPS metrics on OpenCV frames.
"""

import cv2
import config


class Renderer:

    def draw_detection(self, frame, detection):
        """Draw bounding box and class label on frame."""
        x1, y1, x2, y2 = detection.x1, detection.y1, detection.x2, detection.y2

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            config.BOX_COLOR,
            config.BOX_THICKNESS,
        )

        label = f"{detection.class_name} {detection.confidence:.2f}"
        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            config.FONT_SCALE,
            config.TEXT_COLOR,
            config.FONT_THICKNESS,
        )

    def draw_fps(self, frame, fps):
        """Draw FPS counter on top-left of frame."""
        cv2.putText(
            frame,
            f"FPS : {fps}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2,
        )

    def draw_device(self, frame):
        """Draw device hardware accelerator name (CUDA/CPU)."""
        cv2.putText(
            frame,
            f"Device : {config.DEVICE.upper()}",
            (20, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 0),
            2,
        )

    def draw_camera_name(self, frame, name="Camera 1"):
        """Draw camera identifier name."""
        cv2.putText(
            frame,
            name,
            (20, 105),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2,
        )

    def draw_threat(self, frame, threat):
        """Draw threat level badge and warning text overlay."""
        if threat is None:
            return

        if threat.level == "CRITICAL":
            color = (0, 0, 255)
        elif threat.level == "HIGH":
            color = (0, 140, 255)
        elif threat.level == "MEDIUM":
            color = (0, 255, 255)
        else:
            color = (0, 255, 0)

        cv2.putText(
            frame,
            f"Threat : {threat.level}",
            (20, 140),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            color,
            2,
        )

        cv2.putText(
            frame,
            threat.reason,
            (20, 170),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2,
        )

    def show(self, frame):
        """Display image frame in OpenCV desktop GUI window."""
        cv2.imshow(config.WINDOW_NAME, frame)