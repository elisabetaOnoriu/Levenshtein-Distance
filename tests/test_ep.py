import pytest
from src.levenshtein import levenshtein


# =========================
# EP - Invalid input classes
# =========================

def test_ep_invalid_a_is_none():
    # A1: a is None -> invalid
    with pytest.raises(ValueError):
        levenshtein(None, "abc")


def test_ep_invalid_b_is_none():
    with pytest.raises(ValueError):
        levenshtein("abc", None)


def test_ep_invalid_a_too_long():
    a = "a" * 201
    with pytest.raises(ValueError):
        levenshtein(a, "abc", max_len=200)


def test_ep_invalid_b_too_long():
    # A4: len(b) > max_len -> invalid
    b = "b" * 201
    with pytest.raises(ValueError):
        levenshtein("abc", b, max_len=200)


# =======================
# EP - Valid input classes
# =======================

def test_ep_valid_empty_to_nonempty():
    assert levenshtein("", "abc") == 3


def test_ep_valid_nonempty_to_empty():
    assert levenshtein("abc", "") == 3


def test_ep_valid_identical_strings():
    assert levenshtein("same", "same") == 0


def test_ep_valid_single_insertion():
    assert levenshtein("ab", "abc") == 1


def test_ep_valid_single_deletion():
    # B4: deletion: "abc" -> "ab" (delete 'c')
    assert levenshtein("abc", "ab") == 1


def test_ep_valid_single_substitution():
    # B5: substitution: "cat" -> "cut" (a -> u)
    assert levenshtein("cat", "cut") == 1


def test_ep_valid_multiple_edits():
    # B6: multiple edits (classic example)
    assert levenshtein("kitten", "sitting") == 3


def test_ep_ignore_case_makes_equal():
    # B7: ignore_case changes the outcome
    assert levenshtein("ABC", "abc", ignore_case=False) == 3
    assert levenshtein("ABC", "abc", ignore_case=True) == 0
