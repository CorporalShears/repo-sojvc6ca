"""Shared validation utilities."""

import re


def matches_pattern(pattern, value):
    """Return True if value matches the regex pattern (anchored)."""
    return bool(re.match(pattern, value))


def require_positive(value, name="Value"):
    """Raise ValueError if value is not positive."""
    if value <= 0:
        raise ValueError(f"{name} must be positive")
