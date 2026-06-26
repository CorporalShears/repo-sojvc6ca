from src.string_utils import (
    reverse_string,
    is_palindrome,
    capitalize_words,
    count_vowels,
    count_consonants,
    remove_duplicates,
    truncate,
    word_frequency,
    is_anagram,
    caesar_cipher,
    slug,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_empty(self):
        assert is_palindrome("") is True

    def test_mixed_case(self):
        assert is_palindrome("Madam") is True


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty(self):
        assert capitalize_words("") == ""


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_no_vowels(self):
        assert count_vowels("xyz") == 0

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_mixed_case(self):
        assert count_vowels("AEIOU") == 5

    def test_empty(self):
        assert count_vowels("") == 0


class TestCountConsonants:
    def test_basic(self):
        assert count_consonants("hello") == 3

    def test_no_consonants(self):
        assert count_consonants("aeiou") == 0

    def test_with_numbers(self):
        assert count_consonants("h3llo") == 3

    def test_empty(self):
        assert count_consonants("") == 0


class TestRemoveDuplicates:
    def test_basic(self):
        assert remove_duplicates("aabbcc") == "abc"

    def test_no_duplicates(self):
        assert remove_duplicates("abc") == "abc"

    def test_preserves_order(self):
        assert remove_duplicates("banana") == "ban"

    def test_empty(self):
        assert remove_duplicates("") == ""


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="--") == "hello --"

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"


class TestWordFrequency:
    def test_basic(self):
        result = word_frequency("the cat and the dog")
        assert result["the"] == 2
        assert result["cat"] == 1

    def test_case_insensitive(self):
        result = word_frequency("Hello hello HELLO")
        assert result["hello"] == 3

    def test_empty(self):
        assert word_frequency("") == {}


class TestIsAnagram:
    def test_true(self):
        assert is_anagram("listen", "silent") is True

    def test_false(self):
        assert is_anagram("hello", "world") is False

    def test_with_spaces(self):
        assert is_anagram("a gentleman", "elegant man") is True

    def test_different_case(self):
        assert is_anagram("Listen", "Silent") is True


class TestCaesarCipher:
    def test_shift_right(self):
        assert caesar_cipher("abc", 1) == "bcd"

    def test_wrap_around(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_preserves_case(self):
        assert caesar_cipher("Hello", 1) == "Ifmmp"

    def test_preserves_non_alpha(self):
        assert caesar_cipher("Hello, World!", 1) == "Ifmmp, Xpsme!"

    def test_negative_shift(self):
        assert caesar_cipher("bcd", -1) == "abc"


class TestSlug:
    def test_basic(self):
        assert slug("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slug("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slug("hello   world") == "hello-world"

    def test_leading_trailing_spaces(self):
        assert slug("  hello world  ") == "hello-world"

    def test_underscores(self):
        assert slug("hello_world") == "hello-world"
