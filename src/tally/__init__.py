"""Count words and lines in a text."""


def count_words(text: str) -> int:
    """The number of words in ``text``, split on whitespace."""
    return len(text.split())


def count_lines(text: str) -> int:
    """The number of lines in ``text``; a last line needs no newline to count."""
    has_open_last_line = text != "" and not text.endswith("\n")
    return text.count("\n") + has_open_last_line
