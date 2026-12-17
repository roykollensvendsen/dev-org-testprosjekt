from tally import count_chars


def test_count_chars_skips_newlines() -> None:
    assert count_chars("") == 0
    assert count_chars("\n\n") == 0
    # Spaces, tabs and non-ASCII letters count; line breaks do not.
    assert count_chars("to be\n\tblå\n") == 9
    # A Windows line break is two newline characters, and neither counts.
    assert count_chars("one\r\ntwo") == 6
