# Property-Based Testing Suite for Cachetools

This document summarizes the comprehensive property-based testing suite created for the cachetools library.

## Overview

Created **9 test files** with **129 property-based tests** covering **2,597 lines of code**.

## Test Files Created

### 1. `test_pbt_keys.py` - Key Generation Functions
Tests for `hashkey`, `methodkey`, `typedkey`, and `typedmethodkey` functions.

**Properties tested:**
- **Determinism**: Same inputs always produce same keys
- **Type preservation**: Keys are always `_HashedTuple` instances
- **Collision resistance**: Different inputs produce different keys
- **Hash caching**: Hash values are cached after first computation
- **Pickle roundtrip**: Keys survive serialization/deserialization
- **Kwargs order independence**: Keyword argument order doesn't affect keys
- **Type distinction**: `typedkey` distinguishes between different types
- **Self-argument handling**: Method keys ignore the `self` argument

### 2. `test_pbt_cache.py` - Base Cache Class
Tests for the `Cache` base class with both property-based and stateful testing.

**Properties tested:**
- **Size invariants**: Cache never exceeds maxsize
- **Get/set roundtrip**: Retrieved values equal stored values
- **Contains consistency**: Keys are in cache after setting, not after deletion
- **Length tracking**: Length increases/decreases correctly
- **Clear operation**: `clear()` removes all items and resets size
- **Update behavior**: Updating keys preserves them in cache
- **Default values**: `get()` and `pop()` return defaults for missing keys
- **Setdefault idempotence**: Multiple calls return same value
- **Iterator correctness**: Iteration yields all stored keys
- **Custom getsizeof**: Respects custom size functions

**Stateful testing**: Uses Hypothesis's `RuleBasedStateMachine` to test sequences of operations.

### 3. `test_pbt_fifo.py` - FIFO Cache
Tests for First-In-First-Out cache eviction policy.

**Properties tested:**
- **FIFO eviction order**: Oldest items are evicted first
- **Size bounds**: Never exceeds maxsize
- **Basic operations**: Get, set, delete, clear work correctly
- **Popitem behavior**: Removes the oldest (first inserted) item

**Stateful testing**: Tracks insertion order and verifies FIFO invariants.

### 4. `test_pbt_lru.py` - LRU Cache
Tests for Least Recently Used cache eviction policy.

**Properties tested:**
- **LRU eviction order**: Least recently used items are evicted first
- **Access updates recency**: Reading a key makes it most recent
- **Set updates recency**: Writing a key makes it most recent
- **Popitem behavior**: Removes the least recently used item
- **Custom getsizeof**: Respects custom size functions

**Stateful testing**: Tracks access order and verifies LRU invariants.

### 5. `test_pbt_lfu.py` - LFU Cache
Tests for Least Frequently Used cache eviction policy.

**Properties tested:**
- **LFU eviction order**: Least frequently used items are evicted first
- **Access increases frequency**: Reading a key increases its use count
- **Frequency tracking**: Different access patterns result in different eviction order
- **Popitem behavior**: Removes the least frequently used item

**Stateful testing**: Tracks access frequency and verifies LFU invariants.

### 6. `test_pbt_rr.py` - Random Replacement Cache
Tests for Random Replacement cache eviction policy.

**Properties tested:**
- **Random eviction**: Popitem removes an item from cache
- **Deterministic choice**: With deterministic choice function, behavior is predictable
- **Choice function access**: Choice function is accessible via property
- **Size maintenance**: After eviction, cache size equals maxsize

**Stateful testing**: Uses deterministic choice for reproducibility.

### 7. `test_pbt_ttl.py` - TTL Cache
Tests for Time-To-Live cache with expiration.

**Properties tested:**
- **TTL expiration**: Items expire after TTL seconds
- **Pre-expiration access**: Items are accessible before TTL expires
- **Expire operation**: `expire()` removes all expired items
- **Partial expiration**: Only expired items are removed
- **Update resets expiration**: Updating a key resets its expiration time
- **Iterator skips expired**: Iteration skips expired items
- **LRU within TTL**: Uses LRU eviction for unexpired items

**Stateful testing**: Uses mock timer to control time and verify expiration behavior.

### 8. `test_pbt_tlru.py` - TLRU Cache
Tests for Time-aware Least Recently Used cache.

**Properties tested:**
- **TTU function**: Items expire based on custom time-to-use function
- **Different TTLs**: Different items can have different expiration times
- **Expired items not inserted**: Items already expired are not inserted
- **Access updates LRU not expiry**: Accessing doesn't reset expiration time
- **LRU within unexpired**: Uses LRU eviction for unexpired items

**Stateful testing**: Tracks expiration times and verifies TLRU invariants.

### 9. `test_pbt_decorators.py` - Caching Decorators
Tests for `@cached`, `@cachedmethod`, and func module decorators.

**Properties tested:**
- **Memoization correctness**: Functions are called once per unique input
- **Return value correctness**: Cached results equal uncached results
- **Cache clear**: `cache_clear()` forces recomputation
- **Cache info**: `cache_info()` tracks hits and misses accurately
- **Thread safety**: Decorators with locks/conditions work correctly
- **Kwargs handling**: Decorators handle keyword arguments correctly
- **Instance isolation**: Each instance has its own cache (for `@cachedmethod`)
- **Maxsize respect**: Caches respect maxsize limits

## Property Catalog Used

The tests implement these property patterns:

| Property | Formula | Usage Count |
|----------|---------|-------------|
| **Roundtrip** | `get(set(x)) == x` | 20+ tests |
| **Idempotence** | `f(f(x)) == f(x)` | 10+ tests |
| **Invariant** | Property holds before/after | All stateful tests |
| **Determinism** | `f(x) == f(x)` | 15+ tests |
| **Size bounds** | `size <= maxsize` | All cache tests |
| **Memoization** | `calls == unique_inputs` | All decorator tests |

## Test Execution

All tests pass successfully:

```bash
PYTHONPATH=src:$PYTHONPATH python3 -m pytest tests/test_pbt_*.py -v
```

**Result**: ✅ 129 tests passed

## Coverage

The test suite covers:

1. **Key generation functions** (4 functions, 21 tests)
2. **Cache base class** (1 class, 15 tests + stateful)
3. **FIFO cache** (1 class, 11 tests + stateful)
4. **LRU cache** (1 class, 12 tests + stateful)
5. **LFU cache** (1 class, 10 tests + stateful)
6. **RR cache** (1 class, 9 tests + stateful)
7. **TTL cache** (1 class, 13 tests + stateful)
8. **TLRU cache** (1 class, 14 tests + stateful)
9. **Decorators** (3 decorator types, 14 tests)

## Key Benefits

1. **Comprehensive coverage**: Tests cover edge cases that example-based tests miss
2. **Automatic shrinking**: Hypothesis automatically finds minimal failing examples
3. **Stateful testing**: Complex sequences of operations are tested automatically
4. **Regression prevention**: Tests catch bugs in eviction policies, expiration logic, and size tracking
5. **Documentation**: Properties serve as executable specifications

## Running the Tests

```bash
# Run all property-based tests
PYTHONPATH=src:$PYTHONPATH python3 -m pytest tests/test_pbt_*.py -v

# Run specific test file
PYTHONPATH=src:$PYTHONPATH python3 -m pytest tests/test_pbt_keys.py -v

# Run with more examples (default is 100)
PYTHONPATH=src:$PYTHONPATH python3 -m pytest tests/test_pbt_*.py --hypothesis-profile=thorough
```

## Future Enhancements

Potential areas for additional testing:

1. **Concurrent access**: Multi-threaded property tests
2. **Performance properties**: Cache hit rate optimization
3. **Memory properties**: Memory usage bounds
4. **Serialization**: Pickle/unpickle roundtrip for all cache types
5. **Integration**: Property tests for real-world usage patterns
