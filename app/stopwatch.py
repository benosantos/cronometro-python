import time


class Stopwatch:
    def __init__(self):
        self._start_time = None
        self._elapsed_time = 0.0
        self._running = False

    @property
    def running(self):
        return self._running

    @property
    def elapsed(self):
        if self._running:
            return self._elapsed_time + (
                time.perf_counter() - self._start_time
            )

        return self._elapsed_time

    def start(self):
        if self._running:
            return

        self._start_time = time.perf_counter()
        self._running = True

    def pause(self):
        if not self._running:
            return

        self._elapsed_time += (
            time.perf_counter() - self._start_time
        )

        self._start_time = None
        self._running = False

    def reset(self):
        self._start_time = None
        self._elapsed_time = 0.0
        self._running = False

    def get_time(self):
        return self.elapsed
