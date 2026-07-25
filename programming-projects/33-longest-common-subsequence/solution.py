def solution(s1: str, s2: str) -> int:
    """Return the length of the longest common subsequence of two strings."""
    # Use the shorter string as the column (s2) to minimise the 1-D dp array.
    if len(s1) < len(s2):
        s1, s2 = s2, s1

    # dp[j] holds the LCS length for s1[:current_i] vs s2[:j].
    # Index 0 is the empty-prefix column, always 0.
    dp = [0] * (len(s2) + 1)

    for char1 in s1:
        # diagonal holds dp[j-1] from the previous row (the "upper-left"
        # cell in the full 2-D table). It is reset at the start of each row.
        diagonal = 0
        for j, char2 in enumerate(s2, 1):
            # Save the old value of dp[j] — this is dp[j] from the previous
            # row, i.e. the "above" cell. It becomes the diagonal for the next
            # column (j+1) in the current row.
            old = dp[j]
            if char1 == char2:
                # Characters match: the LCS extends by one from the upper-left
                # result stored in `diagonal`.
                dp[j] = diagonal + 1
            else:
                # No match: carry forward the best of "skip char1" (dp[j],
                # same column previous row) and "skip char2" (dp[j-1],
                # current row, previous column).
                dp[j] = max(dp[j], dp[j - 1])
            diagonal = old
    return dp[-1]
