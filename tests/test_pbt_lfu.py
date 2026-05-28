"""Property-based tests for LFUCache."""

from hypothesis import given, strategies as st
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant
import cachetools


keys_strategy = st.one_of(st.integers(), st.text(min_size=1, max_size=20))
values_strategy = st.one_of(st.integers(), st.text(), st.booleans())


class TestLFUCacheProperties:
    """Property-based tests for LFUCache."""

    @given(st.integers(min_value=1, max_value=100))
    def test_lfu_cache_initialization(self, maxsize):
        """Property: LFUCache initializes correctly."""
        cache = cachetools.LFUCache(maxsize)
        assert cache.maxsize == maxsize
        assert len(cache) == 0
        assert cache.currsize == 0

    @given(
        st.integers(min_value=1, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=50)
    )
    def test_lfu_cache_size_bounded(self, maxsize, items):
        """Property: LFUCache never exceeds maxsize."""
        cache = cachetools.LFUCache(maxsize)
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
    def test_lfu_get_set_roundtrip(self, maxsize, key, value):
        """Property: value retrieved equals value stored."""
        cache = cachetools.LFUCache(maxsize)
        cache[key] = value
        assert cache[key] == value

    @given(st.integers(min_value=3, max_value=10))
    def test_lfu_access_increases_frequency(self, maxsize):
        """Property: accessing a key increases its frequency."""
        cache = cachetools.LFUCache(maxsize)

        # Fill cache
        for i in range(maxsize):
            cache[i] = i

        # Access key 0 multiple times
        for _ in range(5):
            _ = cache[0]

        # Add one more item to trigger eviction
        cache[maxsize] = maxsize

        # Key 0 should still be in cache (high frequency)
        # Key 1 should be evicted (low frequency)
        assert 0 in cache
        assert 1 not in cache

    @given(st.integers(min_value=3, max_value=10))
    def test_lfu_popitem_removes_lfu(self, maxsize):
        """Property: popitem removes the least frequently used item."""
        cache = cachetools.LFUCache(maxsize)

        # Fill cache
        for i in range(maxsize):
            cache[i] = i

        # Access all keys except the first one
        for i in range(1, maxsize):
            _ = cache[i]

        # popitem should remove key 0 (least frequently used)
        removed_key, removed_value = cache.popitem()
        assert removed_key == 0
        assert removed_key not in cache

    @given(
        st.integers(min_value=10, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=20)
    )
    def test_lfu_clear_empties_cache(self, maxsize, items):
        """Property: clear() removes all items."""
        cache = cachetools.LFUCache(maxsize)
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
    def test_lfu_delete_removes_item(self, maxsize, key, value):
        """Property: deleting a key removes it from cache."""
        cache = cachetools.LFUCache(maxsize)
        cache[key] = value
        del cache[key]
        assert key not in cache

    @given(st.integers(min_value=5, max_value=10))
    def test_lfu_eviction_based_on_frequency(self, maxsize):
        """Property: LFU evicts based on access frequency."""
        cache = cachetools.LFUCache(maxsize)

        # Fill cache
        for i in range(maxsize):
            cache[i] = i

        # Create different access frequencies
        # Key 0: accessed 1 time (just insertion)
        # Key 1: accessed 3 times
        for _ in range(2):
            _ = cache[1]

        # Key 2: accessed 5 times
        for _ in range(4):
            _ = cache[2]

        # Add new item to trigger eviction
        cache[maxsize] = maxsize

        # Key 0 should be evicted (lowest frequency)
        assert 0 not in cache
        assert 1 in cache
        assert 2 in cache

    @given(st.integers(min_value=3, max_value=10))
    def test_lfu_set_resets_frequency(self, maxsize):
        """Property: setting an existing key updates its frequency."""
        cache = cachetools.LFUCache(maxsize)

        # Fill cache
        for i in range(maxsize):
            cache[i] = i

        # Access key 0 multiple times
        for _ in range(5):
            _ = cache[0]

        # Update key 0
        cache[0] = "updated"

        # Key 0 should still have high frequency
        # Add items to trigger eviction
        for i in range(maxsize, maxsize + 2):
            try:
                cache[i] = i
            except ValueError:
                pass

        # Key 0 should still be in cache due to high frequency
        assert 0 in cache
        assert cache[0] == "updated"


class LFUCacheStateMachine(RuleBasedStateMachine):
    """Stateful property-based testing for LFUCache."""

    def __init__(self):
        super().__init__()
        self.cache = cachetools.LFUCache(maxsize=10)
        self.frequency = {}  # Track access frequency

    @rule(key=keys_strategy, value=values_strategy)
    def set_item(self, key, value):
        """Set an item in cache."""
        try:
            self.cache[key] = value
            # Setting counts as one access
            if key not in self.frequency:
                self.frequency[key] = 1
            else:
                self.frequency[key] += 1
        except ValueError:
            pass

        # Clean up frequency dict
        self.frequency = {k: v for k, v in self.frequency.items() if k in self.cache}

    @rule(key=keys_strategy)
    def get_item(self, key):
        """Get an item from cache."""
        if key in self.cache:
            value = self.cache[key]
            self.frequency[key] = self.frequency.get(key, 0) + 1
            assert value is not None

    @rule(key=keys_strategy)
    def delete_item(self, key):
        """Delete an item from cache."""
        if key in self.cache:
            del self.cache[key]
            if key in self.frequency:
                del self.frequency[key]

    @rule()
    def clear_cache(self):
        """Clear the cache."""
        self.cache.clear()
        self.frequency.clear()

    @rule()
    def popitem(self):
        """Pop the LFU item."""
        if len(self.cache) > 0:
            key, value = self.cache.popitem()
            if key in self.frequency:
                del self.frequency[key]

    @invariant()
    def cache_size_valid(self):
        """Invariant: cache size is always valid."""
        assert self.cache.currsize <= self.cache.maxsize
        assert len(self.cache) <= self.cache.maxsize

    @invariant()
    def frequency_consistent(self):
        """Invariant: all keys in cache have frequency tracking."""
        for key in self.cache:
            assert key in self.frequency
            assert self.frequency[key] >= 1


TestLFUCacheStateMachine = LFUCacheStateMachine.TestCase


class TestLFUCacheWithCustomGetsizeof:
    """Property-based tests for LFUCache with custom getsizeof."""

    @given(
        st.integers(min_value=20, max_value=100),
        st.lists(st.tuples(keys_strategy, st.text(min_size=1, max_size=10)), min_size=1, max_size=20)
    )
    def test_lfu_respects_custom_getsizeof(self, maxsize, items):
        """Property: LFUCache respects custom getsizeof function."""
        cache = cachetools.LFUCache(maxsize, getsizeof=len)

        for key, value in items:
            try:
                cache[key] = value
            except ValueError:
                pass
            assert cache.currsize <= maxsize
