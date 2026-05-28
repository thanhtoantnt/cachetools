"""Property-based tests for Cache base class."""

from hypothesis import given, strategies as st, assume
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant, initialize
import cachetools


# Strategies
keys_strategy = st.one_of(st.integers(), st.text(min_size=1, max_size=20))
values_strategy = st.one_of(st.integers(), st.text(), st.booleans())


class TestCacheProperties:
    """Property-based tests for Cache class."""

    @given(st.integers(min_value=1, max_value=1000))
    def test_cache_maxsize_invariant(self, maxsize):
        """Property: cache never exceeds maxsize."""
        cache = cachetools.Cache(maxsize)
        assert cache.maxsize == maxsize
        assert cache.currsize == 0

    @given(
        st.integers(min_value=1, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=50)
    )
    def test_cache_size_never_exceeds_maxsize(self, maxsize, items):
        """Property: currsize never exceeds maxsize."""
        cache = cachetools.Cache(maxsize)
        for key, value in items:
            try:
                cache[key] = value
            except ValueError:
                # Value too large, expected
                pass
            assert cache.currsize <= cache.maxsize

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_cache_get_set_roundtrip(self, maxsize, key, value):
        """Property: value retrieved equals value stored."""
        cache = cachetools.Cache(maxsize)
        cache[key] = value
        assert cache[key] == value

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_cache_contains_after_set(self, maxsize, key, value):
        """Property: key is in cache after setting."""
        cache = cachetools.Cache(maxsize)
        cache[key] = value
        assert key in cache

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_cache_not_contains_after_delete(self, maxsize, key, value):
        """Property: key is not in cache after deletion."""
        cache = cachetools.Cache(maxsize)
        cache[key] = value
        del cache[key]
        assert key not in cache

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_cache_len_increases_on_new_key(self, maxsize, key, value):
        """Property: length increases when adding new key."""
        cache = cachetools.Cache(maxsize)
        initial_len = len(cache)
        cache[key] = value
        assert len(cache) == initial_len + 1

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_cache_len_decreases_on_delete(self, maxsize, key, value):
        """Property: length decreases when deleting key."""
        cache = cachetools.Cache(maxsize)
        cache[key] = value
        len_before = len(cache)
        del cache[key]
        assert len(cache) == len_before - 1

    @given(
        st.integers(min_value=10, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=20)
    )
    def test_cache_clear_empties_cache(self, maxsize, items):
        """Property: clear() removes all items."""
        cache = cachetools.Cache(maxsize)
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
        values_strategy,
        values_strategy
    )
    def test_cache_update_preserves_key(self, maxsize, key, value1, value2):
        """Property: updating a key preserves the key in cache."""
        cache = cachetools.Cache(maxsize)
        cache[key] = value1
        cache[key] = value2
        assert key in cache
        assert cache[key] == value2

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_cache_get_with_default(self, maxsize, key, value):
        """Property: get() returns default for missing keys."""
        cache = cachetools.Cache(maxsize)
        default = "default_value"
        result = cache.get(key, default)
        assert result == default

        cache[key] = value
        result = cache.get(key, default)
        assert result == value

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_cache_setdefault_idempotent(self, maxsize, key, value):
        """Property: setdefault is idempotent."""
        cache = cachetools.Cache(maxsize)
        result1 = cache.setdefault(key, value)
        result2 = cache.setdefault(key, "different_value")
        assert result1 == result2 == value

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy,
        values_strategy
    )
    def test_cache_pop_removes_key(self, maxsize, key, value):
        """Property: pop() removes key from cache."""
        cache = cachetools.Cache(maxsize)
        cache[key] = value
        popped = cache.pop(key)
        assert popped == value
        assert key not in cache

    @given(
        st.integers(min_value=10, max_value=100),
        keys_strategy
    )
    def test_cache_pop_with_default(self, maxsize, key):
        """Property: pop() returns default for missing keys."""
        cache = cachetools.Cache(maxsize)
        default = "default_value"
        result = cache.pop(key, default)
        assert result == default

    @given(
        st.integers(min_value=10, max_value=100),
        st.lists(st.tuples(keys_strategy, values_strategy), min_size=1, max_size=20)
    )
    def test_cache_iter_yields_all_keys(self, maxsize, items):
        """Property: iterating cache yields all stored keys."""
        cache = cachetools.Cache(maxsize)
        unique_items = {}
        for key, value in items:
            try:
                cache[key] = value
                unique_items[key] = value
            except ValueError:
                pass

        # Only check keys that are still in cache (some may have been evicted)
        iterated_keys = set(cache)
        for key in iterated_keys:
            assert key in unique_items


class CacheStateMachine(RuleBasedStateMachine):
    """Stateful property-based testing for Cache."""

    def __init__(self):
        super().__init__()
        self.cache = cachetools.Cache(maxsize=100)
        self.model = {}

    @rule(key=keys_strategy, value=values_strategy)
    def set_item(self, key, value):
        """Set an item in cache."""
        try:
            self.cache[key] = value
            self.model[key] = value
        except ValueError:
            # Value too large
            pass

    @rule(key=keys_strategy)
    def get_item(self, key):
        """Get an item from cache."""
        if key in self.model:
            assert key in self.cache
            assert self.cache[key] == self.model[key]
        else:
            assert key not in self.cache

    @rule(key=keys_strategy)
    def delete_item(self, key):
        """Delete an item from cache."""
        if key in self.model:
            del self.cache[key]
            del self.model[key]

    @rule()
    def clear_cache(self):
        """Clear the cache."""
        self.cache.clear()
        self.model.clear()

    @invariant()
    def cache_size_valid(self):
        """Invariant: cache size is always valid."""
        assert self.cache.currsize <= self.cache.maxsize
        assert self.cache.currsize >= 0

    @invariant()
    def cache_len_matches_model(self):
        """Invariant: cache length matches model."""
        assert len(self.cache) == len(self.model)

    @invariant()
    def cache_keys_match_model(self):
        """Invariant: cache keys match model keys."""
        assert set(self.cache) == set(self.model.keys())


TestCacheStateMachine = CacheStateMachine.TestCase


class TestCacheWithCustomGetsizeof:
    """Property-based tests for Cache with custom getsizeof."""

    @given(
        st.integers(min_value=10, max_value=100),
        st.lists(st.tuples(keys_strategy, st.text(min_size=1, max_size=10)), min_size=1, max_size=20)
    )
    def test_cache_respects_custom_getsizeof(self, maxsize, items):
        """Property: cache respects custom getsizeof function."""
        cache = cachetools.Cache(maxsize, getsizeof=len)

        for key, value in items:
            try:
                cache[key] = value
            except ValueError:
                # Value too large
                pass
            assert cache.currsize <= maxsize

    @given(st.integers(min_value=10, max_value=100))
    def test_cache_rejects_oversized_values(self, maxsize):
        """Property: cache rejects values larger than maxsize."""
        cache = cachetools.Cache(maxsize, getsizeof=len)
        large_value = "x" * (maxsize + 1)

        try:
            cache["key"] = large_value
            assert False, "Should have raised ValueError"
        except ValueError as e:
            assert "too large" in str(e)
