from statistics import mean, median, stdev

from src.shared.collections import group_into_lists, ordered_unique
from src.shared.validation import require_positive


MAX_FLATTEN_DEPTH = 100


def flatten(nested_list, _depth=0):
    if _depth > MAX_FLATTEN_DEPTH:
        raise ValueError(
            f"Nesting exceeds maximum depth of {MAX_FLATTEN_DEPTH}"
        )
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item, _depth + 1))
        else:
            result.append(item)
    return result


def chunk(lst, size):
    require_positive(size, "Chunk size")
    return [lst[i:i + size] for i in range(0, len(lst), size)]


def unique(lst):
    return ordered_unique(lst)


def group_by(lst, key_func):
    return group_into_lists(lst, key_func)


def moving_average(data, window_size):
    require_positive(window_size, "Window size")
    if window_size > len(data):
        raise ValueError("Window size cannot exceed data length")
    result = []
    for i in range(len(data) - window_size + 1):
        window = data[i:i + window_size]
        result.append(sum(window) / window_size)
    return result


def statistics_summary(data):
    if not data:
        raise ValueError("Data must not be empty")
    result = {
        'count': len(data),
        'sum': sum(data),
        'mean': mean(data),
        'median': median(data),
        'min': min(data),
        'max': max(data),
        'range': max(data) - min(data),
    }
    if len(data) > 1:
        result['stdev'] = stdev(data)
    return result


def merge_dicts(*dicts):
    result = {}
    for d in dicts:
        result.update(d)
    return result


def invert_dict(d):
    return group_into_lists(d.keys(), lambda k: d[k])


def deep_get(d, keys, default=None):
    for key in keys:
        if isinstance(d, dict):
            d = d.get(key, default)
        else:
            return default
    return d
