"""Extensible memoizing collections and decorators."""

__all__ = (
    "Cache",
    "FIFOCache",
    "LFUCache",
    "LRUCache",
    "RRCache",
    "TLRUCache",
    "TTLCache",
    "cached",
    "cachedmethod",
)

__version__ = "7.1.4"

import collections
import collections.abc
import functools
import heapq
import random
import time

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


class _DefaultSize:
    """A minimal "fake" dict that returns a constant size 1 for any key."""

    __slots__ = ()

    def __getitem__(self, _key):
        args = [_key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_DefaultSizeǁ__getitem____mutmut_orig'), object.__getattribute__(self, 'xǁ_DefaultSizeǁ__getitem____mutmut_mutants'), args, kwargs, self)

    def xǁ_DefaultSizeǁ__getitem____mutmut_orig(self, _key):
        return 1

    def xǁ_DefaultSizeǁ__getitem____mutmut_1(self, _key):
        return 2
    
    xǁ_DefaultSizeǁ__getitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_DefaultSizeǁ__getitem____mutmut_1': xǁ_DefaultSizeǁ__getitem____mutmut_1
    }
    xǁ_DefaultSizeǁ__getitem____mutmut_orig.__name__ = 'xǁ_DefaultSizeǁ__getitem__'

    def __setitem__(self, _key, _value):
        pass

    def pop(self, _key):
        args = [_key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_DefaultSizeǁpop__mutmut_orig'), object.__getattribute__(self, 'xǁ_DefaultSizeǁpop__mutmut_mutants'), args, kwargs, self)

    def xǁ_DefaultSizeǁpop__mutmut_orig(self, _key):
        return 1

    def xǁ_DefaultSizeǁpop__mutmut_1(self, _key):
        return 2
    
    xǁ_DefaultSizeǁpop__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_DefaultSizeǁpop__mutmut_1': xǁ_DefaultSizeǁpop__mutmut_1
    }
    xǁ_DefaultSizeǁpop__mutmut_orig.__name__ = 'xǁ_DefaultSizeǁpop'

    def clear(self):
        pass


class Cache(collections.abc.MutableMapping):
    """Mutable mapping to serve as a simple cache or cache base class."""

    __marker = object()

    __size = _DefaultSize()

    def __init__(self, maxsize, getsizeof=None):
        args = [maxsize, getsizeof]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁ__init____mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁ__init____mutmut_mutants'), args, kwargs, self)

    def xǁCacheǁ__init____mutmut_orig(self, maxsize, getsizeof=None):
        if getsizeof:
            self.getsizeof = getsizeof
        if self.getsizeof is not Cache.getsizeof:
            self.__size = dict()
        self.__data = dict()
        self.__currsize = 0
        self.__maxsize = maxsize

    def xǁCacheǁ__init____mutmut_1(self, maxsize, getsizeof=None):
        if getsizeof:
            self.getsizeof = None
        if self.getsizeof is not Cache.getsizeof:
            self.__size = dict()
        self.__data = dict()
        self.__currsize = 0
        self.__maxsize = maxsize

    def xǁCacheǁ__init____mutmut_2(self, maxsize, getsizeof=None):
        if getsizeof:
            self.getsizeof = getsizeof
        if self.getsizeof is Cache.getsizeof:
            self.__size = dict()
        self.__data = dict()
        self.__currsize = 0
        self.__maxsize = maxsize

    def xǁCacheǁ__init____mutmut_3(self, maxsize, getsizeof=None):
        if getsizeof:
            self.getsizeof = getsizeof
        if self.getsizeof is not Cache.getsizeof:
            self.__size = None
        self.__data = dict()
        self.__currsize = 0
        self.__maxsize = maxsize

    def xǁCacheǁ__init____mutmut_4(self, maxsize, getsizeof=None):
        if getsizeof:
            self.getsizeof = getsizeof
        if self.getsizeof is not Cache.getsizeof:
            self.__size = dict()
        self.__data = None
        self.__currsize = 0
        self.__maxsize = maxsize

    def xǁCacheǁ__init____mutmut_5(self, maxsize, getsizeof=None):
        if getsizeof:
            self.getsizeof = getsizeof
        if self.getsizeof is not Cache.getsizeof:
            self.__size = dict()
        self.__data = dict()
        self.__currsize = None
        self.__maxsize = maxsize

    def xǁCacheǁ__init____mutmut_6(self, maxsize, getsizeof=None):
        if getsizeof:
            self.getsizeof = getsizeof
        if self.getsizeof is not Cache.getsizeof:
            self.__size = dict()
        self.__data = dict()
        self.__currsize = 1
        self.__maxsize = maxsize

    def xǁCacheǁ__init____mutmut_7(self, maxsize, getsizeof=None):
        if getsizeof:
            self.getsizeof = getsizeof
        if self.getsizeof is not Cache.getsizeof:
            self.__size = dict()
        self.__data = dict()
        self.__currsize = 0
        self.__maxsize = None
    
    xǁCacheǁ__init____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁ__init____mutmut_1': xǁCacheǁ__init____mutmut_1, 
        'xǁCacheǁ__init____mutmut_2': xǁCacheǁ__init____mutmut_2, 
        'xǁCacheǁ__init____mutmut_3': xǁCacheǁ__init____mutmut_3, 
        'xǁCacheǁ__init____mutmut_4': xǁCacheǁ__init____mutmut_4, 
        'xǁCacheǁ__init____mutmut_5': xǁCacheǁ__init____mutmut_5, 
        'xǁCacheǁ__init____mutmut_6': xǁCacheǁ__init____mutmut_6, 
        'xǁCacheǁ__init____mutmut_7': xǁCacheǁ__init____mutmut_7
    }
    xǁCacheǁ__init____mutmut_orig.__name__ = 'xǁCacheǁ__init__'

    def __repr__(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁ__repr____mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁ__repr____mutmut_mutants'), args, kwargs, self)

    def xǁCacheǁ__repr____mutmut_orig(self):
        return "%s(%s, maxsize=%r, currsize=%r)" % (
            type(self).__name__,
            repr(self.__data),
            self.__maxsize,
            self.__currsize,
        )

    def xǁCacheǁ__repr____mutmut_1(self):
        return "%s(%s, maxsize=%r, currsize=%r)" / (
            type(self).__name__,
            repr(self.__data),
            self.__maxsize,
            self.__currsize,
        )

    def xǁCacheǁ__repr____mutmut_2(self):
        return "XX%s(%s, maxsize=%r, currsize=%r)XX" % (
            type(self).__name__,
            repr(self.__data),
            self.__maxsize,
            self.__currsize,
        )

    def xǁCacheǁ__repr____mutmut_3(self):
        return "%S(%S, MAXSIZE=%R, CURRSIZE=%R)" % (
            type(self).__name__,
            repr(self.__data),
            self.__maxsize,
            self.__currsize,
        )

    def xǁCacheǁ__repr____mutmut_4(self):
        return "%s(%s, maxsize=%r, currsize=%r)" % (
            type(None).__name__,
            repr(self.__data),
            self.__maxsize,
            self.__currsize,
        )

    def xǁCacheǁ__repr____mutmut_5(self):
        return "%s(%s, maxsize=%r, currsize=%r)" % (
            type(self).__name__,
            repr(None),
            self.__maxsize,
            self.__currsize,
        )
    
    xǁCacheǁ__repr____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁ__repr____mutmut_1': xǁCacheǁ__repr____mutmut_1, 
        'xǁCacheǁ__repr____mutmut_2': xǁCacheǁ__repr____mutmut_2, 
        'xǁCacheǁ__repr____mutmut_3': xǁCacheǁ__repr____mutmut_3, 
        'xǁCacheǁ__repr____mutmut_4': xǁCacheǁ__repr____mutmut_4, 
        'xǁCacheǁ__repr____mutmut_5': xǁCacheǁ__repr____mutmut_5
    }
    xǁCacheǁ__repr____mutmut_orig.__name__ = 'xǁCacheǁ__repr__'

    def __getitem__(self, key):
        args = [key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁ__getitem____mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁ__getitem____mutmut_mutants'), args, kwargs, self)

    def xǁCacheǁ__getitem____mutmut_orig(self, key):
        try:
            return self.__data[key]
        except KeyError:
            return self.__missing__(key)

    def xǁCacheǁ__getitem____mutmut_1(self, key):
        try:
            return self.__data[key]
        except KeyError:
            return self.__missing__(None)
    
    xǁCacheǁ__getitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁ__getitem____mutmut_1': xǁCacheǁ__getitem____mutmut_1
    }
    xǁCacheǁ__getitem____mutmut_orig.__name__ = 'xǁCacheǁ__getitem__'

    def __setitem__(self, key, value):
        args = [key, value]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁ__setitem____mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁ__setitem____mutmut_mutants'), args, kwargs, self)

    def xǁCacheǁ__setitem____mutmut_orig(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_1(self, key, value):
        maxsize = None
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_2(self, key, value):
        maxsize = self.__maxsize
        size = None
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_3(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(None)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_4(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size >= maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_5(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError(None)
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_6(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("XXvalue too largeXX")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_7(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("VALUE TOO LARGE")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_8(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data and self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_9(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_10(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] <= size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_11(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize - size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_12(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size >= maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_13(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key not in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_14(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = None
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_15(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size + self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_16(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = None
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_17(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = None
        self.__size[key] = size
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_18(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = None
        self.__currsize += diffsize

    def xǁCacheǁ__setitem____mutmut_19(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize = diffsize

    def xǁCacheǁ__setitem____mutmut_20(self, key, value):
        maxsize = self.__maxsize
        size = self.getsizeof(value)
        if size > maxsize:
            raise ValueError("value too large")
        if key not in self.__data or self.__size[key] < size:
            while self.__currsize + size > maxsize:
                self.popitem()
        if key in self.__data:
            diffsize = size - self.__size[key]
        else:
            diffsize = size
        self.__data[key] = value
        self.__size[key] = size
        self.__currsize -= diffsize
    
    xǁCacheǁ__setitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁ__setitem____mutmut_1': xǁCacheǁ__setitem____mutmut_1, 
        'xǁCacheǁ__setitem____mutmut_2': xǁCacheǁ__setitem____mutmut_2, 
        'xǁCacheǁ__setitem____mutmut_3': xǁCacheǁ__setitem____mutmut_3, 
        'xǁCacheǁ__setitem____mutmut_4': xǁCacheǁ__setitem____mutmut_4, 
        'xǁCacheǁ__setitem____mutmut_5': xǁCacheǁ__setitem____mutmut_5, 
        'xǁCacheǁ__setitem____mutmut_6': xǁCacheǁ__setitem____mutmut_6, 
        'xǁCacheǁ__setitem____mutmut_7': xǁCacheǁ__setitem____mutmut_7, 
        'xǁCacheǁ__setitem____mutmut_8': xǁCacheǁ__setitem____mutmut_8, 
        'xǁCacheǁ__setitem____mutmut_9': xǁCacheǁ__setitem____mutmut_9, 
        'xǁCacheǁ__setitem____mutmut_10': xǁCacheǁ__setitem____mutmut_10, 
        'xǁCacheǁ__setitem____mutmut_11': xǁCacheǁ__setitem____mutmut_11, 
        'xǁCacheǁ__setitem____mutmut_12': xǁCacheǁ__setitem____mutmut_12, 
        'xǁCacheǁ__setitem____mutmut_13': xǁCacheǁ__setitem____mutmut_13, 
        'xǁCacheǁ__setitem____mutmut_14': xǁCacheǁ__setitem____mutmut_14, 
        'xǁCacheǁ__setitem____mutmut_15': xǁCacheǁ__setitem____mutmut_15, 
        'xǁCacheǁ__setitem____mutmut_16': xǁCacheǁ__setitem____mutmut_16, 
        'xǁCacheǁ__setitem____mutmut_17': xǁCacheǁ__setitem____mutmut_17, 
        'xǁCacheǁ__setitem____mutmut_18': xǁCacheǁ__setitem____mutmut_18, 
        'xǁCacheǁ__setitem____mutmut_19': xǁCacheǁ__setitem____mutmut_19, 
        'xǁCacheǁ__setitem____mutmut_20': xǁCacheǁ__setitem____mutmut_20
    }
    xǁCacheǁ__setitem____mutmut_orig.__name__ = 'xǁCacheǁ__setitem__'

    def __delitem__(self, key):
        args = [key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁ__delitem____mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁ__delitem____mutmut_mutants'), args, kwargs, self)

    def xǁCacheǁ__delitem____mutmut_orig(self, key):
        size = self.__size.pop(key)
        del self.__data[key]
        self.__currsize -= size

    def xǁCacheǁ__delitem____mutmut_1(self, key):
        size = None
        del self.__data[key]
        self.__currsize -= size

    def xǁCacheǁ__delitem____mutmut_2(self, key):
        size = self.__size.pop(None)
        del self.__data[key]
        self.__currsize -= size

    def xǁCacheǁ__delitem____mutmut_3(self, key):
        size = self.__size.pop(key)
        del self.__data[key]
        self.__currsize = size

    def xǁCacheǁ__delitem____mutmut_4(self, key):
        size = self.__size.pop(key)
        del self.__data[key]
        self.__currsize += size
    
    xǁCacheǁ__delitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁ__delitem____mutmut_1': xǁCacheǁ__delitem____mutmut_1, 
        'xǁCacheǁ__delitem____mutmut_2': xǁCacheǁ__delitem____mutmut_2, 
        'xǁCacheǁ__delitem____mutmut_3': xǁCacheǁ__delitem____mutmut_3, 
        'xǁCacheǁ__delitem____mutmut_4': xǁCacheǁ__delitem____mutmut_4
    }
    xǁCacheǁ__delitem____mutmut_orig.__name__ = 'xǁCacheǁ__delitem__'

    def __contains__(self, key):
        args = [key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁ__contains____mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁ__contains____mutmut_mutants'), args, kwargs, self)

    def xǁCacheǁ__contains____mutmut_orig(self, key):
        return key in self.__data

    def xǁCacheǁ__contains____mutmut_1(self, key):
        return key not in self.__data
    
    xǁCacheǁ__contains____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁ__contains____mutmut_1': xǁCacheǁ__contains____mutmut_1
    }
    xǁCacheǁ__contains____mutmut_orig.__name__ = 'xǁCacheǁ__contains__'

    def __missing__(self, key):
        args = [key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁ__missing____mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁ__missing____mutmut_mutants'), args, kwargs, self)

    def xǁCacheǁ__missing____mutmut_orig(self, key):
        raise KeyError(key)

    def xǁCacheǁ__missing____mutmut_1(self, key):
        raise KeyError(None)
    
    xǁCacheǁ__missing____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁ__missing____mutmut_1': xǁCacheǁ__missing____mutmut_1
    }
    xǁCacheǁ__missing____mutmut_orig.__name__ = 'xǁCacheǁ__missing__'

    def __iter__(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁ__iter____mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁ__iter____mutmut_mutants'), args, kwargs, self)

    def xǁCacheǁ__iter____mutmut_orig(self):
        return iter(self.__data)

    def xǁCacheǁ__iter____mutmut_1(self):
        return iter(None)
    
    xǁCacheǁ__iter____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁ__iter____mutmut_1': xǁCacheǁ__iter____mutmut_1
    }
    xǁCacheǁ__iter____mutmut_orig.__name__ = 'xǁCacheǁ__iter__'

    def __len__(self):
        return len(self.__data)

    # Note that we cannot simply inherit get(), pop() and setdefault()
    # from MutableMapping, since these rely on __getitem__ throwing a
    # KeyError on cache miss.  This is not the case if __missing__ is
    # implemented for a Cache subclass, so we have to roll our own,
    # somewhat less elegant versions.

    def get(self, key, default=None):
        args = [key, default]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁget__mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁget__mutmut_mutants'), args, kwargs, self)

    # Note that we cannot simply inherit get(), pop() and setdefault()
    # from MutableMapping, since these rely on __getitem__ throwing a
    # KeyError on cache miss.  This is not the case if __missing__ is
    # implemented for a Cache subclass, so we have to roll our own,
    # somewhat less elegant versions.

    def xǁCacheǁget__mutmut_orig(self, key, default=None):
        if key in self:
            return self[key]
        else:
            return default

    # Note that we cannot simply inherit get(), pop() and setdefault()
    # from MutableMapping, since these rely on __getitem__ throwing a
    # KeyError on cache miss.  This is not the case if __missing__ is
    # implemented for a Cache subclass, so we have to roll our own,
    # somewhat less elegant versions.

    def xǁCacheǁget__mutmut_1(self, key, default=None):
        if key not in self:
            return self[key]
        else:
            return default
    
    xǁCacheǁget__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁget__mutmut_1': xǁCacheǁget__mutmut_1
    }
    xǁCacheǁget__mutmut_orig.__name__ = 'xǁCacheǁget'

    def pop(self, key, default=__marker):
        args = [key, default]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁpop__mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁpop__mutmut_mutants'), args, kwargs, self)

    def xǁCacheǁpop__mutmut_orig(self, key, default=__marker):
        if key in self:
            value = self[key]
            del self[key]
        elif default is self.__marker:
            raise KeyError(key)
        else:
            value = default
        return value

    def xǁCacheǁpop__mutmut_1(self, key, default=__marker):
        if key not in self:
            value = self[key]
            del self[key]
        elif default is self.__marker:
            raise KeyError(key)
        else:
            value = default
        return value

    def xǁCacheǁpop__mutmut_2(self, key, default=__marker):
        if key in self:
            value = None
            del self[key]
        elif default is self.__marker:
            raise KeyError(key)
        else:
            value = default
        return value

    def xǁCacheǁpop__mutmut_3(self, key, default=__marker):
        if key in self:
            value = self[key]
            del self[key]
        elif default is not self.__marker:
            raise KeyError(key)
        else:
            value = default
        return value

    def xǁCacheǁpop__mutmut_4(self, key, default=__marker):
        if key in self:
            value = self[key]
            del self[key]
        elif default is self.__marker:
            raise KeyError(None)
        else:
            value = default
        return value

    def xǁCacheǁpop__mutmut_5(self, key, default=__marker):
        if key in self:
            value = self[key]
            del self[key]
        elif default is self.__marker:
            raise KeyError(key)
        else:
            value = None
        return value
    
    xǁCacheǁpop__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁpop__mutmut_1': xǁCacheǁpop__mutmut_1, 
        'xǁCacheǁpop__mutmut_2': xǁCacheǁpop__mutmut_2, 
        'xǁCacheǁpop__mutmut_3': xǁCacheǁpop__mutmut_3, 
        'xǁCacheǁpop__mutmut_4': xǁCacheǁpop__mutmut_4, 
        'xǁCacheǁpop__mutmut_5': xǁCacheǁpop__mutmut_5
    }
    xǁCacheǁpop__mutmut_orig.__name__ = 'xǁCacheǁpop'

    def setdefault(self, key, default=None):
        args = [key, default]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁsetdefault__mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁsetdefault__mutmut_mutants'), args, kwargs, self)

    def xǁCacheǁsetdefault__mutmut_orig(self, key, default=None):
        if key in self:
            value = self[key]
        else:
            self[key] = value = default
        return value

    def xǁCacheǁsetdefault__mutmut_1(self, key, default=None):
        if key not in self:
            value = self[key]
        else:
            self[key] = value = default
        return value

    def xǁCacheǁsetdefault__mutmut_2(self, key, default=None):
        if key in self:
            value = None
        else:
            self[key] = value = default
        return value

    def xǁCacheǁsetdefault__mutmut_3(self, key, default=None):
        if key in self:
            value = self[key]
        else:
            self[key] = value = None
        return value
    
    xǁCacheǁsetdefault__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁsetdefault__mutmut_1': xǁCacheǁsetdefault__mutmut_1, 
        'xǁCacheǁsetdefault__mutmut_2': xǁCacheǁsetdefault__mutmut_2, 
        'xǁCacheǁsetdefault__mutmut_3': xǁCacheǁsetdefault__mutmut_3
    }
    xǁCacheǁsetdefault__mutmut_orig.__name__ = 'xǁCacheǁsetdefault'

    # Although the MutableMapping.clear() default implementation works
    # perfectly well, it calls popitem() in a loop until the cache is
    # empty, resulting in O(n) complexity.  For large caches, this
    # becomes a significant performance bottleneck, so we provide an
    # optimized version for each Cache subclass.

    def clear(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁCacheǁclear__mutmut_orig'), object.__getattribute__(self, 'xǁCacheǁclear__mutmut_mutants'), args, kwargs, self)

    # Although the MutableMapping.clear() default implementation works
    # perfectly well, it calls popitem() in a loop until the cache is
    # empty, resulting in O(n) complexity.  For large caches, this
    # becomes a significant performance bottleneck, so we provide an
    # optimized version for each Cache subclass.

    def xǁCacheǁclear__mutmut_orig(self):
        self.__data.clear()
        self.__size.clear()
        self.__currsize = 0

    # Although the MutableMapping.clear() default implementation works
    # perfectly well, it calls popitem() in a loop until the cache is
    # empty, resulting in O(n) complexity.  For large caches, this
    # becomes a significant performance bottleneck, so we provide an
    # optimized version for each Cache subclass.

    def xǁCacheǁclear__mutmut_1(self):
        self.__data.clear()
        self.__size.clear()
        self.__currsize = None

    # Although the MutableMapping.clear() default implementation works
    # perfectly well, it calls popitem() in a loop until the cache is
    # empty, resulting in O(n) complexity.  For large caches, this
    # becomes a significant performance bottleneck, so we provide an
    # optimized version for each Cache subclass.

    def xǁCacheǁclear__mutmut_2(self):
        self.__data.clear()
        self.__size.clear()
        self.__currsize = 1
    
    xǁCacheǁclear__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁCacheǁclear__mutmut_1': xǁCacheǁclear__mutmut_1, 
        'xǁCacheǁclear__mutmut_2': xǁCacheǁclear__mutmut_2
    }
    xǁCacheǁclear__mutmut_orig.__name__ = 'xǁCacheǁclear'

    @property
    def maxsize(self):
        """The maximum size of the cache."""
        return self.__maxsize

    @property
    def currsize(self):
        """The current size of the cache."""
        return self.__currsize

    @staticmethod
    def getsizeof(value):
        """Return the size of a cache element's value."""
        return 1


class FIFOCache(Cache):
    """First In First Out (FIFO) cache implementation."""

    def __init__(self, maxsize, getsizeof=None):
        args = [maxsize, getsizeof]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁFIFOCacheǁ__init____mutmut_orig'), object.__getattribute__(self, 'xǁFIFOCacheǁ__init____mutmut_mutants'), args, kwargs, self)

    def xǁFIFOCacheǁ__init____mutmut_orig(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__order = collections.OrderedDict()

    def xǁFIFOCacheǁ__init____mutmut_1(self, maxsize, getsizeof=None):
        Cache.__init__(None, maxsize, getsizeof)
        self.__order = collections.OrderedDict()

    def xǁFIFOCacheǁ__init____mutmut_2(self, maxsize, getsizeof=None):
        Cache.__init__(self, None, getsizeof)
        self.__order = collections.OrderedDict()

    def xǁFIFOCacheǁ__init____mutmut_3(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, None)
        self.__order = collections.OrderedDict()

    def xǁFIFOCacheǁ__init____mutmut_4(self, maxsize, getsizeof=None):
        Cache.__init__(maxsize, getsizeof)
        self.__order = collections.OrderedDict()

    def xǁFIFOCacheǁ__init____mutmut_5(self, maxsize, getsizeof=None):
        Cache.__init__(self, getsizeof)
        self.__order = collections.OrderedDict()

    def xǁFIFOCacheǁ__init____mutmut_6(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, )
        self.__order = collections.OrderedDict()

    def xǁFIFOCacheǁ__init____mutmut_7(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__order = None
    
    xǁFIFOCacheǁ__init____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁFIFOCacheǁ__init____mutmut_1': xǁFIFOCacheǁ__init____mutmut_1, 
        'xǁFIFOCacheǁ__init____mutmut_2': xǁFIFOCacheǁ__init____mutmut_2, 
        'xǁFIFOCacheǁ__init____mutmut_3': xǁFIFOCacheǁ__init____mutmut_3, 
        'xǁFIFOCacheǁ__init____mutmut_4': xǁFIFOCacheǁ__init____mutmut_4, 
        'xǁFIFOCacheǁ__init____mutmut_5': xǁFIFOCacheǁ__init____mutmut_5, 
        'xǁFIFOCacheǁ__init____mutmut_6': xǁFIFOCacheǁ__init____mutmut_6, 
        'xǁFIFOCacheǁ__init____mutmut_7': xǁFIFOCacheǁ__init____mutmut_7
    }
    xǁFIFOCacheǁ__init____mutmut_orig.__name__ = 'xǁFIFOCacheǁ__init__'

    def __setitem__(self, key, value, cache_setitem=Cache.__setitem__):
        args = [key, value, cache_setitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁFIFOCacheǁ__setitem____mutmut_orig'), object.__getattribute__(self, 'xǁFIFOCacheǁ__setitem____mutmut_mutants'), args, kwargs, self)

    def xǁFIFOCacheǁ__setitem____mutmut_orig(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__order:
            self.__order.move_to_end(key)
        else:
            self.__order[key] = None

    def xǁFIFOCacheǁ__setitem____mutmut_1(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(None, key, value)
        if key in self.__order:
            self.__order.move_to_end(key)
        else:
            self.__order[key] = None

    def xǁFIFOCacheǁ__setitem____mutmut_2(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, None, value)
        if key in self.__order:
            self.__order.move_to_end(key)
        else:
            self.__order[key] = None

    def xǁFIFOCacheǁ__setitem____mutmut_3(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, None)
        if key in self.__order:
            self.__order.move_to_end(key)
        else:
            self.__order[key] = None

    def xǁFIFOCacheǁ__setitem____mutmut_4(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(key, value)
        if key in self.__order:
            self.__order.move_to_end(key)
        else:
            self.__order[key] = None

    def xǁFIFOCacheǁ__setitem____mutmut_5(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, value)
        if key in self.__order:
            self.__order.move_to_end(key)
        else:
            self.__order[key] = None

    def xǁFIFOCacheǁ__setitem____mutmut_6(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, )
        if key in self.__order:
            self.__order.move_to_end(key)
        else:
            self.__order[key] = None

    def xǁFIFOCacheǁ__setitem____mutmut_7(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key not in self.__order:
            self.__order.move_to_end(key)
        else:
            self.__order[key] = None

    def xǁFIFOCacheǁ__setitem____mutmut_8(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__order:
            self.__order.move_to_end(None)
        else:
            self.__order[key] = None

    def xǁFIFOCacheǁ__setitem____mutmut_9(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__order:
            self.__order.move_to_end(key)
        else:
            self.__order[key] = ""
    
    xǁFIFOCacheǁ__setitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁFIFOCacheǁ__setitem____mutmut_1': xǁFIFOCacheǁ__setitem____mutmut_1, 
        'xǁFIFOCacheǁ__setitem____mutmut_2': xǁFIFOCacheǁ__setitem____mutmut_2, 
        'xǁFIFOCacheǁ__setitem____mutmut_3': xǁFIFOCacheǁ__setitem____mutmut_3, 
        'xǁFIFOCacheǁ__setitem____mutmut_4': xǁFIFOCacheǁ__setitem____mutmut_4, 
        'xǁFIFOCacheǁ__setitem____mutmut_5': xǁFIFOCacheǁ__setitem____mutmut_5, 
        'xǁFIFOCacheǁ__setitem____mutmut_6': xǁFIFOCacheǁ__setitem____mutmut_6, 
        'xǁFIFOCacheǁ__setitem____mutmut_7': xǁFIFOCacheǁ__setitem____mutmut_7, 
        'xǁFIFOCacheǁ__setitem____mutmut_8': xǁFIFOCacheǁ__setitem____mutmut_8, 
        'xǁFIFOCacheǁ__setitem____mutmut_9': xǁFIFOCacheǁ__setitem____mutmut_9
    }
    xǁFIFOCacheǁ__setitem____mutmut_orig.__name__ = 'xǁFIFOCacheǁ__setitem__'

    def __delitem__(self, key, cache_delitem=Cache.__delitem__):
        args = [key, cache_delitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁFIFOCacheǁ__delitem____mutmut_orig'), object.__getattribute__(self, 'xǁFIFOCacheǁ__delitem____mutmut_mutants'), args, kwargs, self)

    def xǁFIFOCacheǁ__delitem____mutmut_orig(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        del self.__order[key]

    def xǁFIFOCacheǁ__delitem____mutmut_1(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(None, key)
        del self.__order[key]

    def xǁFIFOCacheǁ__delitem____mutmut_2(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, None)
        del self.__order[key]

    def xǁFIFOCacheǁ__delitem____mutmut_3(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(key)
        del self.__order[key]

    def xǁFIFOCacheǁ__delitem____mutmut_4(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, )
        del self.__order[key]
    
    xǁFIFOCacheǁ__delitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁFIFOCacheǁ__delitem____mutmut_1': xǁFIFOCacheǁ__delitem____mutmut_1, 
        'xǁFIFOCacheǁ__delitem____mutmut_2': xǁFIFOCacheǁ__delitem____mutmut_2, 
        'xǁFIFOCacheǁ__delitem____mutmut_3': xǁFIFOCacheǁ__delitem____mutmut_3, 
        'xǁFIFOCacheǁ__delitem____mutmut_4': xǁFIFOCacheǁ__delitem____mutmut_4
    }
    xǁFIFOCacheǁ__delitem____mutmut_orig.__name__ = 'xǁFIFOCacheǁ__delitem__'

    def popitem(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁFIFOCacheǁpopitem__mutmut_orig'), object.__getattribute__(self, 'xǁFIFOCacheǁpopitem__mutmut_mutants'), args, kwargs, self)

    def xǁFIFOCacheǁpopitem__mutmut_orig(self):
        """Remove and return the `(key, value)` pair first inserted."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁFIFOCacheǁpopitem__mutmut_1(self):
        """Remove and return the `(key, value)` pair first inserted."""
        try:
            key = None
        except StopIteration:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁFIFOCacheǁpopitem__mutmut_2(self):
        """Remove and return the `(key, value)` pair first inserted."""
        try:
            key = next(None)
        except StopIteration:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁFIFOCacheǁpopitem__mutmut_3(self):
        """Remove and return the `(key, value)` pair first inserted."""
        try:
            key = next(iter(None))
        except StopIteration:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁFIFOCacheǁpopitem__mutmut_4(self):
        """Remove and return the `(key, value)` pair first inserted."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError(None) from None
        else:
            return (key, self.pop(key))

    def xǁFIFOCacheǁpopitem__mutmut_5(self):
        """Remove and return the `(key, value)` pair first inserted."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("%s is empty" / type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁFIFOCacheǁpopitem__mutmut_6(self):
        """Remove and return the `(key, value)` pair first inserted."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("XX%s is emptyXX" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁFIFOCacheǁpopitem__mutmut_7(self):
        """Remove and return the `(key, value)` pair first inserted."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("%S IS EMPTY" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁFIFOCacheǁpopitem__mutmut_8(self):
        """Remove and return the `(key, value)` pair first inserted."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("%s is empty" % type(None).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁFIFOCacheǁpopitem__mutmut_9(self):
        """Remove and return the `(key, value)` pair first inserted."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(None))
    
    xǁFIFOCacheǁpopitem__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁFIFOCacheǁpopitem__mutmut_1': xǁFIFOCacheǁpopitem__mutmut_1, 
        'xǁFIFOCacheǁpopitem__mutmut_2': xǁFIFOCacheǁpopitem__mutmut_2, 
        'xǁFIFOCacheǁpopitem__mutmut_3': xǁFIFOCacheǁpopitem__mutmut_3, 
        'xǁFIFOCacheǁpopitem__mutmut_4': xǁFIFOCacheǁpopitem__mutmut_4, 
        'xǁFIFOCacheǁpopitem__mutmut_5': xǁFIFOCacheǁpopitem__mutmut_5, 
        'xǁFIFOCacheǁpopitem__mutmut_6': xǁFIFOCacheǁpopitem__mutmut_6, 
        'xǁFIFOCacheǁpopitem__mutmut_7': xǁFIFOCacheǁpopitem__mutmut_7, 
        'xǁFIFOCacheǁpopitem__mutmut_8': xǁFIFOCacheǁpopitem__mutmut_8, 
        'xǁFIFOCacheǁpopitem__mutmut_9': xǁFIFOCacheǁpopitem__mutmut_9
    }
    xǁFIFOCacheǁpopitem__mutmut_orig.__name__ = 'xǁFIFOCacheǁpopitem'

    def clear(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁFIFOCacheǁclear__mutmut_orig'), object.__getattribute__(self, 'xǁFIFOCacheǁclear__mutmut_mutants'), args, kwargs, self)

    def xǁFIFOCacheǁclear__mutmut_orig(self):
        Cache.clear(self)
        self.__order.clear()

    def xǁFIFOCacheǁclear__mutmut_1(self):
        Cache.clear(None)
        self.__order.clear()
    
    xǁFIFOCacheǁclear__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁFIFOCacheǁclear__mutmut_1': xǁFIFOCacheǁclear__mutmut_1
    }
    xǁFIFOCacheǁclear__mutmut_orig.__name__ = 'xǁFIFOCacheǁclear'


class LFUCache(Cache):
    """Least Frequently Used (LFU) cache implementation."""

    class _Link:
        __slots__ = ("count", "keys", "next", "prev")

        def __init__(self, count):
            self.count = count
            self.keys = set()

        def unlink(self):
            next = self.next
            prev = self.prev
            prev.next = next
            next.prev = prev

    def __init__(self, maxsize, getsizeof=None):
        args = [maxsize, getsizeof]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLFUCacheǁ__init____mutmut_orig'), object.__getattribute__(self, 'xǁLFUCacheǁ__init____mutmut_mutants'), args, kwargs, self)

    def xǁLFUCacheǁ__init____mutmut_orig(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__root = root = LFUCache._Link(0)  # sentinel
        root.prev = root.next = root
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_1(self, maxsize, getsizeof=None):
        Cache.__init__(None, maxsize, getsizeof)
        self.__root = root = LFUCache._Link(0)  # sentinel
        root.prev = root.next = root
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_2(self, maxsize, getsizeof=None):
        Cache.__init__(self, None, getsizeof)
        self.__root = root = LFUCache._Link(0)  # sentinel
        root.prev = root.next = root
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_3(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, None)
        self.__root = root = LFUCache._Link(0)  # sentinel
        root.prev = root.next = root
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_4(self, maxsize, getsizeof=None):
        Cache.__init__(maxsize, getsizeof)
        self.__root = root = LFUCache._Link(0)  # sentinel
        root.prev = root.next = root
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_5(self, maxsize, getsizeof=None):
        Cache.__init__(self, getsizeof)
        self.__root = root = LFUCache._Link(0)  # sentinel
        root.prev = root.next = root
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_6(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, )
        self.__root = root = LFUCache._Link(0)  # sentinel
        root.prev = root.next = root
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_7(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__root = root = None  # sentinel
        root.prev = root.next = root
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_8(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__root = root = LFUCache._Link(None)  # sentinel
        root.prev = root.next = root
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_9(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__root = root = LFUCache._Link(1)  # sentinel
        root.prev = root.next = root
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_10(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__root = root = LFUCache._Link(0)  # sentinel
        root.prev = root.next = None
        self.__links = {}

    def xǁLFUCacheǁ__init____mutmut_11(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__root = root = LFUCache._Link(0)  # sentinel
        root.prev = root.next = root
        self.__links = None
    
    xǁLFUCacheǁ__init____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLFUCacheǁ__init____mutmut_1': xǁLFUCacheǁ__init____mutmut_1, 
        'xǁLFUCacheǁ__init____mutmut_2': xǁLFUCacheǁ__init____mutmut_2, 
        'xǁLFUCacheǁ__init____mutmut_3': xǁLFUCacheǁ__init____mutmut_3, 
        'xǁLFUCacheǁ__init____mutmut_4': xǁLFUCacheǁ__init____mutmut_4, 
        'xǁLFUCacheǁ__init____mutmut_5': xǁLFUCacheǁ__init____mutmut_5, 
        'xǁLFUCacheǁ__init____mutmut_6': xǁLFUCacheǁ__init____mutmut_6, 
        'xǁLFUCacheǁ__init____mutmut_7': xǁLFUCacheǁ__init____mutmut_7, 
        'xǁLFUCacheǁ__init____mutmut_8': xǁLFUCacheǁ__init____mutmut_8, 
        'xǁLFUCacheǁ__init____mutmut_9': xǁLFUCacheǁ__init____mutmut_9, 
        'xǁLFUCacheǁ__init____mutmut_10': xǁLFUCacheǁ__init____mutmut_10, 
        'xǁLFUCacheǁ__init____mutmut_11': xǁLFUCacheǁ__init____mutmut_11
    }
    xǁLFUCacheǁ__init____mutmut_orig.__name__ = 'xǁLFUCacheǁ__init__'

    def __getitem__(self, key, cache_getitem=Cache.__getitem__):
        args = [key, cache_getitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLFUCacheǁ__getitem____mutmut_orig'), object.__getattribute__(self, 'xǁLFUCacheǁ__getitem____mutmut_mutants'), args, kwargs, self)

    def xǁLFUCacheǁ__getitem____mutmut_orig(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(self, key)
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLFUCacheǁ__getitem____mutmut_1(self, key, cache_getitem=Cache.__getitem__):
        value = None
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLFUCacheǁ__getitem____mutmut_2(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(None, key)
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLFUCacheǁ__getitem____mutmut_3(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(self, None)
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLFUCacheǁ__getitem____mutmut_4(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(key)
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLFUCacheǁ__getitem____mutmut_5(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(self, )
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLFUCacheǁ__getitem____mutmut_6(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(self, key)
        if key not in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLFUCacheǁ__getitem____mutmut_7(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(self, key)
        if key in self:  # __missing__ may not store item
            self.__touch(None)
        return value
    
    xǁLFUCacheǁ__getitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLFUCacheǁ__getitem____mutmut_1': xǁLFUCacheǁ__getitem____mutmut_1, 
        'xǁLFUCacheǁ__getitem____mutmut_2': xǁLFUCacheǁ__getitem____mutmut_2, 
        'xǁLFUCacheǁ__getitem____mutmut_3': xǁLFUCacheǁ__getitem____mutmut_3, 
        'xǁLFUCacheǁ__getitem____mutmut_4': xǁLFUCacheǁ__getitem____mutmut_4, 
        'xǁLFUCacheǁ__getitem____mutmut_5': xǁLFUCacheǁ__getitem____mutmut_5, 
        'xǁLFUCacheǁ__getitem____mutmut_6': xǁLFUCacheǁ__getitem____mutmut_6, 
        'xǁLFUCacheǁ__getitem____mutmut_7': xǁLFUCacheǁ__getitem____mutmut_7
    }
    xǁLFUCacheǁ__getitem____mutmut_orig.__name__ = 'xǁLFUCacheǁ__getitem__'

    def __setitem__(self, key, value, cache_setitem=Cache.__setitem__):
        args = [key, value, cache_setitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLFUCacheǁ__setitem____mutmut_orig'), object.__getattribute__(self, 'xǁLFUCacheǁ__setitem____mutmut_mutants'), args, kwargs, self)

    def xǁLFUCacheǁ__setitem____mutmut_orig(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_1(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(None, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_2(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, None, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_3(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, None)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_4(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_5(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_6(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, )
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_7(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key not in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_8(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(None)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_9(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = None
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_10(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = None
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_11(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count == 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_12(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 2:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_13(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = None
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_14(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(None)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_15(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(2)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_16(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = None
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_17(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = None
            link.prev = root
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_18(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = None
        link.keys.add(key)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_19(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(None)
        self.__links[key] = link

    def xǁLFUCacheǁ__setitem____mutmut_20(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__links:
            self.__touch(key)
            return
        root = self.__root
        link = root.next
        if link.count != 1:
            link = LFUCache._Link(1)
            link.next = root.next
            root.next = link.next.prev = link
            link.prev = root
        link.keys.add(key)
        self.__links[key] = None
    
    xǁLFUCacheǁ__setitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLFUCacheǁ__setitem____mutmut_1': xǁLFUCacheǁ__setitem____mutmut_1, 
        'xǁLFUCacheǁ__setitem____mutmut_2': xǁLFUCacheǁ__setitem____mutmut_2, 
        'xǁLFUCacheǁ__setitem____mutmut_3': xǁLFUCacheǁ__setitem____mutmut_3, 
        'xǁLFUCacheǁ__setitem____mutmut_4': xǁLFUCacheǁ__setitem____mutmut_4, 
        'xǁLFUCacheǁ__setitem____mutmut_5': xǁLFUCacheǁ__setitem____mutmut_5, 
        'xǁLFUCacheǁ__setitem____mutmut_6': xǁLFUCacheǁ__setitem____mutmut_6, 
        'xǁLFUCacheǁ__setitem____mutmut_7': xǁLFUCacheǁ__setitem____mutmut_7, 
        'xǁLFUCacheǁ__setitem____mutmut_8': xǁLFUCacheǁ__setitem____mutmut_8, 
        'xǁLFUCacheǁ__setitem____mutmut_9': xǁLFUCacheǁ__setitem____mutmut_9, 
        'xǁLFUCacheǁ__setitem____mutmut_10': xǁLFUCacheǁ__setitem____mutmut_10, 
        'xǁLFUCacheǁ__setitem____mutmut_11': xǁLFUCacheǁ__setitem____mutmut_11, 
        'xǁLFUCacheǁ__setitem____mutmut_12': xǁLFUCacheǁ__setitem____mutmut_12, 
        'xǁLFUCacheǁ__setitem____mutmut_13': xǁLFUCacheǁ__setitem____mutmut_13, 
        'xǁLFUCacheǁ__setitem____mutmut_14': xǁLFUCacheǁ__setitem____mutmut_14, 
        'xǁLFUCacheǁ__setitem____mutmut_15': xǁLFUCacheǁ__setitem____mutmut_15, 
        'xǁLFUCacheǁ__setitem____mutmut_16': xǁLFUCacheǁ__setitem____mutmut_16, 
        'xǁLFUCacheǁ__setitem____mutmut_17': xǁLFUCacheǁ__setitem____mutmut_17, 
        'xǁLFUCacheǁ__setitem____mutmut_18': xǁLFUCacheǁ__setitem____mutmut_18, 
        'xǁLFUCacheǁ__setitem____mutmut_19': xǁLFUCacheǁ__setitem____mutmut_19, 
        'xǁLFUCacheǁ__setitem____mutmut_20': xǁLFUCacheǁ__setitem____mutmut_20
    }
    xǁLFUCacheǁ__setitem____mutmut_orig.__name__ = 'xǁLFUCacheǁ__setitem__'

    def __delitem__(self, key, cache_delitem=Cache.__delitem__):
        args = [key, cache_delitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLFUCacheǁ__delitem____mutmut_orig'), object.__getattribute__(self, 'xǁLFUCacheǁ__delitem____mutmut_mutants'), args, kwargs, self)

    def xǁLFUCacheǁ__delitem____mutmut_orig(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = self.__links.pop(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()

    def xǁLFUCacheǁ__delitem____mutmut_1(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(None, key)
        link = self.__links.pop(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()

    def xǁLFUCacheǁ__delitem____mutmut_2(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, None)
        link = self.__links.pop(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()

    def xǁLFUCacheǁ__delitem____mutmut_3(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(key)
        link = self.__links.pop(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()

    def xǁLFUCacheǁ__delitem____mutmut_4(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, )
        link = self.__links.pop(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()

    def xǁLFUCacheǁ__delitem____mutmut_5(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = None
        link.keys.remove(key)
        if not link.keys:
            link.unlink()

    def xǁLFUCacheǁ__delitem____mutmut_6(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = self.__links.pop(None)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()

    def xǁLFUCacheǁ__delitem____mutmut_7(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = self.__links.pop(key)
        link.keys.remove(None)
        if not link.keys:
            link.unlink()

    def xǁLFUCacheǁ__delitem____mutmut_8(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = self.__links.pop(key)
        link.keys.remove(key)
        if link.keys:
            link.unlink()
    
    xǁLFUCacheǁ__delitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLFUCacheǁ__delitem____mutmut_1': xǁLFUCacheǁ__delitem____mutmut_1, 
        'xǁLFUCacheǁ__delitem____mutmut_2': xǁLFUCacheǁ__delitem____mutmut_2, 
        'xǁLFUCacheǁ__delitem____mutmut_3': xǁLFUCacheǁ__delitem____mutmut_3, 
        'xǁLFUCacheǁ__delitem____mutmut_4': xǁLFUCacheǁ__delitem____mutmut_4, 
        'xǁLFUCacheǁ__delitem____mutmut_5': xǁLFUCacheǁ__delitem____mutmut_5, 
        'xǁLFUCacheǁ__delitem____mutmut_6': xǁLFUCacheǁ__delitem____mutmut_6, 
        'xǁLFUCacheǁ__delitem____mutmut_7': xǁLFUCacheǁ__delitem____mutmut_7, 
        'xǁLFUCacheǁ__delitem____mutmut_8': xǁLFUCacheǁ__delitem____mutmut_8
    }
    xǁLFUCacheǁ__delitem____mutmut_orig.__name__ = 'xǁLFUCacheǁ__delitem__'

    def popitem(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLFUCacheǁpopitem__mutmut_orig'), object.__getattribute__(self, 'xǁLFUCacheǁpopitem__mutmut_mutants'), args, kwargs, self)

    def xǁLFUCacheǁpopitem__mutmut_orig(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is root:
            raise KeyError("%s is empty" % type(self).__name__) from None
        key = next(iter(curr.keys))  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_1(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = None
        curr = root.next
        if curr is root:
            raise KeyError("%s is empty" % type(self).__name__) from None
        key = next(iter(curr.keys))  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_2(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = None
        if curr is root:
            raise KeyError("%s is empty" % type(self).__name__) from None
        key = next(iter(curr.keys))  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_3(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is not root:
            raise KeyError("%s is empty" % type(self).__name__) from None
        key = next(iter(curr.keys))  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_4(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is root:
            raise KeyError(None) from None
        key = next(iter(curr.keys))  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_5(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is root:
            raise KeyError("%s is empty" / type(self).__name__) from None
        key = next(iter(curr.keys))  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_6(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is root:
            raise KeyError("XX%s is emptyXX" % type(self).__name__) from None
        key = next(iter(curr.keys))  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_7(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is root:
            raise KeyError("%S IS EMPTY" % type(self).__name__) from None
        key = next(iter(curr.keys))  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_8(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is root:
            raise KeyError("%s is empty" % type(None).__name__) from None
        key = next(iter(curr.keys))  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_9(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is root:
            raise KeyError("%s is empty" % type(self).__name__) from None
        key = None  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_10(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is root:
            raise KeyError("%s is empty" % type(self).__name__) from None
        key = next(None)  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_11(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is root:
            raise KeyError("%s is empty" % type(self).__name__) from None
        key = next(iter(None))  # remove an arbitrary element
        return (key, self.pop(key))

    def xǁLFUCacheǁpopitem__mutmut_12(self):
        """Remove and return the `(key, value)` pair least frequently used."""
        root = self.__root
        curr = root.next
        if curr is root:
            raise KeyError("%s is empty" % type(self).__name__) from None
        key = next(iter(curr.keys))  # remove an arbitrary element
        return (key, self.pop(None))
    
    xǁLFUCacheǁpopitem__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLFUCacheǁpopitem__mutmut_1': xǁLFUCacheǁpopitem__mutmut_1, 
        'xǁLFUCacheǁpopitem__mutmut_2': xǁLFUCacheǁpopitem__mutmut_2, 
        'xǁLFUCacheǁpopitem__mutmut_3': xǁLFUCacheǁpopitem__mutmut_3, 
        'xǁLFUCacheǁpopitem__mutmut_4': xǁLFUCacheǁpopitem__mutmut_4, 
        'xǁLFUCacheǁpopitem__mutmut_5': xǁLFUCacheǁpopitem__mutmut_5, 
        'xǁLFUCacheǁpopitem__mutmut_6': xǁLFUCacheǁpopitem__mutmut_6, 
        'xǁLFUCacheǁpopitem__mutmut_7': xǁLFUCacheǁpopitem__mutmut_7, 
        'xǁLFUCacheǁpopitem__mutmut_8': xǁLFUCacheǁpopitem__mutmut_8, 
        'xǁLFUCacheǁpopitem__mutmut_9': xǁLFUCacheǁpopitem__mutmut_9, 
        'xǁLFUCacheǁpopitem__mutmut_10': xǁLFUCacheǁpopitem__mutmut_10, 
        'xǁLFUCacheǁpopitem__mutmut_11': xǁLFUCacheǁpopitem__mutmut_11, 
        'xǁLFUCacheǁpopitem__mutmut_12': xǁLFUCacheǁpopitem__mutmut_12
    }
    xǁLFUCacheǁpopitem__mutmut_orig.__name__ = 'xǁLFUCacheǁpopitem'

    def clear(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLFUCacheǁclear__mutmut_orig'), object.__getattribute__(self, 'xǁLFUCacheǁclear__mutmut_mutants'), args, kwargs, self)

    def xǁLFUCacheǁclear__mutmut_orig(self):
        Cache.clear(self)
        root = self.__root
        root.prev = root.next = root
        self.__links.clear()

    def xǁLFUCacheǁclear__mutmut_1(self):
        Cache.clear(None)
        root = self.__root
        root.prev = root.next = root
        self.__links.clear()

    def xǁLFUCacheǁclear__mutmut_2(self):
        Cache.clear(self)
        root = None
        root.prev = root.next = root
        self.__links.clear()

    def xǁLFUCacheǁclear__mutmut_3(self):
        Cache.clear(self)
        root = self.__root
        root.prev = root.next = None
        self.__links.clear()
    
    xǁLFUCacheǁclear__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLFUCacheǁclear__mutmut_1': xǁLFUCacheǁclear__mutmut_1, 
        'xǁLFUCacheǁclear__mutmut_2': xǁLFUCacheǁclear__mutmut_2, 
        'xǁLFUCacheǁclear__mutmut_3': xǁLFUCacheǁclear__mutmut_3
    }
    xǁLFUCacheǁclear__mutmut_orig.__name__ = 'xǁLFUCacheǁclear'

    def __touch(self, key):
        args = [key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLFUCacheǁ__touch__mutmut_orig'), object.__getattribute__(self, 'xǁLFUCacheǁ__touch__mutmut_mutants'), args, kwargs, self)

    def xǁLFUCacheǁ__touch__mutmut_orig(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_1(self, key):
        """Increment use count"""
        link = None
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_2(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = None
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_3(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count == link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_4(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count - 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_5(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 2:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_6(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) != 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_7(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 2:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_8(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count = 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_9(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count -= 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_10(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 2
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_11(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = None
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_12(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(None)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_13(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count - 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_14(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 2)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_15(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = None
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_16(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = None
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_17(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = None
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_18(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(None)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_19(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(None)
        if not link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_20(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if link.keys:
            link.unlink()
        self.__links[key] = curr

    def xǁLFUCacheǁ__touch__mutmut_21(self, key):
        """Increment use count"""
        link = self.__links[key]
        curr = link.next
        if curr.count != link.count + 1:
            if len(link.keys) == 1:
                link.count += 1
                return
            curr = LFUCache._Link(link.count + 1)
            curr.next = link.next
            link.next = curr.next.prev = curr
            curr.prev = link
        curr.keys.add(key)
        link.keys.remove(key)
        if not link.keys:
            link.unlink()
        self.__links[key] = None
    
    xǁLFUCacheǁ__touch__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLFUCacheǁ__touch__mutmut_1': xǁLFUCacheǁ__touch__mutmut_1, 
        'xǁLFUCacheǁ__touch__mutmut_2': xǁLFUCacheǁ__touch__mutmut_2, 
        'xǁLFUCacheǁ__touch__mutmut_3': xǁLFUCacheǁ__touch__mutmut_3, 
        'xǁLFUCacheǁ__touch__mutmut_4': xǁLFUCacheǁ__touch__mutmut_4, 
        'xǁLFUCacheǁ__touch__mutmut_5': xǁLFUCacheǁ__touch__mutmut_5, 
        'xǁLFUCacheǁ__touch__mutmut_6': xǁLFUCacheǁ__touch__mutmut_6, 
        'xǁLFUCacheǁ__touch__mutmut_7': xǁLFUCacheǁ__touch__mutmut_7, 
        'xǁLFUCacheǁ__touch__mutmut_8': xǁLFUCacheǁ__touch__mutmut_8, 
        'xǁLFUCacheǁ__touch__mutmut_9': xǁLFUCacheǁ__touch__mutmut_9, 
        'xǁLFUCacheǁ__touch__mutmut_10': xǁLFUCacheǁ__touch__mutmut_10, 
        'xǁLFUCacheǁ__touch__mutmut_11': xǁLFUCacheǁ__touch__mutmut_11, 
        'xǁLFUCacheǁ__touch__mutmut_12': xǁLFUCacheǁ__touch__mutmut_12, 
        'xǁLFUCacheǁ__touch__mutmut_13': xǁLFUCacheǁ__touch__mutmut_13, 
        'xǁLFUCacheǁ__touch__mutmut_14': xǁLFUCacheǁ__touch__mutmut_14, 
        'xǁLFUCacheǁ__touch__mutmut_15': xǁLFUCacheǁ__touch__mutmut_15, 
        'xǁLFUCacheǁ__touch__mutmut_16': xǁLFUCacheǁ__touch__mutmut_16, 
        'xǁLFUCacheǁ__touch__mutmut_17': xǁLFUCacheǁ__touch__mutmut_17, 
        'xǁLFUCacheǁ__touch__mutmut_18': xǁLFUCacheǁ__touch__mutmut_18, 
        'xǁLFUCacheǁ__touch__mutmut_19': xǁLFUCacheǁ__touch__mutmut_19, 
        'xǁLFUCacheǁ__touch__mutmut_20': xǁLFUCacheǁ__touch__mutmut_20, 
        'xǁLFUCacheǁ__touch__mutmut_21': xǁLFUCacheǁ__touch__mutmut_21
    }
    xǁLFUCacheǁ__touch__mutmut_orig.__name__ = 'xǁLFUCacheǁ__touch'


class LRUCache(Cache):
    """Least Recently Used (LRU) cache implementation."""

    def __init__(self, maxsize, getsizeof=None):
        args = [maxsize, getsizeof]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLRUCacheǁ__init____mutmut_orig'), object.__getattribute__(self, 'xǁLRUCacheǁ__init____mutmut_mutants'), args, kwargs, self)

    def xǁLRUCacheǁ__init____mutmut_orig(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__order = collections.OrderedDict()

    def xǁLRUCacheǁ__init____mutmut_1(self, maxsize, getsizeof=None):
        Cache.__init__(None, maxsize, getsizeof)
        self.__order = collections.OrderedDict()

    def xǁLRUCacheǁ__init____mutmut_2(self, maxsize, getsizeof=None):
        Cache.__init__(self, None, getsizeof)
        self.__order = collections.OrderedDict()

    def xǁLRUCacheǁ__init____mutmut_3(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, None)
        self.__order = collections.OrderedDict()

    def xǁLRUCacheǁ__init____mutmut_4(self, maxsize, getsizeof=None):
        Cache.__init__(maxsize, getsizeof)
        self.__order = collections.OrderedDict()

    def xǁLRUCacheǁ__init____mutmut_5(self, maxsize, getsizeof=None):
        Cache.__init__(self, getsizeof)
        self.__order = collections.OrderedDict()

    def xǁLRUCacheǁ__init____mutmut_6(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, )
        self.__order = collections.OrderedDict()

    def xǁLRUCacheǁ__init____mutmut_7(self, maxsize, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__order = None
    
    xǁLRUCacheǁ__init____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLRUCacheǁ__init____mutmut_1': xǁLRUCacheǁ__init____mutmut_1, 
        'xǁLRUCacheǁ__init____mutmut_2': xǁLRUCacheǁ__init____mutmut_2, 
        'xǁLRUCacheǁ__init____mutmut_3': xǁLRUCacheǁ__init____mutmut_3, 
        'xǁLRUCacheǁ__init____mutmut_4': xǁLRUCacheǁ__init____mutmut_4, 
        'xǁLRUCacheǁ__init____mutmut_5': xǁLRUCacheǁ__init____mutmut_5, 
        'xǁLRUCacheǁ__init____mutmut_6': xǁLRUCacheǁ__init____mutmut_6, 
        'xǁLRUCacheǁ__init____mutmut_7': xǁLRUCacheǁ__init____mutmut_7
    }
    xǁLRUCacheǁ__init____mutmut_orig.__name__ = 'xǁLRUCacheǁ__init__'

    def __getitem__(self, key, cache_getitem=Cache.__getitem__):
        args = [key, cache_getitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLRUCacheǁ__getitem____mutmut_orig'), object.__getattribute__(self, 'xǁLRUCacheǁ__getitem____mutmut_mutants'), args, kwargs, self)

    def xǁLRUCacheǁ__getitem____mutmut_orig(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(self, key)
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLRUCacheǁ__getitem____mutmut_1(self, key, cache_getitem=Cache.__getitem__):
        value = None
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLRUCacheǁ__getitem____mutmut_2(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(None, key)
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLRUCacheǁ__getitem____mutmut_3(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(self, None)
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLRUCacheǁ__getitem____mutmut_4(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(key)
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLRUCacheǁ__getitem____mutmut_5(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(self, )
        if key in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLRUCacheǁ__getitem____mutmut_6(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(self, key)
        if key not in self:  # __missing__ may not store item
            self.__touch(key)
        return value

    def xǁLRUCacheǁ__getitem____mutmut_7(self, key, cache_getitem=Cache.__getitem__):
        value = cache_getitem(self, key)
        if key in self:  # __missing__ may not store item
            self.__touch(None)
        return value
    
    xǁLRUCacheǁ__getitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLRUCacheǁ__getitem____mutmut_1': xǁLRUCacheǁ__getitem____mutmut_1, 
        'xǁLRUCacheǁ__getitem____mutmut_2': xǁLRUCacheǁ__getitem____mutmut_2, 
        'xǁLRUCacheǁ__getitem____mutmut_3': xǁLRUCacheǁ__getitem____mutmut_3, 
        'xǁLRUCacheǁ__getitem____mutmut_4': xǁLRUCacheǁ__getitem____mutmut_4, 
        'xǁLRUCacheǁ__getitem____mutmut_5': xǁLRUCacheǁ__getitem____mutmut_5, 
        'xǁLRUCacheǁ__getitem____mutmut_6': xǁLRUCacheǁ__getitem____mutmut_6, 
        'xǁLRUCacheǁ__getitem____mutmut_7': xǁLRUCacheǁ__getitem____mutmut_7
    }
    xǁLRUCacheǁ__getitem____mutmut_orig.__name__ = 'xǁLRUCacheǁ__getitem__'

    def __setitem__(self, key, value, cache_setitem=Cache.__setitem__):
        args = [key, value, cache_setitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLRUCacheǁ__setitem____mutmut_orig'), object.__getattribute__(self, 'xǁLRUCacheǁ__setitem____mutmut_mutants'), args, kwargs, self)

    def xǁLRUCacheǁ__setitem____mutmut_orig(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        self.__touch(key)

    def xǁLRUCacheǁ__setitem____mutmut_1(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(None, key, value)
        self.__touch(key)

    def xǁLRUCacheǁ__setitem____mutmut_2(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, None, value)
        self.__touch(key)

    def xǁLRUCacheǁ__setitem____mutmut_3(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, None)
        self.__touch(key)

    def xǁLRUCacheǁ__setitem____mutmut_4(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(key, value)
        self.__touch(key)

    def xǁLRUCacheǁ__setitem____mutmut_5(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, value)
        self.__touch(key)

    def xǁLRUCacheǁ__setitem____mutmut_6(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, )
        self.__touch(key)

    def xǁLRUCacheǁ__setitem____mutmut_7(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        self.__touch(None)
    
    xǁLRUCacheǁ__setitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLRUCacheǁ__setitem____mutmut_1': xǁLRUCacheǁ__setitem____mutmut_1, 
        'xǁLRUCacheǁ__setitem____mutmut_2': xǁLRUCacheǁ__setitem____mutmut_2, 
        'xǁLRUCacheǁ__setitem____mutmut_3': xǁLRUCacheǁ__setitem____mutmut_3, 
        'xǁLRUCacheǁ__setitem____mutmut_4': xǁLRUCacheǁ__setitem____mutmut_4, 
        'xǁLRUCacheǁ__setitem____mutmut_5': xǁLRUCacheǁ__setitem____mutmut_5, 
        'xǁLRUCacheǁ__setitem____mutmut_6': xǁLRUCacheǁ__setitem____mutmut_6, 
        'xǁLRUCacheǁ__setitem____mutmut_7': xǁLRUCacheǁ__setitem____mutmut_7
    }
    xǁLRUCacheǁ__setitem____mutmut_orig.__name__ = 'xǁLRUCacheǁ__setitem__'

    def __delitem__(self, key, cache_delitem=Cache.__delitem__):
        args = [key, cache_delitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLRUCacheǁ__delitem____mutmut_orig'), object.__getattribute__(self, 'xǁLRUCacheǁ__delitem____mutmut_mutants'), args, kwargs, self)

    def xǁLRUCacheǁ__delitem____mutmut_orig(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        del self.__order[key]

    def xǁLRUCacheǁ__delitem____mutmut_1(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(None, key)
        del self.__order[key]

    def xǁLRUCacheǁ__delitem____mutmut_2(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, None)
        del self.__order[key]

    def xǁLRUCacheǁ__delitem____mutmut_3(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(key)
        del self.__order[key]

    def xǁLRUCacheǁ__delitem____mutmut_4(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, )
        del self.__order[key]
    
    xǁLRUCacheǁ__delitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLRUCacheǁ__delitem____mutmut_1': xǁLRUCacheǁ__delitem____mutmut_1, 
        'xǁLRUCacheǁ__delitem____mutmut_2': xǁLRUCacheǁ__delitem____mutmut_2, 
        'xǁLRUCacheǁ__delitem____mutmut_3': xǁLRUCacheǁ__delitem____mutmut_3, 
        'xǁLRUCacheǁ__delitem____mutmut_4': xǁLRUCacheǁ__delitem____mutmut_4
    }
    xǁLRUCacheǁ__delitem____mutmut_orig.__name__ = 'xǁLRUCacheǁ__delitem__'

    def popitem(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLRUCacheǁpopitem__mutmut_orig'), object.__getattribute__(self, 'xǁLRUCacheǁpopitem__mutmut_mutants'), args, kwargs, self)

    def xǁLRUCacheǁpopitem__mutmut_orig(self):
        """Remove and return the `(key, value)` pair least recently used."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁLRUCacheǁpopitem__mutmut_1(self):
        """Remove and return the `(key, value)` pair least recently used."""
        try:
            key = None
        except StopIteration:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁLRUCacheǁpopitem__mutmut_2(self):
        """Remove and return the `(key, value)` pair least recently used."""
        try:
            key = next(None)
        except StopIteration:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁLRUCacheǁpopitem__mutmut_3(self):
        """Remove and return the `(key, value)` pair least recently used."""
        try:
            key = next(iter(None))
        except StopIteration:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁLRUCacheǁpopitem__mutmut_4(self):
        """Remove and return the `(key, value)` pair least recently used."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError(None) from None
        else:
            return (key, self.pop(key))

    def xǁLRUCacheǁpopitem__mutmut_5(self):
        """Remove and return the `(key, value)` pair least recently used."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("%s is empty" / type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁLRUCacheǁpopitem__mutmut_6(self):
        """Remove and return the `(key, value)` pair least recently used."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("XX%s is emptyXX" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁLRUCacheǁpopitem__mutmut_7(self):
        """Remove and return the `(key, value)` pair least recently used."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("%S IS EMPTY" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁLRUCacheǁpopitem__mutmut_8(self):
        """Remove and return the `(key, value)` pair least recently used."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("%s is empty" % type(None).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁLRUCacheǁpopitem__mutmut_9(self):
        """Remove and return the `(key, value)` pair least recently used."""
        try:
            key = next(iter(self.__order))
        except StopIteration:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(None))
    
    xǁLRUCacheǁpopitem__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLRUCacheǁpopitem__mutmut_1': xǁLRUCacheǁpopitem__mutmut_1, 
        'xǁLRUCacheǁpopitem__mutmut_2': xǁLRUCacheǁpopitem__mutmut_2, 
        'xǁLRUCacheǁpopitem__mutmut_3': xǁLRUCacheǁpopitem__mutmut_3, 
        'xǁLRUCacheǁpopitem__mutmut_4': xǁLRUCacheǁpopitem__mutmut_4, 
        'xǁLRUCacheǁpopitem__mutmut_5': xǁLRUCacheǁpopitem__mutmut_5, 
        'xǁLRUCacheǁpopitem__mutmut_6': xǁLRUCacheǁpopitem__mutmut_6, 
        'xǁLRUCacheǁpopitem__mutmut_7': xǁLRUCacheǁpopitem__mutmut_7, 
        'xǁLRUCacheǁpopitem__mutmut_8': xǁLRUCacheǁpopitem__mutmut_8, 
        'xǁLRUCacheǁpopitem__mutmut_9': xǁLRUCacheǁpopitem__mutmut_9
    }
    xǁLRUCacheǁpopitem__mutmut_orig.__name__ = 'xǁLRUCacheǁpopitem'

    def clear(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLRUCacheǁclear__mutmut_orig'), object.__getattribute__(self, 'xǁLRUCacheǁclear__mutmut_mutants'), args, kwargs, self)

    def xǁLRUCacheǁclear__mutmut_orig(self):
        Cache.clear(self)
        self.__order.clear()

    def xǁLRUCacheǁclear__mutmut_1(self):
        Cache.clear(None)
        self.__order.clear()
    
    xǁLRUCacheǁclear__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLRUCacheǁclear__mutmut_1': xǁLRUCacheǁclear__mutmut_1
    }
    xǁLRUCacheǁclear__mutmut_orig.__name__ = 'xǁLRUCacheǁclear'

    def __touch(self, key):
        args = [key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁLRUCacheǁ__touch__mutmut_orig'), object.__getattribute__(self, 'xǁLRUCacheǁ__touch__mutmut_mutants'), args, kwargs, self)

    def xǁLRUCacheǁ__touch__mutmut_orig(self, key):
        """Mark as recently used"""
        try:
            self.__order.move_to_end(key)
        except KeyError:
            self.__order[key] = None

    def xǁLRUCacheǁ__touch__mutmut_1(self, key):
        """Mark as recently used"""
        try:
            self.__order.move_to_end(None)
        except KeyError:
            self.__order[key] = None

    def xǁLRUCacheǁ__touch__mutmut_2(self, key):
        """Mark as recently used"""
        try:
            self.__order.move_to_end(key)
        except KeyError:
            self.__order[key] = ""
    
    xǁLRUCacheǁ__touch__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁLRUCacheǁ__touch__mutmut_1': xǁLRUCacheǁ__touch__mutmut_1, 
        'xǁLRUCacheǁ__touch__mutmut_2': xǁLRUCacheǁ__touch__mutmut_2
    }
    xǁLRUCacheǁ__touch__mutmut_orig.__name__ = 'xǁLRUCacheǁ__touch'


class RRCache(Cache):
    """Random Replacement (RR) cache implementation."""

    def __init__(self, maxsize, choice=random.choice, getsizeof=None):
        args = [maxsize, choice, getsizeof]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁRRCacheǁ__init____mutmut_orig'), object.__getattribute__(self, 'xǁRRCacheǁ__init____mutmut_mutants'), args, kwargs, self)

    def xǁRRCacheǁ__init____mutmut_orig(self, maxsize, choice=random.choice, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__choice = choice
        self.__index = {}
        self.__keys = []

    def xǁRRCacheǁ__init____mutmut_1(self, maxsize, choice=random.choice, getsizeof=None):
        Cache.__init__(None, maxsize, getsizeof)
        self.__choice = choice
        self.__index = {}
        self.__keys = []

    def xǁRRCacheǁ__init____mutmut_2(self, maxsize, choice=random.choice, getsizeof=None):
        Cache.__init__(self, None, getsizeof)
        self.__choice = choice
        self.__index = {}
        self.__keys = []

    def xǁRRCacheǁ__init____mutmut_3(self, maxsize, choice=random.choice, getsizeof=None):
        Cache.__init__(self, maxsize, None)
        self.__choice = choice
        self.__index = {}
        self.__keys = []

    def xǁRRCacheǁ__init____mutmut_4(self, maxsize, choice=random.choice, getsizeof=None):
        Cache.__init__(maxsize, getsizeof)
        self.__choice = choice
        self.__index = {}
        self.__keys = []

    def xǁRRCacheǁ__init____mutmut_5(self, maxsize, choice=random.choice, getsizeof=None):
        Cache.__init__(self, getsizeof)
        self.__choice = choice
        self.__index = {}
        self.__keys = []

    def xǁRRCacheǁ__init____mutmut_6(self, maxsize, choice=random.choice, getsizeof=None):
        Cache.__init__(self, maxsize, )
        self.__choice = choice
        self.__index = {}
        self.__keys = []

    def xǁRRCacheǁ__init____mutmut_7(self, maxsize, choice=random.choice, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__choice = None
        self.__index = {}
        self.__keys = []

    def xǁRRCacheǁ__init____mutmut_8(self, maxsize, choice=random.choice, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__choice = choice
        self.__index = None
        self.__keys = []

    def xǁRRCacheǁ__init____mutmut_9(self, maxsize, choice=random.choice, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__choice = choice
        self.__index = {}
        self.__keys = None
    
    xǁRRCacheǁ__init____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁRRCacheǁ__init____mutmut_1': xǁRRCacheǁ__init____mutmut_1, 
        'xǁRRCacheǁ__init____mutmut_2': xǁRRCacheǁ__init____mutmut_2, 
        'xǁRRCacheǁ__init____mutmut_3': xǁRRCacheǁ__init____mutmut_3, 
        'xǁRRCacheǁ__init____mutmut_4': xǁRRCacheǁ__init____mutmut_4, 
        'xǁRRCacheǁ__init____mutmut_5': xǁRRCacheǁ__init____mutmut_5, 
        'xǁRRCacheǁ__init____mutmut_6': xǁRRCacheǁ__init____mutmut_6, 
        'xǁRRCacheǁ__init____mutmut_7': xǁRRCacheǁ__init____mutmut_7, 
        'xǁRRCacheǁ__init____mutmut_8': xǁRRCacheǁ__init____mutmut_8, 
        'xǁRRCacheǁ__init____mutmut_9': xǁRRCacheǁ__init____mutmut_9
    }
    xǁRRCacheǁ__init____mutmut_orig.__name__ = 'xǁRRCacheǁ__init__'

    @property
    def choice(self):
        """The `choice` function used by the cache."""
        return self.__choice

    def __setitem__(self, key, value, cache_setitem=Cache.__setitem__):
        args = [key, value, cache_setitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁRRCacheǁ__setitem____mutmut_orig'), object.__getattribute__(self, 'xǁRRCacheǁ__setitem____mutmut_mutants'), args, kwargs, self)

    def xǁRRCacheǁ__setitem____mutmut_orig(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key not in self.__index:
            self.__index[key] = len(self.__keys)
            self.__keys.append(key)

    def xǁRRCacheǁ__setitem____mutmut_1(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(None, key, value)
        if key not in self.__index:
            self.__index[key] = len(self.__keys)
            self.__keys.append(key)

    def xǁRRCacheǁ__setitem____mutmut_2(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, None, value)
        if key not in self.__index:
            self.__index[key] = len(self.__keys)
            self.__keys.append(key)

    def xǁRRCacheǁ__setitem____mutmut_3(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, None)
        if key not in self.__index:
            self.__index[key] = len(self.__keys)
            self.__keys.append(key)

    def xǁRRCacheǁ__setitem____mutmut_4(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(key, value)
        if key not in self.__index:
            self.__index[key] = len(self.__keys)
            self.__keys.append(key)

    def xǁRRCacheǁ__setitem____mutmut_5(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, value)
        if key not in self.__index:
            self.__index[key] = len(self.__keys)
            self.__keys.append(key)

    def xǁRRCacheǁ__setitem____mutmut_6(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, )
        if key not in self.__index:
            self.__index[key] = len(self.__keys)
            self.__keys.append(key)

    def xǁRRCacheǁ__setitem____mutmut_7(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key in self.__index:
            self.__index[key] = len(self.__keys)
            self.__keys.append(key)

    def xǁRRCacheǁ__setitem____mutmut_8(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key not in self.__index:
            self.__index[key] = None
            self.__keys.append(key)

    def xǁRRCacheǁ__setitem____mutmut_9(self, key, value, cache_setitem=Cache.__setitem__):
        cache_setitem(self, key, value)
        if key not in self.__index:
            self.__index[key] = len(self.__keys)
            self.__keys.append(None)
    
    xǁRRCacheǁ__setitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁRRCacheǁ__setitem____mutmut_1': xǁRRCacheǁ__setitem____mutmut_1, 
        'xǁRRCacheǁ__setitem____mutmut_2': xǁRRCacheǁ__setitem____mutmut_2, 
        'xǁRRCacheǁ__setitem____mutmut_3': xǁRRCacheǁ__setitem____mutmut_3, 
        'xǁRRCacheǁ__setitem____mutmut_4': xǁRRCacheǁ__setitem____mutmut_4, 
        'xǁRRCacheǁ__setitem____mutmut_5': xǁRRCacheǁ__setitem____mutmut_5, 
        'xǁRRCacheǁ__setitem____mutmut_6': xǁRRCacheǁ__setitem____mutmut_6, 
        'xǁRRCacheǁ__setitem____mutmut_7': xǁRRCacheǁ__setitem____mutmut_7, 
        'xǁRRCacheǁ__setitem____mutmut_8': xǁRRCacheǁ__setitem____mutmut_8, 
        'xǁRRCacheǁ__setitem____mutmut_9': xǁRRCacheǁ__setitem____mutmut_9
    }
    xǁRRCacheǁ__setitem____mutmut_orig.__name__ = 'xǁRRCacheǁ__setitem__'

    def __delitem__(self, key, cache_delitem=Cache.__delitem__):
        args = [key, cache_delitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁRRCacheǁ__delitem____mutmut_orig'), object.__getattribute__(self, 'xǁRRCacheǁ__delitem____mutmut_mutants'), args, kwargs, self)

    def xǁRRCacheǁ__delitem____mutmut_orig(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = self.__index.pop(key)
        if index != len(self.__keys) - 1:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_1(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(None, key)
        index = self.__index.pop(key)
        if index != len(self.__keys) - 1:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_2(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, None)
        index = self.__index.pop(key)
        if index != len(self.__keys) - 1:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_3(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(key)
        index = self.__index.pop(key)
        if index != len(self.__keys) - 1:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_4(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, )
        index = self.__index.pop(key)
        if index != len(self.__keys) - 1:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_5(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = None
        if index != len(self.__keys) - 1:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_6(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = self.__index.pop(None)
        if index != len(self.__keys) - 1:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_7(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = self.__index.pop(key)
        if index == len(self.__keys) - 1:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_8(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = self.__index.pop(key)
        if index != len(self.__keys) + 1:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_9(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = self.__index.pop(key)
        if index != len(self.__keys) - 2:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_10(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = self.__index.pop(key)
        if index != len(self.__keys) - 1:
            last = None
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_11(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = self.__index.pop(key)
        if index != len(self.__keys) - 1:
            last = self.__keys[+1]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_12(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = self.__index.pop(key)
        if index != len(self.__keys) - 1:
            last = self.__keys[-2]
            self.__keys[index] = last
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_13(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = self.__index.pop(key)
        if index != len(self.__keys) - 1:
            last = self.__keys[-1]
            self.__keys[index] = None
            self.__index[last] = index
        self.__keys.pop()

    def xǁRRCacheǁ__delitem____mutmut_14(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        index = self.__index.pop(key)
        if index != len(self.__keys) - 1:
            last = self.__keys[-1]
            self.__keys[index] = last
            self.__index[last] = None
        self.__keys.pop()
    
    xǁRRCacheǁ__delitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁRRCacheǁ__delitem____mutmut_1': xǁRRCacheǁ__delitem____mutmut_1, 
        'xǁRRCacheǁ__delitem____mutmut_2': xǁRRCacheǁ__delitem____mutmut_2, 
        'xǁRRCacheǁ__delitem____mutmut_3': xǁRRCacheǁ__delitem____mutmut_3, 
        'xǁRRCacheǁ__delitem____mutmut_4': xǁRRCacheǁ__delitem____mutmut_4, 
        'xǁRRCacheǁ__delitem____mutmut_5': xǁRRCacheǁ__delitem____mutmut_5, 
        'xǁRRCacheǁ__delitem____mutmut_6': xǁRRCacheǁ__delitem____mutmut_6, 
        'xǁRRCacheǁ__delitem____mutmut_7': xǁRRCacheǁ__delitem____mutmut_7, 
        'xǁRRCacheǁ__delitem____mutmut_8': xǁRRCacheǁ__delitem____mutmut_8, 
        'xǁRRCacheǁ__delitem____mutmut_9': xǁRRCacheǁ__delitem____mutmut_9, 
        'xǁRRCacheǁ__delitem____mutmut_10': xǁRRCacheǁ__delitem____mutmut_10, 
        'xǁRRCacheǁ__delitem____mutmut_11': xǁRRCacheǁ__delitem____mutmut_11, 
        'xǁRRCacheǁ__delitem____mutmut_12': xǁRRCacheǁ__delitem____mutmut_12, 
        'xǁRRCacheǁ__delitem____mutmut_13': xǁRRCacheǁ__delitem____mutmut_13, 
        'xǁRRCacheǁ__delitem____mutmut_14': xǁRRCacheǁ__delitem____mutmut_14
    }
    xǁRRCacheǁ__delitem____mutmut_orig.__name__ = 'xǁRRCacheǁ__delitem__'

    def popitem(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁRRCacheǁpopitem__mutmut_orig'), object.__getattribute__(self, 'xǁRRCacheǁpopitem__mutmut_mutants'), args, kwargs, self)

    def xǁRRCacheǁpopitem__mutmut_orig(self):
        """Remove and return a random `(key, value)` pair."""
        try:
            key = self.__choice(self.__keys)
        except IndexError:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁRRCacheǁpopitem__mutmut_1(self):
        """Remove and return a random `(key, value)` pair."""
        try:
            key = None
        except IndexError:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁRRCacheǁpopitem__mutmut_2(self):
        """Remove and return a random `(key, value)` pair."""
        try:
            key = self.__choice(None)
        except IndexError:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁRRCacheǁpopitem__mutmut_3(self):
        """Remove and return a random `(key, value)` pair."""
        try:
            key = self.__choice(self.__keys)
        except IndexError:
            raise KeyError(None) from None
        else:
            return (key, self.pop(key))

    def xǁRRCacheǁpopitem__mutmut_4(self):
        """Remove and return a random `(key, value)` pair."""
        try:
            key = self.__choice(self.__keys)
        except IndexError:
            raise KeyError("%s is empty" / type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁRRCacheǁpopitem__mutmut_5(self):
        """Remove and return a random `(key, value)` pair."""
        try:
            key = self.__choice(self.__keys)
        except IndexError:
            raise KeyError("XX%s is emptyXX" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁRRCacheǁpopitem__mutmut_6(self):
        """Remove and return a random `(key, value)` pair."""
        try:
            key = self.__choice(self.__keys)
        except IndexError:
            raise KeyError("%S IS EMPTY" % type(self).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁRRCacheǁpopitem__mutmut_7(self):
        """Remove and return a random `(key, value)` pair."""
        try:
            key = self.__choice(self.__keys)
        except IndexError:
            raise KeyError("%s is empty" % type(None).__name__) from None
        else:
            return (key, self.pop(key))

    def xǁRRCacheǁpopitem__mutmut_8(self):
        """Remove and return a random `(key, value)` pair."""
        try:
            key = self.__choice(self.__keys)
        except IndexError:
            raise KeyError("%s is empty" % type(self).__name__) from None
        else:
            return (key, self.pop(None))
    
    xǁRRCacheǁpopitem__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁRRCacheǁpopitem__mutmut_1': xǁRRCacheǁpopitem__mutmut_1, 
        'xǁRRCacheǁpopitem__mutmut_2': xǁRRCacheǁpopitem__mutmut_2, 
        'xǁRRCacheǁpopitem__mutmut_3': xǁRRCacheǁpopitem__mutmut_3, 
        'xǁRRCacheǁpopitem__mutmut_4': xǁRRCacheǁpopitem__mutmut_4, 
        'xǁRRCacheǁpopitem__mutmut_5': xǁRRCacheǁpopitem__mutmut_5, 
        'xǁRRCacheǁpopitem__mutmut_6': xǁRRCacheǁpopitem__mutmut_6, 
        'xǁRRCacheǁpopitem__mutmut_7': xǁRRCacheǁpopitem__mutmut_7, 
        'xǁRRCacheǁpopitem__mutmut_8': xǁRRCacheǁpopitem__mutmut_8
    }
    xǁRRCacheǁpopitem__mutmut_orig.__name__ = 'xǁRRCacheǁpopitem'

    def clear(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁRRCacheǁclear__mutmut_orig'), object.__getattribute__(self, 'xǁRRCacheǁclear__mutmut_mutants'), args, kwargs, self)

    def xǁRRCacheǁclear__mutmut_orig(self):
        Cache.clear(self)
        self.__index.clear()
        del self.__keys[:]

    def xǁRRCacheǁclear__mutmut_1(self):
        Cache.clear(None)
        self.__index.clear()
        del self.__keys[:]
    
    xǁRRCacheǁclear__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁRRCacheǁclear__mutmut_1': xǁRRCacheǁclear__mutmut_1
    }
    xǁRRCacheǁclear__mutmut_orig.__name__ = 'xǁRRCacheǁclear'


class _TimedCache(Cache):
    """Base class for time aware cache implementations."""

    class _Timer:
        def __init__(self, timer):
            self.__timer = timer
            self.__nesting = 0

        def __call__(self):
            if self.__nesting == 0:
                return self.__timer()
            else:
                return self.__time

        def __enter__(self):
            if self.__nesting == 0:
                self.__time = time = self.__timer()
            else:
                time = self.__time
            self.__nesting += 1
            return time

        def __exit__(self, *exc):
            self.__nesting -= 1

        def __reduce__(self):
            return _TimedCache._Timer, (self.__timer,)

        def __getattr__(self, name):
            return getattr(self.__timer, name)

    def __init__(self, maxsize, timer, getsizeof=None):
        args = [maxsize, timer, getsizeof]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_TimedCacheǁ__init____mutmut_orig'), object.__getattribute__(self, 'xǁ_TimedCacheǁ__init____mutmut_mutants'), args, kwargs, self)

    def xǁ_TimedCacheǁ__init____mutmut_orig(self, maxsize, timer, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__timer = _TimedCache._Timer(timer)

    def xǁ_TimedCacheǁ__init____mutmut_1(self, maxsize, timer, getsizeof=None):
        Cache.__init__(None, maxsize, getsizeof)
        self.__timer = _TimedCache._Timer(timer)

    def xǁ_TimedCacheǁ__init____mutmut_2(self, maxsize, timer, getsizeof=None):
        Cache.__init__(self, None, getsizeof)
        self.__timer = _TimedCache._Timer(timer)

    def xǁ_TimedCacheǁ__init____mutmut_3(self, maxsize, timer, getsizeof=None):
        Cache.__init__(self, maxsize, None)
        self.__timer = _TimedCache._Timer(timer)

    def xǁ_TimedCacheǁ__init____mutmut_4(self, maxsize, timer, getsizeof=None):
        Cache.__init__(maxsize, getsizeof)
        self.__timer = _TimedCache._Timer(timer)

    def xǁ_TimedCacheǁ__init____mutmut_5(self, maxsize, timer, getsizeof=None):
        Cache.__init__(self, getsizeof)
        self.__timer = _TimedCache._Timer(timer)

    def xǁ_TimedCacheǁ__init____mutmut_6(self, maxsize, timer, getsizeof=None):
        Cache.__init__(self, maxsize, )
        self.__timer = _TimedCache._Timer(timer)

    def xǁ_TimedCacheǁ__init____mutmut_7(self, maxsize, timer, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__timer = None

    def xǁ_TimedCacheǁ__init____mutmut_8(self, maxsize, timer, getsizeof=None):
        Cache.__init__(self, maxsize, getsizeof)
        self.__timer = _TimedCache._Timer(None)
    
    xǁ_TimedCacheǁ__init____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_TimedCacheǁ__init____mutmut_1': xǁ_TimedCacheǁ__init____mutmut_1, 
        'xǁ_TimedCacheǁ__init____mutmut_2': xǁ_TimedCacheǁ__init____mutmut_2, 
        'xǁ_TimedCacheǁ__init____mutmut_3': xǁ_TimedCacheǁ__init____mutmut_3, 
        'xǁ_TimedCacheǁ__init____mutmut_4': xǁ_TimedCacheǁ__init____mutmut_4, 
        'xǁ_TimedCacheǁ__init____mutmut_5': xǁ_TimedCacheǁ__init____mutmut_5, 
        'xǁ_TimedCacheǁ__init____mutmut_6': xǁ_TimedCacheǁ__init____mutmut_6, 
        'xǁ_TimedCacheǁ__init____mutmut_7': xǁ_TimedCacheǁ__init____mutmut_7, 
        'xǁ_TimedCacheǁ__init____mutmut_8': xǁ_TimedCacheǁ__init____mutmut_8
    }
    xǁ_TimedCacheǁ__init____mutmut_orig.__name__ = 'xǁ_TimedCacheǁ__init__'

    def __repr__(self, cache_repr=Cache.__repr__):
        args = [cache_repr]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_TimedCacheǁ__repr____mutmut_orig'), object.__getattribute__(self, 'xǁ_TimedCacheǁ__repr____mutmut_mutants'), args, kwargs, self)

    def xǁ_TimedCacheǁ__repr____mutmut_orig(self, cache_repr=Cache.__repr__):
        with self.__timer as time:
            self.expire(time)
            return cache_repr(self)

    def xǁ_TimedCacheǁ__repr____mutmut_1(self, cache_repr=Cache.__repr__):
        with self.__timer as time:
            self.expire(None)
            return cache_repr(self)

    def xǁ_TimedCacheǁ__repr____mutmut_2(self, cache_repr=Cache.__repr__):
        with self.__timer as time:
            self.expire(time)
            return cache_repr(None)
    
    xǁ_TimedCacheǁ__repr____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_TimedCacheǁ__repr____mutmut_1': xǁ_TimedCacheǁ__repr____mutmut_1, 
        'xǁ_TimedCacheǁ__repr____mutmut_2': xǁ_TimedCacheǁ__repr____mutmut_2
    }
    xǁ_TimedCacheǁ__repr____mutmut_orig.__name__ = 'xǁ_TimedCacheǁ__repr__'

    def __len__(self, cache_len=Cache.__len__):
        args = [cache_len]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_TimedCacheǁ__len____mutmut_orig'), object.__getattribute__(self, 'xǁ_TimedCacheǁ__len____mutmut_mutants'), args, kwargs, self)

    def xǁ_TimedCacheǁ__len____mutmut_orig(self, cache_len=Cache.__len__):
        with self.__timer as time:
            self.expire(time)
            return cache_len(self)

    def xǁ_TimedCacheǁ__len____mutmut_1(self, cache_len=Cache.__len__):
        with self.__timer as time:
            self.expire(None)
            return cache_len(self)

    def xǁ_TimedCacheǁ__len____mutmut_2(self, cache_len=Cache.__len__):
        with self.__timer as time:
            self.expire(time)
            return cache_len(None)
    
    xǁ_TimedCacheǁ__len____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_TimedCacheǁ__len____mutmut_1': xǁ_TimedCacheǁ__len____mutmut_1, 
        'xǁ_TimedCacheǁ__len____mutmut_2': xǁ_TimedCacheǁ__len____mutmut_2
    }
    xǁ_TimedCacheǁ__len____mutmut_orig.__name__ = 'xǁ_TimedCacheǁ__len__'

    @property
    def currsize(self):
        with self.__timer as time:
            self.expire(time)
            return super().currsize

    @property
    def timer(self):
        """The timer function used by the cache."""
        return self.__timer

    def get(self, *args, **kwargs):
        args = [*args]# type: ignore
        kwargs = {**kwargs}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_TimedCacheǁget__mutmut_orig'), object.__getattribute__(self, 'xǁ_TimedCacheǁget__mutmut_mutants'), args, kwargs, self)

    def xǁ_TimedCacheǁget__mutmut_orig(self, *args, **kwargs):
        with self.__timer:
            return Cache.get(self, *args, **kwargs)

    def xǁ_TimedCacheǁget__mutmut_1(self, *args, **kwargs):
        with self.__timer:
            return Cache.get(None, *args, **kwargs)

    def xǁ_TimedCacheǁget__mutmut_2(self, *args, **kwargs):
        with self.__timer:
            return Cache.get(*args, **kwargs)

    def xǁ_TimedCacheǁget__mutmut_3(self, *args, **kwargs):
        with self.__timer:
            return Cache.get(self, **kwargs)

    def xǁ_TimedCacheǁget__mutmut_4(self, *args, **kwargs):
        with self.__timer:
            return Cache.get(self, *args, )
    
    xǁ_TimedCacheǁget__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_TimedCacheǁget__mutmut_1': xǁ_TimedCacheǁget__mutmut_1, 
        'xǁ_TimedCacheǁget__mutmut_2': xǁ_TimedCacheǁget__mutmut_2, 
        'xǁ_TimedCacheǁget__mutmut_3': xǁ_TimedCacheǁget__mutmut_3, 
        'xǁ_TimedCacheǁget__mutmut_4': xǁ_TimedCacheǁget__mutmut_4
    }
    xǁ_TimedCacheǁget__mutmut_orig.__name__ = 'xǁ_TimedCacheǁget'

    def pop(self, *args, **kwargs):
        args = [*args]# type: ignore
        kwargs = {**kwargs}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_TimedCacheǁpop__mutmut_orig'), object.__getattribute__(self, 'xǁ_TimedCacheǁpop__mutmut_mutants'), args, kwargs, self)

    def xǁ_TimedCacheǁpop__mutmut_orig(self, *args, **kwargs):
        with self.__timer:
            return Cache.pop(self, *args, **kwargs)

    def xǁ_TimedCacheǁpop__mutmut_1(self, *args, **kwargs):
        with self.__timer:
            return Cache.pop(None, *args, **kwargs)

    def xǁ_TimedCacheǁpop__mutmut_2(self, *args, **kwargs):
        with self.__timer:
            return Cache.pop(*args, **kwargs)

    def xǁ_TimedCacheǁpop__mutmut_3(self, *args, **kwargs):
        with self.__timer:
            return Cache.pop(self, **kwargs)

    def xǁ_TimedCacheǁpop__mutmut_4(self, *args, **kwargs):
        with self.__timer:
            return Cache.pop(self, *args, )
    
    xǁ_TimedCacheǁpop__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_TimedCacheǁpop__mutmut_1': xǁ_TimedCacheǁpop__mutmut_1, 
        'xǁ_TimedCacheǁpop__mutmut_2': xǁ_TimedCacheǁpop__mutmut_2, 
        'xǁ_TimedCacheǁpop__mutmut_3': xǁ_TimedCacheǁpop__mutmut_3, 
        'xǁ_TimedCacheǁpop__mutmut_4': xǁ_TimedCacheǁpop__mutmut_4
    }
    xǁ_TimedCacheǁpop__mutmut_orig.__name__ = 'xǁ_TimedCacheǁpop'

    def setdefault(self, *args, **kwargs):
        args = [*args]# type: ignore
        kwargs = {**kwargs}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_TimedCacheǁsetdefault__mutmut_orig'), object.__getattribute__(self, 'xǁ_TimedCacheǁsetdefault__mutmut_mutants'), args, kwargs, self)

    def xǁ_TimedCacheǁsetdefault__mutmut_orig(self, *args, **kwargs):
        with self.__timer:
            return Cache.setdefault(self, *args, **kwargs)

    def xǁ_TimedCacheǁsetdefault__mutmut_1(self, *args, **kwargs):
        with self.__timer:
            return Cache.setdefault(None, *args, **kwargs)

    def xǁ_TimedCacheǁsetdefault__mutmut_2(self, *args, **kwargs):
        with self.__timer:
            return Cache.setdefault(*args, **kwargs)

    def xǁ_TimedCacheǁsetdefault__mutmut_3(self, *args, **kwargs):
        with self.__timer:
            return Cache.setdefault(self, **kwargs)

    def xǁ_TimedCacheǁsetdefault__mutmut_4(self, *args, **kwargs):
        with self.__timer:
            return Cache.setdefault(self, *args, )
    
    xǁ_TimedCacheǁsetdefault__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_TimedCacheǁsetdefault__mutmut_1': xǁ_TimedCacheǁsetdefault__mutmut_1, 
        'xǁ_TimedCacheǁsetdefault__mutmut_2': xǁ_TimedCacheǁsetdefault__mutmut_2, 
        'xǁ_TimedCacheǁsetdefault__mutmut_3': xǁ_TimedCacheǁsetdefault__mutmut_3, 
        'xǁ_TimedCacheǁsetdefault__mutmut_4': xǁ_TimedCacheǁsetdefault__mutmut_4
    }
    xǁ_TimedCacheǁsetdefault__mutmut_orig.__name__ = 'xǁ_TimedCacheǁsetdefault'

    def clear(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_TimedCacheǁclear__mutmut_orig'), object.__getattribute__(self, 'xǁ_TimedCacheǁclear__mutmut_mutants'), args, kwargs, self)

    def xǁ_TimedCacheǁclear__mutmut_orig(self):
        # Subclasses must override to also reset their own time-tracking
        # structures; we do not call expire() here since clear() should
        # be O(1) regardless of cache contents.
        Cache.clear(self)

    def xǁ_TimedCacheǁclear__mutmut_1(self):
        # Subclasses must override to also reset their own time-tracking
        # structures; we do not call expire() here since clear() should
        # be O(1) regardless of cache contents.
        Cache.clear(None)
    
    xǁ_TimedCacheǁclear__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_TimedCacheǁclear__mutmut_1': xǁ_TimedCacheǁclear__mutmut_1
    }
    xǁ_TimedCacheǁclear__mutmut_orig.__name__ = 'xǁ_TimedCacheǁclear'

    def expire(self, time=None):  # pragma: no cover
        raise NotImplementedError


class TTLCache(_TimedCache):
    """LRU Cache implementation with per-item time-to-live (TTL) value."""

    class _Link:
        __slots__ = ("key", "expires", "next", "prev")

        def __init__(self, key=None, expires=None):
            self.key = key
            self.expires = expires

        def __reduce__(self):
            return TTLCache._Link, (self.key, self.expires)

        def unlink(self):
            next = self.next
            prev = self.prev
            prev.next = next
            next.prev = prev

    def __init__(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        args = [maxsize, ttl, timer, getsizeof]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁ__init____mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁ__init____mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁ__init____mutmut_orig(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, getsizeof)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_1(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(None, maxsize, timer, getsizeof)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_2(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, None, timer, getsizeof)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_3(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, None, getsizeof)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_4(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, None)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_5(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(maxsize, timer, getsizeof)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_6(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, timer, getsizeof)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_7(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, getsizeof)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_8(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, )
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_9(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, getsizeof)
        self.__root = root = None
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_10(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, getsizeof)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = None
        self.__links = collections.OrderedDict()
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_11(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, getsizeof)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = None
        self.__ttl = ttl

    def xǁTTLCacheǁ__init____mutmut_12(self, maxsize, ttl, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, getsizeof)
        self.__root = root = TTLCache._Link()
        root.prev = root.next = root
        self.__links = collections.OrderedDict()
        self.__ttl = None
    
    xǁTTLCacheǁ__init____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁ__init____mutmut_1': xǁTTLCacheǁ__init____mutmut_1, 
        'xǁTTLCacheǁ__init____mutmut_2': xǁTTLCacheǁ__init____mutmut_2, 
        'xǁTTLCacheǁ__init____mutmut_3': xǁTTLCacheǁ__init____mutmut_3, 
        'xǁTTLCacheǁ__init____mutmut_4': xǁTTLCacheǁ__init____mutmut_4, 
        'xǁTTLCacheǁ__init____mutmut_5': xǁTTLCacheǁ__init____mutmut_5, 
        'xǁTTLCacheǁ__init____mutmut_6': xǁTTLCacheǁ__init____mutmut_6, 
        'xǁTTLCacheǁ__init____mutmut_7': xǁTTLCacheǁ__init____mutmut_7, 
        'xǁTTLCacheǁ__init____mutmut_8': xǁTTLCacheǁ__init____mutmut_8, 
        'xǁTTLCacheǁ__init____mutmut_9': xǁTTLCacheǁ__init____mutmut_9, 
        'xǁTTLCacheǁ__init____mutmut_10': xǁTTLCacheǁ__init____mutmut_10, 
        'xǁTTLCacheǁ__init____mutmut_11': xǁTTLCacheǁ__init____mutmut_11, 
        'xǁTTLCacheǁ__init____mutmut_12': xǁTTLCacheǁ__init____mutmut_12
    }
    xǁTTLCacheǁ__init____mutmut_orig.__name__ = 'xǁTTLCacheǁ__init__'

    def __contains__(self, key):
        args = [key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁ__contains____mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁ__contains____mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁ__contains____mutmut_orig(self, key):
        try:
            link = self.__links[key]  # no reordering
        except KeyError:
            return False
        else:
            return self.timer() < link.expires

    def xǁTTLCacheǁ__contains____mutmut_1(self, key):
        try:
            link = None  # no reordering
        except KeyError:
            return False
        else:
            return self.timer() < link.expires

    def xǁTTLCacheǁ__contains____mutmut_2(self, key):
        try:
            link = self.__links[key]  # no reordering
        except KeyError:
            return True
        else:
            return self.timer() < link.expires

    def xǁTTLCacheǁ__contains____mutmut_3(self, key):
        try:
            link = self.__links[key]  # no reordering
        except KeyError:
            return False
        else:
            return self.timer() <= link.expires
    
    xǁTTLCacheǁ__contains____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁ__contains____mutmut_1': xǁTTLCacheǁ__contains____mutmut_1, 
        'xǁTTLCacheǁ__contains____mutmut_2': xǁTTLCacheǁ__contains____mutmut_2, 
        'xǁTTLCacheǁ__contains____mutmut_3': xǁTTLCacheǁ__contains____mutmut_3
    }
    xǁTTLCacheǁ__contains____mutmut_orig.__name__ = 'xǁTTLCacheǁ__contains__'

    def __getitem__(self, key, cache_getitem=Cache.__getitem__):
        args = [key, cache_getitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁ__getitem____mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁ__getitem____mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁ__getitem____mutmut_orig(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTTLCacheǁ__getitem____mutmut_1(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = None
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTTLCacheǁ__getitem____mutmut_2(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(None)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTTLCacheǁ__getitem____mutmut_3(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = None
        else:
            expired = not (self.timer() < link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTTLCacheǁ__getitem____mutmut_4(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = True
        else:
            expired = not (self.timer() < link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTTLCacheǁ__getitem____mutmut_5(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = False
        else:
            expired = None
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTTLCacheǁ__getitem____mutmut_6(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = False
        else:
            expired = (self.timer() < link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTTLCacheǁ__getitem____mutmut_7(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() <= link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTTLCacheǁ__getitem____mutmut_8(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < link.expires)
        if expired:
            return self.__missing__(None)
        else:
            return cache_getitem(self, key)

    def xǁTTLCacheǁ__getitem____mutmut_9(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(None, key)

    def xǁTTLCacheǁ__getitem____mutmut_10(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, None)

    def xǁTTLCacheǁ__getitem____mutmut_11(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(key)

    def xǁTTLCacheǁ__getitem____mutmut_12(self, key, cache_getitem=Cache.__getitem__):
        try:
            link = self.__getlink(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < link.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, )
    
    xǁTTLCacheǁ__getitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁ__getitem____mutmut_1': xǁTTLCacheǁ__getitem____mutmut_1, 
        'xǁTTLCacheǁ__getitem____mutmut_2': xǁTTLCacheǁ__getitem____mutmut_2, 
        'xǁTTLCacheǁ__getitem____mutmut_3': xǁTTLCacheǁ__getitem____mutmut_3, 
        'xǁTTLCacheǁ__getitem____mutmut_4': xǁTTLCacheǁ__getitem____mutmut_4, 
        'xǁTTLCacheǁ__getitem____mutmut_5': xǁTTLCacheǁ__getitem____mutmut_5, 
        'xǁTTLCacheǁ__getitem____mutmut_6': xǁTTLCacheǁ__getitem____mutmut_6, 
        'xǁTTLCacheǁ__getitem____mutmut_7': xǁTTLCacheǁ__getitem____mutmut_7, 
        'xǁTTLCacheǁ__getitem____mutmut_8': xǁTTLCacheǁ__getitem____mutmut_8, 
        'xǁTTLCacheǁ__getitem____mutmut_9': xǁTTLCacheǁ__getitem____mutmut_9, 
        'xǁTTLCacheǁ__getitem____mutmut_10': xǁTTLCacheǁ__getitem____mutmut_10, 
        'xǁTTLCacheǁ__getitem____mutmut_11': xǁTTLCacheǁ__getitem____mutmut_11, 
        'xǁTTLCacheǁ__getitem____mutmut_12': xǁTTLCacheǁ__getitem____mutmut_12
    }
    xǁTTLCacheǁ__getitem____mutmut_orig.__name__ = 'xǁTTLCacheǁ__getitem__'

    def __setitem__(self, key, value, cache_setitem=Cache.__setitem__):
        args = [key, value, cache_setitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁ__setitem____mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁ__setitem____mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁ__setitem____mutmut_orig(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_1(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(None)
            cache_setitem(self, key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_2(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(None, key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_3(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, None, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_4(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, None)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_5(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_6(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_7(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, )
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_8(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, value)
        try:
            link = None
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_9(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, value)
        try:
            link = self.__getlink(None)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_10(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = None
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_11(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(None)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_12(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = None
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_13(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time - self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_14(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = None
        link.prev = prev = root.prev
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_15(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = None
        prev.next = root.prev = link

    def xǁTTLCacheǁ__setitem____mutmut_16(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            self.expire(time)
            cache_setitem(self, key, value)
        try:
            link = self.__getlink(key)
        except KeyError:
            self.__links[key] = link = TTLCache._Link(key)
        else:
            link.unlink()
        link.expires = time + self.__ttl
        link.next = root = self.__root
        link.prev = prev = root.prev
        prev.next = root.prev = None
    
    xǁTTLCacheǁ__setitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁ__setitem____mutmut_1': xǁTTLCacheǁ__setitem____mutmut_1, 
        'xǁTTLCacheǁ__setitem____mutmut_2': xǁTTLCacheǁ__setitem____mutmut_2, 
        'xǁTTLCacheǁ__setitem____mutmut_3': xǁTTLCacheǁ__setitem____mutmut_3, 
        'xǁTTLCacheǁ__setitem____mutmut_4': xǁTTLCacheǁ__setitem____mutmut_4, 
        'xǁTTLCacheǁ__setitem____mutmut_5': xǁTTLCacheǁ__setitem____mutmut_5, 
        'xǁTTLCacheǁ__setitem____mutmut_6': xǁTTLCacheǁ__setitem____mutmut_6, 
        'xǁTTLCacheǁ__setitem____mutmut_7': xǁTTLCacheǁ__setitem____mutmut_7, 
        'xǁTTLCacheǁ__setitem____mutmut_8': xǁTTLCacheǁ__setitem____mutmut_8, 
        'xǁTTLCacheǁ__setitem____mutmut_9': xǁTTLCacheǁ__setitem____mutmut_9, 
        'xǁTTLCacheǁ__setitem____mutmut_10': xǁTTLCacheǁ__setitem____mutmut_10, 
        'xǁTTLCacheǁ__setitem____mutmut_11': xǁTTLCacheǁ__setitem____mutmut_11, 
        'xǁTTLCacheǁ__setitem____mutmut_12': xǁTTLCacheǁ__setitem____mutmut_12, 
        'xǁTTLCacheǁ__setitem____mutmut_13': xǁTTLCacheǁ__setitem____mutmut_13, 
        'xǁTTLCacheǁ__setitem____mutmut_14': xǁTTLCacheǁ__setitem____mutmut_14, 
        'xǁTTLCacheǁ__setitem____mutmut_15': xǁTTLCacheǁ__setitem____mutmut_15, 
        'xǁTTLCacheǁ__setitem____mutmut_16': xǁTTLCacheǁ__setitem____mutmut_16
    }
    xǁTTLCacheǁ__setitem____mutmut_orig.__name__ = 'xǁTTLCacheǁ__setitem__'

    def __delitem__(self, key, cache_delitem=Cache.__delitem__):
        args = [key, cache_delitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁ__delitem____mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁ__delitem____mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁ__delitem____mutmut_orig(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = self.__links.pop(key)
        link.unlink()
        if not (self.timer() < link.expires):
            raise KeyError(key)

    def xǁTTLCacheǁ__delitem____mutmut_1(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(None, key)
        link = self.__links.pop(key)
        link.unlink()
        if not (self.timer() < link.expires):
            raise KeyError(key)

    def xǁTTLCacheǁ__delitem____mutmut_2(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, None)
        link = self.__links.pop(key)
        link.unlink()
        if not (self.timer() < link.expires):
            raise KeyError(key)

    def xǁTTLCacheǁ__delitem____mutmut_3(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(key)
        link = self.__links.pop(key)
        link.unlink()
        if not (self.timer() < link.expires):
            raise KeyError(key)

    def xǁTTLCacheǁ__delitem____mutmut_4(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, )
        link = self.__links.pop(key)
        link.unlink()
        if not (self.timer() < link.expires):
            raise KeyError(key)

    def xǁTTLCacheǁ__delitem____mutmut_5(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = None
        link.unlink()
        if not (self.timer() < link.expires):
            raise KeyError(key)

    def xǁTTLCacheǁ__delitem____mutmut_6(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = self.__links.pop(None)
        link.unlink()
        if not (self.timer() < link.expires):
            raise KeyError(key)

    def xǁTTLCacheǁ__delitem____mutmut_7(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = self.__links.pop(key)
        link.unlink()
        if (self.timer() < link.expires):
            raise KeyError(key)

    def xǁTTLCacheǁ__delitem____mutmut_8(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = self.__links.pop(key)
        link.unlink()
        if not (self.timer() <= link.expires):
            raise KeyError(key)

    def xǁTTLCacheǁ__delitem____mutmut_9(self, key, cache_delitem=Cache.__delitem__):
        cache_delitem(self, key)
        link = self.__links.pop(key)
        link.unlink()
        if not (self.timer() < link.expires):
            raise KeyError(None)
    
    xǁTTLCacheǁ__delitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁ__delitem____mutmut_1': xǁTTLCacheǁ__delitem____mutmut_1, 
        'xǁTTLCacheǁ__delitem____mutmut_2': xǁTTLCacheǁ__delitem____mutmut_2, 
        'xǁTTLCacheǁ__delitem____mutmut_3': xǁTTLCacheǁ__delitem____mutmut_3, 
        'xǁTTLCacheǁ__delitem____mutmut_4': xǁTTLCacheǁ__delitem____mutmut_4, 
        'xǁTTLCacheǁ__delitem____mutmut_5': xǁTTLCacheǁ__delitem____mutmut_5, 
        'xǁTTLCacheǁ__delitem____mutmut_6': xǁTTLCacheǁ__delitem____mutmut_6, 
        'xǁTTLCacheǁ__delitem____mutmut_7': xǁTTLCacheǁ__delitem____mutmut_7, 
        'xǁTTLCacheǁ__delitem____mutmut_8': xǁTTLCacheǁ__delitem____mutmut_8, 
        'xǁTTLCacheǁ__delitem____mutmut_9': xǁTTLCacheǁ__delitem____mutmut_9
    }
    xǁTTLCacheǁ__delitem____mutmut_orig.__name__ = 'xǁTTLCacheǁ__delitem__'

    def __iter__(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁ__iter____mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁ__iter____mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁ__iter____mutmut_orig(self):
        root = self.__root
        curr = root.next
        while curr is not root:
            # "freeze" time for iterator access
            with self.timer as time:
                if time < curr.expires:
                    yield curr.key
            curr = curr.next

    def xǁTTLCacheǁ__iter____mutmut_1(self):
        root = None
        curr = root.next
        while curr is not root:
            # "freeze" time for iterator access
            with self.timer as time:
                if time < curr.expires:
                    yield curr.key
            curr = curr.next

    def xǁTTLCacheǁ__iter____mutmut_2(self):
        root = self.__root
        curr = None
        while curr is not root:
            # "freeze" time for iterator access
            with self.timer as time:
                if time < curr.expires:
                    yield curr.key
            curr = curr.next

    def xǁTTLCacheǁ__iter____mutmut_3(self):
        root = self.__root
        curr = root.next
        while curr is root:
            # "freeze" time for iterator access
            with self.timer as time:
                if time < curr.expires:
                    yield curr.key
            curr = curr.next

    def xǁTTLCacheǁ__iter____mutmut_4(self):
        root = self.__root
        curr = root.next
        while curr is not root:
            # "freeze" time for iterator access
            with self.timer as time:
                if time <= curr.expires:
                    yield curr.key
            curr = curr.next

    def xǁTTLCacheǁ__iter____mutmut_5(self):
        root = self.__root
        curr = root.next
        while curr is not root:
            # "freeze" time for iterator access
            with self.timer as time:
                if time < curr.expires:
                    yield curr.key
            curr = None
    
    xǁTTLCacheǁ__iter____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁ__iter____mutmut_1': xǁTTLCacheǁ__iter____mutmut_1, 
        'xǁTTLCacheǁ__iter____mutmut_2': xǁTTLCacheǁ__iter____mutmut_2, 
        'xǁTTLCacheǁ__iter____mutmut_3': xǁTTLCacheǁ__iter____mutmut_3, 
        'xǁTTLCacheǁ__iter____mutmut_4': xǁTTLCacheǁ__iter____mutmut_4, 
        'xǁTTLCacheǁ__iter____mutmut_5': xǁTTLCacheǁ__iter____mutmut_5
    }
    xǁTTLCacheǁ__iter____mutmut_orig.__name__ = 'xǁTTLCacheǁ__iter__'

    def __setstate__(self, state):
        args = [state]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁ__setstate____mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁ__setstate____mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁ__setstate____mutmut_orig(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(self.__links.values(), key=lambda obj: obj.expires):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_1(self, state):
        self.__dict__.update(None)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(self.__links.values(), key=lambda obj: obj.expires):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_2(self, state):
        self.__dict__.update(state)
        root = None
        root.prev = root.next = root
        for link in sorted(self.__links.values(), key=lambda obj: obj.expires):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_3(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = None
        for link in sorted(self.__links.values(), key=lambda obj: obj.expires):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_4(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(None, key=lambda obj: obj.expires):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_5(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(self.__links.values(), key=None):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_6(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(key=lambda obj: obj.expires):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_7(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(self.__links.values(), ):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_8(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(self.__links.values(), key=lambda obj: None):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_9(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(self.__links.values(), key=lambda obj: obj.expires):
            link.next = None
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_10(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(self.__links.values(), key=lambda obj: obj.expires):
            link.next = root
            link.prev = prev = None
            prev.next = root.prev = link
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_11(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(self.__links.values(), key=lambda obj: obj.expires):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = None
        self.expire(self.timer())

    def xǁTTLCacheǁ__setstate____mutmut_12(self, state):
        self.__dict__.update(state)
        root = self.__root
        root.prev = root.next = root
        for link in sorted(self.__links.values(), key=lambda obj: obj.expires):
            link.next = root
            link.prev = prev = root.prev
            prev.next = root.prev = link
        self.expire(None)
    
    xǁTTLCacheǁ__setstate____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁ__setstate____mutmut_1': xǁTTLCacheǁ__setstate____mutmut_1, 
        'xǁTTLCacheǁ__setstate____mutmut_2': xǁTTLCacheǁ__setstate____mutmut_2, 
        'xǁTTLCacheǁ__setstate____mutmut_3': xǁTTLCacheǁ__setstate____mutmut_3, 
        'xǁTTLCacheǁ__setstate____mutmut_4': xǁTTLCacheǁ__setstate____mutmut_4, 
        'xǁTTLCacheǁ__setstate____mutmut_5': xǁTTLCacheǁ__setstate____mutmut_5, 
        'xǁTTLCacheǁ__setstate____mutmut_6': xǁTTLCacheǁ__setstate____mutmut_6, 
        'xǁTTLCacheǁ__setstate____mutmut_7': xǁTTLCacheǁ__setstate____mutmut_7, 
        'xǁTTLCacheǁ__setstate____mutmut_8': xǁTTLCacheǁ__setstate____mutmut_8, 
        'xǁTTLCacheǁ__setstate____mutmut_9': xǁTTLCacheǁ__setstate____mutmut_9, 
        'xǁTTLCacheǁ__setstate____mutmut_10': xǁTTLCacheǁ__setstate____mutmut_10, 
        'xǁTTLCacheǁ__setstate____mutmut_11': xǁTTLCacheǁ__setstate____mutmut_11, 
        'xǁTTLCacheǁ__setstate____mutmut_12': xǁTTLCacheǁ__setstate____mutmut_12
    }
    xǁTTLCacheǁ__setstate____mutmut_orig.__name__ = 'xǁTTLCacheǁ__setstate__'

    @property
    def ttl(self):
        """The time-to-live value of the cache's items."""
        return self.__ttl

    def expire(self, time=None):
        args = [time]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁexpire__mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁexpire__mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁexpire__mutmut_orig(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_1(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is not None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_2(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = None
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_3(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = None
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_4(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = None
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_5(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = None
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_6(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = None
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_7(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = None
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_8(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = None
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_9(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root or not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_10(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_11(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_12(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time <= curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_13(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append(None)
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_14(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(None, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_15(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, None)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_16(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_17(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, )))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_18(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(None, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_19(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, None)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_20(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_21(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, )
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_22(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = None
            curr.unlink()
            curr = next
        return expired

    def xǁTTLCacheǁexpire__mutmut_23(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        root = self.__root
        curr = root.next
        links = self.__links
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while curr is not root and not (time < curr.expires):
            expired.append((curr.key, cache_getitem(self, curr.key)))
            cache_delitem(self, curr.key)
            del links[curr.key]
            next = curr.next
            curr.unlink()
            curr = None
        return expired
    
    xǁTTLCacheǁexpire__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁexpire__mutmut_1': xǁTTLCacheǁexpire__mutmut_1, 
        'xǁTTLCacheǁexpire__mutmut_2': xǁTTLCacheǁexpire__mutmut_2, 
        'xǁTTLCacheǁexpire__mutmut_3': xǁTTLCacheǁexpire__mutmut_3, 
        'xǁTTLCacheǁexpire__mutmut_4': xǁTTLCacheǁexpire__mutmut_4, 
        'xǁTTLCacheǁexpire__mutmut_5': xǁTTLCacheǁexpire__mutmut_5, 
        'xǁTTLCacheǁexpire__mutmut_6': xǁTTLCacheǁexpire__mutmut_6, 
        'xǁTTLCacheǁexpire__mutmut_7': xǁTTLCacheǁexpire__mutmut_7, 
        'xǁTTLCacheǁexpire__mutmut_8': xǁTTLCacheǁexpire__mutmut_8, 
        'xǁTTLCacheǁexpire__mutmut_9': xǁTTLCacheǁexpire__mutmut_9, 
        'xǁTTLCacheǁexpire__mutmut_10': xǁTTLCacheǁexpire__mutmut_10, 
        'xǁTTLCacheǁexpire__mutmut_11': xǁTTLCacheǁexpire__mutmut_11, 
        'xǁTTLCacheǁexpire__mutmut_12': xǁTTLCacheǁexpire__mutmut_12, 
        'xǁTTLCacheǁexpire__mutmut_13': xǁTTLCacheǁexpire__mutmut_13, 
        'xǁTTLCacheǁexpire__mutmut_14': xǁTTLCacheǁexpire__mutmut_14, 
        'xǁTTLCacheǁexpire__mutmut_15': xǁTTLCacheǁexpire__mutmut_15, 
        'xǁTTLCacheǁexpire__mutmut_16': xǁTTLCacheǁexpire__mutmut_16, 
        'xǁTTLCacheǁexpire__mutmut_17': xǁTTLCacheǁexpire__mutmut_17, 
        'xǁTTLCacheǁexpire__mutmut_18': xǁTTLCacheǁexpire__mutmut_18, 
        'xǁTTLCacheǁexpire__mutmut_19': xǁTTLCacheǁexpire__mutmut_19, 
        'xǁTTLCacheǁexpire__mutmut_20': xǁTTLCacheǁexpire__mutmut_20, 
        'xǁTTLCacheǁexpire__mutmut_21': xǁTTLCacheǁexpire__mutmut_21, 
        'xǁTTLCacheǁexpire__mutmut_22': xǁTTLCacheǁexpire__mutmut_22, 
        'xǁTTLCacheǁexpire__mutmut_23': xǁTTLCacheǁexpire__mutmut_23
    }
    xǁTTLCacheǁexpire__mutmut_orig.__name__ = 'xǁTTLCacheǁexpire'

    def popitem(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁpopitem__mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁpopitem__mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁpopitem__mutmut_orig(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__links))
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTTLCacheǁpopitem__mutmut_1(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(None)
            try:
                key = next(iter(self.__links))
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTTLCacheǁpopitem__mutmut_2(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = None
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTTLCacheǁpopitem__mutmut_3(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(None)
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTTLCacheǁpopitem__mutmut_4(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(None))
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTTLCacheǁpopitem__mutmut_5(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__links))
            except StopIteration:
                raise KeyError(None) from None
            else:
                return (key, self.pop(key))

    def xǁTTLCacheǁpopitem__mutmut_6(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__links))
            except StopIteration:
                raise KeyError("%s is empty" / type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTTLCacheǁpopitem__mutmut_7(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__links))
            except StopIteration:
                raise KeyError("XX%s is emptyXX" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTTLCacheǁpopitem__mutmut_8(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__links))
            except StopIteration:
                raise KeyError("%S IS EMPTY" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTTLCacheǁpopitem__mutmut_9(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__links))
            except StopIteration:
                raise KeyError("%s is empty" % type(None).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTTLCacheǁpopitem__mutmut_10(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__links))
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(None))
    
    xǁTTLCacheǁpopitem__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁpopitem__mutmut_1': xǁTTLCacheǁpopitem__mutmut_1, 
        'xǁTTLCacheǁpopitem__mutmut_2': xǁTTLCacheǁpopitem__mutmut_2, 
        'xǁTTLCacheǁpopitem__mutmut_3': xǁTTLCacheǁpopitem__mutmut_3, 
        'xǁTTLCacheǁpopitem__mutmut_4': xǁTTLCacheǁpopitem__mutmut_4, 
        'xǁTTLCacheǁpopitem__mutmut_5': xǁTTLCacheǁpopitem__mutmut_5, 
        'xǁTTLCacheǁpopitem__mutmut_6': xǁTTLCacheǁpopitem__mutmut_6, 
        'xǁTTLCacheǁpopitem__mutmut_7': xǁTTLCacheǁpopitem__mutmut_7, 
        'xǁTTLCacheǁpopitem__mutmut_8': xǁTTLCacheǁpopitem__mutmut_8, 
        'xǁTTLCacheǁpopitem__mutmut_9': xǁTTLCacheǁpopitem__mutmut_9, 
        'xǁTTLCacheǁpopitem__mutmut_10': xǁTTLCacheǁpopitem__mutmut_10
    }
    xǁTTLCacheǁpopitem__mutmut_orig.__name__ = 'xǁTTLCacheǁpopitem'

    def clear(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁclear__mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁclear__mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁclear__mutmut_orig(self):
        _TimedCache.clear(self)
        root = self.__root
        root.prev = root.next = root
        self.__links.clear()

    def xǁTTLCacheǁclear__mutmut_1(self):
        _TimedCache.clear(None)
        root = self.__root
        root.prev = root.next = root
        self.__links.clear()

    def xǁTTLCacheǁclear__mutmut_2(self):
        _TimedCache.clear(self)
        root = None
        root.prev = root.next = root
        self.__links.clear()

    def xǁTTLCacheǁclear__mutmut_3(self):
        _TimedCache.clear(self)
        root = self.__root
        root.prev = root.next = None
        self.__links.clear()
    
    xǁTTLCacheǁclear__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁclear__mutmut_1': xǁTTLCacheǁclear__mutmut_1, 
        'xǁTTLCacheǁclear__mutmut_2': xǁTTLCacheǁclear__mutmut_2, 
        'xǁTTLCacheǁclear__mutmut_3': xǁTTLCacheǁclear__mutmut_3
    }
    xǁTTLCacheǁclear__mutmut_orig.__name__ = 'xǁTTLCacheǁclear'

    def __getlink(self, key):
        args = [key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTTLCacheǁ__getlink__mutmut_orig'), object.__getattribute__(self, 'xǁTTLCacheǁ__getlink__mutmut_mutants'), args, kwargs, self)

    def xǁTTLCacheǁ__getlink__mutmut_orig(self, key):
        value = self.__links[key]
        self.__links.move_to_end(key)
        return value

    def xǁTTLCacheǁ__getlink__mutmut_1(self, key):
        value = None
        self.__links.move_to_end(key)
        return value

    def xǁTTLCacheǁ__getlink__mutmut_2(self, key):
        value = self.__links[key]
        self.__links.move_to_end(None)
        return value
    
    xǁTTLCacheǁ__getlink__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTTLCacheǁ__getlink__mutmut_1': xǁTTLCacheǁ__getlink__mutmut_1, 
        'xǁTTLCacheǁ__getlink__mutmut_2': xǁTTLCacheǁ__getlink__mutmut_2
    }
    xǁTTLCacheǁ__getlink__mutmut_orig.__name__ = 'xǁTTLCacheǁ__getlink'


class TLRUCache(_TimedCache):
    """Time aware Least Recently Used (TLRU) cache implementation."""

    __HEAP_CLEANUP_FACTOR = 2  # clean up the heap if size > N * len(items)

    @functools.total_ordering
    class _Item:
        __slots__ = ("key", "expires", "removed")

        def __init__(self, key=None, expires=None):
            self.key = key
            self.expires = expires
            self.removed = False

        def __lt__(self, other):
            return self.expires < other.expires

    def __init__(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        args = [maxsize, ttu, timer, getsizeof]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTLRUCacheǁ__init____mutmut_orig'), object.__getattribute__(self, 'xǁTLRUCacheǁ__init____mutmut_mutants'), args, kwargs, self)

    def xǁTLRUCacheǁ__init____mutmut_orig(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, getsizeof)
        self.__items = collections.OrderedDict()
        self.__order = []
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_1(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(None, maxsize, timer, getsizeof)
        self.__items = collections.OrderedDict()
        self.__order = []
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_2(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, None, timer, getsizeof)
        self.__items = collections.OrderedDict()
        self.__order = []
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_3(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, None, getsizeof)
        self.__items = collections.OrderedDict()
        self.__order = []
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_4(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, None)
        self.__items = collections.OrderedDict()
        self.__order = []
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_5(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(maxsize, timer, getsizeof)
        self.__items = collections.OrderedDict()
        self.__order = []
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_6(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, timer, getsizeof)
        self.__items = collections.OrderedDict()
        self.__order = []
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_7(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, getsizeof)
        self.__items = collections.OrderedDict()
        self.__order = []
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_8(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, )
        self.__items = collections.OrderedDict()
        self.__order = []
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_9(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, getsizeof)
        self.__items = None
        self.__order = []
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_10(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, getsizeof)
        self.__items = collections.OrderedDict()
        self.__order = None
        self.__ttu = ttu

    def xǁTLRUCacheǁ__init____mutmut_11(self, maxsize, ttu, timer=time.monotonic, getsizeof=None):
        _TimedCache.__init__(self, maxsize, timer, getsizeof)
        self.__items = collections.OrderedDict()
        self.__order = []
        self.__ttu = None
    
    xǁTLRUCacheǁ__init____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTLRUCacheǁ__init____mutmut_1': xǁTLRUCacheǁ__init____mutmut_1, 
        'xǁTLRUCacheǁ__init____mutmut_2': xǁTLRUCacheǁ__init____mutmut_2, 
        'xǁTLRUCacheǁ__init____mutmut_3': xǁTLRUCacheǁ__init____mutmut_3, 
        'xǁTLRUCacheǁ__init____mutmut_4': xǁTLRUCacheǁ__init____mutmut_4, 
        'xǁTLRUCacheǁ__init____mutmut_5': xǁTLRUCacheǁ__init____mutmut_5, 
        'xǁTLRUCacheǁ__init____mutmut_6': xǁTLRUCacheǁ__init____mutmut_6, 
        'xǁTLRUCacheǁ__init____mutmut_7': xǁTLRUCacheǁ__init____mutmut_7, 
        'xǁTLRUCacheǁ__init____mutmut_8': xǁTLRUCacheǁ__init____mutmut_8, 
        'xǁTLRUCacheǁ__init____mutmut_9': xǁTLRUCacheǁ__init____mutmut_9, 
        'xǁTLRUCacheǁ__init____mutmut_10': xǁTLRUCacheǁ__init____mutmut_10, 
        'xǁTLRUCacheǁ__init____mutmut_11': xǁTLRUCacheǁ__init____mutmut_11
    }
    xǁTLRUCacheǁ__init____mutmut_orig.__name__ = 'xǁTLRUCacheǁ__init__'

    def __contains__(self, key):
        args = [key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTLRUCacheǁ__contains____mutmut_orig'), object.__getattribute__(self, 'xǁTLRUCacheǁ__contains____mutmut_mutants'), args, kwargs, self)

    def xǁTLRUCacheǁ__contains____mutmut_orig(self, key):
        try:
            item = self.__items[key]  # no reordering
        except KeyError:
            return False
        else:
            return self.timer() < item.expires

    def xǁTLRUCacheǁ__contains____mutmut_1(self, key):
        try:
            item = None  # no reordering
        except KeyError:
            return False
        else:
            return self.timer() < item.expires

    def xǁTLRUCacheǁ__contains____mutmut_2(self, key):
        try:
            item = self.__items[key]  # no reordering
        except KeyError:
            return True
        else:
            return self.timer() < item.expires

    def xǁTLRUCacheǁ__contains____mutmut_3(self, key):
        try:
            item = self.__items[key]  # no reordering
        except KeyError:
            return False
        else:
            return self.timer() <= item.expires
    
    xǁTLRUCacheǁ__contains____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTLRUCacheǁ__contains____mutmut_1': xǁTLRUCacheǁ__contains____mutmut_1, 
        'xǁTLRUCacheǁ__contains____mutmut_2': xǁTLRUCacheǁ__contains____mutmut_2, 
        'xǁTLRUCacheǁ__contains____mutmut_3': xǁTLRUCacheǁ__contains____mutmut_3
    }
    xǁTLRUCacheǁ__contains____mutmut_orig.__name__ = 'xǁTLRUCacheǁ__contains__'

    def __getitem__(self, key, cache_getitem=Cache.__getitem__):
        args = [key, cache_getitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTLRUCacheǁ__getitem____mutmut_orig'), object.__getattribute__(self, 'xǁTLRUCacheǁ__getitem____mutmut_mutants'), args, kwargs, self)

    def xǁTLRUCacheǁ__getitem____mutmut_orig(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTLRUCacheǁ__getitem____mutmut_1(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = None
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTLRUCacheǁ__getitem____mutmut_2(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(None)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTLRUCacheǁ__getitem____mutmut_3(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = None
        else:
            expired = not (self.timer() < item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTLRUCacheǁ__getitem____mutmut_4(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = True
        else:
            expired = not (self.timer() < item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTLRUCacheǁ__getitem____mutmut_5(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = False
        else:
            expired = None
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTLRUCacheǁ__getitem____mutmut_6(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = False
        else:
            expired = (self.timer() < item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTLRUCacheǁ__getitem____mutmut_7(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() <= item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, key)

    def xǁTLRUCacheǁ__getitem____mutmut_8(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < item.expires)
        if expired:
            return self.__missing__(None)
        else:
            return cache_getitem(self, key)

    def xǁTLRUCacheǁ__getitem____mutmut_9(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(None, key)

    def xǁTLRUCacheǁ__getitem____mutmut_10(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, None)

    def xǁTLRUCacheǁ__getitem____mutmut_11(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(key)

    def xǁTLRUCacheǁ__getitem____mutmut_12(self, key, cache_getitem=Cache.__getitem__):
        try:
            item = self.__getitem(key)
        except KeyError:
            expired = False
        else:
            expired = not (self.timer() < item.expires)
        if expired:
            return self.__missing__(key)
        else:
            return cache_getitem(self, )
    
    xǁTLRUCacheǁ__getitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTLRUCacheǁ__getitem____mutmut_1': xǁTLRUCacheǁ__getitem____mutmut_1, 
        'xǁTLRUCacheǁ__getitem____mutmut_2': xǁTLRUCacheǁ__getitem____mutmut_2, 
        'xǁTLRUCacheǁ__getitem____mutmut_3': xǁTLRUCacheǁ__getitem____mutmut_3, 
        'xǁTLRUCacheǁ__getitem____mutmut_4': xǁTLRUCacheǁ__getitem____mutmut_4, 
        'xǁTLRUCacheǁ__getitem____mutmut_5': xǁTLRUCacheǁ__getitem____mutmut_5, 
        'xǁTLRUCacheǁ__getitem____mutmut_6': xǁTLRUCacheǁ__getitem____mutmut_6, 
        'xǁTLRUCacheǁ__getitem____mutmut_7': xǁTLRUCacheǁ__getitem____mutmut_7, 
        'xǁTLRUCacheǁ__getitem____mutmut_8': xǁTLRUCacheǁ__getitem____mutmut_8, 
        'xǁTLRUCacheǁ__getitem____mutmut_9': xǁTLRUCacheǁ__getitem____mutmut_9, 
        'xǁTLRUCacheǁ__getitem____mutmut_10': xǁTLRUCacheǁ__getitem____mutmut_10, 
        'xǁTLRUCacheǁ__getitem____mutmut_11': xǁTLRUCacheǁ__getitem____mutmut_11, 
        'xǁTLRUCacheǁ__getitem____mutmut_12': xǁTLRUCacheǁ__getitem____mutmut_12
    }
    xǁTLRUCacheǁ__getitem____mutmut_orig.__name__ = 'xǁTLRUCacheǁ__getitem__'

    def __setitem__(self, key, value, cache_setitem=Cache.__setitem__):
        args = [key, value, cache_setitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTLRUCacheǁ__setitem____mutmut_orig'), object.__getattribute__(self, 'xǁTLRUCacheǁ__setitem____mutmut_mutants'), args, kwargs, self)

    def xǁTLRUCacheǁ__setitem____mutmut_orig(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_1(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = None
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_2(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(None, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_3(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, None, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_4(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, None)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_5(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_6(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_7(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, )
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_8(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_9(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time <= expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_10(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(None)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_11(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(None, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_12(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, None, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_13(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, None)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_14(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_15(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_16(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, )
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_17(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = None
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_18(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(None).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_19(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = False
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_20(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = None
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_21(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(None, expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_22(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, None)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_23(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(expires)
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_24(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, )
        heapq.heappush(self.__order, item)

    def xǁTLRUCacheǁ__setitem____mutmut_25(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(None, item)

    def xǁTLRUCacheǁ__setitem____mutmut_26(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, None)

    def xǁTLRUCacheǁ__setitem____mutmut_27(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(item)

    def xǁTLRUCacheǁ__setitem____mutmut_28(self, key, value, cache_setitem=Cache.__setitem__):
        with self.timer as time:
            expires = self.__ttu(key, value, time)
            if not (time < expires):
                return  # skip expired items
            self.expire(time)
            cache_setitem(self, key, value)
        # removing an existing item would break the heap structure, so
        # only mark it as removed for now
        try:
            self.__getitem(key).removed = True
        except KeyError:
            pass
        self.__items[key] = item = TLRUCache._Item(key, expires)
        heapq.heappush(self.__order, )
    
    xǁTLRUCacheǁ__setitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTLRUCacheǁ__setitem____mutmut_1': xǁTLRUCacheǁ__setitem____mutmut_1, 
        'xǁTLRUCacheǁ__setitem____mutmut_2': xǁTLRUCacheǁ__setitem____mutmut_2, 
        'xǁTLRUCacheǁ__setitem____mutmut_3': xǁTLRUCacheǁ__setitem____mutmut_3, 
        'xǁTLRUCacheǁ__setitem____mutmut_4': xǁTLRUCacheǁ__setitem____mutmut_4, 
        'xǁTLRUCacheǁ__setitem____mutmut_5': xǁTLRUCacheǁ__setitem____mutmut_5, 
        'xǁTLRUCacheǁ__setitem____mutmut_6': xǁTLRUCacheǁ__setitem____mutmut_6, 
        'xǁTLRUCacheǁ__setitem____mutmut_7': xǁTLRUCacheǁ__setitem____mutmut_7, 
        'xǁTLRUCacheǁ__setitem____mutmut_8': xǁTLRUCacheǁ__setitem____mutmut_8, 
        'xǁTLRUCacheǁ__setitem____mutmut_9': xǁTLRUCacheǁ__setitem____mutmut_9, 
        'xǁTLRUCacheǁ__setitem____mutmut_10': xǁTLRUCacheǁ__setitem____mutmut_10, 
        'xǁTLRUCacheǁ__setitem____mutmut_11': xǁTLRUCacheǁ__setitem____mutmut_11, 
        'xǁTLRUCacheǁ__setitem____mutmut_12': xǁTLRUCacheǁ__setitem____mutmut_12, 
        'xǁTLRUCacheǁ__setitem____mutmut_13': xǁTLRUCacheǁ__setitem____mutmut_13, 
        'xǁTLRUCacheǁ__setitem____mutmut_14': xǁTLRUCacheǁ__setitem____mutmut_14, 
        'xǁTLRUCacheǁ__setitem____mutmut_15': xǁTLRUCacheǁ__setitem____mutmut_15, 
        'xǁTLRUCacheǁ__setitem____mutmut_16': xǁTLRUCacheǁ__setitem____mutmut_16, 
        'xǁTLRUCacheǁ__setitem____mutmut_17': xǁTLRUCacheǁ__setitem____mutmut_17, 
        'xǁTLRUCacheǁ__setitem____mutmut_18': xǁTLRUCacheǁ__setitem____mutmut_18, 
        'xǁTLRUCacheǁ__setitem____mutmut_19': xǁTLRUCacheǁ__setitem____mutmut_19, 
        'xǁTLRUCacheǁ__setitem____mutmut_20': xǁTLRUCacheǁ__setitem____mutmut_20, 
        'xǁTLRUCacheǁ__setitem____mutmut_21': xǁTLRUCacheǁ__setitem____mutmut_21, 
        'xǁTLRUCacheǁ__setitem____mutmut_22': xǁTLRUCacheǁ__setitem____mutmut_22, 
        'xǁTLRUCacheǁ__setitem____mutmut_23': xǁTLRUCacheǁ__setitem____mutmut_23, 
        'xǁTLRUCacheǁ__setitem____mutmut_24': xǁTLRUCacheǁ__setitem____mutmut_24, 
        'xǁTLRUCacheǁ__setitem____mutmut_25': xǁTLRUCacheǁ__setitem____mutmut_25, 
        'xǁTLRUCacheǁ__setitem____mutmut_26': xǁTLRUCacheǁ__setitem____mutmut_26, 
        'xǁTLRUCacheǁ__setitem____mutmut_27': xǁTLRUCacheǁ__setitem____mutmut_27, 
        'xǁTLRUCacheǁ__setitem____mutmut_28': xǁTLRUCacheǁ__setitem____mutmut_28
    }
    xǁTLRUCacheǁ__setitem____mutmut_orig.__name__ = 'xǁTLRUCacheǁ__setitem__'

    def __delitem__(self, key, cache_delitem=Cache.__delitem__):
        args = [key, cache_delitem]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTLRUCacheǁ__delitem____mutmut_orig'), object.__getattribute__(self, 'xǁTLRUCacheǁ__delitem____mutmut_mutants'), args, kwargs, self)

    def xǁTLRUCacheǁ__delitem____mutmut_orig(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(self, key)
        item = self.__items.pop(key)
        item.removed = True
        if not (time < item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_1(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(None, key)
        item = self.__items.pop(key)
        item.removed = True
        if not (time < item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_2(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(self, None)
        item = self.__items.pop(key)
        item.removed = True
        if not (time < item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_3(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(key)
        item = self.__items.pop(key)
        item.removed = True
        if not (time < item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_4(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(self, )
        item = self.__items.pop(key)
        item.removed = True
        if not (time < item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_5(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(self, key)
        item = None
        item.removed = True
        if not (time < item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_6(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(self, key)
        item = self.__items.pop(None)
        item.removed = True
        if not (time < item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_7(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(self, key)
        item = self.__items.pop(key)
        item.removed = None
        if not (time < item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_8(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(self, key)
        item = self.__items.pop(key)
        item.removed = False
        if not (time < item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_9(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(self, key)
        item = self.__items.pop(key)
        item.removed = True
        if (time < item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_10(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(self, key)
        item = self.__items.pop(key)
        item.removed = True
        if not (time <= item.expires):
            raise KeyError(key)

    def xǁTLRUCacheǁ__delitem____mutmut_11(self, key, cache_delitem=Cache.__delitem__):
        with self.timer as time:
            # no self.expire() for performance reasons, e.g. self.clear() [#67]
            cache_delitem(self, key)
        item = self.__items.pop(key)
        item.removed = True
        if not (time < item.expires):
            raise KeyError(None)
    
    xǁTLRUCacheǁ__delitem____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTLRUCacheǁ__delitem____mutmut_1': xǁTLRUCacheǁ__delitem____mutmut_1, 
        'xǁTLRUCacheǁ__delitem____mutmut_2': xǁTLRUCacheǁ__delitem____mutmut_2, 
        'xǁTLRUCacheǁ__delitem____mutmut_3': xǁTLRUCacheǁ__delitem____mutmut_3, 
        'xǁTLRUCacheǁ__delitem____mutmut_4': xǁTLRUCacheǁ__delitem____mutmut_4, 
        'xǁTLRUCacheǁ__delitem____mutmut_5': xǁTLRUCacheǁ__delitem____mutmut_5, 
        'xǁTLRUCacheǁ__delitem____mutmut_6': xǁTLRUCacheǁ__delitem____mutmut_6, 
        'xǁTLRUCacheǁ__delitem____mutmut_7': xǁTLRUCacheǁ__delitem____mutmut_7, 
        'xǁTLRUCacheǁ__delitem____mutmut_8': xǁTLRUCacheǁ__delitem____mutmut_8, 
        'xǁTLRUCacheǁ__delitem____mutmut_9': xǁTLRUCacheǁ__delitem____mutmut_9, 
        'xǁTLRUCacheǁ__delitem____mutmut_10': xǁTLRUCacheǁ__delitem____mutmut_10, 
        'xǁTLRUCacheǁ__delitem____mutmut_11': xǁTLRUCacheǁ__delitem____mutmut_11
    }
    xǁTLRUCacheǁ__delitem____mutmut_orig.__name__ = 'xǁTLRUCacheǁ__delitem__'

    def __iter__(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTLRUCacheǁ__iter____mutmut_orig'), object.__getattribute__(self, 'xǁTLRUCacheǁ__iter____mutmut_mutants'), args, kwargs, self)

    def xǁTLRUCacheǁ__iter____mutmut_orig(self):
        for curr in self.__order:
            # "freeze" time for iterator access
            with self.timer as time:
                if time < curr.expires and not curr.removed:
                    yield curr.key

    def xǁTLRUCacheǁ__iter____mutmut_1(self):
        for curr in self.__order:
            # "freeze" time for iterator access
            with self.timer as time:
                if time < curr.expires or not curr.removed:
                    yield curr.key

    def xǁTLRUCacheǁ__iter____mutmut_2(self):
        for curr in self.__order:
            # "freeze" time for iterator access
            with self.timer as time:
                if time <= curr.expires and not curr.removed:
                    yield curr.key

    def xǁTLRUCacheǁ__iter____mutmut_3(self):
        for curr in self.__order:
            # "freeze" time for iterator access
            with self.timer as time:
                if time < curr.expires and curr.removed:
                    yield curr.key
    
    xǁTLRUCacheǁ__iter____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTLRUCacheǁ__iter____mutmut_1': xǁTLRUCacheǁ__iter____mutmut_1, 
        'xǁTLRUCacheǁ__iter____mutmut_2': xǁTLRUCacheǁ__iter____mutmut_2, 
        'xǁTLRUCacheǁ__iter____mutmut_3': xǁTLRUCacheǁ__iter____mutmut_3
    }
    xǁTLRUCacheǁ__iter____mutmut_orig.__name__ = 'xǁTLRUCacheǁ__iter__'

    @property
    def ttu(self):
        """The local time-to-use function used by the cache."""
        return self.__ttu

    def expire(self, time=None):
        args = [time]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTLRUCacheǁexpire__mutmut_orig'), object.__getattribute__(self, 'xǁTLRUCacheǁexpire__mutmut_mutants'), args, kwargs, self)

    def xǁTLRUCacheǁexpire__mutmut_orig(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_1(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is not None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_2(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = None
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_3(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = None
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_4(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = None
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_5(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) >= len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_6(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) / self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_7(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = None
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_8(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_9(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(None)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_10(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = None
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_11(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = None
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_12(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = None
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_13(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order or (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_14(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed and not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_15(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[1].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_16(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_17(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time <= order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_18(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[1].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_19(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = None
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_20(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(None)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_21(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_22(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append(None)
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_23(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(None, item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_24(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, None)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_25(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(item.key)))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_26(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, )))
                cache_delitem(self, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_27(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(None, item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_28(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, None)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_29(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(item.key)
                del items[item.key]
        return expired

    def xǁTLRUCacheǁexpire__mutmut_30(self, time=None):
        """Remove expired items from the cache and return an iterable of the
        expired `(key, value)` pairs.

        """
        if time is None:
            time = self.timer()
        items = self.__items
        order = self.__order
        # clean up the heap if too many items are marked as removed
        if len(order) > len(items) * self.__HEAP_CLEANUP_FACTOR:
            self.__order = order = [item for item in order if not item.removed]
            heapq.heapify(order)
        expired = []
        cache_delitem = Cache.__delitem__
        cache_getitem = Cache.__getitem__
        while order and (order[0].removed or not (time < order[0].expires)):
            item = heapq.heappop(order)
            if not item.removed:
                expired.append((item.key, cache_getitem(self, item.key)))
                cache_delitem(self, )
                del items[item.key]
        return expired
    
    xǁTLRUCacheǁexpire__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTLRUCacheǁexpire__mutmut_1': xǁTLRUCacheǁexpire__mutmut_1, 
        'xǁTLRUCacheǁexpire__mutmut_2': xǁTLRUCacheǁexpire__mutmut_2, 
        'xǁTLRUCacheǁexpire__mutmut_3': xǁTLRUCacheǁexpire__mutmut_3, 
        'xǁTLRUCacheǁexpire__mutmut_4': xǁTLRUCacheǁexpire__mutmut_4, 
        'xǁTLRUCacheǁexpire__mutmut_5': xǁTLRUCacheǁexpire__mutmut_5, 
        'xǁTLRUCacheǁexpire__mutmut_6': xǁTLRUCacheǁexpire__mutmut_6, 
        'xǁTLRUCacheǁexpire__mutmut_7': xǁTLRUCacheǁexpire__mutmut_7, 
        'xǁTLRUCacheǁexpire__mutmut_8': xǁTLRUCacheǁexpire__mutmut_8, 
        'xǁTLRUCacheǁexpire__mutmut_9': xǁTLRUCacheǁexpire__mutmut_9, 
        'xǁTLRUCacheǁexpire__mutmut_10': xǁTLRUCacheǁexpire__mutmut_10, 
        'xǁTLRUCacheǁexpire__mutmut_11': xǁTLRUCacheǁexpire__mutmut_11, 
        'xǁTLRUCacheǁexpire__mutmut_12': xǁTLRUCacheǁexpire__mutmut_12, 
        'xǁTLRUCacheǁexpire__mutmut_13': xǁTLRUCacheǁexpire__mutmut_13, 
        'xǁTLRUCacheǁexpire__mutmut_14': xǁTLRUCacheǁexpire__mutmut_14, 
        'xǁTLRUCacheǁexpire__mutmut_15': xǁTLRUCacheǁexpire__mutmut_15, 
        'xǁTLRUCacheǁexpire__mutmut_16': xǁTLRUCacheǁexpire__mutmut_16, 
        'xǁTLRUCacheǁexpire__mutmut_17': xǁTLRUCacheǁexpire__mutmut_17, 
        'xǁTLRUCacheǁexpire__mutmut_18': xǁTLRUCacheǁexpire__mutmut_18, 
        'xǁTLRUCacheǁexpire__mutmut_19': xǁTLRUCacheǁexpire__mutmut_19, 
        'xǁTLRUCacheǁexpire__mutmut_20': xǁTLRUCacheǁexpire__mutmut_20, 
        'xǁTLRUCacheǁexpire__mutmut_21': xǁTLRUCacheǁexpire__mutmut_21, 
        'xǁTLRUCacheǁexpire__mutmut_22': xǁTLRUCacheǁexpire__mutmut_22, 
        'xǁTLRUCacheǁexpire__mutmut_23': xǁTLRUCacheǁexpire__mutmut_23, 
        'xǁTLRUCacheǁexpire__mutmut_24': xǁTLRUCacheǁexpire__mutmut_24, 
        'xǁTLRUCacheǁexpire__mutmut_25': xǁTLRUCacheǁexpire__mutmut_25, 
        'xǁTLRUCacheǁexpire__mutmut_26': xǁTLRUCacheǁexpire__mutmut_26, 
        'xǁTLRUCacheǁexpire__mutmut_27': xǁTLRUCacheǁexpire__mutmut_27, 
        'xǁTLRUCacheǁexpire__mutmut_28': xǁTLRUCacheǁexpire__mutmut_28, 
        'xǁTLRUCacheǁexpire__mutmut_29': xǁTLRUCacheǁexpire__mutmut_29, 
        'xǁTLRUCacheǁexpire__mutmut_30': xǁTLRUCacheǁexpire__mutmut_30
    }
    xǁTLRUCacheǁexpire__mutmut_orig.__name__ = 'xǁTLRUCacheǁexpire'

    def popitem(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTLRUCacheǁpopitem__mutmut_orig'), object.__getattribute__(self, 'xǁTLRUCacheǁpopitem__mutmut_mutants'), args, kwargs, self)

    def xǁTLRUCacheǁpopitem__mutmut_orig(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__items))
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTLRUCacheǁpopitem__mutmut_1(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(None)
            try:
                key = next(iter(self.__items))
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTLRUCacheǁpopitem__mutmut_2(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = None
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTLRUCacheǁpopitem__mutmut_3(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(None)
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTLRUCacheǁpopitem__mutmut_4(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(None))
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTLRUCacheǁpopitem__mutmut_5(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__items))
            except StopIteration:
                raise KeyError(None) from None
            else:
                return (key, self.pop(key))

    def xǁTLRUCacheǁpopitem__mutmut_6(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__items))
            except StopIteration:
                raise KeyError("%s is empty" / type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTLRUCacheǁpopitem__mutmut_7(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__items))
            except StopIteration:
                raise KeyError("XX%s is emptyXX" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTLRUCacheǁpopitem__mutmut_8(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__items))
            except StopIteration:
                raise KeyError("%S IS EMPTY" % type(self).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTLRUCacheǁpopitem__mutmut_9(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__items))
            except StopIteration:
                raise KeyError("%s is empty" % type(None).__name__) from None
            else:
                return (key, self.pop(key))

    def xǁTLRUCacheǁpopitem__mutmut_10(self):
        """Remove and return the `(key, value)` pair least recently used that
        has not already expired.

        """
        with self.timer as time:
            self.expire(time)
            try:
                key = next(iter(self.__items))
            except StopIteration:
                raise KeyError("%s is empty" % type(self).__name__) from None
            else:
                return (key, self.pop(None))
    
    xǁTLRUCacheǁpopitem__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTLRUCacheǁpopitem__mutmut_1': xǁTLRUCacheǁpopitem__mutmut_1, 
        'xǁTLRUCacheǁpopitem__mutmut_2': xǁTLRUCacheǁpopitem__mutmut_2, 
        'xǁTLRUCacheǁpopitem__mutmut_3': xǁTLRUCacheǁpopitem__mutmut_3, 
        'xǁTLRUCacheǁpopitem__mutmut_4': xǁTLRUCacheǁpopitem__mutmut_4, 
        'xǁTLRUCacheǁpopitem__mutmut_5': xǁTLRUCacheǁpopitem__mutmut_5, 
        'xǁTLRUCacheǁpopitem__mutmut_6': xǁTLRUCacheǁpopitem__mutmut_6, 
        'xǁTLRUCacheǁpopitem__mutmut_7': xǁTLRUCacheǁpopitem__mutmut_7, 
        'xǁTLRUCacheǁpopitem__mutmut_8': xǁTLRUCacheǁpopitem__mutmut_8, 
        'xǁTLRUCacheǁpopitem__mutmut_9': xǁTLRUCacheǁpopitem__mutmut_9, 
        'xǁTLRUCacheǁpopitem__mutmut_10': xǁTLRUCacheǁpopitem__mutmut_10
    }
    xǁTLRUCacheǁpopitem__mutmut_orig.__name__ = 'xǁTLRUCacheǁpopitem'

    def clear(self):
        args = []# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTLRUCacheǁclear__mutmut_orig'), object.__getattribute__(self, 'xǁTLRUCacheǁclear__mutmut_mutants'), args, kwargs, self)

    def xǁTLRUCacheǁclear__mutmut_orig(self):
        _TimedCache.clear(self)
        self.__items.clear()
        del self.__order[:]

    def xǁTLRUCacheǁclear__mutmut_1(self):
        _TimedCache.clear(None)
        self.__items.clear()
        del self.__order[:]
    
    xǁTLRUCacheǁclear__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTLRUCacheǁclear__mutmut_1': xǁTLRUCacheǁclear__mutmut_1
    }
    xǁTLRUCacheǁclear__mutmut_orig.__name__ = 'xǁTLRUCacheǁclear'

    def __getitem(self, key):
        args = [key]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁTLRUCacheǁ__getitem__mutmut_orig'), object.__getattribute__(self, 'xǁTLRUCacheǁ__getitem__mutmut_mutants'), args, kwargs, self)

    def xǁTLRUCacheǁ__getitem__mutmut_orig(self, key):
        value = self.__items[key]
        self.__items.move_to_end(key)
        return value

    def xǁTLRUCacheǁ__getitem__mutmut_1(self, key):
        value = None
        self.__items.move_to_end(key)
        return value

    def xǁTLRUCacheǁ__getitem__mutmut_2(self, key):
        value = self.__items[key]
        self.__items.move_to_end(None)
        return value
    
    xǁTLRUCacheǁ__getitem__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁTLRUCacheǁ__getitem__mutmut_1': xǁTLRUCacheǁ__getitem__mutmut_1, 
        'xǁTLRUCacheǁ__getitem__mutmut_2': xǁTLRUCacheǁ__getitem__mutmut_2
    }
    xǁTLRUCacheǁ__getitem__mutmut_orig.__name__ = 'xǁTLRUCacheǁ__getitem'


# note that the runtime __name__ is "CacheInfo", as in stdlib:
# https://github.com/python/cpython/blob/3.14/Lib/functools.py#L520
_CacheInfo = collections.namedtuple(
    "CacheInfo", ["hits", "misses", "maxsize", "currsize"]
)


def cached(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    args = [cache, key, lock, condition, info]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_cached__mutmut_orig, x_cached__mutmut_mutants, args, kwargs, None)


def x_cached__mutmut_orig(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_1(cache, key=keys.hashkey, lock=None, condition=None, info=True):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_2(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(None, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_3(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, None, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_4(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_5(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, None)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_6(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_7(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_8(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_9(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, )

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_10(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(None, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_11(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, None, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_12(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, None)

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_13(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_14(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_15(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_16(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, )

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_17(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(None, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_18(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, None, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_19(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_20(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, None)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_21(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_22(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_23(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_24(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, )

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_25(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 1, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_26(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 1)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_27(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(None, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_28(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, None, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_29(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, None, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_30(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, None, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_31(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, None, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_32(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=None)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_33(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_34(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_35(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_36(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_37(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_38(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, )
        else:
            return _wrapper(func, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_39(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(None, cache, key, lock, condition)

    return decorator


def x_cached__mutmut_40(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, None, key, lock, condition)

    return decorator


def x_cached__mutmut_41(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, None, lock, condition)

    return decorator


def x_cached__mutmut_42(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, None, condition)

    return decorator


def x_cached__mutmut_43(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, None)

    return decorator


def x_cached__mutmut_44(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(cache, key, lock, condition)

    return decorator


def x_cached__mutmut_45(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, key, lock, condition)

    return decorator


def x_cached__mutmut_46(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, lock, condition)

    return decorator


def x_cached__mutmut_47(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, condition)

    return decorator


def x_cached__mutmut_48(cache, key=keys.hashkey, lock=None, condition=None, info=False):
    """Decorator to wrap a function with a memoizing callable that saves
    results in a cache.

    """
    from ._cached import _wrapper

    def decorator(func):
        if info:
            if isinstance(cache, Cache):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)

            elif isinstance(cache, collections.abc.Mapping):

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, None, len(cache))

            else:

                def make_info(hits, misses):
                    return _CacheInfo(hits, misses, 0, 0)

            return _wrapper(func, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(func, cache, key, lock, )

    return decorator

x_cached__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_cached__mutmut_1': x_cached__mutmut_1, 
    'x_cached__mutmut_2': x_cached__mutmut_2, 
    'x_cached__mutmut_3': x_cached__mutmut_3, 
    'x_cached__mutmut_4': x_cached__mutmut_4, 
    'x_cached__mutmut_5': x_cached__mutmut_5, 
    'x_cached__mutmut_6': x_cached__mutmut_6, 
    'x_cached__mutmut_7': x_cached__mutmut_7, 
    'x_cached__mutmut_8': x_cached__mutmut_8, 
    'x_cached__mutmut_9': x_cached__mutmut_9, 
    'x_cached__mutmut_10': x_cached__mutmut_10, 
    'x_cached__mutmut_11': x_cached__mutmut_11, 
    'x_cached__mutmut_12': x_cached__mutmut_12, 
    'x_cached__mutmut_13': x_cached__mutmut_13, 
    'x_cached__mutmut_14': x_cached__mutmut_14, 
    'x_cached__mutmut_15': x_cached__mutmut_15, 
    'x_cached__mutmut_16': x_cached__mutmut_16, 
    'x_cached__mutmut_17': x_cached__mutmut_17, 
    'x_cached__mutmut_18': x_cached__mutmut_18, 
    'x_cached__mutmut_19': x_cached__mutmut_19, 
    'x_cached__mutmut_20': x_cached__mutmut_20, 
    'x_cached__mutmut_21': x_cached__mutmut_21, 
    'x_cached__mutmut_22': x_cached__mutmut_22, 
    'x_cached__mutmut_23': x_cached__mutmut_23, 
    'x_cached__mutmut_24': x_cached__mutmut_24, 
    'x_cached__mutmut_25': x_cached__mutmut_25, 
    'x_cached__mutmut_26': x_cached__mutmut_26, 
    'x_cached__mutmut_27': x_cached__mutmut_27, 
    'x_cached__mutmut_28': x_cached__mutmut_28, 
    'x_cached__mutmut_29': x_cached__mutmut_29, 
    'x_cached__mutmut_30': x_cached__mutmut_30, 
    'x_cached__mutmut_31': x_cached__mutmut_31, 
    'x_cached__mutmut_32': x_cached__mutmut_32, 
    'x_cached__mutmut_33': x_cached__mutmut_33, 
    'x_cached__mutmut_34': x_cached__mutmut_34, 
    'x_cached__mutmut_35': x_cached__mutmut_35, 
    'x_cached__mutmut_36': x_cached__mutmut_36, 
    'x_cached__mutmut_37': x_cached__mutmut_37, 
    'x_cached__mutmut_38': x_cached__mutmut_38, 
    'x_cached__mutmut_39': x_cached__mutmut_39, 
    'x_cached__mutmut_40': x_cached__mutmut_40, 
    'x_cached__mutmut_41': x_cached__mutmut_41, 
    'x_cached__mutmut_42': x_cached__mutmut_42, 
    'x_cached__mutmut_43': x_cached__mutmut_43, 
    'x_cached__mutmut_44': x_cached__mutmut_44, 
    'x_cached__mutmut_45': x_cached__mutmut_45, 
    'x_cached__mutmut_46': x_cached__mutmut_46, 
    'x_cached__mutmut_47': x_cached__mutmut_47, 
    'x_cached__mutmut_48': x_cached__mutmut_48
}
x_cached__mutmut_orig.__name__ = 'x_cached'


def cachedmethod(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    args = [cache, key, lock, condition, info]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_cachedmethod__mutmut_orig, x_cachedmethod__mutmut_mutants, args, kwargs, None)


def x_cachedmethod__mutmut_orig(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_1(cache, key=keys.methodkey, lock=None, condition=None, info=True):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_2(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(None, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_3(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, None, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_4(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, None, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_5(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, None)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_6(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_7(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_8(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_9(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, )
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_10(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(None, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_11(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, None, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_12(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, None)
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_13(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_14(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_15(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_16(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, )
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_17(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError(None)

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_18(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("XXcache(self) must return a mutable mappingXX")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_19(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("CACHE(SELF) MUST RETURN A MUTABLE MAPPING")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_20(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(None, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_21(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, None, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_22(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, None, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_23(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, None, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_24(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, None, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_25(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=None)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_26(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_27(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_28(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_29(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_30(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_31(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, )
        else:
            return _wrapper(method, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_32(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(None, cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_33(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, None, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_34(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, None, lock, condition)

    return decorator


def x_cachedmethod__mutmut_35(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, None, condition)

    return decorator


def x_cachedmethod__mutmut_36(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, None)

    return decorator


def x_cachedmethod__mutmut_37(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(cache, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_38(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, key, lock, condition)

    return decorator


def x_cachedmethod__mutmut_39(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, lock, condition)

    return decorator


def x_cachedmethod__mutmut_40(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, condition)

    return decorator


def x_cachedmethod__mutmut_41(cache, key=keys.methodkey, lock=None, condition=None, info=False):
    """Decorator to wrap a method with a memoizing callable that saves
    results in a cache.

    """
    from ._cachedmethod import _wrapper

    def decorator(method):
        if info:

            def make_info(cache, hits, misses):
                if isinstance(cache, Cache):
                    return _CacheInfo(hits, misses, cache.maxsize, cache.currsize)
                elif isinstance(cache, collections.abc.Mapping):
                    return _CacheInfo(hits, misses, None, len(cache))
                else:
                    raise TypeError("cache(self) must return a mutable mapping")

            return _wrapper(method, cache, key, lock, condition, info=make_info)
        else:
            return _wrapper(method, cache, key, lock, )

    return decorator

x_cachedmethod__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_cachedmethod__mutmut_1': x_cachedmethod__mutmut_1, 
    'x_cachedmethod__mutmut_2': x_cachedmethod__mutmut_2, 
    'x_cachedmethod__mutmut_3': x_cachedmethod__mutmut_3, 
    'x_cachedmethod__mutmut_4': x_cachedmethod__mutmut_4, 
    'x_cachedmethod__mutmut_5': x_cachedmethod__mutmut_5, 
    'x_cachedmethod__mutmut_6': x_cachedmethod__mutmut_6, 
    'x_cachedmethod__mutmut_7': x_cachedmethod__mutmut_7, 
    'x_cachedmethod__mutmut_8': x_cachedmethod__mutmut_8, 
    'x_cachedmethod__mutmut_9': x_cachedmethod__mutmut_9, 
    'x_cachedmethod__mutmut_10': x_cachedmethod__mutmut_10, 
    'x_cachedmethod__mutmut_11': x_cachedmethod__mutmut_11, 
    'x_cachedmethod__mutmut_12': x_cachedmethod__mutmut_12, 
    'x_cachedmethod__mutmut_13': x_cachedmethod__mutmut_13, 
    'x_cachedmethod__mutmut_14': x_cachedmethod__mutmut_14, 
    'x_cachedmethod__mutmut_15': x_cachedmethod__mutmut_15, 
    'x_cachedmethod__mutmut_16': x_cachedmethod__mutmut_16, 
    'x_cachedmethod__mutmut_17': x_cachedmethod__mutmut_17, 
    'x_cachedmethod__mutmut_18': x_cachedmethod__mutmut_18, 
    'x_cachedmethod__mutmut_19': x_cachedmethod__mutmut_19, 
    'x_cachedmethod__mutmut_20': x_cachedmethod__mutmut_20, 
    'x_cachedmethod__mutmut_21': x_cachedmethod__mutmut_21, 
    'x_cachedmethod__mutmut_22': x_cachedmethod__mutmut_22, 
    'x_cachedmethod__mutmut_23': x_cachedmethod__mutmut_23, 
    'x_cachedmethod__mutmut_24': x_cachedmethod__mutmut_24, 
    'x_cachedmethod__mutmut_25': x_cachedmethod__mutmut_25, 
    'x_cachedmethod__mutmut_26': x_cachedmethod__mutmut_26, 
    'x_cachedmethod__mutmut_27': x_cachedmethod__mutmut_27, 
    'x_cachedmethod__mutmut_28': x_cachedmethod__mutmut_28, 
    'x_cachedmethod__mutmut_29': x_cachedmethod__mutmut_29, 
    'x_cachedmethod__mutmut_30': x_cachedmethod__mutmut_30, 
    'x_cachedmethod__mutmut_31': x_cachedmethod__mutmut_31, 
    'x_cachedmethod__mutmut_32': x_cachedmethod__mutmut_32, 
    'x_cachedmethod__mutmut_33': x_cachedmethod__mutmut_33, 
    'x_cachedmethod__mutmut_34': x_cachedmethod__mutmut_34, 
    'x_cachedmethod__mutmut_35': x_cachedmethod__mutmut_35, 
    'x_cachedmethod__mutmut_36': x_cachedmethod__mutmut_36, 
    'x_cachedmethod__mutmut_37': x_cachedmethod__mutmut_37, 
    'x_cachedmethod__mutmut_38': x_cachedmethod__mutmut_38, 
    'x_cachedmethod__mutmut_39': x_cachedmethod__mutmut_39, 
    'x_cachedmethod__mutmut_40': x_cachedmethod__mutmut_40, 
    'x_cachedmethod__mutmut_41': x_cachedmethod__mutmut_41
}
x_cachedmethod__mutmut_orig.__name__ = 'x_cachedmethod'
