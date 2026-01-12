import threading
import time
import random

class DataProcessor:
    """
    Process data in a background thread to avoid blocking the main execution.

    This class exposes a `wait` method that blocks until the background work
    completes. Tests should use `wait(...)` instead of fixed sleeps to avoid
    flaky timing-dependent assertions.
    """
    def __init__(self):
        self.result = None
        self._processing = False
        self._thread = None
        # An Event used to signal when the background work is finished. This
        # provides deterministic synchronization for tests and callers.
        self._done = threading.Event()

    def process_data(self, data):
        """
        Starts processing data in a background thread.
        """
        self._processing = True
        # Clear the event before starting new work.
        self._done.clear()
        self._thread = threading.Thread(target=self._worker, args=(data,))
        self._thread.daemon = True
        self._thread.start()

    def _worker(self, data):
        """
        Simulates a workload that takes a variable amount of time.
        """
        # Simulate processing time between 50ms and 150ms
        processing_time = random.uniform(0.05, 0.15)
        time.sleep(processing_time)

        self.result = f"Processed: {data}"
        self._processing = False
        # Signal completion so callers/tests can wait deterministically.
        self._done.set()

    def wait(self, timeout=None):
        """
        Wait for the background work to finish and return True if it completed
        before the timeout, or False otherwise.
        """
        return self._done.wait(timeout)

    @property
    def is_processing(self):
        return self._processing
