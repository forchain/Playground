def solution(s: str) -> int:
    """
    Returns the length of the longest substring that appears at least twice
    without overlap in string s.

    A DP table dp[i][j] stores the length of the longest common suffix
    ending at positions i-1 and j-1 in s.  The overlap constraint is
    enforced by cutting off the length at j-i (the distance between the
    two ending positions).  The answer is the maximum value stored.
    """
    n = len(s)
    # dp[i][j] = longest suffix length ending at s[i-1] and s[j-1]
    # Extra row/column at index 0 is padding so that dp[i-1][j-1] is always valid.
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    answer = 0

    # i is the rightmost index of the left occurrence; j is the rightmost
    # index of the right occurrence.  Starting j at i+1 guarantees
    # the two occurrences do not overlap.
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            if s[i - 1] == s[j - 1]:
                # Extend the previous suffix by one, but cap the length at
                # j-i so that the two occurrences never touch or cross.
                dp[i][j] = min(dp[i - 1][j - 1] + 1, j - i)
                answer = max(answer, dp[i][j])

    return answer
