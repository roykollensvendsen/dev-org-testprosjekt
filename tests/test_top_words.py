from tally import top_words


def test_top_words_ignores_case_and_punctuation() -> None:
    text = "Pear, apple! (Apple) “pear” fig; PEAR... — don't well-known"
    assert top_words(text, 2) == ["pear", "apple"]
    # Equal counts keep first-seen order, and punctuation inside a word stays.
    assert top_words(text, 10) == ["pear", "apple", "fig", "don't", "well-known"]


def test_ties_keep_first_seen_order_when_cut_short() -> None:
    assert top_words("zebra ant moose ant zebra", 1) == ["zebra"]
    assert top_words("zebra ant moose", 2) == ["zebra", "ant"]


def test_no_words_or_none_asked_for_gives_an_empty_list() -> None:
    assert top_words("", 3) == []
    assert top_words("... — !", 3) == []
    assert top_words("one two", 0) == []
