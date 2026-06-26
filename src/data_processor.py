from statistics import mean, median, stdev


def flatten(nested_list):
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst, size):
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [lst[i:i + size] for i in range(0, len(lst), size)]


def unique(lst):
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(lst, key_func):
    groups = {}
    for item in lst:
        key = key_func(item)
        if key not in groups:
            groups[key] = []
        groups[key].append(item)
    return groups


def moving_average(data, window_size):
    if window_size <= 0:
        raise ValueError("Window size must be positive")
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
    inverted = {}
    for key, value in d.items():
        if value not in inverted:
            inverted[value] = []
        inverted[value].append(key)
    return inverted


def deep_get(d, keys, default=None):
    for key in keys:
        if isinstance(d, dict):
            d = d.get(key, default)
        else:
            return default
    return d
