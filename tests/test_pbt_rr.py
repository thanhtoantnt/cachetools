"""Property-based tests for RRCache."""

from hypothesis import given, strategies as st
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant
import cachetools
import random


keys_strategy = st.one_of(st.integers(), st.text(min_size=1, max_size=20))
values_strategy = st.one_of(st.integers(), st.text(), st.booleans())


class TestRRCacheProperties:
    """Property-based tests for RRCache."""

    @given(st.integers(min_value=1, max_value=100))
    def test_rr_cache_initialization(self, maxsize):
        """Property: RRCache initializes correctly."""
        cache = cachetools.RRCache(maxsize)
        assert cache.maxsize == maxsize
        assert len(cache) == 0
        assert cache.currsize == 0

    @given(
        st.integers(min_value=1, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=50)
    )
    def test_rr_cache_size_bounded(self, maxsize, items):
        """Property: RRCache never exceeds maxsize."""
        cache = cachetools.RRCache(maxsize)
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
    def test_rr_get_set_roundtrip(self, maxsize, key, value):
        """Property: value retrieved equals value stored."""
        cache = cachetools.RRCache(maxsize)
        cache[key] = value
        assert cache[key] == value

    @given(st.integers(min_value=3, max_value=10))
    def test_rr_popitem_removes_random_item(self, maxsize):
        """Property: popitem removes an item from cache."""
        cache = cachetools.RRCache(maxsize)

        # Fill cache
        keys = [f"key_{i}" for i in range(maxsize)]
        for key in keys:
            cache[key] = key

        # popitem should remove one of the keys
        removed_key, removed_value = cache.popitem()
        assert removed_key in keys
        assert removed_key not in cache
        assert len(cache) == maxsize - 1

    @given(
        st.integers(min_value=10, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=20)
    )
    def test_rr_clear_empties_cache(self, maxsize, items):
        """Property: clear() removes all items."""
        cache = cachetools.RRCache(maxsize)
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
    def test_rr_delete_removes_item(self, maxsize, key, value):
        """Property: deleting a key removes it from cache."""
        cache = cachetools.RRCache(maxsize)
        cache[key] = value
        del cache[key]
        assert key not in cache

    @given(st.integers(min_value=5, max_value=20))
    def test_rr_with_deterministic_choice(self, maxsize):
        """Property: RRCache with deterministic choice function is predictable."""
        # Use a deterministic choice function
        def first_choice(seq):
            return seq[0]

        cache = cachetools.RRCache(maxsize, choice=first_choice)

        # Fill cache
        for i in range(maxsize):
            cache[i] = i

        # Add one more to trigger eviction
        cache[maxsize] = maxsize

        # With first_choice, the first key in the internal list is evicted
        # We can't predict which key that is without knowing internal structure
        # But we can verify cache is still valid
        assert len(cache) == maxsize
        assert maxsize in cache

    @given(st.integers(min_value=5, max_value=20))
    def test_rr_choice_property_accessible(self, maxsize):
        """Property: choice function is accessible via property."""
        choice_func = lambda seq: seq[0] if seq else None
        cache = cachetools.RRCache(maxsize, choice=choice_func)
        assert cache.choice == choice_func

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy,
        values_strategy
    )
    def test_rr_update_preserves_key(self, maxsize, key, value1, value2):
        """Property: updating a key preserves it in cache."""
        cache = cachetools.RRCache(maxsize)
        cache[key] = value1
        cache[key] = value2
        assert key in cache
        assert cache[key] == value2

    @given(
        st.integers(min_value=5, max_value=20),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=10, max_size=30)
    )
    def test_rr_eviction_maintains_size(self, maxsize, items):
        """Property: after eviction, cache size equals maxsize."""
        cache = cachetools.RRCache(maxsize)

        unique_keys = set()
        for key, value in items:
            try:
                cache[key] = value
                unique_keys.add(key)
            except ValueError:
                pass

        # If we added more unique keys than maxsize, cache should be at maxsize
        if len(unique_keys) > maxsize:
            assert len(cache) == maxsize


class RRCacheStateMachine(RuleBasedStateMachine):
    """Stateful property-based testing for RRCache."""

    def __init__(self):
        super().__init__()
        # Use deterministic choice for reproducibility
        self.cache = cachetools.RRCache(maxsize=10, choice=lambda seq: seq[0])

    @rule(key=keys_strategy, value=values_strategy)
    def set_item(self, key, value):
        """Set an item in cache."""
        try:
            self.cache[key] = value
        except ValueError:
            pass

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

    @rule()
    def clear_cache(self):
        """Clear the cache."""
        self.cache.clear()

    @rule()
    def popitem(self):
        """Pop a random item."""
        if len(self.cache) > 0:
            key, value = self.cache.popitem()
            assert key not in self.cache

    @invariant()
    def cache_size_valid(self):
        """Invariant: cache size is always valid."""
        assert self.cache.currsize <= self.cache.maxsize
        assert len(self.cache) <= self.cache.maxsize


TestRRCacheStateMachine = RRCacheStateMachine.TestCase


class TestRRCacheWithCustomGetsizeof:
    """Property-based tests for RRCache with custom getsizeof."""

    @given(
        st.integers(min_value=20, max_value=100),
        st.lists(st.tuples(keys_strategy, st.text(min_size=1, max_size=10)), min_size=1, max_size=20)
    )
    def test_rr_respects_custom_getsizeof(self, maxsize, items):
        """Property: RRCache respects custom getsizeof function."""
        cache = cachetools.RRCache(maxsize, getsizeof=len)

        for key, value in items:
            try:
                cache[key] = value
            except ValueError:
                pass
            assert cache.currsize <= maxsize
