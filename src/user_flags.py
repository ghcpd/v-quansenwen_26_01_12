import time
import random

class FlagManager:
    """
    Manages feature flags with an in-memory cache for performance.

    The original implementation allowed a brief window where a recently-set
    flag would not be visible because an earlier cached value remained fresh.
    To make reads consistent after writes we update the cache on `set_flag`
    so subsequent `get_flag` calls reflect the latest value immediately.
    """
    def __init__(self):
        self._flags = {}
        self._cache = {}
        # Short TTL (Time To Live) for cache to balance freshness and performance
        self._cache_ttl = 0.02  # 20ms

    def set_flag(self, name, value):
        """
        Updates a feature flag.
        
        This method simulates write latency but also updates the in-memory
        cache so readers see the new value immediately; that removes a race
        between cache freshness and persistence latency that caused flakes in
        tests.
        """
        # Simulate some latency in the persistence layer (e.g., database write)
        # Latency varies between 1ms and 50ms
        write_latency = random.uniform(0.001, 0.05)
        time.sleep(write_latency)

        self._flags[name] = value
        # Keep the cache consistent with the source of truth so reads after
        # a write are deterministic.
        self._cache[name] = (value, time.time())


    def get_flag(self, name):
        """
        Retrieves a feature flag, using cache if available and fresh.
        """
        now = time.time()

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
