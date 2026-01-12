import pytest
from src.background_job import DataProcessor

def test_async_processing_completion():
    """
    Tests that the background job completes successfully using the
    deterministic `wait_for_completion` API instead of fixed sleeps.
    """
    processor = DataProcessor()
    processor.process_data("test_item")

    # Wait deterministically (timeout to avoid hanging if something goes wrong)
    assert processor.wait_for_completion(timeout=1), "Background job did not complete in time"
    assert processor.result == "Processed: test_item"
