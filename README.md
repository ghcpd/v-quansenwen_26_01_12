# Project Simulation

This project provides a small, realistic codebase with background work and cached reads.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

Run the test suite using pytest:

```bash
python -m pytest
```

## Project Overview

The project consists of two main modules:

1.  `src/background_job.py`: A module for processing data in background threads.
2.  `src/user_flags.py`: A service for managing user feature flags with caching.

## Fixes for flaky tests ✅

- `DataProcessor` now uses a `threading.Event` (`wait_done(timeout)`) to let callers wait deterministically for completion instead of relying on fragile `time.sleep()` calls. This removes timing-based race conditions in tests.
- `FlagManager.set_flag` now invalidates the cache entry for the updated flag so reads after a write reflect the new value immediately, preventing stale-cache-related flakiness.

These changes preserve the original behavior while making tests deterministic and robust. To run tests locally without pytest installed, use the provided `run_tests.py` lightweight runner.


