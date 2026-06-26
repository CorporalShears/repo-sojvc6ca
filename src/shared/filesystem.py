"""Shared filesystem utilities."""

import os


def ensure_parent_dirs(filepath):
    """Create parent directories for filepath if they don't exist."""
    os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)
