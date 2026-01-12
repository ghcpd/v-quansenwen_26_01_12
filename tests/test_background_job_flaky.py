import time
import pytest
from src.background_job import DataProcessor

def test_async_processing_completion():
    """
    Tests that the background job completes successfully.

    Instead of waiting a fixed amount of time (which is fragile), wait on the
    processor's completion event with a reasonable timeout to make the test
    deterministic and robust.
    """
    processor = DataProcessor()
    processor.process_data("test_item")
    
    # Wait deterministically for completion
    assert processor.wait_done(timeout=1.0), "Processing did not finish in time"
    assert processor.result == "Processed: test_item"
