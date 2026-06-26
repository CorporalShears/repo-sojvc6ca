"""Tests for shared utility modules."""

import os

import pytest

from src.shared.collections import ordered_unique, group_into_lists
from src.shared.validation import matches_pattern, require_positive
from src.shared.filesystem import ensure_parent_dirs, sanitize_path
from src.shared.text import clean_for_comparison


class TestOrderedUnique:
    def test_removes_duplicates(self):
        assert ordered_unique([1, 2, 2, 3, 3, 3]) == [1, 2, 3]

    def test_preserves_order(self):
        assert ordered_unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_empty(self):
        assert ordered_unique([]) == []

    def test_strings(self):
        assert ordered_unique("aabbcc") == ['a', 'b', 'c']

    def test_no_duplicates(self):
        assert ordered_unique([1, 2, 3]) == [1, 2, 3]


class TestGroupIntoLists:
    def test_basic_grouping(self):
        result = group_into_lists([1, 2, 3, 4, 5], lambda x: x % 2)
        assert result == {1: [1, 3, 5], 0: [2, 4]}

    def test_empty(self):
        assert group_into_lists([], lambda x: x) == {}

    def test_single_group(self):
        result = group_into_lists([2, 4, 6], lambda x: "even")
        assert result == {"even": [2, 4, 6]}


class TestMatchesPattern:
    def test_matches(self):
        assert matches_pattern(r'^\d+$', "123") is True

    def test_no_match(self):
        assert matches_pattern(r'^\d+$', "abc") is False

    def test_empty_string(self):
        assert matches_pattern(r'^$', "") is True


class TestRequirePositive:
    def test_positive_passes(self):
        require_positive(1, "Value")

    def test_zero_raises(self):
        with pytest.raises(ValueError, match="must be positive"):
            require_positive(0, "Size")

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="must be positive"):
            require_positive(-1, "Count")

    def test_custom_name_in_message(self):
        with pytest.raises(ValueError, match="Window size must be positive"):
            require_positive(0, "Window size")


class TestEnsureParentDirs:
    def test_creates_directories(self, tmp_path):
        filepath = str(tmp_path / "a" / "b" / "file.txt")
        ensure_parent_dirs(filepath)
        assert os.path.isdir(str(tmp_path / "a" / "b"))

    def test_existing_directory_no_error(self, tmp_path):
        filepath = str(tmp_path / "file.txt")
        ensure_parent_dirs(filepath)


class TestSanitizePath:
    def test_resolves_path(self, tmp_path):
        result = sanitize_path(str(tmp_path / "file.txt"))
        assert os.path.isabs(result)

    def test_rejects_null_bytes(self):
        with pytest.raises(ValueError, match="null bytes"):
            sanitize_path("/tmp/evil\x00.txt")

    def test_base_dir_allows_subpath(self, tmp_path):
        result = sanitize_path(str(tmp_path / "sub" / "file.txt"), base_dir=str(tmp_path))
        assert result.startswith(str(tmp_path.resolve()))

    def test_base_dir_rejects_traversal(self, tmp_path):
        with pytest.raises(ValueError, match="escapes base directory"):
            sanitize_path(str(tmp_path / ".." / "etc" / "passwd"), base_dir=str(tmp_path))

    def test_base_dir_rejects_absolute_escape(self, tmp_path):
        with pytest.raises(ValueError, match="escapes base directory"):
            sanitize_path("/etc/passwd", base_dir=str(tmp_path))

    def test_no_base_dir_allows_any_path(self):
        result = sanitize_path("/tmp/anything")
        assert os.path.isabs(result)


class TestCleanForComparison:
    def test_default_removes_non_alphanumeric(self):
        assert clean_for_comparison("Hello, World!") == "helloworld"

    def test_custom_pattern(self):
        assert clean_for_comparison("Hello 123", pattern=r'[^a-zA-Z]') == "hello"

    def test_empty_string(self):
        assert clean_for_comparison("") == ""

    def test_preserves_digits_by_default(self):
        assert clean_for_comparison("abc123") == "abc123"
