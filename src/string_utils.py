import re
from collections import Counter

from src.shared.collections import ordered_unique
from src.shared.text import clean_for_comparison


def reverse_string(s):
    return s[::-1]


def is_palindrome(s):
    cleaned = clean_for_comparison(s)
    return cleaned == cleaned[::-1]


def capitalize_words(s):
    return ' '.join(word.capitalize() for word in s.split())


def count_vowels(s):
    return sum(1 for char in s.lower() if char in 'aeiou')


def count_consonants(s):
    return sum(1 for char in s.lower() if char.isalpha() and char not in 'aeiou')


def remove_duplicates(s):
    return ''.join(ordered_unique(s))


def truncate(s, max_length, suffix='...'):
    if len(s) <= max_length:
        return s
    return s[:max_length - len(suffix)] + suffix


def word_frequency(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return dict(Counter(words))


def is_anagram(s1, s2):
    clean1 = clean_for_comparison(s1, pattern=r'[^a-zA-Z]')
    clean2 = clean_for_comparison(s2, pattern=r'[^a-zA-Z]')
    return sorted(clean1) == sorted(clean2)


def caesar_cipher(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return ''.join(result)


def slug(text):
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_]+', '-', text)
    text = re.sub(r'-+', '-', text)
    return text.strip('-')
