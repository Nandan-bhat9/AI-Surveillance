"""
camera/stream.py

Handles:
- Webcam
- Video File
- RTSP Stream
"""

import cv2
import time


class CameraStream:

    def __init__(self, source=0):

        self.source = source
        self.cap = None

        self.connect()

    def connect(self):

        self.cap = cv2.VideoCapture(self.source)

        if not self.cap.isOpened():
            raise Exception(f"Unable to open video source: {self.source}")

    def read(self):

        success, frame = self.cap.read()

        if not success:

            print("Frame lost... Reconnecting")

            self.cap.release()

            time.sleep(2)

            self.connect()

            success, frame = self.cap.read()

            if not success:
                return None

        return frame

    def is_open(self):

        return self.cap.isOpened()

    def release(self):

        if self.cap:
            self.cap.release()