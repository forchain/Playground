def solution(s1, s2):
    # Rotation preserves length; mismatch here means s2 can never be a rotation.
    if len(s1) != len(s2):
        return -1

    # Search each non-empty left rotation and return its cut length.
    # cut = k means s1 is left-rotated by k characters (0 < k <= n).
    for cut in range(1, len(s1) + 1):
        # s1[cut:]  = suffix after the cut
        # s1[:cut]  = prefix that moves to the end
        # Concatenating them yields s1 left-rotated by `cut` positions.
        if s1[cut:] + s1[:cut] == s2:
            return cut
    return -1
