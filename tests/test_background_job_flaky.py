import time
import pytest
from src.background_job import DataProcessor

def test_async_processing_completion():
    """
    Tests that the background job completes successfully.
    """
    processor = DataProcessor()
    processor.process_data("test_item")
    
    # Wait for the job to finish
    processor.completed.wait(timeout=1.0)
    
    assert processor.result == "Processed: test_item"
