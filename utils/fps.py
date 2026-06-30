import time


class FPSCounter:

    def __init__(self):

        self.prev_time = time.time()

        self.fps = 0

    def update(self):

        current = time.time()

        self.fps = 1 / (current - self.prev_time)

        self.prev_time = current

        return int(self.fps)