from collections import Counter


def solution(s):
    """
    Return the sum of ASCII values of characters that appear exactly once in s.

    A two-pass approach:
      1. Count how many times each character occurs.
      2. Add the ASCII code (ord) of each character whose count == 1.
    """
    # Count occurrences of every character in a single pass.
    counts = Counter(s)

    # Accumulate ord(ch) only for characters that are unique (count == 1).
    return sum(ord(ch) for ch, count in counts.items() if count == 1)
