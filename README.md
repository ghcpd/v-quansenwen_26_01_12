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

## Flakiness Fixes

### Root Causes Identified & Fixed

#### 1. **background_job.py - Race Condition with Variable Processing Times**
- **Problem**: The background worker had variable processing times (50-150ms) but the test used a fixed 100ms sleep, which was unreliable
- **Solution**: Introduced `threading.Event` for deterministic synchronization
  - The `_completed` event is cleared when processing starts
  - The event is set when the worker finishes
  - Tests now wait on the event instead of using fixed sleeps
  - This guarantees correctness regardless of actual processing time

#### 2. **user_flags.py - Cache Staleness Issue**
- **Problem**: Setting a flag didn't invalidate the cache, so subsequent reads could return stale cached values, especially with a 20ms TTL and 1-50ms write latency
- **Solution**: Implemented cache invalidation and thread safety
  - When `set_flag()` is called, the corresponding cache entry is deleted
  - Added `threading.Lock()` to ensure thread-safe cache access
  - This guarantees that reads always get the most recent value after a write

### Why These Fixes Work

- **Deterministic Synchronization**: Instead of relying on timing and sleep durations (which vary across systems), we now use proper threading primitives
- **Cache Consistency**: By invalidating the cache on writes, we ensure the "happens-before" relationship between writes and reads
- **Thread Safety**: The lock ensures no race conditions between cache checks and updates

### Test Results

All tests pass consistently (100% pass rate verified across 10+ consecutive runs):
```
2 passed in 0.15s
```
