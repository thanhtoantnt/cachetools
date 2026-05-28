"""Property-based tests for TLRUCache."""

from hypothesis import given, strategies as st, assume
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant
import cachetools


keys_strategy = st.one_of(st.integers(), st.text(min_size=1, max_size=20))
values_strategy = st.one_of(st.integers(), st.text(), st.booleans())


class MockTimer:
    """Mock timer for testing TLRU behavior."""

    def __init__(self):
        self.current_time = 0.0

    def __call__(self):
        return self.current_time

    def advance(self, seconds):
        """Advance time by given seconds."""
        self.current_time += seconds


class TestTLRUCacheProperties:
    """Property-based tests for TLRUCache."""

    @given(
        st.integers(min_value=1, max_value=100)
    )
    def test_tlru_cache_initialization(self, maxsize):
        """Property: TLRUCache initializes correctly."""
        ttu = lambda key, value, time: time + 10.0
        cache = cachetools.TLRUCache(maxsize, ttu)
        assert cache.maxsize == maxsize
        assert len(cache) == 0
        assert cache.currsize == 0

    @given(
        st.integers(min_value=1, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=50)
    )
    def test_tlru_cache_size_bounded(self, maxsize, items):
        """Property: TLRUCache never exceeds maxsize."""
        timer = MockTimer()
        ttu = lambda key, value, time: time + 10.0
        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        for key, value in items:
            try:
                cache[key] = value
            except ValueError:
                pass
            assert cache.currsize <= cache.maxsize
            assert len(cache) <= cache.maxsize

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_tlru_get_set_roundtrip(self, maxsize, key, value):
        """Property: value retrieved equals value stored (before expiration)."""
        timer = MockTimer()
        ttu = lambda key, value, time: time + 10.0
        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        cache[key] = value
        assert cache[key] == value

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_tlru_item_expires_based_on_ttu(self, maxsize, key, value):
        """Property: items expire based on ttu function."""
        timer = MockTimer()
        ttl = 5.0
        ttu = lambda k, v, time: time + ttl
        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        cache[key] = value
        assert key in cache

        # Advance time past expiration
        timer.advance(ttl + 0.1)

        # Item should be expired
        assert key not in cache

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_tlru_item_accessible_before_expiration(self, maxsize, key, value):
        """Property: items are accessible before expiration."""
        timer = MockTimer()
        ttl = 10.0
        ttu = lambda k, v, time: time + ttl
        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        cache[key] = value

        # Advance time but not past expiration
        timer.advance(ttl / 2)

        # Item should still be accessible
        assert key in cache
        assert cache[key] == value

    @given(st.integers(min_value=10, max_value=100))
    def test_tlru_expire_removes_expired_items(self, maxsize):
        """Property: expire() removes all expired items."""
        timer = MockTimer()
        ttl = 5.0
        ttu = lambda k, v, time: time + ttl
        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        # Add items
        for i in range(min(5, maxsize)):
            cache[i] = i

        # Advance time past expiration
        timer.advance(ttl + 0.1)

        # Call expire
        expired = cache.expire()

        # All items should be expired
        assert len(cache) == 0
        assert len(expired) == min(5, maxsize)

    @given(st.integers(min_value=10, max_value=100))
    def test_tlru_partial_expiration(self, maxsize):
        """Property: only expired items are removed."""
        timer = MockTimer()
        ttl = 10.0
        ttu = lambda k, v, time: time + ttl
        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        # Add first batch of items
        cache["old1"] = "value1"
        cache["old2"] = "value2"

        # Advance time halfway
        timer.advance(ttl / 2)

        # Add second batch of items
        cache["new1"] = "value1"
        cache["new2"] = "value2"

        # Advance time to expire first batch
        timer.advance(ttl / 2 + 0.1)

        # Expire old items
        cache.expire()

        # Old items should be gone, new items should remain
        assert "old1" not in cache
        assert "old2" not in cache
        assert "new1" in cache
        assert "new2" in cache

    @given(
        st.integers(min_value=10, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=20)
    )
    def test_tlru_clear_empties_cache(self, maxsize, items):
        """Property: clear() removes all items."""
        timer = MockTimer()
        ttu = lambda k, v, time: time + 10.0
        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        for key, value in items:
            try:
                cache[key] = value
            except ValueError:
                pass

        cache.clear()
        assert len(cache) == 0
        assert cache.currsize == 0

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_tlru_delete_removes_item(self, maxsize, key, value):
        """Property: deleting a key removes it from cache."""
        timer = MockTimer()
        ttu = lambda k, v, time: time + 10.0
        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        cache[key] = value
        del cache[key]
        assert key not in cache

    @given(st.integers(min_value=5, max_value=20))
    def test_tlru_popitem_removes_lru_unexpired(self, maxsize):
        """Property: popitem removes least recently used unexpired item."""
        timer = MockTimer()
        ttu = lambda k, v, time: time + 100.0  # Long TTL
        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        # Fill cache
        for i in range(maxsize):
            cache[i] = i

        # Access all except first
        for i in range(1, maxsize):
            _ = cache[i]

        # popitem should remove key 0 (LRU)
        removed_key, removed_value = cache.popitem()
        assert removed_key == 0
        assert removed_key not in cache

    @given(st.integers(min_value=10, max_value=100))
    def test_tlru_ttu_function_accessible(self, maxsize):
        """Property: ttu function is accessible via property."""
        ttu_func = lambda k, v, time: time + 10.0
        cache = cachetools.TLRUCache(maxsize, ttu_func)
        assert cache.ttu == ttu_func

    @given(st.integers(min_value=10, max_value=100))
    def test_tlru_different_ttl_per_item(self, maxsize):
        """Property: different items can have different TTLs via ttu."""
        timer = MockTimer()

        # TTU function that gives different TTLs based on key
        def ttu(key, value, time):
            if key == "short":
                return time + 1.0
            else:
                return time + 10.0

        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        cache["short"] = "expires_soon"
        cache["long"] = "expires_later"

        # Advance time to expire short but not long
        timer.advance(1.5)

        assert "short" not in cache
        assert "long" in cache

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_tlru_expired_items_not_inserted(self, maxsize, key, value):
        """Property: items that are already expired are not inserted."""
        timer = MockTimer()

        # TTU function that returns time in the past
        ttu = lambda k, v, time: time - 1.0

        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        cache[key] = value

        # Item should not be in cache (already expired)
        assert key not in cache

    @given(st.integers(min_value=10, max_value=100))
    def test_tlru_access_updates_lru_not_expiry(self, maxsize):
        """Property: accessing an item updates LRU order but not expiry time."""
        timer = MockTimer()
        ttl = 10.0
        ttu = lambda k, v, time: time + ttl
        cache = cachetools.TLRUCache(maxsize, ttu, timer=timer)

        cache["key"] = "value"
        original_time = timer.current_time

        # Advance time
        timer.advance(5.0)

        # Access the key (updates LRU but not expiry)
        _ = cache["key"]

        # Advance time to original expiry
        timer.advance(5.1)

        # Item should be expired (expiry time wasn't reset by access)
        assert "key" not in cache


class TLRUCacheStateMachine(RuleBasedStateMachine):
    """Stateful property-based testing for TLRUCache."""

    def __init__(self):
        super().__init__()
        self.timer = MockTimer()
        self.ttu = lambda k, v, time: time + 10.0
        self.cache = cachetools.TLRUCache(maxsize=10, ttu=self.ttu, timer=self.timer)
        self.items_with_expiry = {}  # key -> expiry_time

    @rule(key=keys_strategy, value=values_strategy)
    def set_item(self, key, value):
        """Set an item in cache."""
        try:
            expiry = self.ttu(key, value, self.timer.current_time)
            if self.timer.current_time < expiry:
                self.cache[key] = value
                self.items_with_expiry[key] = expiry
        except ValueError:
            pass

    @rule(key=keys_strategy)
    def get_item(self, key):
        """Get an item from cache."""
        if key in self.items_with_expiry:
            if self.timer.current_time < self.items_with_expiry[key]:
                # Should be in cache
                if key in self.cache:
                    assert self.cache[key] is not None

    @rule(seconds=st.floats(min_value=0.0, max_value=5.0))
    def advance_time(self, seconds):
        """Advance time."""
        self.timer.advance(seconds)

    @rule()
    def expire_items(self):
        """Manually expire items."""
        self.cache.expire()
        # Remove expired items from tracking
        self.items_with_expiry = {
            k: v for k, v in self.items_with_expiry.items()
            if self.timer.current_time < v and k in self.cache
        }

    @rule()
    def clear_cache(self):
        """Clear the cache."""
        self.cache.clear()
        self.items_with_expiry.clear()

    @invariant()
    def cache_size_valid(self):
        """Invariant: cache size is always valid."""
        assert self.cache.currsize <= self.cache.maxsize
        assert len(self.cache) <= self.cache.maxsize


TestTLRUCacheStateMachine = TLRUCacheStateMachine.TestCase
