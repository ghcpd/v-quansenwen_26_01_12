import pytest
from src.background_job import DataProcessor

def test_async_processing_completion():
    """
    Tests that the background job completes successfully.
    
    Instead of using a fixed sleep (which is flaky when processing time is variable),
    we now wait on the threading.Event that signals completion. This ensures 100%
    deterministic behavior regardless of how long processing takes.
    """
    processor = DataProcessor()
    processor.process_data("test_item")
    
    # Wait deterministically for the job to finish (with a generous timeout)
    # The event will be signaled as soon as processing completes
    completed = processor.wait_for_completion(timeout=5.0)
    
    assert completed, "Processing did not complete within timeout"
    assert processor.result == "Processed: test_item"
