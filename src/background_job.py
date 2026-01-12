import threading
import time
import random

class DataProcessor:
    """
    Process data in a background thread to avoid blocking the main execution.
    """
    def __init__(self):
        self.result = None
        self._processing = False
        # Use Event for deterministic synchronization instead of relying on sleep times
        self._completed = threading.Event()

    def process_data(self, data):
        """
        Starts processing data in a background thread.
        """
        self._processing = True
        self._completed.clear()
        thread = threading.Thread(target=self._worker, args=(data,))
        thread.start()

    def _worker(self, data):
        """
        Simulates a workload that takes a variable amount of time.
        """
        # Simulate processing time between 50ms and 150ms
        processing_time = random.uniform(0.05, 0.15)
        time.sleep(processing_time)
        
        self.result = f"Processed: {data}"
        self._processing = False
        # Signal that processing is complete
        self._completed.set()
    
    def wait_for_completion(self, timeout=None):
        """
        Waits for the background job to complete.
        Returns True if completed, False if timeout occurred.
        """
        return self._completed.wait(timeout=timeout)
