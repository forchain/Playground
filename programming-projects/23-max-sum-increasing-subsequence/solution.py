def solution(array: list[int]) -> int:
    """Return the maximum sum of a strictly increasing subsequence."""
    # Empty input: no elements to choose from.
    if not array:
        return 0

    # dp[i] holds the best sum for an increasing subsequence that ends at
    # index i. Starting with array[i] itself (the single-element subsequence)
    # is the baseline; any longer subsequence must extend from a prior j.
    dp = array.copy()

    # For each position i, look back at all earlier positions j.
    # If array[j] < array[i] we can legally append array[i] to the
    # subsequence ending at j, giving sum dp[j] + array[i].
    for i in range(len(array)):
        for j in range(i):
            if array[j] < array[i]:
                # Either keep the current best for i, or extend from j.
                dp[i] = max(dp[i], dp[j] + array[i])

    # The optimal subsequence ends somewhere; take the best over all i.
    return max(dp)
