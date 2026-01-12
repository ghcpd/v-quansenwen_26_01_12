import threading
import time
import random

class DataProcessor:
    """
    Process data in a background thread to avoid blocking the main execution.

    This class exposes a `wait_for_completion` method which allows callers
    (and tests) to deterministically wait for the background work to finish
    instead of relying on fixed `sleep()` durations.
    """
    def __init__(self):
        self.result = None
        self._processing = False
        # Event to signal completion to callers/tests
        self._done_event = threading.Event()
        self._thread = None

    def process_data(self, data):
        """
        Starts processing data in a background thread. Clears the completion
        event so each call can be awaited independently.
        """
        self._processing = True
        self._done_event.clear()
        self._thread = threading.Thread(target=self._worker, args=(data,), daemon=True)
        self._thread.start()

    def wait_for_completion(self, timeout=None):
        """
        Waits until the worker signals completion or the optional timeout elapses.
        Returns True if completed, False on timeout.
        """
        return self._done_event.wait(timeout)

    def _worker(self, data):
        """
        Simulates a workload that takes a variable amount of time.
        """
        # Simulate processing time between 50ms and 150ms
        processing_time = random.uniform(0.05, 0.15)
        time.sleep(processing_time)

        self.result = f"Processed: {data}"
        self._processing = False
        # Signal completion to any waiter
        self._done_event.set()
