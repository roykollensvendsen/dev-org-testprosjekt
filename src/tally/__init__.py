"""Count words in a text."""


def count_words(text: str) -> int:
    """The number of words in ``text``, split on whitespace."""
    return len(text.split())
