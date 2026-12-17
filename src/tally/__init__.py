"""Count words, lines and characters in a text."""

import string
import unicodedata
from collections import Counter


def count_words(text: str) -> int:
    """The number of words in ``text``, split on whitespace."""
    return len(text.split())


def count_chars(text: str) -> int:
    r"""The number of characters in ``text``, not counting ``\n`` and ``\r``."""
    return len(text) - text.count("\n") - text.count("\r")


def top_words(text: str, n: int) -> list[str]:
    """The ``n`` most common words in ``text``, most common first.

    Words are lower-cased and lose leading and trailing punctuation; "don't"
    and "well-known" stay whole. Words with equal counts keep first-seen order.
    """
    words = (_strip_punctuation(word) for word in text.lower().split())
    counts = Counter(word for word in words if word)
    return [word for word, _ in counts.most_common(n)]


def _strip_punctuation(word: str) -> str:
    """``word`` without punctuation at its ends, typographic marks included."""
    return word.strip("".join(filter(_is_punctuation, word)))


def _is_punctuation(char: str) -> bool:
    return char in string.punctuation or unicodedata.category(char).startswith("P")


def count_lines(text: str) -> int:
    """The number of lines in ``text``; a last line needs no newline to count."""
    has_open_last_line = text != "" and not text.endswith("\n")
    return text.count("\n") + has_open_last_line
