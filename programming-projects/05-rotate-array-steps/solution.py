def solution(n, arr, k):
    if not arr:          # Empty array: nothing to rotate.
        return []
    k %= len(arr)        # Normalize k; full-cycle rotations cancel out.
    # Slice and concatenate: last k elements lead, the rest follows.
    # When k == 0 the ternary short-circuits to a copy of the whole array.
    return arr[-k:] + arr[:-k] if k else arr[:]
