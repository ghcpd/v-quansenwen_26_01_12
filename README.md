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

## What I changed (test-flakiness fixes) ✅

- `DataProcessor` (`src/background_job.py`): added an explicit `Event`-based
  completion API (`wait_for_completion`) and a lock to remove timing races
  instead of relying on fixed `sleep()` in tests.

- `FlagManager` (`src/user_flags.py`): made `set_flag` write-through and
  thread-safe (updates the cache immediately). Simulated persistence
  latency remains but is applied after the in-memory update so reads are
  deterministic.

These changes preserve the original behavior (background processing and
cache TTL) while removing timing-dependent flakes.

## Project Overview

The project consists of two main modules:

1.  `src/background_job.py`: A module for processing data in background threads.
2.  `src/user_flags.py`: A service for managing user feature flags with caching.


