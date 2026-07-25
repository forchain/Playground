def solution(string, m, n):
    # Length determines the modulus for all rotations.
    length = len(string)

    # Cumulative right-rotation offset; zero means the original string.
    offset = 0

    # Each turn alternates between Harry (odd) and Ron (even). There are
    # at most `length` possible offsets and 2 possible players, so the
    # combined state repeats within 2*length turns.
    for turns in range(1, 2 * length + 1):

        # Harry moves on odd turns using m; Ron moves on even turns using n.
        # The move is a right rotation, so it adds to the running offset and
        # wraps around at the string length.
        offset = (offset + (m if turns % 2 else n)) % length

        # Build the rotated string in O(length) time. When offset is zero,
        # the original string is already correct; otherwise the suffix of
        # length `offset` becomes the prefix.
        rotated = string[-offset:] + string[:-offset] if offset else string

        # The first turn that reproduces the original string is the answer.
        if rotated == string:
            return turns

    # The pigeonhole principle guarantees a repeat of (offset, parity), so
    # this path is unreachable for valid inputs.
    raise ValueError("有限旋转必然会回到原字符串")
