from collections import defaultdict

def solution(s):
    # Total distinct characters we need to collect in a window.
    required = len(set(s))
    # counts[c] = how many times c appears in the current window.
    counts = defaultdict(int)
    # Number of distinct characters currently present in the window.
    formed = 0
    # Left boundary of the sliding window.
    left = 0
    # Best window length found so far; start with "infinity".
    best = len(s) + 1

    # Expand the window by moving `right` from left to right.
    for right, ch in enumerate(s):
        counts[ch] += 1
        # A character contributes a new distinct type only the first time
        # it enters the window (count goes 0 -> 1).
        if counts[ch] == 1:
            formed += 1

        # When the window already covers all required distinct characters,
        # try to shrink it from the left as much as possible while staying valid.
        while formed == required:
            best = min(best, right - left + 1)
            # Remove s[left] from the window.
            counts[s[left]] -= 1
            # If that character's count drops to zero, we lost a distinct type;
            # the window is no longer valid and we must stop shrinking.
            if counts[s[left]] == 0:
                formed -= 1
            left += 1

    return best
