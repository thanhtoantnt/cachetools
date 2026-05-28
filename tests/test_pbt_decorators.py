"""Property-based tests for caching decorators."""

from hypothesis import given, strategies as st, settings
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant
import cachetools
from threading import Lock, Condition


keys_strategy = st.one_of(st.integers(min_value=-100, max_value=100), st.text(min_size=1, max_size=20))
values_strategy = st.one_of(st.integers(), st.text(), st.booleans())


class TestCachedDecoratorProperties:
    """Property-based tests for @cached decorator."""

    @given(st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20))
    def test_cached_memoization(self, inputs):
        """Property: cached decorator memoizes function results."""
        call_count = [0]
        cache = cachetools.LRUCache(maxsize=100)

        @cachetools.cached(cache)
        def expensive_func(x):
            call_count[0] += 1
            return x * 2

        # Call function with same inputs multiple times
        results = []
        for inp in inputs:
            results.append(expensive_func(inp))

        # Call again with same inputs
        for inp in inputs:
            expensive_func(inp)

        # Function should be called once per unique input
        unique_inputs = len(set(inputs))
        assert call_count[0] == unique_inputs

    @given(st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20))
    def test_cached_returns_correct_values(self, inputs):
        """Property: cached decorator returns correct values."""
        cache = cachetools.LRUCache(maxsize=100)

        @cachetools.cached(cache)
        def func(x):
            return x * 2

        for inp in inputs:
            result = func(inp)
            assert result == inp * 2

    @given(st.integers(min_value=0, max_value=100))
    def test_cached_cache_clear(self, value):
        """Property: cache_clear() clears the cache."""
        call_count = [0]
        cache = cachetools.LRUCache(maxsize=100)

        @cachetools.cached(cache)
        def func(x):
            call_count[0] += 1
            return x * 2

        # Call function
        func(value)
        assert call_count[0] == 1

        # Call again (should use cache)
        func(value)
        assert call_count[0] == 1

        # Clear cache
        func.cache_clear()

        # Call again (should recompute)
        func(value)
        assert call_count[0] == 2

    @given(st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20))
    def test_cached_with_info(self, inputs):
        """Property: cache_info() tracks hits and misses correctly."""
        cache = cachetools.LRUCache(maxsize=100)

        @cachetools.cached(cache, info=True)
        def func(x):
            return x * 2

        # Call with unique inputs
        unique_inputs = list(set(inputs))
        for inp in unique_inputs:
            func(inp)

        info = func.cache_info()
        assert info.misses == len(unique_inputs)
        assert info.hits == 0

        # Call again with same inputs
        for inp in unique_inputs:
            func(inp)

        info = func.cache_info()
        assert info.hits == len(unique_inputs)

    @given(st.integers(min_value=0, max_value=100))
    def test_cached_with_lock(self, value):
        """Property: cached with lock is thread-safe."""
        cache = cachetools.LRUCache(maxsize=100)
        lock = Lock()

        @cachetools.cached(cache, lock=lock)
        def func(x):
            return x * 2

        result = func(value)
        assert result == value * 2

    @given(st.integers(min_value=0, max_value=100))
    def test_cached_with_condition(self, value):
        """Property: cached with condition prevents cache stampede."""
        cache = cachetools.LRUCache(maxsize=100)
        cond = Condition()

        @cachetools.cached(cache, condition=cond)
        def func(x):
            return x * 2

        result = func(value)
        assert result == value * 2

    @given(
        st.integers(min_value=0, max_value=100),
        st.integers(min_value=0, max_value=100)
    )
    def test_cached_with_kwargs(self, arg, kwarg):
        """Property: cached handles kwargs correctly."""
        cache = cachetools.LRUCache(maxsize=100)

        @cachetools.cached(cache)
        def func(x, y=0):
            return x + y

        result1 = func(arg, y=kwarg)
        result2 = func(arg, y=kwarg)

        assert result1 == result2 == arg + kwarg

    @given(st.integers(min_value=1, max_value=10))
    def test_cached_respects_maxsize(self, maxsize):
        """Property: cache respects maxsize limit."""
        cache = cachetools.LRUCache(maxsize=maxsize)

        @cachetools.cached(cache)
        def func(x):
            return x * 2

        # Call with more inputs than maxsize
        for i in range(maxsize * 2):
            func(i)

        # Cache should not exceed maxsize
        assert len(cache) <= maxsize


class TestCachedmethodDecoratorProperties:
    """Property-based tests for @cachedmethod decorator."""

    @given(st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20))
    def test_cachedmethod_memoization(self, inputs):
        """Property: cachedmethod decorator memoizes method results."""
        class MyClass:
            def __init__(self):
                self.cache = cachetools.LRUCache(maxsize=100)
                self.call_count = 0

            @cachetools.cachedmethod(lambda self: self.cache)
            def expensive_method(self, x):
                self.call_count += 1
                return x * 2

        obj = MyClass()

        # Call method with same inputs multiple times
        for inp in inputs:
            obj.expensive_method(inp)

        # Call again with same inputs
        for inp in inputs:
            obj.expensive_method(inp)

        # Method should be called once per unique input
        unique_inputs = len(set(inputs))
        assert obj.call_count == unique_inputs

    @given(st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20))
    def test_cachedmethod_returns_correct_values(self, inputs):
        """Property: cachedmethod returns correct values."""
        class MyClass:
            def __init__(self):
                self.cache = cachetools.LRUCache(maxsize=100)

            @cachetools.cachedmethod(lambda self: self.cache)
            def method(self, x):
                return x * 2

        obj = MyClass()

        for inp in inputs:
            result = obj.method(inp)
            assert result == inp * 2

    @given(st.integers(min_value=0, max_value=100))
    def test_cachedmethod_cache_clear(self, value):
        """Property: cache_clear() clears the method cache."""
        class MyClass:
            def __init__(self):
                self.cache = cachetools.LRUCache(maxsize=100)
                self.call_count = 0

            @cachetools.cachedmethod(lambda self: self.cache)
            def method(self, x):
                self.call_count += 1
                return x * 2

        obj = MyClass()

        # Call method
        obj.method(value)
        assert obj.call_count == 1

        # Call again (should use cache)
        obj.method(value)
        assert obj.call_count == 1

        # Clear cache
        obj.method.cache_clear()

        # Call again (should recompute)
        obj.method(value)
        assert obj.call_count == 2

    @given(st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20))
    def test_cachedmethod_with_info(self, inputs):
        """Property: cache_info() tracks hits and misses correctly."""
        class MyClass:
            def __init__(self):
                self.cache = cachetools.LRUCache(maxsize=100)

            @cachetools.cachedmethod(lambda self: self.cache, info=True)
            def method(self, x):
                return x * 2

        obj = MyClass()

        # Call with unique inputs
        unique_inputs = list(set(inputs))
        for inp in unique_inputs:
            obj.method(inp)

        info = obj.method.cache_info()
        assert info.misses == len(unique_inputs)
        assert info.hits == 0

        # Call again with same inputs
        for inp in unique_inputs:
            obj.method(inp)

        info = obj.method.cache_info()
        assert info.hits == len(unique_inputs)

    @given(st.integers(min_value=0, max_value=100))
    def test_cachedmethod_separate_caches_per_instance(self, value):
        """Property: each instance has its own cache."""
        class MyClass:
            def __init__(self):
                self.cache = cachetools.LRUCache(maxsize=100)
                self.call_count = 0

            @cachetools.cachedmethod(lambda self: self.cache)
            def method(self, x):
                self.call_count += 1
                return x * 2

        obj1 = MyClass()
        obj2 = MyClass()

        # Call on obj1
        obj1.method(value)
        assert obj1.call_count == 1
        assert obj2.call_count == 0

        # Call on obj2
        obj2.method(value)
        assert obj1.call_count == 1
        assert obj2.call_count == 1

    @given(st.integers(min_value=0, max_value=100))
    def test_cachedmethod_with_lock(self, value):
        """Property: cachedmethod with lock is thread-safe."""
        class MyClass:
            def __init__(self):
                self.cache = cachetools.LRUCache(maxsize=100)
                self.lock = Lock()

            @cachetools.cachedmethod(lambda self: self.cache, lock=lambda self: self.lock)
            def method(self, x):
                return x * 2

        obj = MyClass()
        result = obj.method(value)
        assert result == value * 2


class TestFuncDecoratorsProperties:
    """Property-based tests for func module decorators."""

    @given(st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20))
    def test_lru_cache_memoization(self, inputs):
        """Property: lru_cache decorator memoizes results."""
        from cachetools import func
        call_count = [0]

        @func.lru_cache(maxsize=100)
        def test_func(x):
            call_count[0] += 1
            return x * 2

        # Call with inputs
        for inp in inputs:
            test_func(inp)

        # Call again
        for inp in inputs:
            test_func(inp)

        # Should be called once per unique input
        unique_inputs = len(set(inputs))
        assert call_count[0] == unique_inputs

    @given(st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20))
    def test_fifo_cache_memoization(self, inputs):
        """Property: fifo_cache decorator memoizes results."""
        from cachetools import func
        call_count = [0]

        @func.fifo_cache(maxsize=100)
        def test_func(x):
            call_count[0] += 1
            return x * 2

        # Call with inputs
        for inp in inputs:
            test_func(inp)

        # Call again
        for inp in inputs:
            test_func(inp)

        # Should be called once per unique input
        unique_inputs = len(set(inputs))
        assert call_count[0] == unique_inputs

    @given(st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20))
    def test_lfu_cache_memoization(self, inputs):
        """Property: lfu_cache decorator memoizes results."""
        from cachetools import func
        call_count = [0]

        @func.lfu_cache(maxsize=100)
        def test_func(x):
            call_count[0] += 1
            return x * 2

        # Call with inputs
        for inp in inputs:
            test_func(inp)

        # Call again
        for inp in inputs:
            test_func(inp)

        # Should be called once per unique input
        unique_inputs = len(set(inputs))
        assert call_count[0] == unique_inputs

    @given(st.integers(min_value=0, max_value=100))
    def test_cache_info_available(self, value):
        """Property: func decorators provide cache_info()."""
        from cachetools import func

        @func.lru_cache(maxsize=100)
        def test_func(x):
            return x * 2

        test_func(value)
        info = test_func.cache_info()

        assert info.misses == 1
        assert info.hits == 0

        test_func(value)
        info = test_func.cache_info()

        assert info.hits == 1

    @given(st.integers(min_value=0, max_value=100))
    def test_cache_clear_available(self, value):
        """Property: func decorators provide cache_clear()."""
        from cachetools import func
        call_count = [0]

        @func.lru_cache(maxsize=100)
        def test_func(x):
            call_count[0] += 1
            return x * 2

        test_func(value)
        test_func(value)
        assert call_count[0] == 1

        test_func.cache_clear()
        test_func(value)
        assert call_count[0] == 2
