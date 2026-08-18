"""
Renderer Module

Responsible for drawing bounding boxes, threat overlays, and FPS metrics on OpenCV frames.
"""

import time

import cv2
import config


class Renderer:

    def draw_detection(self, frame, detection):
        """Draw bounding box and class label on frame.

        For clip-level detections (e.g. ``class_name == 'violence'``) there is
        no spatial bounding box.  Instead a full-width alert banner is rendered
        at the top of the frame so the operator sees a clear visual cue.
        """
        if detection.class_name == "violence":
            self._draw_violence_banner(frame, detection.confidence)
            return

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

    def _draw_violence_banner(self, frame, confidence: float):
        """Draw a flashing red full-width banner for violence detections."""
        h, w = frame.shape[:2]
        banner_h = max(40, int(h * 0.08))

        # Alternate between two reds at ~4 Hz for a flashing effect
        banner_color = (0, 0, 220) if int(time.time() * 4) % 2 == 0 else (0, 0, 150)
        cv2.rectangle(frame, (0, 0), (w, banner_h), banner_color, -1)

        text = f"VIOLENCE DETECTED  |  {confidence * 100:.1f}%  confidence"
        cv2.putText(
            frame,
            text,
            (12, int(banner_h * 0.68)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (255, 255, 255),
            2,
            cv2.LINE_AA,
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