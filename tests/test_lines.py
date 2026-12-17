from tally import count_lines


def test_count_lines_counts_a_last_line_without_newline() -> None:
    assert count_lines("one\ntwo") == 2
    assert count_lines("one\ntwo\n") == 2
    assert count_lines("") == 0


def test_count_lines_counts_blank_lines() -> None:
    assert count_lines("\n") == 1
    assert count_lines("one\n\nthree") == 3


def test_count_lines_counts_a_windows_line_ending_once() -> None:
    assert count_lines("one\r\ntwo\r\n") == 2
