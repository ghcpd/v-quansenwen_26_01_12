import pytest
from src.background_job import DataProcessor

def test_async_processing_completion():
    """Tests that the background job completes successfully (deterministically)."""
    processor = DataProcessor()
    processor.process_data("test_item")

    # Wait deterministically for completion instead of using a fixed sleep
    assert processor.wait_for_completion(timeout=0.5), "background job did not complete in time"
    assert processor.result == "Processed: test_item"
