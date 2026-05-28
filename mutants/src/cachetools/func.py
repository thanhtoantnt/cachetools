"""`functools.lru_cache` compatible memoizing function decorators."""

__all__ = ("fifo_cache", "lfu_cache", "lru_cache", "rr_cache", "ttl_cache")

import math
import random
import time
from threading import Condition

from . import FIFOCache, LFUCache, LRUCache, RRCache, TTLCache
from . import cached
from . import keys
from typing import Annotated
from typing import Callable
from typing import ClassVar

MutantDict = Annotated[dict[str, Callable], "Mutant"] # type: ignore


def _mutmut_trampoline(orig, mutants, call_args, call_kwargs, self_arg = None): # type: ignore
    """Forward call to original or mutated function, depending on the environment"""
    import os # type: ignore
    mutant_under_test = os.environ['MUTANT_UNDER_TEST'] # type: ignore
    if mutant_under_test == 'fail': # type: ignore
        from mutmut.__main__ import MutmutProgrammaticFailException # type: ignore
        raise MutmutProgrammaticFailException('Failed programmatically')       # type: ignore
    elif mutant_under_test == 'stats': # type: ignore
        from mutmut.__main__ import record_trampoline_hit # type: ignore
        record_trampoline_hit(orig.__module__ + '.' + orig.__name__) # type: ignore
        # (for class methods, orig is bound and thus does not need the explicit self argument)
        result = orig(*call_args, **call_kwargs) # type: ignore
        return result # type: ignore
    prefix = orig.__module__ + '.' + orig.__name__ + '__mutmut_' # type: ignore
    if not mutant_under_test.startswith(prefix): # type: ignore
        result = orig(*call_args, **call_kwargs) # type: ignore
        return result # type: ignore
    mutant_name = mutant_under_test.rpartition('.')[-1] # type: ignore
    if self_arg is not None: # type: ignore
        # call to a class method where self is not bound
        result = mutants[mutant_name](self_arg, *call_args, **call_kwargs) # type: ignore
    else:
        result = mutants[mutant_name](*call_args, **call_kwargs) # type: ignore
    return result # type: ignore


class _UnboundTTLCache(TTLCache):
    def __init__(self, ttl, timer):
        args = [ttl, timer]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_UnboundTTLCacheǁ__init____mutmut_orig'), object.__getattribute__(self, 'xǁ_UnboundTTLCacheǁ__init____mutmut_mutants'), args, kwargs, self)
    def xǁ_UnboundTTLCacheǁ__init____mutmut_orig(self, ttl, timer):
        TTLCache.__init__(self, math.inf, ttl, timer)
    def xǁ_UnboundTTLCacheǁ__init____mutmut_1(self, ttl, timer):
        TTLCache.__init__(None, math.inf, ttl, timer)
    def xǁ_UnboundTTLCacheǁ__init____mutmut_2(self, ttl, timer):
        TTLCache.__init__(self, None, ttl, timer)
    def xǁ_UnboundTTLCacheǁ__init____mutmut_3(self, ttl, timer):
        TTLCache.__init__(self, math.inf, None, timer)
    def xǁ_UnboundTTLCacheǁ__init____mutmut_4(self, ttl, timer):
        TTLCache.__init__(self, math.inf, ttl, None)
    def xǁ_UnboundTTLCacheǁ__init____mutmut_5(self, ttl, timer):
        TTLCache.__init__(math.inf, ttl, timer)
    def xǁ_UnboundTTLCacheǁ__init____mutmut_6(self, ttl, timer):
        TTLCache.__init__(self, ttl, timer)
    def xǁ_UnboundTTLCacheǁ__init____mutmut_7(self, ttl, timer):
        TTLCache.__init__(self, math.inf, timer)
    def xǁ_UnboundTTLCacheǁ__init____mutmut_8(self, ttl, timer):
        TTLCache.__init__(self, math.inf, ttl, )
    
    xǁ_UnboundTTLCacheǁ__init____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_UnboundTTLCacheǁ__init____mutmut_1': xǁ_UnboundTTLCacheǁ__init____mutmut_1, 
        'xǁ_UnboundTTLCacheǁ__init____mutmut_2': xǁ_UnboundTTLCacheǁ__init____mutmut_2, 
        'xǁ_UnboundTTLCacheǁ__init____mutmut_3': xǁ_UnboundTTLCacheǁ__init____mutmut_3, 
        'xǁ_UnboundTTLCacheǁ__init____mutmut_4': xǁ_UnboundTTLCacheǁ__init____mutmut_4, 
        'xǁ_UnboundTTLCacheǁ__init____mutmut_5': xǁ_UnboundTTLCacheǁ__init____mutmut_5, 
        'xǁ_UnboundTTLCacheǁ__init____mutmut_6': xǁ_UnboundTTLCacheǁ__init____mutmut_6, 
        'xǁ_UnboundTTLCacheǁ__init____mutmut_7': xǁ_UnboundTTLCacheǁ__init____mutmut_7, 
        'xǁ_UnboundTTLCacheǁ__init____mutmut_8': xǁ_UnboundTTLCacheǁ__init____mutmut_8
    }
    xǁ_UnboundTTLCacheǁ__init____mutmut_orig.__name__ = 'xǁ_UnboundTTLCacheǁ__init__'

    @property
    def maxsize(self):  # type: ignore
        return None


def _cache(cache, maxsize, typed):
    args = [cache, maxsize, typed]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x__cache__mutmut_orig, x__cache__mutmut_mutants, args, kwargs, None)


def x__cache__mutmut_orig(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_1(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = None
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_2(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = None
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_3(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=True)(None)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_4(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=None, key=key, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_5(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=None, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_6(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=None, info=True)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_7(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=None)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_8(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(key=key, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_9(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_10(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, info=True)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_11(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), )(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_12(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=False)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_13(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = None  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_14(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: None  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_15(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: {"XXmaxsizeXX": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_16(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: {"MAXSIZE": maxsize, "typed": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_17(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "XXtypedXX": typed}  # type: ignore
        return wrapper

    return decorator


def x__cache__mutmut_18(cache, maxsize, typed):
    def decorator(func):
        # like functools.lru_cache, this has to be thread-safe;
        # additionally, this also prevents cache stampede scenarios
        # using a condition variable
        key = keys.typedkey if typed else keys.hashkey
        wrapper = cached(cache=cache, key=key, condition=Condition(), info=True)(func)
        wrapper.cache_parameters = lambda: {"maxsize": maxsize, "TYPED": typed}  # type: ignore
        return wrapper

    return decorator

x__cache__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x__cache__mutmut_1': x__cache__mutmut_1, 
    'x__cache__mutmut_2': x__cache__mutmut_2, 
    'x__cache__mutmut_3': x__cache__mutmut_3, 
    'x__cache__mutmut_4': x__cache__mutmut_4, 
    'x__cache__mutmut_5': x__cache__mutmut_5, 
    'x__cache__mutmut_6': x__cache__mutmut_6, 
    'x__cache__mutmut_7': x__cache__mutmut_7, 
    'x__cache__mutmut_8': x__cache__mutmut_8, 
    'x__cache__mutmut_9': x__cache__mutmut_9, 
    'x__cache__mutmut_10': x__cache__mutmut_10, 
    'x__cache__mutmut_11': x__cache__mutmut_11, 
    'x__cache__mutmut_12': x__cache__mutmut_12, 
    'x__cache__mutmut_13': x__cache__mutmut_13, 
    'x__cache__mutmut_14': x__cache__mutmut_14, 
    'x__cache__mutmut_15': x__cache__mutmut_15, 
    'x__cache__mutmut_16': x__cache__mutmut_16, 
    'x__cache__mutmut_17': x__cache__mutmut_17, 
    'x__cache__mutmut_18': x__cache__mutmut_18
}
x__cache__mutmut_orig.__name__ = 'x__cache'


def fifo_cache(maxsize=128, typed=False):
    args = [maxsize, typed]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_fifo_cache__mutmut_orig, x_fifo_cache__mutmut_mutants, args, kwargs, None)


def x_fifo_cache__mutmut_orig(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_1(maxsize=129, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_2(maxsize=128, typed=True):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_3(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is not None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_4(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache(None, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_5(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, None)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_6(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache(None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_7(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_8(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, )
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_9(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(None):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_10(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(None)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_11(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(None, 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_12(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), None, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_13(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, None)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_14(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_15(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_16(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, )(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_17(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(None), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_18(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(129), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_19(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 129, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, typed)


def x_fifo_cache__mutmut_20(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(None, maxsize, typed)


def x_fifo_cache__mutmut_21(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), None, typed)


def x_fifo_cache__mutmut_22(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, None)


def x_fifo_cache__mutmut_23(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(maxsize, typed)


def x_fifo_cache__mutmut_24(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), typed)


def x_fifo_cache__mutmut_25(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(maxsize), maxsize, )


def x_fifo_cache__mutmut_26(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a First In First Out (FIFO)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(FIFOCache(128), 128, typed)(maxsize)
    else:
        return _cache(FIFOCache(None), maxsize, typed)

x_fifo_cache__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_fifo_cache__mutmut_1': x_fifo_cache__mutmut_1, 
    'x_fifo_cache__mutmut_2': x_fifo_cache__mutmut_2, 
    'x_fifo_cache__mutmut_3': x_fifo_cache__mutmut_3, 
    'x_fifo_cache__mutmut_4': x_fifo_cache__mutmut_4, 
    'x_fifo_cache__mutmut_5': x_fifo_cache__mutmut_5, 
    'x_fifo_cache__mutmut_6': x_fifo_cache__mutmut_6, 
    'x_fifo_cache__mutmut_7': x_fifo_cache__mutmut_7, 
    'x_fifo_cache__mutmut_8': x_fifo_cache__mutmut_8, 
    'x_fifo_cache__mutmut_9': x_fifo_cache__mutmut_9, 
    'x_fifo_cache__mutmut_10': x_fifo_cache__mutmut_10, 
    'x_fifo_cache__mutmut_11': x_fifo_cache__mutmut_11, 
    'x_fifo_cache__mutmut_12': x_fifo_cache__mutmut_12, 
    'x_fifo_cache__mutmut_13': x_fifo_cache__mutmut_13, 
    'x_fifo_cache__mutmut_14': x_fifo_cache__mutmut_14, 
    'x_fifo_cache__mutmut_15': x_fifo_cache__mutmut_15, 
    'x_fifo_cache__mutmut_16': x_fifo_cache__mutmut_16, 
    'x_fifo_cache__mutmut_17': x_fifo_cache__mutmut_17, 
    'x_fifo_cache__mutmut_18': x_fifo_cache__mutmut_18, 
    'x_fifo_cache__mutmut_19': x_fifo_cache__mutmut_19, 
    'x_fifo_cache__mutmut_20': x_fifo_cache__mutmut_20, 
    'x_fifo_cache__mutmut_21': x_fifo_cache__mutmut_21, 
    'x_fifo_cache__mutmut_22': x_fifo_cache__mutmut_22, 
    'x_fifo_cache__mutmut_23': x_fifo_cache__mutmut_23, 
    'x_fifo_cache__mutmut_24': x_fifo_cache__mutmut_24, 
    'x_fifo_cache__mutmut_25': x_fifo_cache__mutmut_25, 
    'x_fifo_cache__mutmut_26': x_fifo_cache__mutmut_26
}
x_fifo_cache__mutmut_orig.__name__ = 'x_fifo_cache'


def lfu_cache(maxsize=128, typed=False):
    args = [maxsize, typed]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_lfu_cache__mutmut_orig, x_lfu_cache__mutmut_mutants, args, kwargs, None)


def x_lfu_cache__mutmut_orig(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_1(maxsize=129, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_2(maxsize=128, typed=True):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_3(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is not None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_4(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache(None, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_5(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, None)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_6(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache(None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_7(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_8(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, )
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_9(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(None):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_10(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(None)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_11(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(None, 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_12(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), None, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_13(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, None)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_14(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_15(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_16(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, )(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_17(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(None), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_18(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(129), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_19(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 129, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, typed)


def x_lfu_cache__mutmut_20(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(None, maxsize, typed)


def x_lfu_cache__mutmut_21(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), None, typed)


def x_lfu_cache__mutmut_22(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, None)


def x_lfu_cache__mutmut_23(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(maxsize, typed)


def x_lfu_cache__mutmut_24(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), typed)


def x_lfu_cache__mutmut_25(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(maxsize), maxsize, )


def x_lfu_cache__mutmut_26(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Frequently Used (LFU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LFUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LFUCache(None), maxsize, typed)

x_lfu_cache__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_lfu_cache__mutmut_1': x_lfu_cache__mutmut_1, 
    'x_lfu_cache__mutmut_2': x_lfu_cache__mutmut_2, 
    'x_lfu_cache__mutmut_3': x_lfu_cache__mutmut_3, 
    'x_lfu_cache__mutmut_4': x_lfu_cache__mutmut_4, 
    'x_lfu_cache__mutmut_5': x_lfu_cache__mutmut_5, 
    'x_lfu_cache__mutmut_6': x_lfu_cache__mutmut_6, 
    'x_lfu_cache__mutmut_7': x_lfu_cache__mutmut_7, 
    'x_lfu_cache__mutmut_8': x_lfu_cache__mutmut_8, 
    'x_lfu_cache__mutmut_9': x_lfu_cache__mutmut_9, 
    'x_lfu_cache__mutmut_10': x_lfu_cache__mutmut_10, 
    'x_lfu_cache__mutmut_11': x_lfu_cache__mutmut_11, 
    'x_lfu_cache__mutmut_12': x_lfu_cache__mutmut_12, 
    'x_lfu_cache__mutmut_13': x_lfu_cache__mutmut_13, 
    'x_lfu_cache__mutmut_14': x_lfu_cache__mutmut_14, 
    'x_lfu_cache__mutmut_15': x_lfu_cache__mutmut_15, 
    'x_lfu_cache__mutmut_16': x_lfu_cache__mutmut_16, 
    'x_lfu_cache__mutmut_17': x_lfu_cache__mutmut_17, 
    'x_lfu_cache__mutmut_18': x_lfu_cache__mutmut_18, 
    'x_lfu_cache__mutmut_19': x_lfu_cache__mutmut_19, 
    'x_lfu_cache__mutmut_20': x_lfu_cache__mutmut_20, 
    'x_lfu_cache__mutmut_21': x_lfu_cache__mutmut_21, 
    'x_lfu_cache__mutmut_22': x_lfu_cache__mutmut_22, 
    'x_lfu_cache__mutmut_23': x_lfu_cache__mutmut_23, 
    'x_lfu_cache__mutmut_24': x_lfu_cache__mutmut_24, 
    'x_lfu_cache__mutmut_25': x_lfu_cache__mutmut_25, 
    'x_lfu_cache__mutmut_26': x_lfu_cache__mutmut_26
}
x_lfu_cache__mutmut_orig.__name__ = 'x_lfu_cache'


def lru_cache(maxsize=128, typed=False):
    args = [maxsize, typed]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_lru_cache__mutmut_orig, x_lru_cache__mutmut_mutants, args, kwargs, None)


def x_lru_cache__mutmut_orig(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_1(maxsize=129, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_2(maxsize=128, typed=True):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_3(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is not None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_4(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache(None, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_5(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, None)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_6(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache(None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_7(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_8(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, )
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_9(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(None):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_10(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(None)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_11(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(None, 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_12(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), None, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_13(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, None)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_14(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_15(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_16(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, )(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_17(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(None), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_18(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(129), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_19(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 129, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, typed)


def x_lru_cache__mutmut_20(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(None, maxsize, typed)


def x_lru_cache__mutmut_21(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), None, typed)


def x_lru_cache__mutmut_22(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, None)


def x_lru_cache__mutmut_23(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(maxsize, typed)


def x_lru_cache__mutmut_24(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), typed)


def x_lru_cache__mutmut_25(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(maxsize), maxsize, )


def x_lru_cache__mutmut_26(maxsize=128, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(LRUCache(128), 128, typed)(maxsize)
    else:
        return _cache(LRUCache(None), maxsize, typed)

x_lru_cache__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_lru_cache__mutmut_1': x_lru_cache__mutmut_1, 
    'x_lru_cache__mutmut_2': x_lru_cache__mutmut_2, 
    'x_lru_cache__mutmut_3': x_lru_cache__mutmut_3, 
    'x_lru_cache__mutmut_4': x_lru_cache__mutmut_4, 
    'x_lru_cache__mutmut_5': x_lru_cache__mutmut_5, 
    'x_lru_cache__mutmut_6': x_lru_cache__mutmut_6, 
    'x_lru_cache__mutmut_7': x_lru_cache__mutmut_7, 
    'x_lru_cache__mutmut_8': x_lru_cache__mutmut_8, 
    'x_lru_cache__mutmut_9': x_lru_cache__mutmut_9, 
    'x_lru_cache__mutmut_10': x_lru_cache__mutmut_10, 
    'x_lru_cache__mutmut_11': x_lru_cache__mutmut_11, 
    'x_lru_cache__mutmut_12': x_lru_cache__mutmut_12, 
    'x_lru_cache__mutmut_13': x_lru_cache__mutmut_13, 
    'x_lru_cache__mutmut_14': x_lru_cache__mutmut_14, 
    'x_lru_cache__mutmut_15': x_lru_cache__mutmut_15, 
    'x_lru_cache__mutmut_16': x_lru_cache__mutmut_16, 
    'x_lru_cache__mutmut_17': x_lru_cache__mutmut_17, 
    'x_lru_cache__mutmut_18': x_lru_cache__mutmut_18, 
    'x_lru_cache__mutmut_19': x_lru_cache__mutmut_19, 
    'x_lru_cache__mutmut_20': x_lru_cache__mutmut_20, 
    'x_lru_cache__mutmut_21': x_lru_cache__mutmut_21, 
    'x_lru_cache__mutmut_22': x_lru_cache__mutmut_22, 
    'x_lru_cache__mutmut_23': x_lru_cache__mutmut_23, 
    'x_lru_cache__mutmut_24': x_lru_cache__mutmut_24, 
    'x_lru_cache__mutmut_25': x_lru_cache__mutmut_25, 
    'x_lru_cache__mutmut_26': x_lru_cache__mutmut_26
}
x_lru_cache__mutmut_orig.__name__ = 'x_lru_cache'


def rr_cache(maxsize=128, choice=random.choice, typed=False):
    args = [maxsize, choice, typed]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_rr_cache__mutmut_orig, x_rr_cache__mutmut_mutants, args, kwargs, None)


def x_rr_cache__mutmut_orig(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_1(maxsize=129, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_2(maxsize=128, choice=random.choice, typed=True):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_3(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is not None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_4(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache(None, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_5(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, None)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_6(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache(None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_7(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_8(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, )
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_9(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(None):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_10(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(None)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_11(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(None, 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_12(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), None, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_13(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, None)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_14(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_15(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_16(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, )(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_17(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(None, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_18(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, None), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_19(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_20(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, ), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_21(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(129, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_22(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 129, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, typed)


def x_rr_cache__mutmut_23(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(None, maxsize, typed)


def x_rr_cache__mutmut_24(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), None, typed)


def x_rr_cache__mutmut_25(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, None)


def x_rr_cache__mutmut_26(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(maxsize, typed)


def x_rr_cache__mutmut_27(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), typed)


def x_rr_cache__mutmut_28(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, choice), maxsize, )


def x_rr_cache__mutmut_29(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(None, choice), maxsize, typed)


def x_rr_cache__mutmut_30(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, None), maxsize, typed)


def x_rr_cache__mutmut_31(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(choice), maxsize, typed)


def x_rr_cache__mutmut_32(maxsize=128, choice=random.choice, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Random Replacement (RR)
    algorithm.

    """
    if maxsize is None:
        return _cache({}, None, typed)
    elif callable(maxsize):
        return _cache(RRCache(128, choice), 128, typed)(maxsize)
    else:
        return _cache(RRCache(maxsize, ), maxsize, typed)

x_rr_cache__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_rr_cache__mutmut_1': x_rr_cache__mutmut_1, 
    'x_rr_cache__mutmut_2': x_rr_cache__mutmut_2, 
    'x_rr_cache__mutmut_3': x_rr_cache__mutmut_3, 
    'x_rr_cache__mutmut_4': x_rr_cache__mutmut_4, 
    'x_rr_cache__mutmut_5': x_rr_cache__mutmut_5, 
    'x_rr_cache__mutmut_6': x_rr_cache__mutmut_6, 
    'x_rr_cache__mutmut_7': x_rr_cache__mutmut_7, 
    'x_rr_cache__mutmut_8': x_rr_cache__mutmut_8, 
    'x_rr_cache__mutmut_9': x_rr_cache__mutmut_9, 
    'x_rr_cache__mutmut_10': x_rr_cache__mutmut_10, 
    'x_rr_cache__mutmut_11': x_rr_cache__mutmut_11, 
    'x_rr_cache__mutmut_12': x_rr_cache__mutmut_12, 
    'x_rr_cache__mutmut_13': x_rr_cache__mutmut_13, 
    'x_rr_cache__mutmut_14': x_rr_cache__mutmut_14, 
    'x_rr_cache__mutmut_15': x_rr_cache__mutmut_15, 
    'x_rr_cache__mutmut_16': x_rr_cache__mutmut_16, 
    'x_rr_cache__mutmut_17': x_rr_cache__mutmut_17, 
    'x_rr_cache__mutmut_18': x_rr_cache__mutmut_18, 
    'x_rr_cache__mutmut_19': x_rr_cache__mutmut_19, 
    'x_rr_cache__mutmut_20': x_rr_cache__mutmut_20, 
    'x_rr_cache__mutmut_21': x_rr_cache__mutmut_21, 
    'x_rr_cache__mutmut_22': x_rr_cache__mutmut_22, 
    'x_rr_cache__mutmut_23': x_rr_cache__mutmut_23, 
    'x_rr_cache__mutmut_24': x_rr_cache__mutmut_24, 
    'x_rr_cache__mutmut_25': x_rr_cache__mutmut_25, 
    'x_rr_cache__mutmut_26': x_rr_cache__mutmut_26, 
    'x_rr_cache__mutmut_27': x_rr_cache__mutmut_27, 
    'x_rr_cache__mutmut_28': x_rr_cache__mutmut_28, 
    'x_rr_cache__mutmut_29': x_rr_cache__mutmut_29, 
    'x_rr_cache__mutmut_30': x_rr_cache__mutmut_30, 
    'x_rr_cache__mutmut_31': x_rr_cache__mutmut_31, 
    'x_rr_cache__mutmut_32': x_rr_cache__mutmut_32
}
x_rr_cache__mutmut_orig.__name__ = 'x_rr_cache'


def ttl_cache(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    args = [maxsize, ttl, timer, typed]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_ttl_cache__mutmut_orig, x_ttl_cache__mutmut_mutants, args, kwargs, None)


def x_ttl_cache__mutmut_orig(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_1(maxsize=129, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_2(maxsize=128, ttl=601, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_3(maxsize=128, ttl=600, timer=time.monotonic, typed=True):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_4(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is not None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_5(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(None, None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_6(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, None)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_7(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_8(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_9(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, )
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_10(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(None, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_11(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, None), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_12(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_13(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, ), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_14(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(None):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_15(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(None)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_16(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(None, 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_17(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), None, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_18(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, None)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_19(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_20(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_21(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, )(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_22(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(None, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_23(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, None, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_24(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, None), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_25(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_26(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_27(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, ), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_28(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(129, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_29(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 129, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_30(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(None, maxsize, typed)


def x_ttl_cache__mutmut_31(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), None, typed)


def x_ttl_cache__mutmut_32(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, None)


def x_ttl_cache__mutmut_33(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(maxsize, typed)


def x_ttl_cache__mutmut_34(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), typed)


def x_ttl_cache__mutmut_35(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, timer), maxsize, )


def x_ttl_cache__mutmut_36(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(None, ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_37(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, None, timer), maxsize, typed)


def x_ttl_cache__mutmut_38(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, None), maxsize, typed)


def x_ttl_cache__mutmut_39(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(ttl, timer), maxsize, typed)


def x_ttl_cache__mutmut_40(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, timer), maxsize, typed)


def x_ttl_cache__mutmut_41(maxsize=128, ttl=600, timer=time.monotonic, typed=False):
    """Decorator to wrap a function with a memoizing callable that saves
    up to `maxsize` results based on a Least Recently Used (LRU)
    algorithm with a per-item time-to-live (TTL) value.

    """
    if maxsize is None:
        return _cache(_UnboundTTLCache(ttl, timer), None, typed)
    elif callable(maxsize):
        return _cache(TTLCache(128, ttl, timer), 128, typed)(maxsize)
    else:
        return _cache(TTLCache(maxsize, ttl, ), maxsize, typed)

x_ttl_cache__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_ttl_cache__mutmut_1': x_ttl_cache__mutmut_1, 
    'x_ttl_cache__mutmut_2': x_ttl_cache__mutmut_2, 
    'x_ttl_cache__mutmut_3': x_ttl_cache__mutmut_3, 
    'x_ttl_cache__mutmut_4': x_ttl_cache__mutmut_4, 
    'x_ttl_cache__mutmut_5': x_ttl_cache__mutmut_5, 
    'x_ttl_cache__mutmut_6': x_ttl_cache__mutmut_6, 
    'x_ttl_cache__mutmut_7': x_ttl_cache__mutmut_7, 
    'x_ttl_cache__mutmut_8': x_ttl_cache__mutmut_8, 
    'x_ttl_cache__mutmut_9': x_ttl_cache__mutmut_9, 
    'x_ttl_cache__mutmut_10': x_ttl_cache__mutmut_10, 
    'x_ttl_cache__mutmut_11': x_ttl_cache__mutmut_11, 
    'x_ttl_cache__mutmut_12': x_ttl_cache__mutmut_12, 
    'x_ttl_cache__mutmut_13': x_ttl_cache__mutmut_13, 
    'x_ttl_cache__mutmut_14': x_ttl_cache__mutmut_14, 
    'x_ttl_cache__mutmut_15': x_ttl_cache__mutmut_15, 
    'x_ttl_cache__mutmut_16': x_ttl_cache__mutmut_16, 
    'x_ttl_cache__mutmut_17': x_ttl_cache__mutmut_17, 
    'x_ttl_cache__mutmut_18': x_ttl_cache__mutmut_18, 
    'x_ttl_cache__mutmut_19': x_ttl_cache__mutmut_19, 
    'x_ttl_cache__mutmut_20': x_ttl_cache__mutmut_20, 
    'x_ttl_cache__mutmut_21': x_ttl_cache__mutmut_21, 
    'x_ttl_cache__mutmut_22': x_ttl_cache__mutmut_22, 
    'x_ttl_cache__mutmut_23': x_ttl_cache__mutmut_23, 
    'x_ttl_cache__mutmut_24': x_ttl_cache__mutmut_24, 
    'x_ttl_cache__mutmut_25': x_ttl_cache__mutmut_25, 
    'x_ttl_cache__mutmut_26': x_ttl_cache__mutmut_26, 
    'x_ttl_cache__mutmut_27': x_ttl_cache__mutmut_27, 
    'x_ttl_cache__mutmut_28': x_ttl_cache__mutmut_28, 
    'x_ttl_cache__mutmut_29': x_ttl_cache__mutmut_29, 
    'x_ttl_cache__mutmut_30': x_ttl_cache__mutmut_30, 
    'x_ttl_cache__mutmut_31': x_ttl_cache__mutmut_31, 
    'x_ttl_cache__mutmut_32': x_ttl_cache__mutmut_32, 
    'x_ttl_cache__mutmut_33': x_ttl_cache__mutmut_33, 
    'x_ttl_cache__mutmut_34': x_ttl_cache__mutmut_34, 
    'x_ttl_cache__mutmut_35': x_ttl_cache__mutmut_35, 
    'x_ttl_cache__mutmut_36': x_ttl_cache__mutmut_36, 
    'x_ttl_cache__mutmut_37': x_ttl_cache__mutmut_37, 
    'x_ttl_cache__mutmut_38': x_ttl_cache__mutmut_38, 
    'x_ttl_cache__mutmut_39': x_ttl_cache__mutmut_39, 
    'x_ttl_cache__mutmut_40': x_ttl_cache__mutmut_40, 
    'x_ttl_cache__mutmut_41': x_ttl_cache__mutmut_41
}
x_ttl_cache__mutmut_orig.__name__ = 'x_ttl_cache'
