from tally import count_words


def test_count_words_splits_on_whitespace() -> None:
    assert count_words("one two  three\nfour") == 4


def test_an_empty_text_has_no_words() -> None:
    assert count_words("") == 0
