def min_subarray_length(values: list[int]) -> int:
    # Global extremes; when all elements are equal the whole array qualifies.
    low, high = min(values), max(values)
    if low == high:
        return 1

    # Most recent indices where each extreme was seen; -1 means "not seen yet".
    last_low = last_high = -1
    # Upper bound on answer is the full array length.
    answer = len(values)

    for index, value in enumerate(values):
        # Update the last-seen position for whichever extreme matches.
        if value == low:
            last_low = index
        if value == high:
            last_high = index

        # Both extremes have been seen at least once.
        # The shortest subarray ending at `index` that contains both extremes
        # stretches from the earlier of the two positions to `index`.
        if last_low >= 0 and last_high >= 0:
            candidate = abs(last_low - last_high) + 1
            answer = min(answer, candidate)

    return answer
