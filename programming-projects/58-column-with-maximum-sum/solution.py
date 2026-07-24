def max_sum_column(values: list[int], width: int) -> int:
    # One accumulator bucket per column; all start at 0.
    sums = [0] * width
    # Each element belongs to exactly one column: the one with
    # index % width. Accumulate into the matching bucket.
    for index, value in enumerate(values):
        sums[index % width] += value
    # list.index returns the first (smallest) position of the
    # maximum value, satisfying the tie-breaking requirement.
    # Adding 1 converts from 0-indexed to the required 1-indexed column number.
    return sums.index(max(sums)) + 1
