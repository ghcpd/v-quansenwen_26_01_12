import time
import random
import threading

class FlagManager:
    """
    Manages feature flags with an in-memory cache for performance.

    Fix for flakiness:
    - Make set_flag write-through (update cache immediately) so readers see
      the new value deterministically.
    - Protects shared state with a lock to be safe under concurrency.
    - Keeps simulated persistence latency **after** the in-memory update so
      tests/clients are not exposed to timing races.
    """
    def __init__(self):
        self._flags = {}
        self._cache = {}
        # Short TTL (Time To Live) for cache to balance freshness and performance
        self._cache_ttl = 0.02  # 20ms
        self._lock = threading.RLock()

    def set_flag(self, name, value):
        """Update a feature flag and the cache (write-through).

        The simulated write latency is applied after the in-memory update so
        callers observing the FlagManager get consistent, deterministic reads.
        """
        now = time.time()
        with self._lock:
            # Update source of truth and cache atomically
            self._flags[name] = value
            self._cache[name] = (value, now)

        # Simulate persistence latency **after** updating in-memory state
        write_latency = random.uniform(0.001, 0.05)
        time.sleep(write_latency)

    def get_flag(self, name):
        """Retrieve a feature flag using cache if fresh; thread-safe."""
        now = time.time()
        with self._lock:
            # Check cache first
            if name in self._cache:
                val, timestamp = self._cache[name]
                # If cache is still valid (within TTL), return it
                if now - timestamp < self._cache_ttl:
                    return val

            # Cache miss or expired: fetch from "source of truth"
            val = self._flags.get(name)
            # Update cache
            self._cache[name] = (val, now)
            return val
