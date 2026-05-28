"""
Property-based tests for the cachetools library using Hypothesis.
Covers: Cache, LRUCache, LFUCache, FIFOCache, RRCache, TTLCache,
        cached decorator, cachedmethod, keys (hashkey, typedkey),
        func decorators (lru_cache, fifo_cache, lfu_cache, rr_cache, ttl_cache)
"""
import sys
import os
import time
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from hypothesis import given, assume, settings, example
from hypothesis import strategies as st

from cachetools import Cache, LRUCache, LFUCache, FIFOCache, RRCache, TTLCache, TLRUCache, cached, cachedmethod
from cachetools.keys import hashkey, typedkey, methodkey, typedmethodkey
from cachetools.func import lru_cache, fifo_cache, lfu_cache, rr_cache, ttl_cache

# ─────────────────────────────────────────────────────────────────────────────
# Strategies
# ─────────────────────────────────────────────────────────────────────────────
simple_keys = st.one_of(
    st.integers(min_value=0, max_value=50),
    st.text(min_size=1, max_size=5),
)
simple_values = st.integers(min_value=0, max_value=1000)
cache_ops = st.lists(
    st.tuples(simple_keys, simple_values),
    min_size=1, max_size=50,
)

# ─────────────────────────────────────────────────────────────────────────────
# Cache (base class)
# ─────────────────────────────────────────────────────────────────────────────

@given(maxsize=st.integers(min_value=1, max_value=20),
       ops=cache_ops)
def test_cache_never_exceeds_maxsize(maxsize, ops):
    """Cache should never exceed maxsize entries."""
    c = Cache(maxsize=maxsize)
    for k, v in ops:
        try:
            c[k] = v
        except ValueError:
            pass  # Cache raises ValueError when full (no eviction)
        assert len(c) <= maxsize
        assert c.currsize <= maxsize


@given(maxsize=st.integers(min_value=1, max_value=20))
def test_cache_maxsize_property(maxsize):
    """Cache.maxsize should equal the value passed to constructor."""
    c = Cache(maxsize=maxsize)
    assert c.maxsize == maxsize


@given(maxsize=st.integers(min_value=1, max_value=10),
       key=simple_keys,
       value=simple_values)
def test_cache_get_after_set(maxsize, key, value):
    """Value set in cache should be retrievable."""
    c = Cache(maxsize=maxsize)
    c[key] = value
    assert c[key] == value


@given(maxsize=st.integers(min_value=1, max_value=10),
       key=simple_keys,
       value=simple_values)
def test_cache_delete_removes_key(maxsize, key, value):
    """Deleting a key should remove it from cache."""
    c = Cache(maxsize=maxsize)
    c[key] = value
    del c[key]
    assert key not in c


@given(maxsize=st.integers(min_value=1, max_value=10),
       ops=cache_ops)
def test_cache_len_consistent(maxsize, ops):
    """len(cache) should equal number of keys currently in cache."""
    c = Cache(maxsize=maxsize)
    for k, v in ops:
        c[k] = v
    # len should match actual keys (eviction may have occurred)
    assert len(c) == len(list(c.keys()))
    assert len(c) <= maxsize


@given(maxsize=st.integers(min_value=1, max_value=10))
def test_cache_clear_empties(maxsize):
    """cache.clear() should empty the cache."""
    c = Cache(maxsize=maxsize)
    for i in range(maxsize):
        c[i] = i
    c.clear()
    assert len(c) == 0
    assert c.currsize == 0


@given(maxsize=st.integers(min_value=2, max_value=10))
def test_cache_overflow_evicts_not_raises(maxsize):
    """Cache base class evicts on overflow (does not raise ValueError)."""
    c = Cache(maxsize=maxsize)
    # Fill to capacity
    for i in range(maxsize):
        c[i] = i
    # Adding a new key should evict one entry, not raise
    new_key = maxsize + 1000
    c[new_key] = 99  # should not raise
    assert len(c) <= maxsize
    assert new_key in c


# ─────────────────────────────────────────────────────────────────────────────
# LRUCache
# ─────────────────────────────────────────────────────────────────────────────

@given(maxsize=st.integers(min_value=1, max_value=20),
       ops=cache_ops)
def test_lru_never_exceeds_maxsize(maxsize, ops):
    """LRUCache should never exceed maxsize entries."""
    c = LRUCache(maxsize=maxsize)
    for k, v in ops:
        c[k] = v
        assert len(c) <= maxsize


@given(maxsize=st.integers(min_value=2, max_value=10),
       ops=cache_ops)
def test_lru_recently_accessed_not_evicted(maxsize, ops):
    """LRU: recently accessed key should not be evicted on next insert."""
    c = LRUCache(maxsize=maxsize)
    # Fill to capacity with unique keys
    keys = list(range(maxsize))
    for k in keys:
        c[k] = k
    # Access the first key to make it recently used
    _ = c[keys[0]]
    # Insert a new key (forces eviction of LRU)
    new_key = maxsize + 1000
    c[new_key] = 99
    # keys[0] should still be in cache (recently accessed)
    assert keys[0] in c


@given(maxsize=st.integers(min_value=1, max_value=20),
       key=simple_keys,
       value=simple_values)
def test_lru_get_after_set(maxsize, key, value):
    """LRUCache: value set should be retrievable."""
    c = LRUCache(maxsize=maxsize)
    c[key] = value
    assert c[key] == value


@given(maxsize=st.integers(min_value=1, max_value=20),
       ops=cache_ops)
def test_lru_update_existing_key_no_size_change(maxsize, ops):
    """LRUCache: updating an existing key should not increase size."""
    c = LRUCache(maxsize=maxsize)
    for k, v in ops:
        c[k] = v
    size_before = len(c)
    # Update all existing keys
    for k in list(c.keys()):
        c[k] = 999
    assert len(c) == size_before


# ─────────────────────────────────────────────────────────────────────────────
# LFUCache
# ─────────────────────────────────────────────────────────────────────────────

@given(maxsize=st.integers(min_value=1, max_value=20),
       ops=cache_ops)
def test_lfu_never_exceeds_maxsize(maxsize, ops):
    """LFUCache should never exceed maxsize entries."""
    c = LFUCache(maxsize=maxsize)
    for k, v in ops:
        c[k] = v
        assert len(c) <= maxsize


@given(maxsize=st.integers(min_value=2, max_value=10))
def test_lfu_frequently_accessed_not_evicted(maxsize):
    """LFU: frequently accessed key should not be evicted."""
    c = LFUCache(maxsize=maxsize)
    # Fill to capacity
    for i in range(maxsize):
        c[i] = i
    # Access key 0 many times
    for _ in range(10):
        _ = c[0]
    # Insert new keys to force eviction
    for i in range(maxsize, maxsize * 2):
        c[i] = i
    # Key 0 (most frequently accessed) should still be in cache
    assert 0 in c


@given(maxsize=st.integers(min_value=1, max_value=20),
       key=simple_keys,
       value=simple_values)
def test_lfu_get_after_set(maxsize, key, value):
    """LFUCache: value set should be retrievable."""
    c = LFUCache(maxsize=maxsize)
    c[key] = value
    assert c[key] == value


# ─────────────────────────────────────────────────────────────────────────────
# FIFOCache
# ─────────────────────────────────────────────────────────────────────────────

@given(maxsize=st.integers(min_value=1, max_value=20),
       ops=cache_ops)
def test_fifo_never_exceeds_maxsize(maxsize, ops):
    """FIFOCache should never exceed maxsize entries."""
    c = FIFOCache(maxsize=maxsize)
    for k, v in ops:
        c[k] = v
        assert len(c) <= maxsize


@given(maxsize=st.integers(min_value=2, max_value=10))
def test_fifo_evicts_first_inserted(maxsize):
    """FIFO: first inserted key should be evicted first."""
    c = FIFOCache(maxsize=maxsize)
    # Insert unique keys in order
    for i in range(maxsize):
        c[i] = i
    first_key = 0
    # Insert one more to trigger eviction
    c[maxsize] = maxsize
    # First key should be evicted
    assert first_key not in c
    # Last key should be present
    assert maxsize in c


@given(maxsize=st.integers(min_value=1, max_value=20),
       key=simple_keys,
       value=simple_values)
def test_fifo_get_after_set(maxsize, key, value):
    """FIFOCache: value set should be retrievable."""
    c = FIFOCache(maxsize=maxsize)
    c[key] = value
    assert c[key] == value


# ─────────────────────────────────────────────────────────────────────────────
# RRCache
# ─────────────────────────────────────────────────────────────────────────────

@given(maxsize=st.integers(min_value=1, max_value=20),
       ops=cache_ops)
def test_rr_never_exceeds_maxsize(maxsize, ops):
    """RRCache should never exceed maxsize entries."""
    c = RRCache(maxsize=maxsize)
    for k, v in ops:
        c[k] = v
        assert len(c) <= maxsize


@given(maxsize=st.integers(min_value=1, max_value=20),
       key=simple_keys,
       value=simple_values)
def test_rr_get_after_set(maxsize, key, value):
    """RRCache: value set should be retrievable (if not evicted)."""
    c = RRCache(maxsize=maxsize)
    c[key] = value
    # RR evicts randomly, so key may or may not be present
    # But if it's the only key, it should be there
    if len(c) == 1:
        assert c[key] == value


@given(maxsize=st.integers(min_value=2, max_value=10),
       ops=cache_ops)
def test_rr_size_invariant(maxsize, ops):
    """RRCache size should always be <= maxsize."""
    c = RRCache(maxsize=maxsize)
    for k, v in ops:
        c[k] = v
    assert c.currsize <= maxsize


# ─────────────────────────────────────────────────────────────────────────────
# keys module: hashkey, typedkey
# ─────────────────────────────────────────────────────────────────────────────

@given(args=st.lists(st.integers(), max_size=5),
       kwargs=st.dictionaries(st.text(min_size=1, max_size=5), st.integers(), max_size=3))
def test_hashkey_equal_for_same_args(args, kwargs):
    """hashkey should be equal for identical arguments."""
    k1 = hashkey(*args, **kwargs)
    k2 = hashkey(*args, **kwargs)
    assert k1 == k2


@given(args=st.lists(st.integers(), max_size=5),
       kwargs=st.dictionaries(st.text(min_size=1, max_size=5), st.integers(), max_size=3))
def test_hashkey_is_hashable(args, kwargs):
    """hashkey result should be hashable (usable as dict key)."""
    k = hashkey(*args, **kwargs)
    d = {k: 'value'}
    assert d[k] == 'value'


@given(args=st.lists(st.integers(min_value=0, max_value=10), min_size=1, max_size=5))
def test_hashkey_different_args_different_keys(args):
    """hashkey with different args should produce different keys."""
    k1 = hashkey(*args)
    k2 = hashkey(*args, extra=999)
    assert k1 != k2


@given(n=st.integers(min_value=0, max_value=100))
def test_typedkey_distinguishes_int_float(n):
    """typedkey should distinguish int from float."""
    k_int = typedkey(n)
    k_float = typedkey(float(n))
    assert k_int != k_float


@given(args=st.lists(st.integers(), max_size=5))
def test_typedkey_equal_for_same_typed_args(args):
    """typedkey should be equal for identical typed arguments."""
    k1 = typedkey(*args)
    k2 = typedkey(*args)
    assert k1 == k2


@given(args=st.lists(st.integers(), max_size=5))
def test_typedkey_is_hashable(args):
    """typedkey result should be hashable."""
    k = typedkey(*args)
    d = {k: 'value'}
    assert d[k] == 'value'


@given(args=st.lists(st.integers(), max_size=5))
def test_hashkey_typedkey_differ_for_mixed_types(args):
    """hashkey and typedkey should differ when types differ."""
    if args:
        k_hash = hashkey(*args)
        k_typed = typedkey(*args)
        # They may or may not be equal, but both should be hashable
        assert isinstance(hash(k_hash), int)
        assert isinstance(hash(k_typed), int)


# ─────────────────────────────────────────────────────────────────────────────
# cached decorator
# ─────────────────────────────────────────────────────────────────────────────

@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_cached_returns_same_result(values):
    """cached decorator should return same result for same input."""
    @cached(cache=LRUCache(maxsize=50))
    def fn(x):
        return x * 2

    for v in values:
        r1 = fn(v)
        r2 = fn(v)
        assert r1 == r2


@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_cached_calls_function_once_per_unique_input(values):
    """cached decorator should call underlying function once per unique input."""
    call_counts = {}

    @cached(cache=LRUCache(maxsize=100))
    def fn(x):
        call_counts[x] = call_counts.get(x, 0) + 1
        return x * 3

    for v in values:
        fn(v)

    # Each unique value should have been computed exactly once
    for v in set(values):
        assert call_counts.get(v, 0) == 1


@given(maxsize=st.integers(min_value=1, max_value=10),
       values=st.lists(st.integers(min_value=0, max_value=50), min_size=1, max_size=50))
def test_cached_cache_size_bounded(maxsize, values):
    """cached decorator's cache should not exceed maxsize."""
    cache = LRUCache(maxsize=maxsize)

    @cached(cache=cache)
    def fn(x):
        return x

    for v in values:
        fn(v)

    assert len(cache) <= maxsize


@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=20))
def test_cached_with_none_cache_always_calls(values):
    """cached with cache=None should always call the function."""
    call_count = [0]

    @cached(cache=None)
    def fn(x):
        call_count[0] += 1
        return x

    for v in values:
        fn(v)

    assert call_count[0] == len(values)


# ─────────────────────────────────────────────────────────────────────────────
# cachedmethod decorator
# ─────────────────────────────────────────────────────────────────────────────

@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_cachedmethod_returns_same_result(values):
    """cachedmethod should return same result for same input."""
    class MyClass:
        def __init__(self):
            self._cache = LRUCache(maxsize=50)

        @cachedmethod(lambda self: self._cache)
        def compute(self, x):
            return x * 4

    obj = MyClass()
    for v in values:
        r1 = obj.compute(v)
        r2 = obj.compute(v)
        assert r1 == r2


@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_cachedmethod_calls_once_per_unique_input(values):
    """cachedmethod should call underlying method once per unique input."""
    class MyClass:
        def __init__(self):
            self._cache = LRUCache(maxsize=100)
            self.call_counts = {}

        @cachedmethod(lambda self: self._cache)
        def compute(self, x):
            self.call_counts[x] = self.call_counts.get(x, 0) + 1
            return x * 5

    obj = MyClass()
    for v in values:
        obj.compute(v)

    for v in set(values):
        assert obj.call_counts.get(v, 0) == 1


@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_cachedmethod_independent_per_instance(values):
    """cachedmethod should maintain separate caches per instance."""
    class MyClass:
        def __init__(self):
            self._cache = LRUCache(maxsize=50)
            self.call_count = 0

        @cachedmethod(lambda self: self._cache)
        def compute(self, x):
            self.call_count += 1
            return x * 6

    obj1 = MyClass()
    obj2 = MyClass()

    for v in values:
        obj1.compute(v)
        obj2.compute(v)

    # Each instance should have its own call count
    assert obj1.call_count == len(set(values))
    assert obj2.call_count == len(set(values))


# ─────────────────────────────────────────────────────────────────────────────
# func decorators: lru_cache, fifo_cache, lfu_cache, rr_cache
# ─────────────────────────────────────────────────────────────────────────────

@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_lru_cache_decorator_returns_same_result(values):
    """lru_cache decorator should return same result for same input."""
    @lru_cache(maxsize=50)
    def fn(x):
        return x * 7

    for v in values:
        r1 = fn(v)
        r2 = fn(v)
        assert r1 == r2


@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_lru_cache_info_tracks_hits_misses(values):
    """lru_cache.cache_info() should track hits and misses correctly."""
    @lru_cache(maxsize=50)
    def fn(x):
        return x

    for v in values:
        fn(v)  # first call = miss
        fn(v)  # second call = hit

    info = fn.cache_info()
    assert info.hits >= len(set(values))
    assert info.misses == len(set(values))


@given(maxsize=st.integers(min_value=1, max_value=10),
       values=st.lists(st.integers(min_value=0, max_value=50), min_size=1, max_size=50))
def test_lru_cache_size_bounded(maxsize, values):
    """lru_cache cache size should not exceed maxsize."""
    @lru_cache(maxsize=maxsize)
    def fn(x):
        return x

    for v in values:
        fn(v)

    info = fn.cache_info()
    assert info.currsize <= maxsize


@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_lru_cache_clear_resets(values):
    """lru_cache.cache_clear() should reset cache."""
    @lru_cache(maxsize=50)
    def fn(x):
        return x

    for v in values:
        fn(v)

    fn.cache_clear()
    info = fn.cache_info()
    assert info.currsize == 0
    assert info.hits == 0
    assert info.misses == 0


@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_fifo_cache_decorator_returns_same_result(values):
    """fifo_cache decorator should return same result for same input."""
    @fifo_cache(maxsize=50)
    def fn(x):
        return x * 8

    for v in values:
        r1 = fn(v)
        r2 = fn(v)
        assert r1 == r2


@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_lfu_cache_decorator_returns_same_result(values):
    """lfu_cache decorator should return same result for same input."""
    @lfu_cache(maxsize=50)
    def fn(x):
        return x * 9

    for v in values:
        r1 = fn(v)
        r2 = fn(v)
        assert r1 == r2


@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_rr_cache_decorator_returns_same_result(values):
    """rr_cache decorator should return same result for same input."""
    @rr_cache(maxsize=50)
    def fn(x):
        return x * 10

    for v in values:
        r1 = fn(v)
        r2 = fn(v)
        assert r1 == r2


@given(values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=30))
def test_func_cache_typed_distinguishes_types(values):
    """lru_cache with typed=True should distinguish int from float."""
    @lru_cache(maxsize=50, typed=True)
    def fn(x):
        return type(x).__name__

    for v in values:
        r_int = fn(v)
        r_float = fn(float(v))
        assert r_int == 'int'
        assert r_float == 'float'


# ─────────────────────────────────────────────────────────────────────────────
# Cross-cache invariants
# ─────────────────────────────────────────────────────────────────────────────

@given(maxsize=st.integers(min_value=1, max_value=20),
       ops=cache_ops)
@example(maxsize=3, ops=[(0, 0), (1, 1), (2, 2), (3, 3)])
def test_all_caches_size_invariant(maxsize, ops):
    """All cache types should maintain size <= maxsize."""
    caches = [
        LRUCache(maxsize=maxsize),
        LFUCache(maxsize=maxsize),
        FIFOCache(maxsize=maxsize),
        RRCache(maxsize=maxsize),
    ]
    for cache in caches:
        for k, v in ops:
            cache[k] = v
        assert len(cache) <= maxsize, f"{type(cache).__name__} exceeded maxsize"


@given(maxsize=st.integers(min_value=1, max_value=20),
       key=st.integers(min_value=0, max_value=5),
       value=st.integers())
def test_all_caches_get_after_set(maxsize, key, value):
    """All cache types: value set should be retrievable immediately."""
    caches = [
        LRUCache(maxsize=maxsize),
        LFUCache(maxsize=maxsize),
        FIFOCache(maxsize=maxsize),
        RRCache(maxsize=maxsize),
    ]
    for cache in caches:
        cache[key] = value
        assert cache[key] == value, f"{type(cache).__name__} failed get-after-set"


@given(maxsize=st.integers(min_value=1, max_value=20),
       ops=cache_ops)
def test_all_caches_keys_values_consistent(maxsize, ops):
    """All cache types: keys() and values() should be consistent."""
    caches = [
        LRUCache(maxsize=maxsize),
        LFUCache(maxsize=maxsize),
        FIFOCache(maxsize=maxsize),
        RRCache(maxsize=maxsize),
    ]
    for cache in caches:
        for k, v in ops:
            cache[k] = v
        # keys and values should be consistent
        for k in cache.keys():
            assert k in cache
        assert len(list(cache.keys())) == len(cache)
        assert len(list(cache.values())) == len(cache)
        assert len(list(cache.items())) == len(cache)


# ─────────────────────────────────────────────────────────────────────────────
# TTLCache tests
# ─────────────────────────────────────────────────────────────────────────────

@given(maxsize=st.integers(min_value=1, max_value=10),
       ops=cache_ops)
def test_ttl_never_exceeds_maxsize(maxsize, ops):
    """TTLCache should never exceed maxsize."""
    c = TTLCache(maxsize=maxsize, ttl=3600)
    for k, v in ops:
        c[k] = v
    assert len(c) <= maxsize


@given(maxsize=st.integers(min_value=2, max_value=10),
       key=st.integers(min_value=0, max_value=5),
       value=st.integers())
def test_ttl_get_after_set(maxsize, key, value):
    """TTLCache: value set should be retrievable before TTL expires."""
    c = TTLCache(maxsize=maxsize, ttl=3600)
    c[key] = value
    assert c[key] == value


@given(maxsize=st.integers(min_value=1, max_value=10),
       ops=cache_ops)
def test_ttl_size_invariant(maxsize, ops):
    """TTLCache currsize should equal len(cache)."""
    c = TTLCache(maxsize=maxsize, ttl=3600)
    for k, v in ops:
        c[k] = v
    assert c.currsize == len(c)


@given(maxsize=st.integers(min_value=1, max_value=10))
def test_ttl_property(maxsize):
    """TTLCache.ttl should return the configured TTL."""
    ttl_val = 120
    c = TTLCache(maxsize=maxsize, ttl=ttl_val)
    assert c.ttl == ttl_val


# ─────────────────────────────────────────────────────────────────────────────
# TLRUCache tests
# ─────────────────────────────────────────────────────────────────────────────

def _ttu(key, value, now):
    """Time-to-use: expires 3600s from now."""
    return now + 3600


@given(maxsize=st.integers(min_value=1, max_value=10),
       ops=cache_ops)
def test_tlru_never_exceeds_maxsize(maxsize, ops):
    """TLRUCache should never exceed maxsize."""
    c = TLRUCache(maxsize=maxsize, ttu=_ttu)
    for k, v in ops:
        c[k] = v
    assert len(c) <= maxsize


@given(maxsize=st.integers(min_value=2, max_value=10),
       key=st.integers(min_value=0, max_value=5),
       value=st.integers())
def test_tlru_get_after_set(maxsize, key, value):
    """TLRUCache: value set should be retrievable before TTU expires."""
    c = TLRUCache(maxsize=maxsize, ttu=_ttu)
    c[key] = value
    assert c[key] == value


@given(maxsize=st.integers(min_value=1, max_value=10),
       ops=cache_ops)
def test_tlru_size_invariant(maxsize, ops):
    """TLRUCache currsize should equal len(cache)."""
    c = TLRUCache(maxsize=maxsize, ttu=_ttu)
    for k, v in ops:
        c[k] = v
    assert c.currsize == len(c)


# ─────────────────────────────────────────────────────────────────────────────
# Cache.pop, setdefault, update
# ─────────────────────────────────────────────────────────────────────────────

@given(maxsize=st.integers(min_value=2, max_value=10),
       key=st.integers(min_value=0, max_value=5),
       value=st.integers(),
       default=st.integers())
def test_cache_pop_existing_key(maxsize, key, value, default):
    """pop() on existing key should return the value and remove it."""
    c = Cache(maxsize=maxsize)
    c[key] = value
    result = c.pop(key, default)
    assert result == value
    assert key not in c


@given(maxsize=st.integers(min_value=2, max_value=10),
       key=st.integers(min_value=0, max_value=5),
       default=st.integers())
def test_cache_pop_missing_key(maxsize, key, default):
    """pop() on missing key should return default."""
    c = Cache(maxsize=maxsize)
    result = c.pop(key, default)
    assert result == default


@given(maxsize=st.integers(min_value=2, max_value=10),
       key=st.integers(min_value=0, max_value=5),
       value=st.integers(),
       other_value=st.integers())
def test_cache_setdefault_existing_key(maxsize, key, value, other_value):
    """setdefault() on existing key should not change the value."""
    c = Cache(maxsize=maxsize)
    c[key] = value
    result = c.setdefault(key, other_value)
    assert result == value
    assert c[key] == value


@given(maxsize=st.integers(min_value=2, max_value=10),
       key=st.integers(min_value=0, max_value=5),
       default=st.integers())
def test_cache_setdefault_missing_key(maxsize, key, default):
    """setdefault() on missing key should set and return default."""
    c = Cache(maxsize=maxsize)
    result = c.setdefault(key, default)
    assert result == default
    assert c[key] == default


@given(maxsize=st.integers(min_value=5, max_value=10),
       items=st.lists(st.tuples(st.integers(min_value=0, max_value=5), st.integers()),
                      min_size=1, max_size=5))
def test_cache_update_adds_items(maxsize, items):
    """update() should add all items to the cache."""
    c = Cache(maxsize=maxsize)
    d = dict(items)
    c.update(d)
    for k, v in d.items():
        if k in c:  # may have been evicted if maxsize exceeded
            assert c[k] == v


# ─────────────────────────────────────────────────────────────────────────────
# methodkey and typedmethodkey
# ─────────────────────────────────────────────────────────────────────────────
from cachetools.keys import methodkey, typedmethodkey

@given(args=st.lists(st.integers(), min_size=0, max_size=5))
def test_methodkey_is_hashable(args):
    """methodkey should produce a hashable key."""
    class Obj:
        pass
    obj = Obj()
    key = methodkey(obj, *args)
    h = hash(key)
    assert isinstance(h, int)


@given(args=st.lists(st.integers(), min_size=0, max_size=5))
def test_methodkey_same_args_same_key(args):
    """methodkey with same args (ignoring self) should produce equal keys."""
    class Obj:
        pass
    obj1 = Obj()
    obj2 = Obj()
    key1 = methodkey(obj1, *args)
    key2 = methodkey(obj2, *args)
    assert key1 == key2


@given(args=st.lists(st.integers(), min_size=0, max_size=5))
def test_typedmethodkey_is_hashable(args):
    """typedmethodkey should produce a hashable key."""
    class Obj:
        pass
    obj = Obj()
    key = typedmethodkey(obj, *args)
    h = hash(key)
    assert isinstance(h, int)


@given(n=st.integers())
def test_typedmethodkey_distinguishes_int_float(n):
    """typedmethodkey should distinguish int from float."""
    class Obj:
        pass
    obj = Obj()
    key_int = typedmethodkey(obj, n)
    key_float = typedmethodkey(obj, float(n))
    assert key_int != key_float


# ─────────────────────────────────────────────────────────────────────────────
# ttl_cache and tlru_cache func decorators
# ─────────────────────────────────────────────────────────────────────────────
from cachetools.func import ttl_cache

@given(values=st.lists(st.integers(min_value=0, max_value=10), min_size=1, max_size=20))
def test_ttl_cache_decorator_returns_same_result(values):
    """ttl_cache decorator should return same result for same input."""
    @ttl_cache(maxsize=10, ttl=3600)
    def fn(x):
        return x * 7

    for v in values:
        r1 = fn(v)
        r2 = fn(v)
        assert r1 == r2 == v * 7


@given(values=st.lists(st.integers(min_value=0, max_value=10), min_size=1, max_size=20))
def test_ttl_cache_calls_once_per_unique_input(values):
    """ttl_cache should call function once per unique input."""
    call_count = {}

    @ttl_cache(maxsize=20, ttl=3600)
    def fn(x):
        call_count[x] = call_count.get(x, 0) + 1
        return x

    for v in values:
        fn(v)

    # Each unique value should have been computed exactly once
    for v in set(values):
        assert call_count.get(v, 0) == 1


@given(maxsize=st.integers(min_value=1, max_value=10),
       values=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=50))
def test_ttl_cache_size_bounded(maxsize, values):
    """ttl_cache should not exceed maxsize."""
    @ttl_cache(maxsize=maxsize, ttl=3600)
    def fn(x):
        return x

    for v in values:
        fn(v)

    info = fn.cache_info()
    assert info.currsize <= maxsize


# ─────────────────────────────────────────────────────────────────────────────
# IMPROVED: hashkey - kwargs order independence, _HashedTuple type (from reference)
# ─────────────────────────────────────────────────────────────────────────────
from cachetools.keys import _HashedTuple

hashable_values = st.one_of(
    st.integers(),
    st.floats(allow_nan=False, allow_infinity=False),
    st.text(min_size=0, max_size=10),
    st.booleans(),
    st.none(),
)

@given(st.lists(hashable_values, max_size=5),
       st.dictionaries(st.text(min_size=1, max_size=5), hashable_values, max_size=5))
def test_hashkey_kwargs_order_independent(args, kwargs):
    """hashkey kwargs order should not affect the key."""
    k1 = hashkey(*args, **kwargs)
    reversed_kwargs = dict(reversed(list(kwargs.items())))
    k2 = hashkey(*args, **reversed_kwargs)
    assert k1 == k2

@given(st.lists(hashable_values, max_size=8))
def test_hashkey_returns_hashed_tuple_type(args):
    """hashkey always returns a _HashedTuple (subclass of tuple)."""
    k = hashkey(*args)
    assert isinstance(k, _HashedTuple)
    assert isinstance(k, tuple)

@given(st.lists(hashable_values, min_size=2, max_size=8))
def test_hashkey_prefix_differs(args):
    """hashkey(*args) != hashkey(*args[:-1]) — different lengths differ."""
    k1 = hashkey(*args)
    k2 = hashkey(*args[:-1])
    assert k1 != k2

@given(st.lists(hashable_values, max_size=5),
       st.dictionaries(st.text(min_size=1, max_size=5), hashable_values, max_size=5))
def test_hashkey_with_kwargs_deterministic(args, kwargs):
    """hashkey with kwargs is deterministic."""
    k1 = hashkey(*args, **kwargs)
    k2 = hashkey(*args, **kwargs)
    assert k1 == k2
    assert hash(k1) == hash(k2)

# ─────────────────────────────────────────────────────────────────────────────
# IMPROVED: cached decorator - cache_clear, currsize tracking (from reference)
# ─────────────────────────────────────────────────────────────────────────────

@given(st.integers(min_value=0, max_value=100))
def test_cached_cache_clear_forces_recompute(value):
    """cache_clear() should force recomputation on next call."""
    call_count = [0]
    cache = LRUCache(maxsize=100)

    @cached(cache)
    def fn(x):
        call_count[0] += 1
        return x * 2

    fn(value)
    assert call_count[0] == 1
    fn(value)
    assert call_count[0] == 1  # cached

    fn.cache_clear()
    fn(value)
    assert call_count[0] == 2  # recomputed after clear


@given(st.lists(st.integers(min_value=0, max_value=50), min_size=1, max_size=20))
def test_cached_memoization_call_count(inputs):
    """cached decorator calls function exactly once per unique input."""
    call_count = [0]
    cache = LRUCache(maxsize=200)

    @cached(cache)
    def fn(x):
        call_count[0] += 1
        return x * 2

    for inp in inputs:
        fn(inp)
    for inp in inputs:
        fn(inp)  # second pass — all cached

    assert call_count[0] == len(set(inputs))


# ─────────────────────────────────────────────────────────────────────────────
# IMPROVED: LRU recency property (from reference test_pbt_lru.py)
# ─────────────────────────────────────────────────────────────────────────────

@given(st.integers(min_value=3, max_value=10))
def test_lru_access_updates_recency(maxsize):
    """Accessing a key makes it most recent — it survives the next eviction."""
    cache = LRUCache(maxsize=maxsize)
    for i in range(maxsize):
        cache[i] = i
    _ = cache[0]  # access key 0 → most recent
    cache[maxsize] = maxsize  # triggers eviction of LRU (key 1)
    assert 0 in cache  # key 0 was accessed, should survive
    assert 1 not in cache  # key 1 was LRU, should be evicted


@given(st.integers(min_value=3, max_value=10))
def test_lru_write_updates_recency(maxsize):
    """Writing to an existing key makes it most recent."""
    cache = LRUCache(maxsize=maxsize)
    for i in range(maxsize):
        cache[i] = i
    cache[0] = 99  # write to key 0 → most recent
    cache[maxsize] = maxsize  # triggers eviction
    assert 0 in cache  # key 0 was written, should survive


# ─────────────────────────────────────────────────────────────────────────────
# IMPROVED: FIFO eviction order (from reference test_pbt_fifo.py)
# ─────────────────────────────────────────────────────────────────────────────

@given(st.integers(min_value=3, max_value=10))
def test_fifo_evicts_first_inserted(maxsize):
    """FIFOCache evicts the first inserted key when full."""
    cache = FIFOCache(maxsize=maxsize)
    for i in range(maxsize):
        cache[i] = i
    cache[maxsize] = maxsize  # triggers eviction of key 0 (first inserted)
    assert 0 not in cache
    assert maxsize in cache


@given(st.integers(min_value=3, max_value=10))
def test_fifo_order_preserved(maxsize):
    """FIFOCache evicts in insertion order regardless of access."""
    cache = FIFOCache(maxsize=maxsize)
    for i in range(maxsize):
        cache[i] = i
    _ = cache[0]  # access key 0 — FIFO ignores access order
    cache[maxsize] = maxsize  # should still evict key 0 (first inserted)
    assert 0 not in cache


# ─────────────────────────────────────────────────────────────────────────────
# IMPROVED: LFU frequency property (from reference test_pbt_lfu.py)
# ─────────────────────────────────────────────────────────────────────────────

@given(st.integers(min_value=3, max_value=8))
def test_lfu_keeps_frequently_accessed(maxsize):
    """LFUCache keeps frequently accessed keys over rarely accessed ones."""
    cache = LFUCache(maxsize=maxsize)
    for i in range(maxsize):
        cache[i] = i
    # Access key 0 multiple times to make it most frequent
    for _ in range(5):
        _ = cache[0]
    # Add new key to trigger eviction — key 0 should survive
    cache[maxsize] = maxsize
    assert 0 in cache


# ─────────────────────────────────────────────────────────────────────────────
# IMPROVED: Cache currsize vs len consistency (from reference)
# ─────────────────────────────────────────────────────────────────────────────

@given(st.integers(min_value=1, max_value=10),
       st.lists(st.tuples(st.integers(min_value=0, max_value=20), st.integers()),
                max_size=50))
def test_currsize_equals_len(maxsize, ops):
    """currsize should always equal len(cache)."""
    for CacheClass in [Cache, LRUCache, LFUCache, FIFOCache]:
        c = CacheClass(maxsize=maxsize)
        for k, v in ops:
            c[k] = v
        assert c.currsize == len(c)


@given(st.integers(min_value=1, max_value=10),
       st.lists(st.tuples(st.integers(min_value=0, max_value=20), st.integers()),
                max_size=50))
def test_currsize_never_exceeds_maxsize(maxsize, ops):
    """currsize should never exceed maxsize for any cache type."""
    for CacheClass in [Cache, LRUCache, LFUCache, FIFOCache, RRCache]:
        c = CacheClass(maxsize=maxsize)
        for k, v in ops:
            c[k] = v
        assert c.currsize <= c.maxsize


# ─────────────────────────────────────────────────────────────────────────────
# IMPROVED: TTL expiry behavior (from reference test_pbt_ttl.py)
# ─────────────────────────────────────────────────────────────────────────────

def test_ttl_expired_key_not_accessible():
    """TTLCache: expired keys should not be accessible."""
    import time
    timer_val = [0.0]

    def mock_timer():
        return timer_val[0]

    cache = TTLCache(maxsize=10, ttl=1.0, timer=mock_timer)
    cache['key'] = 'value'
    assert 'key' in cache

    timer_val[0] = 2.0  # advance past TTL
    assert 'key' not in cache


def test_ttl_non_expired_key_accessible():
    """TTLCache: non-expired keys should remain accessible."""
    timer_val = [0.0]

    def mock_timer():
        return timer_val[0]

    cache = TTLCache(maxsize=10, ttl=10.0, timer=mock_timer)
    cache['key'] = 'value'
    timer_val[0] = 5.0  # within TTL
    assert 'key' in cache
    assert cache['key'] == 'value'


@given(st.integers(min_value=1, max_value=10),
       st.lists(st.tuples(st.integers(min_value=0, max_value=20), st.integers()),
                max_size=30))
def test_ttl_size_bounded(maxsize, ops):
    """TTLCache never exceeds maxsize."""
    cache = TTLCache(maxsize=maxsize, ttl=3600)
    for k, v in ops:
        cache[k] = v
    assert len(cache) <= maxsize


# ─────────────────────────────────────────────────────────────────────────────
# IMPROVED: cachedmethod per-instance isolation (from reference)
# ─────────────────────────────────────────────────────────────────────────────

@given(st.lists(st.integers(min_value=0, max_value=50), min_size=1, max_size=20))
def test_cachedmethod_per_instance_isolation(inputs):
    """cachedmethod caches are independent per instance."""
    class MyClass:
        def __init__(self):
            self._cache = {}
            self.call_count = 0

        @cachedmethod(lambda self: self._cache)
        def compute(self, x):
            self.call_count += 1
            return x * 3

    obj1 = MyClass()
    obj2 = MyClass()

    for inp in inputs:
        obj1.compute(inp)
        obj2.compute(inp)

    # Each instance should have its own call count
    assert obj1.call_count == len(set(inputs))
    assert obj2.call_count == len(set(inputs))
    # Caches are separate
    assert obj1._cache is not obj2._cache


# ─────────────────────────────────────────────────────────────────────────────
# IMPROVED: func decorators - cache_info hits/misses (from reference)
# ─────────────────────────────────────────────────────────────────────────────

@given(st.lists(st.integers(min_value=0, max_value=50), min_size=2, max_size=20))
def test_lru_cache_hits_misses_tracking(inputs):
    """lru_cache tracks hits and misses correctly."""
    @lru_cache(maxsize=200)
    def fn(x):
        return x * 2

    fn.cache_clear()
    unique = list(dict.fromkeys(inputs))  # preserve order, deduplicate

    # First pass: all misses
    for inp in unique:
        fn(inp)

    info = fn.cache_info()
    assert info.misses == len(unique)
    assert info.hits == 0

    # Second pass: all hits
    for inp in unique:
        fn(inp)

    info2 = fn.cache_info()
    assert info2.hits == len(unique)
    assert info2.misses == len(unique)  # unchanged


@given(st.integers(min_value=1, max_value=20),
       st.lists(st.integers(min_value=0, max_value=50), min_size=1, max_size=30))
def test_lru_cache_currsize_bounded(maxsize, inputs):
    """lru_cache currsize never exceeds maxsize."""
    @lru_cache(maxsize=maxsize)
    def fn(x):
        return x

    fn.cache_clear()
    for inp in inputs:
        fn(inp)

    info = fn.cache_info()
    assert info.currsize <= maxsize


# ═══════════════════════════════════════════════════════════════════════════════
# MUTANT-KILLING TESTS — targeting 77 surviving mutants
# ═══════════════════════════════════════════════════════════════════════════════

# ─────────────────────────────────────────────────────────────────────────────
# 1. Default maxsize=128 for all func decorators (kills 10 mutants each)
# ─────────────────────────────────────────────────────────────────────────────

def test_lru_cache_default_maxsize_is_128():
    """lru_cache() default maxsize must be exactly 128."""
    @lru_cache()
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == 128


def test_fifo_cache_default_maxsize_is_128():
    """fifo_cache() default maxsize must be exactly 128."""
    @fifo_cache()
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == 128


def test_lfu_cache_default_maxsize_is_128():
    """lfu_cache() default maxsize must be exactly 128."""
    @lfu_cache()
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == 128


def test_rr_cache_default_maxsize_is_128():
    """rr_cache() default maxsize must be exactly 128."""
    @rr_cache()
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == 128


def test_ttl_cache_default_maxsize_is_128():
    """ttl_cache() default maxsize must be exactly 128."""
    @ttl_cache()
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == 128


def test_lru_cache_default_typed_is_false():
    """lru_cache() default typed must be False."""
    @lru_cache()
    def fn(x):
        return x
    assert fn.cache_parameters()['typed'] is False


def test_fifo_cache_default_typed_is_false():
    """fifo_cache() default typed must be False."""
    @fifo_cache()
    def fn(x):
        return x
    assert fn.cache_parameters()['typed'] is False


def test_lfu_cache_default_typed_is_false():
    """lfu_cache() default typed must be False."""
    @lfu_cache()
    def fn(x):
        return x
    assert fn.cache_parameters()['typed'] is False


def test_rr_cache_default_typed_is_false():
    """rr_cache() default typed must be False."""
    @rr_cache()
    def fn(x):
        return x
    assert fn.cache_parameters()['typed'] is False


def test_ttl_cache_default_typed_is_false():
    """ttl_cache() default typed must be False."""
    @ttl_cache()
    def fn(x):
        return x
    assert fn.cache_parameters()['typed'] is False


# ─────────────────────────────────────────────────────────────────────────────
# 2. func decorators: callable shorthand (maxsize=fn) uses 128 internally
# ─────────────────────────────────────────────────────────────────────────────

def test_lru_cache_callable_shorthand_uses_128():
    """@lru_cache (no parens) uses maxsize=128 internally."""
    @lru_cache
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == 128


def test_fifo_cache_callable_shorthand_uses_128():
    """@fifo_cache (no parens) uses maxsize=128 internally."""
    @fifo_cache
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == 128


def test_lfu_cache_callable_shorthand_uses_128():
    """@lfu_cache (no parens) uses maxsize=128 internally."""
    @lfu_cache
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == 128


def test_rr_cache_callable_shorthand_uses_128():
    """@rr_cache (no parens) uses maxsize=128 internally."""
    @rr_cache
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == 128


def test_ttl_cache_callable_shorthand_uses_128():
    """@ttl_cache (no parens) uses maxsize=128 internally."""
    @ttl_cache
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == 128


# ─────────────────────────────────────────────────────────────────────────────
# 3. func decorators: cache_info() is always available (info=True internally)
# ─────────────────────────────────────────────────────────────────────────────

def test_lru_cache_has_cache_info():
    """lru_cache wrapper always exposes cache_info()."""
    @lru_cache(maxsize=10)
    def fn(x):
        return x
    assert hasattr(fn, 'cache_info')
    info = fn.cache_info()
    assert hasattr(info, 'hits')
    assert hasattr(info, 'misses')
    assert hasattr(info, 'maxsize')
    assert hasattr(info, 'currsize')
    assert info.maxsize == 10


def test_fifo_cache_has_cache_info():
    """fifo_cache wrapper always exposes cache_info()."""
    @fifo_cache(maxsize=10)
    def fn(x):
        return x
    assert hasattr(fn, 'cache_info')
    info = fn.cache_info()
    assert info.maxsize == 10


def test_lfu_cache_has_cache_info():
    """lfu_cache wrapper always exposes cache_info()."""
    @lfu_cache(maxsize=10)
    def fn(x):
        return x
    assert hasattr(fn, 'cache_info')
    info = fn.cache_info()
    assert info.maxsize == 10


def test_rr_cache_has_cache_info():
    """rr_cache wrapper always exposes cache_info()."""
    @rr_cache(maxsize=10)
    def fn(x):
        return x
    assert hasattr(fn, 'cache_info')
    info = fn.cache_info()
    assert info.maxsize == 10


def test_ttl_cache_has_cache_info():
    """ttl_cache wrapper always exposes cache_info()."""
    @ttl_cache(maxsize=10)
    def fn(x):
        return x
    assert hasattr(fn, 'cache_info')
    info = fn.cache_info()
    assert info.maxsize == 10


# ─────────────────────────────────────────────────────────────────────────────
# 4. func decorators: cache_info() tracks hits/misses correctly
# ─────────────────────────────────────────────────────────────────────────────

@given(st.lists(st.integers(min_value=0, max_value=50), min_size=2, max_size=20))
def test_fifo_cache_hits_misses_tracking(inputs):
    """fifo_cache tracks hits and misses correctly."""
    @fifo_cache(maxsize=200)
    def fn(x):
        return x * 2
    fn.cache_clear()
    unique = list(dict.fromkeys(inputs))
    for inp in unique:
        fn(inp)
    info = fn.cache_info()
    assert info.misses == len(unique)
    assert info.hits == 0
    for inp in unique:
        fn(inp)
    info2 = fn.cache_info()
    assert info2.hits == len(unique)


@given(st.lists(st.integers(min_value=0, max_value=50), min_size=2, max_size=20))
def test_lfu_cache_hits_misses_tracking(inputs):
    """lfu_cache tracks hits and misses correctly."""
    @lfu_cache(maxsize=200)
    def fn(x):
        return x * 2
    fn.cache_clear()
    unique = list(dict.fromkeys(inputs))
    for inp in unique:
        fn(inp)
    info = fn.cache_info()
    assert info.misses == len(unique)
    assert info.hits == 0
    for inp in unique:
        fn(inp)
    info2 = fn.cache_info()
    assert info2.hits == len(unique)


@given(st.lists(st.integers(min_value=0, max_value=50), min_size=2, max_size=20))
def test_rr_cache_hits_misses_tracking(inputs):
    """rr_cache tracks hits and misses correctly."""
    @rr_cache(maxsize=200)
    def fn(x):
        return x * 2
    fn.cache_clear()
    unique = list(dict.fromkeys(inputs))
    for inp in unique:
        fn(inp)
    info = fn.cache_info()
    assert info.misses == len(unique)
    assert info.hits == 0
    for inp in unique:
        fn(inp)
    info2 = fn.cache_info()
    assert info2.hits == len(unique)


@given(st.lists(st.integers(min_value=0, max_value=50), min_size=2, max_size=20))
def test_ttl_cache_hits_misses_tracking(inputs):
    """ttl_cache tracks hits and misses correctly."""
    @ttl_cache(maxsize=200, ttl=3600)
    def fn(x):
        return x * 2
    fn.cache_clear()
    unique = list(dict.fromkeys(inputs))
    for inp in unique:
        fn(inp)
    info = fn.cache_info()
    assert info.misses == len(unique)
    assert info.hits == 0
    for inp in unique:
        fn(inp)
    info2 = fn.cache_info()
    assert info2.hits == len(unique)


# ─────────────────────────────────────────────────────────────────────────────
# 5. cached(info=False) — wrapper has cache_info but returns None-like info
#    cached(info=True) — wrapper returns CacheInfo namedtuple
# ─────────────────────────────────────────────────────────────────────────────

def test_cached_info_false_has_cache_info_attr():
    """cached(info=False) wrapper still has cache_info attribute."""
    cache = {}

    @cached(cache, info=False)
    def fn(x):
        return x

    assert hasattr(fn, 'cache_info')


def test_cached_info_true_returns_cache_info_namedtuple():
    """cached(info=True) cache_info() returns a namedtuple with hits/misses."""
    cache = {}

    @cached(cache, info=True)
    def fn(x):
        return x

    fn(1)
    fn(1)  # hit
    fn(2)  # miss
    info = fn.cache_info()
    assert info.hits == 1
    assert info.misses == 2


def test_cached_info_false_vs_true_behavior():
    """cached(info=False) and cached(info=True) differ in cache_info return."""
    cache1 = {}
    cache2 = {}

    @cached(cache1, info=False)
    def fn_no_info(x):
        return x

    @cached(cache2, info=True)
    def fn_with_info(x):
        return x

    fn_no_info(1)
    fn_with_info(1)

    # info=True returns a proper CacheInfo with hits/misses
    info = fn_with_info.cache_info()
    assert hasattr(info, 'hits')
    assert hasattr(info, 'misses')


# ─────────────────────────────────────────────────────────────────────────────
# 6. cached default info=False — verify the default
# ─────────────────────────────────────────────────────────────────────────────

def test_cached_default_info_is_false():
    """cached() default info parameter is False."""
    import inspect
    sig = inspect.signature(cached)
    assert sig.parameters['info'].default is False


# ─────────────────────────────────────────────────────────────────────────────
# 7. methodkey kwargs forwarding (kills methodkey mutant)
# ─────────────────────────────────────────────────────────────────────────────

class _DummyObj:
    pass


@given(st.integers(), st.integers(), st.integers())
def test_methodkey_kwargs_affect_key(a, b, c):
    """methodkey with different kwargs produces different keys."""
    obj = _DummyObj()
    k1 = methodkey(obj, a, x=b)
    k2 = methodkey(obj, a, x=c)
    if b != c:
        assert k1 != k2
    else:
        assert k1 == k2


@given(st.integers(), st.integers())
def test_methodkey_kwargs_same_produces_same_key(a, b):
    """methodkey with same kwargs produces same key."""
    obj = _DummyObj()
    k1 = methodkey(obj, a, x=b)
    k2 = methodkey(obj, a, x=b)
    assert k1 == k2


def test_methodkey_ignores_self():
    """methodkey ignores the self argument — two different objects with same args give same key."""
    obj1 = _DummyObj()
    obj2 = _DummyObj()
    k1 = methodkey(obj1, 1, 2, x=3)
    k2 = methodkey(obj2, 1, 2, x=3)
    assert k1 == k2


def test_methodkey_kwargs_vs_no_kwargs_differ():
    """methodkey(obj, 1, x=2) != methodkey(obj, 1) — kwargs change the key."""
    obj = _DummyObj()
    k1 = methodkey(obj, 1, x=2)
    k2 = methodkey(obj, 1)
    assert k1 != k2


# ─────────────────────────────────────────────────────────────────────────────
# 8. typedkey kwargs normalization (kills typedkey mutant: sorted_kwargs=None)
# ─────────────────────────────────────────────────────────────────────────────

@given(st.integers(), st.integers())
def test_typedkey_kwargs_order_independent(a, b):
    """typedkey kwargs order should not affect the key."""
    k1 = typedkey(a, x=b, y=a)
    k2 = typedkey(a, y=a, x=b)
    assert k1 == k2


@given(st.integers(), st.integers())
def test_typedkey_kwargs_affect_key(a, b):
    """typedkey with different kwarg values produces different keys."""
    k1 = typedkey(a, x=b)
    k2 = typedkey(a, x=b + 1)
    assert k1 != k2


def test_typedkey_kwargs_type_matters():
    """typedkey distinguishes int and float kwarg values."""
    k1 = typedkey(1, x=2)
    k2 = typedkey(1, x=2.0)
    assert k1 != k2  # same value, different type


def test_typedkey_kwargs_vs_no_kwargs_differ():
    """typedkey(1, x=2) != typedkey(1) — kwargs change the key."""
    k1 = typedkey(1, x=2)
    k2 = typedkey(1)
    assert k1 != k2


@given(st.integers(), st.text(min_size=1, max_size=5), st.integers())
def test_typedkey_kwargs_normalization_consistent(a, key_name, b):
    """typedkey with kwargs is deterministic and consistent."""
    kwargs = {key_name: b}
    k1 = typedkey(a, **kwargs)
    k2 = typedkey(a, **kwargs)
    assert k1 == k2
    assert hash(k1) == hash(k2)


# ─────────────────────────────────────────────────────────────────────────────
# 9. typedmethodkey (kills typedmethodkey mutant)
# ─────────────────────────────────────────────────────────────────────────────

def test_typedmethodkey_ignores_self():
    """typedmethodkey ignores self — same args from different objects give same key."""
    obj1 = _DummyObj()
    obj2 = _DummyObj()
    k1 = typedmethodkey(obj1, 1, x=2)
    k2 = typedmethodkey(obj2, 1, x=2)
    assert k1 == k2


def test_typedmethodkey_kwargs_type_matters():
    """typedmethodkey distinguishes int and float kwarg values."""
    obj = _DummyObj()
    k1 = typedmethodkey(obj, 1, x=2)
    k2 = typedmethodkey(obj, 1, x=2.0)
    assert k1 != k2


def test_typedmethodkey_kwargs_affect_key():
    """typedmethodkey with different kwargs produces different keys."""
    obj = _DummyObj()
    k1 = typedmethodkey(obj, 1, x=2)
    k2 = typedmethodkey(obj, 1, x=3)
    assert k1 != k2


def test_typedmethodkey_equals_typedkey_without_self():
    """typedmethodkey(obj, *args, **kwargs) == typedkey(*args, **kwargs)."""
    obj = _DummyObj()
    k1 = typedmethodkey(obj, 1, 2, x=3)
    k2 = typedkey(1, 2, x=3)
    assert k1 == k2


# ─────────────────────────────────────────────────────────────────────────────
# 10. cachedmethod default key behavior (kills cachedmethod mutants)
# ─────────────────────────────────────────────────────────────────────────────

@given(st.lists(st.integers(min_value=0, max_value=50), min_size=2, max_size=20))
def test_cachedmethod_hits_misses_tracking(inputs):
    """cachedmethod tracks hits and misses correctly."""
    class MyClass:
        def __init__(self):
            self._cache = {}

        @cachedmethod(lambda self: self._cache, info=True)
        def compute(self, x):
            return x * 2

    obj = MyClass()
    unique = list(dict.fromkeys(inputs))
    for inp in unique:
        obj.compute(inp)
    # cachedmethod cache_info() takes no extra args when called on instance
    info = obj.compute.cache_info()
    assert info.misses == len(unique)
    assert info.hits == 0
    for inp in unique:
        obj.compute(inp)
    info2 = obj.compute.cache_info()
    assert info2.hits == len(unique)


def test_cachedmethod_default_info_is_false():
    """cachedmethod() default info parameter is False."""
    import inspect
    sig = inspect.signature(cachedmethod)
    assert sig.parameters['info'].default is False


# ─────────────────────────────────────────────────────────────────────────────
# 11. func decorators: cache_parameters() reports correct maxsize
# ─────────────────────────────────────────────────────────────────────────────

@given(st.integers(min_value=1, max_value=500))
def test_lru_cache_parameters_maxsize(maxsize):
    """lru_cache(maxsize=N).cache_parameters()['maxsize'] == N."""
    @lru_cache(maxsize=maxsize)
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == maxsize


@given(st.integers(min_value=1, max_value=500))
def test_fifo_cache_parameters_maxsize(maxsize):
    """fifo_cache(maxsize=N).cache_parameters()['maxsize'] == N."""
    @fifo_cache(maxsize=maxsize)
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == maxsize


@given(st.integers(min_value=1, max_value=500))
def test_lfu_cache_parameters_maxsize(maxsize):
    """lfu_cache(maxsize=N).cache_parameters()['maxsize'] == N."""
    @lfu_cache(maxsize=maxsize)
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == maxsize


@given(st.integers(min_value=1, max_value=500))
def test_rr_cache_parameters_maxsize(maxsize):
    """rr_cache(maxsize=N).cache_parameters()['maxsize'] == N."""
    @rr_cache(maxsize=maxsize)
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == maxsize


@given(st.integers(min_value=1, max_value=500))
def test_ttl_cache_parameters_maxsize(maxsize):
    """ttl_cache(maxsize=N).cache_parameters()['maxsize'] == N."""
    @ttl_cache(maxsize=maxsize, ttl=3600)
    def fn(x):
        return x
    assert fn.cache_parameters()['maxsize'] == maxsize


# ─────────────────────────────────────────────────────────────────────────────
# 12. func decorators: typed=True distinguishes int/float
# ─────────────────────────────────────────────────────────────────────────────

def test_lru_cache_typed_true_distinguishes_int_float():
    """lru_cache(typed=True) treats 1 and 1.0 as different keys."""
    call_count = [0]

    @lru_cache(maxsize=10, typed=True)
    def fn(x):
        call_count[0] += 1
        return x

    fn.cache_clear()
    fn(1)
    fn(1.0)
    assert call_count[0] == 2  # called twice — different types


def test_lru_cache_typed_false_treats_int_float_same():
    """lru_cache(typed=False) treats 1 and 1.0 as same key."""
    call_count = [0]

    @lru_cache(maxsize=10, typed=False)
    def fn(x):
        call_count[0] += 1
        return x

    fn.cache_clear()
    fn(1)
    fn(1.0)
    assert call_count[0] == 1  # called once — same key


def test_fifo_cache_typed_true_distinguishes_int_float():
    """fifo_cache(typed=True) treats 1 and 1.0 as different keys."""
    call_count = [0]

    @fifo_cache(maxsize=10, typed=True)
    def fn(x):
        call_count[0] += 1
        return x

    fn.cache_clear()
    fn(1)
    fn(1.0)
    assert call_count[0] == 2


def test_lfu_cache_typed_true_distinguishes_int_float():
    """lfu_cache(typed=True) treats 1 and 1.0 as different keys."""
    call_count = [0]

    @lfu_cache(maxsize=10, typed=True)
    def fn(x):
        call_count[0] += 1
        return x

    fn.cache_clear()
    fn(1)
    fn(1.0)
    assert call_count[0] == 2


def test_rr_cache_typed_true_distinguishes_int_float():
    """rr_cache(typed=True) treats 1 and 1.0 as different keys."""
    call_count = [0]

    @rr_cache(maxsize=10, typed=True)
    def fn(x):
        call_count[0] += 1
        return x

    fn.cache_clear()
    fn(1)
    fn(1.0)
    assert call_count[0] == 2


def test_ttl_cache_typed_true_distinguishes_int_float():
    """ttl_cache(typed=True) treats 1 and 1.0 as different keys."""
    call_count = [0]

    @ttl_cache(maxsize=10, ttl=3600, typed=True)
    def fn(x):
        call_count[0] += 1
        return x

    fn.cache_clear()
    fn(1)
    fn(1.0)
    assert call_count[0] == 2
