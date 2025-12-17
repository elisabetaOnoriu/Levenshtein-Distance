import pytest
from src.levenshtein_distance import levenshtein


# ==========================
# BVA for max_len constraint
# ==========================

def test_bva_a_length_at_max_is_allowed():
    # Boundary: len(a) == max_len should be OK
    a = "a" * 200
    assert levenshtein(a, a, max_len=200) == 0


def test_bva_a_length_just_over_max_is_rejected():
    # Boundary + 1: len(a) == max_len + 1 should raise
    a = "a" * 201
    with pytest.raises(ValueError):
        levenshtein(a, "x", max_len=200)


def test_bva_b_length_at_max_is_allowed():
    # Boundary: len(b) == max_len should be OK
    b = "b" * 200
    assert levenshtein(b, b, max_len=200) == 0


def test_bva_b_length_just_over_max_is_rejected():
    # Boundary + 1: len(b) == max_len + 1 should raise
    b = "b" * 201
    with pytest.raises(ValueError):
        levenshtein("x", b, max_len=200)


# ==========================
# BVA for empty/small strings
# ==========================

def test_bva_empty_vs_empty():
    # Boundary: both empty (length 0)
    assert levenshtein("", "") == 0


def test_bva_empty_vs_one_char():
    # Boundary: length 0 vs length 1
    assert levenshtein("", "a") == 1


def test_bva_one_char_vs_empty():
    # Boundary: length 1 vs length 0
    assert levenshtein("a", "") == 1


def test_bva_one_char_vs_one_char_equal():
    # Boundary: length 1 vs length 1 (same)
    assert levenshtein("a", "a") == 0


def test_bva_one_char_vs_one_char_diff():
    # Boundary: length 1 vs length 1 (different)
    assert levenshtein("a", "b") == 1
