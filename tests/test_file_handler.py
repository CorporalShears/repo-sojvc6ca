import json
import os

import pytest

from src.file_handler import (
    read_text,
    write_text,
    read_json,
    write_json,
    read_csv,
    write_csv,
    append_text,
    file_exists,
    file_size,
    list_files,
    count_lines,
)


@pytest.fixture
def tmp_dir(tmp_path):
    return tmp_path


class TestWriteAndReadText:
    def test_write_and_read(self, tmp_dir):
        path = str(tmp_dir / "test.txt")
        write_text(path, "hello world")
        assert read_text(path) == "hello world"

    def test_overwrite(self, tmp_dir):
        path = str(tmp_dir / "test.txt")
        write_text(path, "first")
        write_text(path, "second")
        assert read_text(path) == "second"

    def test_creates_dirs(self, tmp_dir):
        path = str(tmp_dir / "sub" / "dir" / "test.txt")
        write_text(path, "nested")
        assert read_text(path) == "nested"

    def test_read_nonexistent(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_text(str(tmp_dir / "nonexistent.txt"))


class TestWriteAndReadJson:
    def test_write_and_read(self, tmp_dir):
        path = str(tmp_dir / "data.json")
        data = {"key": "value", "number": 42}
        write_json(path, data)
        result = read_json(path)
        assert result == data

    def test_nested_data(self, tmp_dir):
        path = str(tmp_dir / "nested.json")
        data = {"a": {"b": [1, 2, 3]}}
        write_json(path, data)
        assert read_json(path) == data

    def test_creates_dirs(self, tmp_dir):
        path = str(tmp_dir / "sub" / "data.json")
        write_json(path, {"x": 1})
        assert read_json(path) == {"x": 1}


class TestWriteAndReadCsv:
    def test_write_and_read(self, tmp_dir):
        path = str(tmp_dir / "data.csv")
        data = [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]
        write_csv(path, data)
        result = read_csv(path)
        assert result == data

    def test_custom_fieldnames(self, tmp_dir):
        path = str(tmp_dir / "data.csv")
        data = [{"name": "Alice", "age": "30"}]
        write_csv(path, data, fieldnames=["name", "age"])
        result = read_csv(path)
        assert result[0]["name"] == "Alice"

    def test_empty_data(self, tmp_dir):
        path = str(tmp_dir / "empty.csv")
        write_csv(path, [])
        assert not os.path.exists(path)


class TestAppendText:
    def test_append(self, tmp_dir):
        path = str(tmp_dir / "log.txt")
        write_text(path, "line1\n")
        append_text(path, "line2\n")
        assert read_text(path) == "line1\nline2\n"

    def test_append_creates_file(self, tmp_dir):
        path = str(tmp_dir / "new.txt")
        append_text(path, "hello")
        assert read_text(path) == "hello"


class TestFileExists:
    def test_exists(self, tmp_dir):
        path = str(tmp_dir / "exists.txt")
        write_text(path, "x")
        assert file_exists(path) is True

    def test_not_exists(self, tmp_dir):
        assert file_exists(str(tmp_dir / "nope.txt")) is False


class TestFileSize:
    def test_size(self, tmp_dir):
        path = str(tmp_dir / "sized.txt")
        write_text(path, "12345")
        assert file_size(path) == 5

    def test_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            file_size(str(tmp_dir / "missing.txt"))


class TestListFiles:
    def test_list_all(self, tmp_dir):
        write_text(str(tmp_dir / "a.txt"), "a")
        write_text(str(tmp_dir / "b.py"), "b")
        result = list_files(str(tmp_dir))
        assert "a.txt" in result
        assert "b.py" in result

    def test_filter_extension(self, tmp_dir):
        write_text(str(tmp_dir / "a.txt"), "a")
        write_text(str(tmp_dir / "b.py"), "b")
        result = list_files(str(tmp_dir), extension=".txt")
        assert result == ["a.txt"]

    def test_not_a_directory(self, tmp_dir):
        with pytest.raises(NotADirectoryError):
            list_files(str(tmp_dir / "fake_dir"))


class TestCountLines:
    def test_basic(self, tmp_dir):
        path = str(tmp_dir / "lines.txt")
        write_text(path, "line1\nline2\nline3\n")
        assert count_lines(path) == 3

    def test_single_line(self, tmp_dir):
        path = str(tmp_dir / "one.txt")
        write_text(path, "hello")
        assert count_lines(path) == 1

    def test_empty(self, tmp_dir):
        path = str(tmp_dir / "empty.txt")
        write_text(path, "")
        assert count_lines(path) == 0
