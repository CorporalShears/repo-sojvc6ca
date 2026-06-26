import pytest

from src.data_processor import (
    flatten,
    chunk,
    unique,
    group_by,
    moving_average,
    statistics_summary,
    merge_dicts,
    invert_dict,
    deep_get,
)


class TestFlatten:
    def test_nested(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert flatten([]) == []

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]], [[3]]]) == [1, 2, 3]

    def test_excessive_depth_raises(self):
        nested = [1]
        for _ in range(101):
            nested = [nested]
        with pytest.raises(ValueError, match="maximum depth"):
            flatten(nested)


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_single_chunk(self):
        assert chunk([1, 2, 3], 5) == [[1, 2, 3]]

    def test_size_one(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_invalid_size(self):
        with pytest.raises(ValueError, match="positive"):
            chunk([1, 2], 0)

    def test_negative_size(self):
        with pytest.raises(ValueError, match="positive"):
            chunk([1, 2], -1)


class TestUnique:
    def test_with_duplicates(self):
        assert unique([1, 2, 2, 3, 3, 3]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert unique([]) == []

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]


class TestGroupBy:
    def test_by_length(self):
        result = group_by(["hi", "hey", "hello", "yo"], len)
        assert result == {2: ["hi", "yo"], 3: ["hey"], 5: ["hello"]}

    def test_by_parity(self):
        result = group_by([1, 2, 3, 4, 5], lambda x: x % 2)
        assert result[0] == [2, 4]
        assert result[1] == [1, 3, 5]

    def test_empty(self):
        assert group_by([], len) == {}


class TestMovingAverage:
    def test_basic(self):
        result = moving_average([1, 2, 3, 4, 5], 3)
        assert result == pytest.approx([2.0, 3.0, 4.0])

    def test_window_equals_length(self):
        result = moving_average([1, 2, 3], 3)
        assert result == pytest.approx([2.0])

    def test_window_one(self):
        result = moving_average([1, 2, 3], 1)
        assert result == pytest.approx([1.0, 2.0, 3.0])

    def test_invalid_window(self):
        with pytest.raises(ValueError, match="positive"):
            moving_average([1, 2, 3], 0)

    def test_window_exceeds_data(self):
        with pytest.raises(ValueError, match="exceed"):
            moving_average([1, 2], 5)


class TestStatisticsSummary:
    def test_basic(self):
        result = statistics_summary([1, 2, 3, 4, 5])
        assert result['count'] == 5
        assert result['sum'] == 15
        assert result['mean'] == pytest.approx(3.0)
        assert result['median'] == 3
        assert result['min'] == 1
        assert result['max'] == 5
        assert result['range'] == 4
        assert 'stdev' in result

    def test_single_element(self):
        result = statistics_summary([42])
        assert result['count'] == 1
        assert result['mean'] == 42
        assert 'stdev' not in result

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            statistics_summary([])


class TestMergeDicts:
    def test_basic(self):
        result = merge_dicts({'a': 1}, {'b': 2})
        assert result == {'a': 1, 'b': 2}

    def test_overlapping_keys(self):
        result = merge_dicts({'a': 1}, {'a': 2})
        assert result == {'a': 2}

    def test_multiple(self):
        result = merge_dicts({'a': 1}, {'b': 2}, {'c': 3})
        assert result == {'a': 1, 'b': 2, 'c': 3}

    def test_empty(self):
        assert merge_dicts() == {}


class TestInvertDict:
    def test_basic(self):
        result = invert_dict({'a': 1, 'b': 2, 'c': 1})
        assert result == {1: ['a', 'c'], 2: ['b']}

    def test_unique_values(self):
        result = invert_dict({'a': 1, 'b': 2})
        assert result == {1: ['a'], 2: ['b']}

    def test_empty(self):
        assert invert_dict({}) == {}


class TestDeepGet:
    def test_nested_access(self):
        d = {'a': {'b': {'c': 42}}}
        assert deep_get(d, ['a', 'b', 'c']) == 42

    def test_missing_key(self):
        d = {'a': {'b': 1}}
        assert deep_get(d, ['a', 'x']) is None

    def test_custom_default(self):
        d = {'a': 1}
        assert deep_get(d, ['x', 'y'], default='N/A') == 'N/A'

    def test_empty_keys(self):
        d = {'a': 1}
        assert deep_get(d, []) == {'a': 1}

    def test_non_dict_intermediate(self):
        d = {'a': 'not a dict'}
        assert deep_get(d, ['a', 'b']) is None
