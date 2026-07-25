def solution(s: str) -> int:
    """返回最长回文子序列的长度。"""
    n = len(s)
    if n == 0:
        return 0

    # Each single character is a palindrome of length 1; dp[i] holds the
    # answer for the interval whose right endpoint is i and left endpoint
    # is the current `left` being processed.
    dp = [1] * n

    # Iterate `left` from right to left so that dp[right-1] (the "inner"
    # subproblem when s[left] != s[right]) has already been computed.
    for left in range(n - 2, -1, -1):
        # `diagonal` stores dp[left+1][right-1] from the previous
        # outer iteration — i.e., the top-left cell of the current
        # 2-D subproblem matrix. It is updated each inner-loop step.
        diagonal = 0
        for right in range(left + 1, n):
            # Save the value that belongs one row above and one column
            # left of the current cell; it becomes the next `diagonal`.
            old = dp[right]

            if s[left] == s[right]:
                # Both ends can be used: answer is inner subproblem + 2.
                dp[right] = diagonal + 2
            else:
                # Cannot use both ends simultaneously: drop one side.
                # dp[right]   = drop left  (already computed this row)
                # dp[right-1] = drop right (computed in previous column)
                dp[right] = max(dp[right], dp[right - 1])

            diagonal = old

    return dp[-1]
