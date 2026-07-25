def solution(n, arr):
    # Sum of the complete consecutive sequence 1..n+1 using the
    # arithmetic-series formula: S = count * (first + last) / 2,
    # where count = n+1, first = 1, last = n+1.
    expected = (n + 1) * (n + 2) // 2
    return expected - sum(arr)
