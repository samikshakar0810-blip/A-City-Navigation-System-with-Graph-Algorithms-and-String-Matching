"""Sorting algorithms for route records."""

import random
from typing import Callable, Iterable, List, TypeVar

T = TypeVar("T")


def _key_function(key):
    if callable(key):
        return key
    return lambda item: item[key]


def merge_sort(items: Iterable[T], key="distance") -> List[T]:
    """Stable merge sort; returns a new sorted list."""
    values = list(items)
    key_fn = _key_function(key)

    def sort(part):
        if len(part) <= 1:
            return part
        middle = len(part) // 2
        left = sort(part[:middle])
        right = sort(part[middle:])
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if key_fn(left[i]) <= key_fn(right[j]):
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        return merged + left[i:] + right[j:]

    return sort(values)


def quick_sort(items: Iterable[T], key="distance") -> List[T]:
    """Randomized-pivot quicksort; returns a new sorted list."""
    values = list(items)
    key_fn = _key_function(key)

    def sort(part):
        if len(part) <= 1:
            return part
        pivot = key_fn(random.choice(part))
        lower = [item for item in part if key_fn(item) < pivot]
        equal = [item for item in part if key_fn(item) == pivot]
        higher = [item for item in part if key_fn(item) > pivot]
        return sort(lower) + equal + sort(higher)

    return sort(values)
