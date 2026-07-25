def solution(s):
    # Maps each character to its most recent index (i.e., the last
    # position where it appeared). When a duplicate is encountered,
    # this dict tells us exactly where the conflicting occurrence is.
    last_seen, left, best = {}, 0, 0

    for right, ch in enumerate(s):
        # If `ch` has been seen before and that occurrence lies inside
        # the current window (i.e., its index is >= `left`), then `ch`
        # is a duplicate within the window. We must slide `left` to the
        # position right after the previous `ch` so the window stays
        # clean.  Using `>=` (not `>`) is correct because `last_seen[ch]`
        # is the index of the conflicting character itself.
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1

        # Record the current (most recent) position of `ch`.
        last_seen[ch] = right

        # Window now spans [left, right]; its length is right-left+1.
        # Track the maximum length seen so far.
        best = max(best, right - left + 1)

    return best
