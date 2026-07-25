def solution(array: list[int]) -> int:
    """Return the maximum sum of a non-empty contiguous subarray in a circular array."""
    # Initialise running and global max/min values at the first element,
    # and accumulate the total sum simultaneously.
    total = array[0]
    max_ending = min_ending = array[0]
    max_sum = min_sum = array[0]
    for value in array[1:]:
        # Kadane recurrence: extend the current subarray or start fresh from here.
        max_ending = max(value, max_ending + value)
        min_ending = min(value, min_ending + value)
        # Keep the best (maximum) and worst (minimum) subarray sums seen so far.
        max_sum = max(max_sum, max_ending)
        min_sum = min(min_sum, min_ending)
        total += value
    # If max_sum < 0 all elements are negative; falling through to
    # total - min_sum would incorrectly pick an empty subarray (sum 0),
    # so we must return the plain Kadane result (max_sum) in this case.
    return max_sum if max_sum < 0 else max(max_sum, total - min_sum)
