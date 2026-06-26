import json
import csv
import os


def read_text(filepath):
    with open(filepath, 'r') as f:
        return f.read()


def write_text(filepath, content):
    os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)
    with open(filepath, 'w') as f:
        f.write(content)


def read_json(filepath):
    with open(filepath, 'r') as f:
        return json.load(f)


def write_json(filepath, data, indent=2):
    os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=indent)


def read_csv(filepath):
    with open(filepath, 'r', newline='') as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath, data, fieldnames=None):
    if not data:
        return
    os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def append_text(filepath, content):
    os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)
    with open(filepath, 'a') as f:
        f.write(content)


def file_exists(filepath):
    return os.path.exists(filepath)


def file_size(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return os.path.getsize(filepath)


def list_files(directory, extension=None):
    if not os.path.isdir(directory):
        raise NotADirectoryError(f"Not a directory: {directory}")
    files = []
    for f in os.listdir(directory):
        full_path = os.path.join(directory, f)
        if os.path.isfile(full_path):
            if extension is None or f.endswith(extension):
                files.append(f)
    return sorted(files)


def count_lines(filepath):
    with open(filepath, 'r') as f:
        return sum(1 for _ in f)
