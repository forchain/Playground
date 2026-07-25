def solution(matrix: list[list[int]]) -> int:
    """
    Return the area of the largest all-1 square in a binary matrix.

    Uses a rolling one-dimensional DP array.  dp[j] holds the largest
    square side-length whose bottom-right corner is at (current_row, j).
    `diagonal` carries the top-left neighbour from the previous row,
    enabling the min(dp[col], dp[col-1], diagonal) recurrence without
    a second full row buffer.
    """
    if not matrix or not matrix[0]:
        return 0

    # m + 1 entries so that dp[col-1] is always valid (dp[0] stays 0).
    dp = [0] * (len(matrix[0]) + 1)
    best_side = 0

    for row in matrix:
        diagonal = 0  # Represents dp[i-1][j-1] before it gets overwritten.
        for col, value in enumerate(row, 1):
            # Snapshot of dp[col] BEFORE we overwrite it; this is the
            # value from the previous row (i-1, j) that we need later
            # as the "upper" neighbour when processing the next column.
            old = dp[col]

            if value == 1:
                # Current side = 1 (the cell itself) plus the smallest
                # side supported by the left, top, and top-left neighbours.
                # dp[col]  → left neighbour  (dp[i][j-1], already updated
                #             for the current row)
                # dp[col-1]→ top neighbour   (dp[i-1][j], from the previous
                #             row, not yet overwritten)
                # diagonal → top-left neighbour (dp[i-1][j-1])
                dp[col] = min(dp[col], dp[col - 1], diagonal) + 1
                best_side = max(best_side, dp[col])
            else:
                # A zero cell cannot end a square; reset to break any
                # ongoing square that would extend through this cell.
                dp[col] = 0

            # Advance diagonal: what was dp[i-1][j] becomes dp[i-1][j+1]
            # in the next iteration (i.e., the top-left neighbour for
            # the column to the right).
            diagonal = old

    return best_side * best_side
