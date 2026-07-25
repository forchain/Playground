def solution(array: list[int]) -> int:
    """Return the length of the longest strictly increasing then strictly decreasing subsequence."""
    n = len(array)
    if n == 0:
        return 0

    # inc[i] = length of the longest strictly increasing subsequence
    # ending at index i (the peak is included as the last element of the increasing part).
    inc = [1] * n
    # dec[i] = length of the longest strictly decreasing subsequence
    # starting at index i (the peak is included as the first element of the decreasing part).
    dec = [1] * n

    # Forward pass: compute inc[i] for every position i.
    # For each i, look back at all earlier positions j.
    # If array[j] < array[i], we can extend the increasing subsequence that ended at j.
    for i in range(n):
        for j in range(i):
            if array[j] < array[i]:
                inc[i] = max(inc[i], inc[j] + 1)

    # Backward pass: compute dec[i] for every position i.
    # For each i, look ahead at all later positions j.
    # If array[j] < array[i], we can extend the decreasing subsequence that started at j.
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if array[j] < array[i]:
                dec[i] = max(dec[i], dec[j] + 1)

    # The peak belongs to both halves, so subtract 1 to avoid double-counting it.
    return max(inc[i] + dec[i] - 1 for i in range(n))
