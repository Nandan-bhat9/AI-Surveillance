"""
Camera Manager

Manages multiple camera streams.
"""

from camera.stream import CameraStream


class CameraManager:

    def __init__(self):

        self.cameras = {}

    def add_camera(self, name, source):

        self.cameras[name] = CameraStream(source)

    def read_all(self):

        frames = []

        for name, camera in self.cameras.items():

            frame = camera.read()

            if frame is not None:

                frames.append(
                    (name, frame)
                )

        return frames
    def release_all(self):

        for camera in self.cameras.values():

            camera.release()