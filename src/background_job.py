import threading
import time
import random

class DataProcessor:
    """
    Process data in a background thread.

    Fix for flakiness:
    - Uses a threading.Event to signal completion so callers/tests can wait
      deterministically instead of relying on fixed sleeps.
    - Protects shared state with a lock.
    """
    def __init__(self):
        self.result = None
        self._processing = False
        self._done_event = threading.Event()
        self._thread = None
        self._lock = threading.Lock()

    def process_data(self, data):
        """Start processing in a background (daemon) thread and return immediately."""
        with self._lock:
            # reset state for a new job
            self.result = None
            self._processing = True
            self._done_event.clear()

            thread = threading.Thread(target=self._worker, args=(data,), daemon=True)
            self._thread = thread
            thread.start()

    def _worker(self, data):
        """Background worker; sets an Event on completion."""
        # Simulate processing time between 50ms and 150ms (kept for realism)
        processing_time = random.uniform(0.05, 0.15)
        time.sleep(processing_time)

        with self._lock:
            self.result = f"Processed: {data}"
            self._processing = False
            self._done_event.set()

    def wait_for_completion(self, timeout=None):
        """Block until the current job is complete or timeout expires.

        Returns True if the job completed, False on timeout.
        """
        return self._done_event.wait(timeout)

    def is_processing(self):
        """Return whether a job is currently in progress."""
        with self._lock:
            return self._processing
