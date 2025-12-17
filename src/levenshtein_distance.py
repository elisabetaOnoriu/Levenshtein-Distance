from typing import Optional


def levenshtein(a: str, b: str, *, ignore_case: bool = False, max_len: int = 200) -> int:
    """
    Compute Levenshtein distance between two strings.

    Operations allowed (cost 1 each):
      - insertion
      - deletion
      - substitution

    Parameters:
      a, b: input strings (must not be None)
      ignore_case: if True, compare lowercased strings
      max_len: guardrail; if len(a) or len(b) exceeds this, raise ValueError

    Returns:
      Minimum number of edits needed to transform a into b.
    """
    if a is None or b is None:
        raise ValueError("Inputs must not be None")

    if ignore_case:
        a = a.lower()
        b = b.lower()

    if len(a) > max_len or len(b) > max_len:
        raise ValueError(f"Inputs exceed max_len={max_len}")

    # Shortcut: if one is empty
    if not a:
        return len(b)
    if not b:
        return len(a)

    # Make sure b is the shorter string to reduce memory (optional, but nice)
    if len(b) > len(a):
        a, b = b, a  # swap

    # prev[j] will represent dp[i-1][j]
    prev = list(range(len(b) + 1))  # dp[0][j] = j

    for i in range(1, len(a) + 1):
        # curr[0] = i  (dp[i][0] = i)
        curr = [i] + [0] * len(b)

        ai = a[i - 1]
        for j in range(1, len(b) + 1):
            bj = b[j - 1]
            cost = 0 if ai == bj else 1

            delete_cost = prev[j] + 1        # dp[i-1][j] + 1
            insert_cost = curr[j - 1] + 1    # dp[i][j-1] + 1
            replace_cost = prev[j - 1] + cost  # dp[i-1][j-1] + cost

            curr[j] = min(delete_cost, insert_cost, replace_cost)

        prev = curr

    return prev[len(b)]
