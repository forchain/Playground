def balanced_word(word: str) -> int:
    # Odd length cannot be split into two equal halves.
    if len(word) % 2:
        return -1

    # Midpoint of the string; left and right are each half.
    middle = len(word) // 2

    # Helper: map each character to its alphabetical index (a->1, b->2, ...).
    # ord(ch) - ord('a') + 1 converts 'a' to 1, 'b' to 2, etc.
    value = lambda part: sum(ord(ch) - ord('a') + 1 for ch in part)

    # Compare the sums of the left and right halves.
    # int(True) == 1, int(False) == 0.
    return int(value(word[:middle]) == value(word[middle:]))
