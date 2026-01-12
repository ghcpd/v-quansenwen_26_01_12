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

## Flaky-test fixes

- Background jobs now expose a `wait(timeout)` method and use a `threading.Event` to signal completion. Tests should use `wait(...)` instead of fixed `sleep` calls so they don't depend on timing.
- The flag manager updates its in-memory cache when a flag is set, removing a short race where a stale cached value could be returned after an update.

These changes make the tests deterministic while preserving the original behavior.


