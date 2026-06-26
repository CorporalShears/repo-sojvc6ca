import json
import csv
import os

from src.shared.filesystem import ensure_parent_dirs, sanitize_path


def read_text(filepath, base_dir=None):
    filepath = sanitize_path(filepath, base_dir)
    with open(filepath, 'r') as f:
        return f.read()


def write_text(filepath, content, base_dir=None):
    filepath = sanitize_path(filepath, base_dir)
    ensure_parent_dirs(filepath)
    with open(filepath, 'w') as f:
        f.write(content)


def read_json(filepath, base_dir=None):
    filepath = sanitize_path(filepath, base_dir)
    with open(filepath, 'r') as f:
        return json.load(f)


def write_json(filepath, data, indent=2, base_dir=None):
    filepath = sanitize_path(filepath, base_dir)
    ensure_parent_dirs(filepath)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=indent)


def read_csv(filepath, base_dir=None):
    filepath = sanitize_path(filepath, base_dir)
    with open(filepath, 'r', newline='') as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath, data, fieldnames=None, base_dir=None):
    if not data:
        return
    filepath = sanitize_path(filepath, base_dir)
    ensure_parent_dirs(filepath)
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def append_text(filepath, content, base_dir=None):
    filepath = sanitize_path(filepath, base_dir)
    ensure_parent_dirs(filepath)
    with open(filepath, 'a') as f:
        f.write(content)


def file_exists(filepath, base_dir=None):
    filepath = sanitize_path(filepath, base_dir)
    return os.path.exists(filepath)


def file_size(filepath, base_dir=None):
    filepath = sanitize_path(filepath, base_dir)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return os.path.getsize(filepath)


def list_files(directory, extension=None, base_dir=None):
    directory = sanitize_path(directory, base_dir)
    if not os.path.isdir(directory):
        raise NotADirectoryError(f"Not a directory: {directory}")
    files = []
    for f in os.listdir(directory):
        full_path = os.path.join(directory, f)
        if os.path.isfile(full_path):
            if extension is None or f.endswith(extension):
                files.append(f)
    return sorted(files)


def count_lines(filepath, base_dir=None):
    filepath = sanitize_path(filepath, base_dir)
    with open(filepath, 'r') as f:
        return sum(1 for _ in f)
