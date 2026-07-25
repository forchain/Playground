def solution(n, arr):
    # Boyer-Moore majority vote: a candidate survives only when
    # paired with a different element; when balance hits zero we
    # know all previous elements have cancelled out and the current
    # element becomes the new potential majority.
    candidate, balance = None, 0
    for value in arr:
        if balance == 0:
            # All previous votes have cancelled; start fresh with
            # the current element as the new candidate.
            candidate = value
        # Increment balance when the current vote matches the
        # candidate, decrement otherwise. This is equivalent to
        # cancelling one candidate vote with one non-candidate vote.
        balance += 1 if value == candidate else -1

    # Boyer-Moore yields a candidate that is *guaranteed* to be
    # the majority only when a majority exists. When no majority
    # is present, any element may survive the first pass, so a
    # second pass is mandatory to verify the actual count.
    return candidate if arr.count(candidate) > n // 2 else -1
