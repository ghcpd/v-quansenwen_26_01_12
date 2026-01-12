import pytest
from src.background_job import DataProcessor


def test_async_processing_completion():
    """
    Tests that the background job completes successfully.

    Instead of waiting a fixed time (which is flaky), the test waits on the
    producer's `wait` method which deterministically blocks until the worker
    signals completion.
    """
    processor = DataProcessor()
    processor.process_data("test_item")

    # Wait up to 500ms for the background work to finish. If the background
    # thread doesn't complete within that time the test fails — this keeps the
    # test fast while removing timing brittleness.
    assert processor.wait(timeout=0.5), "background job did not finish in time"
    assert processor.result == "Processed: test_item"
