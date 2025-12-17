import pytest
from src.levenshtein import levenshtein


# =========================
# CEG - Effects: E1 (errors)
# =========================

def test_ceg_e1_a_is_none_raises():
    # C1 -> E1
    with pytest.raises(ValueError):
        levenshtein(None, "abc")


def test_ceg_e1_b_is_none_raises():
    # C2 -> E1
    with pytest.raises(ValueError):
        levenshtein("abc", None)


def test_ceg_e1_a_too_long_raises():
    # C3 -> E1
    a = "a" * 201
    with pytest.raises(ValueError):
        levenshtein(a, "x", max_len=200)


# ==============================
# CEG - Effects: E2/E3 (empty)
# ==============================

def test_ceg_e2_a_empty_returns_len_b():
    # C7 -> E2
    assert levenshtein("", "abcd") == 4


def test_ceg_e3_b_empty_returns_len_a():
    # C8 -> E3
    assert levenshtein("abcd", "") == 4


# ======================================
# CEG - Effects: E4 (equal after normalize)
# + also hits ignore_case branch (C5)
# ======================================

def test_ceg_e4_equal_after_ignore_case():
    # C5 + C6 -> E4
    assert levenshtein("ABC", "abc", ignore_case=True) == 0


# ======================================
# CEG - Effect: E5 (valid but different)
# + hits DP cost=0 and cost=1 branches (C10, C11)
# ======================================

def test_ceg_e5_different_hits_cost0_and_cost1():
    # Here, 'a' matches 'a' (cost=0 happens), and 'b' differs from 'c' (cost=1 happens)
    assert levenshtein("ab", "ac") == 1


# ======================================
# Extra coverage booster derived from causes:
# triggers swap branch (C9) and still returns correct result
# ======================================

def test_ceg_swap_branch_len_b_greater_than_len_a():
    # C9: len(b) > len(a) triggers internal swap optimization.
    # Distance should still be correct because Levenshtein is symmetric.
    assert levenshtein("a", "bbbb") == 4
