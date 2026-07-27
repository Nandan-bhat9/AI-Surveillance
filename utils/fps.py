"""
FPS Counter Utility
"""

import time


class FPSCounter:

    def __init__(self):
        self.prev_time = time.time()
        self.fps = 0

    def update(self):
        """Calculate and return smoothed integer FPS."""
        current = time.time()
        delta = current - self.prev_time
        self.fps = 1 / delta if delta > 0 else 0
        self.prev_time = current
        return int(self.fps)