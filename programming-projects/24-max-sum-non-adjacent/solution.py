def solution(array: list[int]) -> int:
    """Return the maximum sum of a non-adjacent subset; 0 if all are negative."""
    # skip: best sum so far where the previous element was NOT taken.
    # take: best sum so far where the previous element WAS taken.
    skip = take = 0
    for value in array:
        # New take must follow a "skipped" previous element.
        # New skip is the better of the two previous states.
        skip, take = max(skip, take), skip + value
    return max(skip, take)
