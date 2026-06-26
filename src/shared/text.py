"""Shared text processing utilities."""

import re


def clean_for_comparison(s, pattern=r'[^a-zA-Z0-9]'):
    """Remove characters matching pattern and lowercase the result.

    Default pattern removes all non-alphanumeric characters.
    """
    return re.sub(pattern, '', s).lower()
