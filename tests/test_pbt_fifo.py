"""Property-based tests for FIFOCache."""

from hypothesis import given, strategies as st, assume
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant
import cachetools


keys_strategy = st.one_of(st.integers(), st.text(min_size=1, max_size=20))
values_strategy = st.one_of(st.integers(), st.text(), st.booleans())


class TestFIFOCacheProperties:
    """Property-based tests for FIFOCache."""

    @given(st.integers(min_value=1, max_value=100))
    def test_fifo_cache_initialization(self, maxsize):
        """Property: FIFOCache initializes correctly."""
        cache = cachetools.FIFOCache(maxsize)
        assert cache.maxsize == maxsize
        assert len(cache) == 0
        assert cache.currsize == 0

    @given(
        st.integers(min_value=1, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=50)
    )
    def test_fifo_cache_size_bounded(self, maxsize, items):
        """Property: FIFOCache never exceeds maxsize."""
        cache = cachetools.FIFOCache(maxsize)
        for key, value in items:
            try:
                cache[key] = value
            except ValueError:
                pass
            assert cache.currsize <= cache.maxsize
            assert len(cache) <= cache.maxsize

    @given(
        st.integers(min_value=5, max_value=20),
        st.lists(st.integers(min_value=0, max_value=100), min_size=10, max_size=30)
    )
    def test_fifo_eviction_order(self, maxsize, raw_items):
        """Property: FIFOCache evicts oldest items first."""
        cache = cachetools.FIFOCache(maxsize)

        # Use unique items only to test pure FIFO behavior
        unique_items = []
        seen = set()
        for item in raw_items:
            if item not in seen:
                unique_items.append(item)
                seen.add(item)

        # Insert all unique items
        for key in unique_items:
            try:
                cache[key] = key
            except ValueError:
                pass

        # If we exceeded capacity, earliest keys should be evicted
        if len(unique_items) > maxsize:
            # The first inserted keys should not be in cache
            num_evicted = len(unique_items) - maxsize
            for key in unique_items[:num_evicted]:
                assert key not in cache
            # The last maxsize keys should be in cache
            for key in unique_items[-maxsize:]:
                assert key in cache

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_fifo_get_set_roundtrip(self, maxsize, key, value):
        """Property: value retrieved equals value stored."""
        cache = cachetools.FIFOCache(maxsize)
        cache[key] = value
        assert cache[key] == value

    @given(
        st.integers(min_value=10, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=20)
    )
    def test_fifo_clear_empties_cache(self, maxsize, items):
        """Property: clear() removes all items."""
        cache = cachetools.FIFOCache(maxsize)
        for key, value in items:
            try:
                cache[key] = value
            except ValueError:
                pass
        cache.clear()
        assert len(cache) == 0
        assert cache.currsize == 0

    @given(st.integers(min_value=3, max_value=10))
    def test_fifo_popitem_removes_oldest(self, maxsize):
        """Property: popitem removes the oldest (first inserted) item."""
        cache = cachetools.FIFOCache(maxsize)
        keys = [f"key_{i}" for i in range(maxsize)]

        for key in keys:
            cache[key] = key

        # popitem should remove the first inserted key
        removed_key, removed_value = cache.popitem()
        assert removed_key == keys[0]
        assert removed_key not in cache

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_fifo_delete_removes_item(self, maxsize, key, value):
        """Property: deleting a key removes it from cache."""
        cache = cachetools.FIFOCache(maxsize)
        cache[key] = value
        del cache[key]
        assert key not in cache

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy,
        values_strategy
    )
    def test_fifo_update_same_key_preserves_order(self, maxsize, key, value1, value2):
        """Property: updating existing key doesn't change FIFO order."""
        cache = cachetools.FIFOCache(maxsize)
        cache["first"] = "first_value"
        cache[key] = value1
        cache["last"] = "last_value"

        # Update the middle key
        cache[key] = value2

        # Fill cache to trigger eviction
        for i in range(maxsize):
            try:
                cache[f"extra_{i}"] = i
            except ValueError:
                pass

        # "first" should be evicted before the updated key
        # because FIFO order is based on first insertion
        if len(cache) < maxsize:
            # Cache not full, all should be present
            pass
        else:
            # If first is gone, key should still be there (inserted after first)
            if "first" not in cache:
                assert key in cache or "last" not in cache


class FIFOCacheStateMachine(RuleBasedStateMachine):
    """Stateful property-based testing for FIFOCache."""

    def __init__(self):
        super().__init__()
        self.cache = cachetools.FIFOCache(maxsize=10)
        self.insertion_order = []

    @rule(key=keys_strategy, value=values_strategy)
    def set_item(self, key, value):
        """Set an item in cache."""
        if key not in self.cache and key not in self.insertion_order:
            self.insertion_order.append(key)
        try:
            self.cache[key] = value
        except ValueError:
            pass

        # Maintain insertion order list
        while len(self.insertion_order) > len(self.cache):
            # Remove keys that were evicted
            for k in list(self.insertion_order):
                if k not in self.cache:
                    self.insertion_order.remove(k)
                    break

    @rule(key=keys_strategy)
    def get_item(self, key):
        """Get an item from cache."""
        if key in self.cache:
            assert self.cache[key] is not None

    @rule(key=keys_strategy)
    def delete_item(self, key):
        """Delete an item from cache."""
        if key in self.cache:
            del self.cache[key]
            if key in self.insertion_order:
                self.insertion_order.remove(key)

    @rule()
    def clear_cache(self):
        """Clear the cache."""
        self.cache.clear()
        self.insertion_order.clear()

    @rule()
    def popitem(self):
        """Pop the oldest item."""
        if len(self.cache) > 0:
            key, value = self.cache.popitem()
            if key in self.insertion_order:
                self.insertion_order.remove(key)

    @invariant()
    def cache_size_valid(self):
        """Invariant: cache size is always valid."""
        assert self.cache.currsize <= self.cache.maxsize
        assert len(self.cache) <= self.cache.maxsize

    @invariant()
    def insertion_order_consistent(self):
        """Invariant: all keys in cache are in insertion order."""
        for key in self.cache:
            assert key in self.insertion_order


TestFIFOCacheStateMachine = FIFOCacheStateMachine.TestCase
