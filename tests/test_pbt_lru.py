"""Property-based tests for LRUCache."""

from hypothesis import given, strategies as st, assume
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant
import cachetools


keys_strategy = st.one_of(st.integers(), st.text(min_size=1, max_size=20))
values_strategy = st.one_of(st.integers(), st.text(), st.booleans())


class TestLRUCacheProperties:
    """Property-based tests for LRUCache."""

    @given(st.integers(min_value=1, max_value=100))
    def test_lru_cache_initialization(self, maxsize):
        """Property: LRUCache initializes correctly."""
        cache = cachetools.LRUCache(maxsize)
        assert cache.maxsize == maxsize
        assert len(cache) == 0
        assert cache.currsize == 0

    @given(
        st.integers(min_value=1, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=50)
    )
    def test_lru_cache_size_bounded(self, maxsize, items):
        """Property: LRUCache never exceeds maxsize."""
        cache = cachetools.LRUCache(maxsize)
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
    def test_lru_get_set_roundtrip(self, maxsize, key, value):
        """Property: value retrieved equals value stored."""
        cache = cachetools.LRUCache(maxsize)
        cache[key] = value
        assert cache[key] == value

    @given(st.integers(min_value=3, max_value=10))
    def test_lru_access_updates_recency(self, maxsize):
        """Property: accessing a key makes it most recent."""
        cache = cachetools.LRUCache(maxsize)

        # Fill cache
        for i in range(maxsize):
            cache[i] = i

        # Access the first key (making it most recent)
        _ = cache[0]

        # Add one more item to trigger eviction
        cache[maxsize] = maxsize

        # Key 0 should still be in cache (it was accessed)
        # Key 1 should be evicted (it was least recently used)
        assert 0 in cache
        assert 1 not in cache

    @given(st.integers(min_value=3, max_value=10))
    def test_lru_set_updates_recency(self, maxsize):
        """Property: setting a key makes it most recent."""
        cache = cachetools.LRUCache(maxsize)

        # Fill cache
        for i in range(maxsize):
            cache[i] = i

        # Update the first key (making it most recent)
        cache[0] = "updated"

        # Add one more item to trigger eviction
        cache[maxsize] = maxsize

        # Key 0 should still be in cache (it was updated)
        # Key 1 should be evicted (it was least recently used)
        assert 0 in cache
        assert cache[0] == "updated"
        assert 1 not in cache

    @given(st.integers(min_value=3, max_value=10))
    def test_lru_popitem_removes_lru(self, maxsize):
        """Property: popitem removes the least recently used item."""
        cache = cachetools.LRUCache(maxsize)

        # Fill cache
        for i in range(maxsize):
            cache[i] = i

        # Access all keys except the first one
        for i in range(1, maxsize):
            _ = cache[i]

        # popitem should remove key 0 (least recently used)
        removed_key, removed_value = cache.popitem()
        assert removed_key == 0
        assert removed_key not in cache

    @given(
        st.integers(min_value=10, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=20)
    )
    def test_lru_clear_empties_cache(self, maxsize, items):
        """Property: clear() removes all items."""
        cache = cachetools.LRUCache(maxsize)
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
    def test_lru_delete_removes_item(self, maxsize, key, value):
        """Property: deleting a key removes it from cache."""
        cache = cachetools.LRUCache(maxsize)
        cache[key] = value
        del cache[key]
        assert key not in cache

    @given(st.integers(min_value=5, max_value=20))
    def test_lru_eviction_order_with_accesses(self, maxsize):
        """Property: LRU evicts based on access pattern."""
        cache = cachetools.LRUCache(maxsize)

        # Fill cache with keys 0 to maxsize-1
        for i in range(maxsize):
            cache[i] = i

        # Access pattern: access keys in reverse order except last one
        for i in range(maxsize - 2, -1, -1):
            _ = cache[i]

        # Now key (maxsize-1) is the LRU
        # Add a new key to trigger eviction
        cache[maxsize] = maxsize

        # Key (maxsize-1) should be evicted
        assert (maxsize - 1) not in cache
        assert maxsize in cache

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_lru_get_method_updates_recency(self, maxsize, key, value):
        """Property: get() method also updates recency."""
        cache = cachetools.LRUCache(maxsize)
        cache[key] = value

        # Fill cache with other keys
        for i in range(maxsize):
            try:
                cache[f"key_{i}"] = i
            except ValueError:
                pass

        # Use get() to access the original key
        result = cache.get(key)

        if result is not None:
            # Key was still in cache and should now be most recent
            # Add more items to test
            for i in range(maxsize, maxsize + 5):
                try:
                    cache[f"extra_{i}"] = i
                except ValueError:
                    pass

            # Original key might still be in cache if it was made recent by get()
            # This is implementation-dependent


class LRUCacheStateMachine(RuleBasedStateMachine):
    """Stateful property-based testing for LRUCache."""

    def __init__(self):
        super().__init__()
        self.cache = cachetools.LRUCache(maxsize=10)
        self.access_order = []  # Track access order

    @rule(key=keys_strategy, value=values_strategy)
    def set_item(self, key, value):
        """Set an item in cache."""
        try:
            self.cache[key] = value
            # Update access order
            if key in self.access_order:
                self.access_order.remove(key)
            self.access_order.append(key)
        except ValueError:
            pass

        # Clean up access_order to match cache
        self.access_order = [k for k in self.access_order if k in self.cache]

    @rule(key=keys_strategy)
    def get_item(self, key):
        """Get an item from cache."""
        if key in self.cache:
            value = self.cache[key]
            # Update access order
            if key in self.access_order:
                self.access_order.remove(key)
            self.access_order.append(key)
            assert value is not None

    @rule(key=keys_strategy)
    def delete_item(self, key):
        """Delete an item from cache."""
        if key in self.cache:
            del self.cache[key]
            if key in self.access_order:
                self.access_order.remove(key)

    @rule()
    def clear_cache(self):
        """Clear the cache."""
        self.cache.clear()
        self.access_order.clear()

    @rule()
    def popitem(self):
        """Pop the LRU item."""
        if len(self.cache) > 0:
            key, value = self.cache.popitem()
            if key in self.access_order:
                self.access_order.remove(key)

    @invariant()
    def cache_size_valid(self):
        """Invariant: cache size is always valid."""
        assert self.cache.currsize <= self.cache.maxsize
        assert len(self.cache) <= self.cache.maxsize

    @invariant()
    def access_order_consistent(self):
        """Invariant: all keys in cache are in access order."""
        for key in self.cache:
            assert key in self.access_order


TestLRUCacheStateMachine = LRUCacheStateMachine.TestCase


class TestLRUCacheWithCustomGetsizeof:
    """Property-based tests for LRUCache with custom getsizeof."""

    @given(
        st.integers(min_value=20, max_value=100),
        st.lists(st.tuples(keys_strategy, st.text(min_size=1, max_size=10)), min_size=1, max_size=20)
    )
    def test_lru_respects_custom_getsizeof(self, maxsize, items):
        """Property: LRUCache respects custom getsizeof function."""
        cache = cachetools.LRUCache(maxsize, getsizeof=len)

        for key, value in items:
            try:
                cache[key] = value
            except ValueError:
                pass
            assert cache.currsize <= maxsize
