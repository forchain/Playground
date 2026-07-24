def solution(array: list[int], k: int) -> int:
    """
    Return the maximum possible sum after flipping at most k elements' signs.

    The greedy strategy: sort the array so the most negative values come
    first, then flip them one by one until either k operations are used or
    there are no more negative numbers to flip.  This is optimal because
    each flip of a negative value x increases the total by exactly 2*|x|,
    so we always want to flip the most negative (largest |x|) values first.
    """
    # Because the problem says "at most k" rather than "exactly k", each
    # element needs at most one flip, and flipping a non-negative number
    # would never increase the sum, so we skip it.
    values = sorted(array)

    # Greedily flip the k most negative values in sorted order.
    for i, value in enumerate(values):
        if k == 0 or value >= 0:
            # Either we have exhausted our k flips, or the current value
            # is already non-negative — no benefit to flipping it.
            break
        values[i] = -value  # x → -x increases sum by 2*|x|
        k -= 1

    return sum(values)
