"""Key functions for memoizing decorators."""

__all__ = ("hashkey", "methodkey", "typedkey", "typedmethodkey")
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


class _HashedTuple(tuple):
    """A tuple that ensures that hash() will be called no more than once
    per element, since cache decorators will hash the key multiple
    times on a cache miss.  See also _HashedSeq in the standard
    library functools implementation.

    """

    __hashvalue = None  # default value, set in instance on first use

    def __hash__(self, hash=tuple.__hash__):
        args = [hash]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_HashedTupleǁ__hash____mutmut_orig'), object.__getattribute__(self, 'xǁ_HashedTupleǁ__hash____mutmut_mutants'), args, kwargs, self)

    def xǁ_HashedTupleǁ__hash____mutmut_orig(self, hash=tuple.__hash__):
        hashvalue = self.__hashvalue
        if hashvalue is None:
            self.__hashvalue = hashvalue = hash(self)
        return hashvalue

    def xǁ_HashedTupleǁ__hash____mutmut_1(self, hash=tuple.__hash__):
        hashvalue = None
        if hashvalue is None:
            self.__hashvalue = hashvalue = hash(self)
        return hashvalue

    def xǁ_HashedTupleǁ__hash____mutmut_2(self, hash=tuple.__hash__):
        hashvalue = self.__hashvalue
        if hashvalue is not None:
            self.__hashvalue = hashvalue = hash(self)
        return hashvalue

    def xǁ_HashedTupleǁ__hash____mutmut_3(self, hash=tuple.__hash__):
        hashvalue = self.__hashvalue
        if hashvalue is None:
            self.__hashvalue = hashvalue = None
        return hashvalue

    def xǁ_HashedTupleǁ__hash____mutmut_4(self, hash=tuple.__hash__):
        hashvalue = self.__hashvalue
        if hashvalue is None:
            self.__hashvalue = hashvalue = hash(None)
        return hashvalue
    
    xǁ_HashedTupleǁ__hash____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_HashedTupleǁ__hash____mutmut_1': xǁ_HashedTupleǁ__hash____mutmut_1, 
        'xǁ_HashedTupleǁ__hash____mutmut_2': xǁ_HashedTupleǁ__hash____mutmut_2, 
        'xǁ_HashedTupleǁ__hash____mutmut_3': xǁ_HashedTupleǁ__hash____mutmut_3, 
        'xǁ_HashedTupleǁ__hash____mutmut_4': xǁ_HashedTupleǁ__hash____mutmut_4
    }
    xǁ_HashedTupleǁ__hash____mutmut_orig.__name__ = 'xǁ_HashedTupleǁ__hash__'

    def __add__(self, other, add=tuple.__add__):
        args = [other, add]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_HashedTupleǁ__add____mutmut_orig'), object.__getattribute__(self, 'xǁ_HashedTupleǁ__add____mutmut_mutants'), args, kwargs, self)

    def xǁ_HashedTupleǁ__add____mutmut_orig(self, other, add=tuple.__add__):
        return _HashedTuple(add(self, other))

    def xǁ_HashedTupleǁ__add____mutmut_1(self, other, add=tuple.__add__):
        return _HashedTuple(None)

    def xǁ_HashedTupleǁ__add____mutmut_2(self, other, add=tuple.__add__):
        return _HashedTuple(add(None, other))

    def xǁ_HashedTupleǁ__add____mutmut_3(self, other, add=tuple.__add__):
        return _HashedTuple(add(self, None))

    def xǁ_HashedTupleǁ__add____mutmut_4(self, other, add=tuple.__add__):
        return _HashedTuple(add(other))

    def xǁ_HashedTupleǁ__add____mutmut_5(self, other, add=tuple.__add__):
        return _HashedTuple(add(self, ))
    
    xǁ_HashedTupleǁ__add____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_HashedTupleǁ__add____mutmut_1': xǁ_HashedTupleǁ__add____mutmut_1, 
        'xǁ_HashedTupleǁ__add____mutmut_2': xǁ_HashedTupleǁ__add____mutmut_2, 
        'xǁ_HashedTupleǁ__add____mutmut_3': xǁ_HashedTupleǁ__add____mutmut_3, 
        'xǁ_HashedTupleǁ__add____mutmut_4': xǁ_HashedTupleǁ__add____mutmut_4, 
        'xǁ_HashedTupleǁ__add____mutmut_5': xǁ_HashedTupleǁ__add____mutmut_5
    }
    xǁ_HashedTupleǁ__add____mutmut_orig.__name__ = 'xǁ_HashedTupleǁ__add__'

    def __radd__(self, other, add=tuple.__add__):
        args = [other, add]# type: ignore
        kwargs = {}# type: ignore
        return _mutmut_trampoline(object.__getattribute__(self, 'xǁ_HashedTupleǁ__radd____mutmut_orig'), object.__getattribute__(self, 'xǁ_HashedTupleǁ__radd____mutmut_mutants'), args, kwargs, self)

    def xǁ_HashedTupleǁ__radd____mutmut_orig(self, other, add=tuple.__add__):
        return _HashedTuple(add(other, self))

    def xǁ_HashedTupleǁ__radd____mutmut_1(self, other, add=tuple.__add__):
        return _HashedTuple(None)

    def xǁ_HashedTupleǁ__radd____mutmut_2(self, other, add=tuple.__add__):
        return _HashedTuple(add(None, self))

    def xǁ_HashedTupleǁ__radd____mutmut_3(self, other, add=tuple.__add__):
        return _HashedTuple(add(other, None))

    def xǁ_HashedTupleǁ__radd____mutmut_4(self, other, add=tuple.__add__):
        return _HashedTuple(add(self))

    def xǁ_HashedTupleǁ__radd____mutmut_5(self, other, add=tuple.__add__):
        return _HashedTuple(add(other, ))
    
    xǁ_HashedTupleǁ__radd____mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
    'xǁ_HashedTupleǁ__radd____mutmut_1': xǁ_HashedTupleǁ__radd____mutmut_1, 
        'xǁ_HashedTupleǁ__radd____mutmut_2': xǁ_HashedTupleǁ__radd____mutmut_2, 
        'xǁ_HashedTupleǁ__radd____mutmut_3': xǁ_HashedTupleǁ__radd____mutmut_3, 
        'xǁ_HashedTupleǁ__radd____mutmut_4': xǁ_HashedTupleǁ__radd____mutmut_4, 
        'xǁ_HashedTupleǁ__radd____mutmut_5': xǁ_HashedTupleǁ__radd____mutmut_5
    }
    xǁ_HashedTupleǁ__radd____mutmut_orig.__name__ = 'xǁ_HashedTupleǁ__radd__'

    def __getstate__(self):
        return {}


# A sentinel for separating args from kwargs.  Using the class itself
# ensures uniqueness and preserves identity when pickling/unpickling.
_kwmark = (_HashedTuple,)


def hashkey(*args, **kwargs):
    args = [*args]# type: ignore
    kwargs = {**kwargs}# type: ignore
    return _mutmut_trampoline(x_hashkey__mutmut_orig, x_hashkey__mutmut_mutants, args, kwargs, None)


def x_hashkey__mutmut_orig(*args, **kwargs):
    """Return a cache key for the specified hashable arguments."""

    if kwargs:
        return _HashedTuple(args + _kwmark + tuple(sorted(kwargs.items())))
    else:
        return _HashedTuple(args)


def x_hashkey__mutmut_1(*args, **kwargs):
    """Return a cache key for the specified hashable arguments."""

    if kwargs:
        return _HashedTuple(None)
    else:
        return _HashedTuple(args)


def x_hashkey__mutmut_2(*args, **kwargs):
    """Return a cache key for the specified hashable arguments."""

    if kwargs:
        return _HashedTuple(args + _kwmark - tuple(sorted(kwargs.items())))
    else:
        return _HashedTuple(args)


def x_hashkey__mutmut_3(*args, **kwargs):
    """Return a cache key for the specified hashable arguments."""

    if kwargs:
        return _HashedTuple(args - _kwmark + tuple(sorted(kwargs.items())))
    else:
        return _HashedTuple(args)


def x_hashkey__mutmut_4(*args, **kwargs):
    """Return a cache key for the specified hashable arguments."""

    if kwargs:
        return _HashedTuple(args + _kwmark + tuple(None))
    else:
        return _HashedTuple(args)


def x_hashkey__mutmut_5(*args, **kwargs):
    """Return a cache key for the specified hashable arguments."""

    if kwargs:
        return _HashedTuple(args + _kwmark + tuple(sorted(None)))
    else:
        return _HashedTuple(args)


def x_hashkey__mutmut_6(*args, **kwargs):
    """Return a cache key for the specified hashable arguments."""

    if kwargs:
        return _HashedTuple(args + _kwmark + tuple(sorted(kwargs.items())))
    else:
        return _HashedTuple(None)

x_hashkey__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_hashkey__mutmut_1': x_hashkey__mutmut_1, 
    'x_hashkey__mutmut_2': x_hashkey__mutmut_2, 
    'x_hashkey__mutmut_3': x_hashkey__mutmut_3, 
    'x_hashkey__mutmut_4': x_hashkey__mutmut_4, 
    'x_hashkey__mutmut_5': x_hashkey__mutmut_5, 
    'x_hashkey__mutmut_6': x_hashkey__mutmut_6
}
x_hashkey__mutmut_orig.__name__ = 'x_hashkey'


def methodkey(self, *args, **kwargs):
    args = [self, *args]# type: ignore
    kwargs = {**kwargs}# type: ignore
    return _mutmut_trampoline(x_methodkey__mutmut_orig, x_methodkey__mutmut_mutants, args, kwargs, None)


def x_methodkey__mutmut_orig(self, *args, **kwargs):
    """Return a cache key for use with cached methods."""
    return hashkey(*args, **kwargs)


def x_methodkey__mutmut_1(self, *args, **kwargs):
    """Return a cache key for use with cached methods."""
    return hashkey(**kwargs)


def x_methodkey__mutmut_2(self, *args, **kwargs):
    """Return a cache key for use with cached methods."""
    return hashkey(*args, )

x_methodkey__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_methodkey__mutmut_1': x_methodkey__mutmut_1, 
    'x_methodkey__mutmut_2': x_methodkey__mutmut_2
}
x_methodkey__mutmut_orig.__name__ = 'x_methodkey'


def typedkey(*args, **kwargs):
    args = [*args]# type: ignore
    kwargs = {**kwargs}# type: ignore
    return _mutmut_trampoline(x_typedkey__mutmut_orig, x_typedkey__mutmut_mutants, args, kwargs, None)


def x_typedkey__mutmut_orig(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_1(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = None
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_2(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(None)
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_3(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(None))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_4(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = None
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_5(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(None)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_6(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark - sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_7(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args - _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_8(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key = tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_9(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key -= tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_10(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(None)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_11(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(None) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_12(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = None
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_13(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(None)
    key += tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_14(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key = tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_15(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key -= tuple(type(v) for v in args)
    return key


def x_typedkey__mutmut_16(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(None)
    return key


def x_typedkey__mutmut_17(*args, **kwargs):
    """Return a typed cache key for the specified hashable arguments."""

    if kwargs:
        sorted_kwargs = tuple(sorted(kwargs.items()))
        key = _HashedTuple(args + _kwmark + sorted_kwargs)
        key += tuple(type(v) for _, v in sorted_kwargs)
    else:
        key = _HashedTuple(args)
    key += tuple(type(None) for v in args)
    return key

x_typedkey__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_typedkey__mutmut_1': x_typedkey__mutmut_1, 
    'x_typedkey__mutmut_2': x_typedkey__mutmut_2, 
    'x_typedkey__mutmut_3': x_typedkey__mutmut_3, 
    'x_typedkey__mutmut_4': x_typedkey__mutmut_4, 
    'x_typedkey__mutmut_5': x_typedkey__mutmut_5, 
    'x_typedkey__mutmut_6': x_typedkey__mutmut_6, 
    'x_typedkey__mutmut_7': x_typedkey__mutmut_7, 
    'x_typedkey__mutmut_8': x_typedkey__mutmut_8, 
    'x_typedkey__mutmut_9': x_typedkey__mutmut_9, 
    'x_typedkey__mutmut_10': x_typedkey__mutmut_10, 
    'x_typedkey__mutmut_11': x_typedkey__mutmut_11, 
    'x_typedkey__mutmut_12': x_typedkey__mutmut_12, 
    'x_typedkey__mutmut_13': x_typedkey__mutmut_13, 
    'x_typedkey__mutmut_14': x_typedkey__mutmut_14, 
    'x_typedkey__mutmut_15': x_typedkey__mutmut_15, 
    'x_typedkey__mutmut_16': x_typedkey__mutmut_16, 
    'x_typedkey__mutmut_17': x_typedkey__mutmut_17
}
x_typedkey__mutmut_orig.__name__ = 'x_typedkey'


def typedmethodkey(self, *args, **kwargs):
    args = [self, *args]# type: ignore
    kwargs = {**kwargs}# type: ignore
    return _mutmut_trampoline(x_typedmethodkey__mutmut_orig, x_typedmethodkey__mutmut_mutants, args, kwargs, None)


def x_typedmethodkey__mutmut_orig(self, *args, **kwargs):
    """Return a typed cache key for use with cached methods."""
    return typedkey(*args, **kwargs)


def x_typedmethodkey__mutmut_1(self, *args, **kwargs):
    """Return a typed cache key for use with cached methods."""
    return typedkey(**kwargs)


def x_typedmethodkey__mutmut_2(self, *args, **kwargs):
    """Return a typed cache key for use with cached methods."""
    return typedkey(*args, )

x_typedmethodkey__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_typedmethodkey__mutmut_1': x_typedmethodkey__mutmut_1, 
    'x_typedmethodkey__mutmut_2': x_typedmethodkey__mutmut_2
}
x_typedmethodkey__mutmut_orig.__name__ = 'x_typedmethodkey'
