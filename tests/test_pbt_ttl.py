"""Property-based tests for TTLCache."""

from hypothesis import given, strategies as st, assume
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant
import cachetools
import time


keys_strategy = st.one_of(st.integers(), st.text(min_size=1, max_size=20))
values_strategy = st.one_of(st.integers(), st.text(), st.booleans())


class MockTimer:
    """Mock timer for testing TTL behavior."""

    def __init__(self):
        self.current_time = 0.0

    def __call__(self):
        return self.current_time

    def advance(self, seconds):
        """Advance time by given seconds."""
        self.current_time += seconds


class TestTTLCacheProperties:
    """Property-based tests for TTLCache."""

    @given(
        st.integers(min_value=1, max_value=100),
        st.floats(min_value=0.1, max_value=1000.0)
    )
    def test_ttl_cache_initialization(self, maxsize, ttl):
        """Property: TTLCache initializes correctly."""
        cache = cachetools.TTLCache(maxsize, ttl)
        assert cache.maxsize == maxsize
        assert cache.ttl == ttl
        assert len(cache) == 0
        assert cache.currsize == 0

    @given(
        st.integers(min_value=1, max_value=100),
        st.floats(min_value=0.1, max_value=100.0),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=50)
    )
    def test_ttl_cache_size_bounded(self, maxsize, ttl, items):
        """Property: TTLCache never exceeds maxsize."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)

        for key, value in items:
            try:
                cache[key] = value
            except ValueError:
                pass
            assert cache.currsize <= cache.maxsize
            assert len(cache) <= cache.maxsize

    @given(
        st.integers(min_value=10, max_value=100),
        st.floats(min_value=1.0, max_value=100.0),
        keys_strategy,
        values_strategy
    )
    def test_ttl_get_set_roundtrip(self, maxsize, ttl, key, value):
        """Property: value retrieved equals value stored (before expiration)."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)
        cache[key] = value
        assert cache[key] == value

    @given(
        st.integers(min_value=10, max_value=100),
        st.floats(min_value=1.0, max_value=10.0),
        keys_strategy,
        values_strategy
    )
    def test_ttl_item_expires_after_ttl(self, maxsize, ttl, key, value):
        """Property: items expire after TTL seconds."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)

        cache[key] = value
        assert key in cache

        # Advance time past TTL
        timer.advance(ttl + 0.1)

        # Item should be expired
        assert key not in cache

    @given(
        st.integers(min_value=10, max_value=100),
        st.floats(min_value=2.0, max_value=10.0),
        keys_strategy,
        values_strategy
    )
    def test_ttl_item_accessible_before_expiration(self, maxsize, ttl, key, value):
        """Property: items are accessible before TTL expires."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)

        cache[key] = value

        # Advance time but not past TTL
        timer.advance(ttl / 2)

        # Item should still be accessible
        assert key in cache
        assert cache[key] == value

    @given(
        st.integers(min_value=10, max_value=100),
        st.floats(min_value=1.0, max_value=10.0)
    )
    def test_ttl_expire_removes_expired_items(self, maxsize, ttl):
        """Property: expire() removes all expired items."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)

        # Add items
        for i in range(min(5, maxsize)):
            cache[i] = i

        # Advance time past TTL
        timer.advance(ttl + 0.1)

        # Call expire
        expired = cache.expire()

        # All items should be expired
        assert len(cache) == 0
        assert len(expired) == min(5, maxsize)

    @given(
        st.integers(min_value=10, max_value=100),
        st.floats(min_value=2.0, max_value=10.0)
    )
    def test_ttl_partial_expiration(self, maxsize, ttl):
        """Property: only expired items are removed."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)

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
        st.floats(min_value=1.0, max_value=10.0),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=20)
    )
    def test_ttl_clear_empties_cache(self, maxsize, ttl, items):
        """Property: clear() removes all items."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)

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
        st.floats(min_value=1.0, max_value=10.0),
        keys_strategy,
        values_strategy
    )
    def test_ttl_delete_removes_item(self, maxsize, ttl, key, value):
        """Property: deleting a key removes it from cache."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)

        cache[key] = value
        del cache[key]
        assert key not in cache

    @given(
        st.integers(min_value=5, max_value=20),
        st.floats(min_value=1.0, max_value=10.0)
    )
    def test_ttl_popitem_removes_lru_unexpired(self, maxsize, ttl):
        """Property: popitem removes least recently used unexpired item."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)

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

    @given(
        st.integers(min_value=10, max_value=100),
        st.floats(min_value=1.0, max_value=10.0),
        keys_strategy,
        values_strategy,
        values_strategy
    )
    def test_ttl_update_resets_expiration(self, maxsize, ttl, key, value1, value2):
        """Property: updating a key resets its expiration time."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)

        cache[key] = value1

        # Advance time almost to expiration
        timer.advance(ttl - 0.1)

        # Update the key
        cache[key] = value2

        # Advance time past original expiration
        timer.advance(0.2)

        # Key should still be in cache (expiration was reset)
        assert key in cache
        assert cache[key] == value2

    @given(
        st.integers(min_value=10, max_value=100),
        st.floats(min_value=1.0, max_value=10.0)
    )
    def test_ttl_iter_skips_expired(self, maxsize, ttl):
        """Property: iterating cache skips expired items."""
        timer = MockTimer()
        cache = cachetools.TTLCache(maxsize, ttl, timer=timer)

        # Add items
        for i in range(min(5, maxsize)):
            cache[i] = i

        # Advance time past TTL
        timer.advance(ttl + 0.1)

        # Iteration should yield no items
        items = list(cache)
        assert len(items) == 0


class TTLCacheStateMachine(RuleBasedStateMachine):
    """Stateful property-based testing for TTLCache."""

    def __init__(self):
        super().__init__()
        self.timer = MockTimer()
        self.cache = cachetools.TTLCache(maxsize=10, ttl=10.0, timer=self.timer)
        self.items_with_expiry = {}  # key -> expiry_time

    @rule(key=keys_strategy, value=values_strategy)
    def set_item(self, key, value):
        """Set an item in cache."""
        try:
            self.cache[key] = value
            self.items_with_expiry[key] = self.timer.current_time + 10.0
        except ValueError:
            pass

    @rule(key=keys_strategy)
    def get_item(self, key):
        """Get an item from cache."""
        if key in self.items_with_expiry:
            if self.timer.current_time < self.items_with_expiry[key]:
                # Should be in cache if not evicted
                if key in self.cache:
                    assert self.cache[key] is not None
            else:
                # Should be expired
                assert key not in self.cache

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


TestTTLCacheStateMachine = TTLCacheStateMachine.TestCase
