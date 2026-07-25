def compress_string(chars: str) -> str:
    # Count occurrences of each character.
    # Python dict preserves insertion order, which matches the problem's
    # requirement to output characters in their first-appearance order.
    counts = {}
    for char in chars:
        counts[char] = counts.get(char, 0) + 1

    # Build output fragments from the ordered counts table.
    parts = []
    for char in counts:  # dict preserves first-seen order (Python 3.7+)
        # Rule: single occurrence -> character only; n >= 2 -> character + str(n).
        parts.append(char if counts[char] == 1 else char + str(counts[char]))
    return ''.join(parts)
