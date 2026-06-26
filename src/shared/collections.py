"""Shared collection utilities for deduplication and grouping."""


def ordered_unique(iterable):
    """Return items from iterable in order, removing duplicates.

    Preserves first occurrence of each item.
    """
    seen = set()
    result = []
    for item in iterable:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_into_lists(iterable, key_func):
    """Group items from iterable into lists keyed by key_func(item).

    Returns a dict mapping each key to a list of items with that key.
    """
    groups = {}
    for item in iterable:
        key = key_func(item)
        if key not in groups:
            groups[key] = []
        groups[key].append(item)
    return groups
