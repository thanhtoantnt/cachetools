"""Property-based tests for key generation functions."""

import pickle
from hypothesis import given, strategies as st, assume
from cachetools.keys import hashkey, methodkey, typedkey, typedmethodkey, _HashedTuple


# Strategy for hashable values
hashable_values = st.one_of(
    st.integers(),
    st.floats(allow_nan=False, allow_infinity=False),
    st.text(),
    st.binary(),
    st.booleans(),
    st.none(),
    st.tuples(st.integers(), st.text()),
)


class TestHashkey:
    """Property-based tests for hashkey function."""

    @given(st.lists(hashable_values, max_size=10))
    def test_hashkey_deterministic(self, args):
        """Property: hashkey is deterministic - same inputs produce same key."""
        key1 = hashkey(*args)
        key2 = hashkey(*args)
        assert key1 == key2
        assert hash(key1) == hash(key2)

    @given(st.lists(hashable_values, max_size=10))
    def test_hashkey_returns_hashed_tuple(self, args):
        """Property: hashkey always returns a _HashedTuple."""
        key = hashkey(*args)
        assert isinstance(key, _HashedTuple)
        assert isinstance(key, tuple)

    @given(
        st.lists(hashable_values, max_size=5),
        st.dictionaries(st.text(min_size=1), hashable_values, max_size=5)
    )
    def test_hashkey_with_kwargs_deterministic(self, args, kwargs):
        """Property: hashkey with kwargs is deterministic."""
        key1 = hashkey(*args, **kwargs)
        key2 = hashkey(*args, **kwargs)
        assert key1 == key2
        assert hash(key1) == hash(key2)

    @given(
        st.lists(hashable_values, max_size=5),
        st.dictionaries(st.text(min_size=1), hashable_values, min_size=1, max_size=5)
    )
    def test_hashkey_kwargs_order_independent(self, args, kwargs):
        """Property: kwargs order doesn't affect the key (sorted internally)."""
        key1 = hashkey(*args, **kwargs)
        # Create kwargs in different order
        reversed_kwargs = dict(reversed(list(kwargs.items())))
        key2 = hashkey(*args, **reversed_kwargs)
        assert key1 == key2

    @given(st.lists(hashable_values, min_size=1, max_size=10))
    def test_hashkey_different_args_different_keys(self, args):
        """Property: different args should produce different keys (collision resistance)."""
        assume(len(args) > 1)
        key1 = hashkey(*args)
        key2 = hashkey(*args[:-1])  # Remove last element
        assert key1 != key2

    @given(st.lists(hashable_values, max_size=10))
    def test_hashkey_hash_cached(self, args):
        """Property: hash value is cached after first computation."""
        key = hashkey(*args)
        hash1 = hash(key)
        hash2 = hash(key)
        # Both should return the same value
        assert hash1 == hash2

    @given(st.lists(hashable_values, max_size=10))
    def test_hashkey_pickleable(self, args):
        """Property: hashkey results are pickleable."""
        key = hashkey(*args)
        pickled = pickle.dumps(key)
        unpickled = pickle.loads(pickled)
        assert key == unpickled
        assert hash(key) == hash(unpickled)

    @given(
        st.lists(hashable_values, max_size=5),
        st.text(min_size=1),
        hashable_values
    )
    def test_hashkey_args_vs_kwargs_different(self, args, kwarg_name, kwarg_value):
        """Property: same value as arg vs kwarg produces different keys."""
        key_with_arg = hashkey(*args, kwarg_value)
        key_with_kwarg = hashkey(*args, **{kwarg_name: kwarg_value})
        # These should be different because one has kwargs, one doesn't
        assert key_with_arg != key_with_kwarg


class TestMethodkey:
    """Property-based tests for methodkey function."""

    @given(st.integers(), st.lists(hashable_values, max_size=10))
    def test_methodkey_ignores_self(self, self_arg, args):
        """Property: methodkey ignores self argument (first arg)."""
        key1 = methodkey(self_arg, *args)
        key2 = methodkey(object(), *args)  # Different self
        # Keys should be the same because self is ignored
        assert key1 == key2

    @given(st.integers(), st.lists(hashable_values, max_size=10))
    def test_methodkey_deterministic(self, self_arg, args):
        """Property: methodkey is deterministic."""
        key1 = methodkey(self_arg, *args)
        key2 = methodkey(self_arg, *args)
        assert key1 == key2
        assert hash(key1) == hash(key2)


class TestTypedkey:
    """Property-based tests for typedkey function."""

    @given(st.lists(hashable_values, max_size=10))
    def test_typedkey_deterministic(self, args):
        """Property: typedkey is deterministic."""
        key1 = typedkey(*args)
        key2 = typedkey(*args)
        assert key1 == key2
        assert hash(key1) == hash(key2)

    @given(st.integers(min_value=-1000, max_value=1000))
    def test_typedkey_distinguishes_types(self, val):
        """Property: typedkey distinguishes between different types with same value."""
        # Use same numeric value but different types
        key_int = typedkey(val)
        key_float = typedkey(float(val))
        # Types differ, so keys should differ
        assert key_int != key_float

    @given(st.lists(hashable_values, max_size=10))
    def test_typedkey_returns_hashed_tuple(self, args):
        """Property: typedkey returns a _HashedTuple."""
        key = typedkey(*args)
        assert isinstance(key, _HashedTuple)

    @given(
        st.lists(hashable_values, max_size=5),
        st.dictionaries(st.text(min_size=1), hashable_values, max_size=5)
    )
    def test_typedkey_with_kwargs_deterministic(self, args, kwargs):
        """Property: typedkey with kwargs is deterministic."""
        key1 = typedkey(*args, **kwargs)
        key2 = typedkey(*args, **kwargs)
        assert key1 == key2

    @given(st.lists(hashable_values, max_size=10))
    def test_typedkey_pickleable(self, args):
        """Property: typedkey results are pickleable."""
        key = typedkey(*args)
        pickled = pickle.dumps(key)
        unpickled = pickle.loads(pickled)
        assert key == unpickled


class TestTypedmethodkey:
    """Property-based tests for typedmethodkey function."""

    @given(st.integers(), st.lists(hashable_values, max_size=10))
    def test_typedmethodkey_ignores_self(self, self_arg, args):
        """Property: typedmethodkey ignores self argument."""
        key1 = typedmethodkey(self_arg, *args)
        key2 = typedmethodkey(object(), *args)
        assert key1 == key2

    @given(st.integers(), st.lists(hashable_values, max_size=10))
    def test_typedmethodkey_deterministic(self, self_arg, args):
        """Property: typedmethodkey is deterministic."""
        key1 = typedmethodkey(self_arg, *args)
        key2 = typedmethodkey(self_arg, *args)
        assert key1 == key2


class TestHashedTuple:
    """Property-based tests for _HashedTuple class."""

    @given(st.lists(hashable_values, max_size=10))
    def test_hashed_tuple_add(self, values):
        """Property: adding tuples produces a _HashedTuple."""
        ht = _HashedTuple(values)
        result = ht + (1, 2, 3)
        assert isinstance(result, _HashedTuple)

    @given(st.lists(hashable_values, max_size=10))
    def test_hashed_tuple_radd(self, values):
        """Property: reverse add produces a _HashedTuple."""
        ht = _HashedTuple(values)
        result = (1, 2, 3) + ht
        assert isinstance(result, _HashedTuple)

    @given(st.lists(hashable_values, max_size=10))
    def test_hashed_tuple_hash_idempotent(self, values):
        """Property: hashing multiple times returns same value."""
        ht = _HashedTuple(values)
        hash1 = hash(ht)
        hash2 = hash(ht)
        hash3 = hash(ht)
        assert hash1 == hash2 == hash3

    @given(st.lists(hashable_values, max_size=10))
    def test_hashed_tuple_pickle_roundtrip(self, values):
        """Property: _HashedTuple survives pickle roundtrip."""
        ht = _HashedTuple(values)
        pickled = pickle.dumps(ht)
        unpickled = pickle.loads(pickled)
        assert ht == unpickled
        assert hash(ht) == hash(unpickled)
