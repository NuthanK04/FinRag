import time
from collections import OrderedDict
from threading import RLock


class TTLCache:

    def __init__(self, max_size=256, ttl=300):
        self.max_size = max_size
        self.ttl = ttl
        self.store = OrderedDict()
        self.lock = RLock()
        self.hits = 0
        self.misses = 0

    def get(self, key):
        with self.lock:
            if key not in self.store:
                self.misses += 1
                return None

            value, expires = self.store[key]

            if time.monotonic() >= expires:
                del self.store[key]
                self.misses += 1
                return None

            self.store.move_to_end(key)
            self.hits += 1
            return value

    def set(self, key, value):
        with self.lock:
            self.store[key] = (
                value,
                time.monotonic() + self.ttl,
            )
            self.store.move_to_end(key)

            while len(self.store) > self.max_size:
                self.store.popitem(last=False)

    def clear(self):
        with self.lock:
            self.store.clear()
            self.hits = 0
            self.misses = 0

    def stats(self):
        with self.lock:
            total = self.hits + self.misses

            return {
                "entries": len(self.store),
                "hits": self.hits,
                "misses": self.misses,
                "hit_rate": round(
                    self.hits / total * 100, 2
                ) if total else 0,
                "max_size": self.max_size,
                "ttl_seconds": self.ttl,
            }


embedding_cache = TTLCache(max_size=256, ttl=3600)
retrieval_cache = TTLCache(max_size=64, ttl=300)
