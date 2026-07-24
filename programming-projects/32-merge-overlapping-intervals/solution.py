def solution(intervals: list[list[int]]) -> list[list[int]]:
    """Merge all overlapping (or touching) closed intervals."""
    # Empty input: nothing to merge.
    if not intervals:
        return []

    # Sort by start coordinate so that any interval that could overlap
    # with the current merged segment appears consecutively.
    ordered = sorted(intervals)

    # Seed the result with a copy of the first interval so that later
    # updates to merged[-1] do not mutate the caller's data.
    merged = [ordered[0].copy()]

    # Scan forward; each interval either extends the last merged segment
    # or starts a new one.
    for start, end in ordered[1:]:
        # Overlap exists when the current start does not exceed the
        # last segment's end (touching at an endpoint counts as overlap).
        if start <= merged[-1][1]:
            # Extend the last segment to cover the union of the two.
            # Taking the max of both ends is sufficient because starts
            # are already ordered non-decreasingly.
            merged[-1][1] = max(merged[-1][1], end)
        else:
            # Gap found; finalise the current segment and begin a new one.
            merged.append([start, end])

    return merged
