def solution(n, arr):
    # Two-pointers: left scans the smallest end, right scans the largest end.
    left, right, result = 0, n - 1, []

    # Keep pulling until the two pointers cross.
    while left <= right:
        # Always take the current largest (right end of the sorted array).
        result.append(arr[right])
        right -= 1

        # After removing the largest, there may still be elements left.
        # If so, also take the current smallest (left end) to interleave.
        if left <= right:
            result.append(arr[left])
            left += 1

    # Convert the list of integers to a space-separated string.
    return ' '.join(map(str, result))
