def solution(n, arr):
    # Trivial case: a sequence of length 0 or 1 is already a valid zigzag.
    if n < 2:
        return n

    # up   = longest zigzag length ending with a "rise"   (last diff > 0)
    # down = longest zigzag length ending with a "fall"   (last diff < 0)
    # Both start at 1 because any single element alone forms a length-1 zigzag.
    up = down = 1

    # Scan all adjacent pairs; each pair reveals whether the direction at
    # this step is a rise or a fall. The key invariant:
    #   - up   can only be extended from a sequence that ended with a fall.
    #   - down can only be extended from a sequence that ended with a rise.
    for previous, current in zip(arr, arr[1:]):
        if current > previous:
            # A rise can only attach to a sequence whose last step was a fall.
            up = down + 1
        elif current < previous:
            # A fall can only attach to a sequence whose last step was a rise.
            down = up + 1
        # If current == previous, the diff is zero — no direction change,
        # so neither up nor down can be extended; skip silently.

    # The answer is the longer of the two directional states seen so far.
    return max(up, down)
