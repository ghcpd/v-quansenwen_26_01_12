import threading
import time
import random

class DataProcessor:
    """
    Process data in a background thread to avoid blocking the main execution.

    This class provides a deterministic way for tests to wait for completion
    using `wait_done(timeout)`, avoiding fragile time.sleep-based waits.
    """
    def __init__(self):
        self.result = None
        self._processing = False
        # Event used to signal completion to callers (tests) deterministically
        self._done_event = threading.Event()
        self._thread = None

    def process_data(self, data):
        """
        Starts processing data in a background thread.
        """
        self._processing = True
        # Clear any previous done state and start a new worker
        self._done_event.clear()
        self._thread = threading.Thread(target=self._worker, args=(data,))
        self._thread.start()

    def wait_done(self, timeout=None):
        """
        Waits for the background processing to complete.
        Returns True if finished within timeout, False otherwise.
        """
        return self._done_event.wait(timeout=timeout)

    def _worker(self, data):
        """
        Simulates a workload that takes a variable amount of time.
        """
        # Simulate processing time between 50ms and 150ms
        processing_time = random.uniform(0.05, 0.15)
        time.sleep(processing_time)
        
        self.result = f"Processed: {data}"
        self._processing = False
        # Signal completion to any waiters
        self._done_event.set()
