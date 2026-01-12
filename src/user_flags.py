import time
import random
import threading

class FlagManager:
    """
    Manages feature flags with an in-memory cache for performance.
    """
    def __init__(self):
        self._flags = {}
        self._cache = {}
        # Short TTL (Time To Live) for cache to balance freshness and performance
        self._cache_ttl = 0.02  # 20ms
        # Use a lock to ensure thread-safe cache invalidation
        self._lock = threading.Lock()

    def set_flag(self, name, value):
        """
        Updates a feature flag and invalidates the cache for this flag.
        This ensures subsequent reads get the new value immediately.
        """
        # Simulate some latency in the persistence layer (e.g., database write)
        # Latency varies between 1ms and 50ms
        write_latency = random.uniform(0.001, 0.05)
        time.sleep(write_latency)
        
        with self._lock:
            self._flags[name] = value
            # Invalidate cache for this flag on update to ensure consistency
            if name in self._cache:
                del self._cache[name]


    def get_flag(self, name):
        """
        Retrieves a feature flag, using cache if available and fresh.
        """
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
