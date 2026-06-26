"""Shared filesystem utilities."""

import os


def sanitize_path(filepath, base_dir=None):
    """Validate and resolve a file path to prevent path traversal attacks.

    Rejects paths containing null bytes.  When *base_dir* is supplied the
    resolved path must reside inside that directory; otherwise a
    ``ValueError`` is raised.

    Returns the resolved absolute path.
    """
    if '\x00' in filepath:
        raise ValueError("Path must not contain null bytes")

    resolved = os.path.realpath(filepath)

    if base_dir is not None:
        base = os.path.realpath(base_dir)
        if not (resolved == base or resolved.startswith(base + os.sep)):
            raise ValueError(
                f"Path escapes base directory: {filepath}"
            )

    return resolved


def ensure_parent_dirs(filepath):
    """Create parent directories for filepath if they don't exist."""
    os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)
