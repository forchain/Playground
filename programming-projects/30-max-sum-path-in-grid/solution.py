def solution(grid: list[list[int]]) -> int:
    """Return the maximum sum of a path from the top-left corner to the
    bottom-right corner, moving only right or down each step."""
    # Empty grid or empty first row has no valid path.
    if not grid or not grid[0]:
        return 0

    # dp[col] holds the best sum to reach the cell in the current row
    # at column `col`.  Initialise with -inf to represent "unreachable"
    # except for the top-left origin which we seed with 0.
    dp = [float("-inf")] * len(grid[0])
    dp[0] = 0

    for row in grid:
        for col, value in enumerate(row):
            # before this iteration, dp[col] still stores the sum that
            # came from *above* (the previous row).  dp[col-1] has already
            # been updated this row, so it represents the path from the
            # *left* neighbour.  Take the better of the two and add the
            # current cell's value.
            from_left = dp[col - 1] if col else float("-inf")
            dp[col] = max(dp[col], from_left) + value

    return int(dp[-1])
