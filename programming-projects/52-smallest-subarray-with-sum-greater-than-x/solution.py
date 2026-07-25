def smallest_subarray_over(values: list[int], target: int) -> int:
    from collections import deque

    # prefix[i] is the sum of the first i elements;
    # the sum of subarray [left, right] is prefix[right+1] - prefix[left].
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)

    # Tracks the best (shortest) window length found so far.
    # Initialized to n+1 so any valid window improves it.
    best = len(values) + 1
    candidates = deque()

    # Scan all right endpoints; `right` is the index in `prefix`
    # (i.e. one past the last included element in the subarray).
    for right, current in enumerate(prefix):
        # Evict the earliest candidate as long as it forms a window
        # whose sum exceeds `target`.  Each eviction records a
        # candidate window and tightens the answer, and a later left
        # endpoint can only yield a shorter window.
        while candidates and current - prefix[candidates[0]] > target:
            best = min(best, right - candidates.popleft())

        # Before adding `right` as a new candidate, discard from the
        # back any index whose prefix sum is greater-than-or-equal to
        # the current one: it is strictly dominated — it appears no
        # earlier and its prefix sum is at least as large, so it can
        # never yield a better (shorter or higher-sum) window for any
        # future right endpoint.
        while candidates and prefix[candidates[-1]] >= current:
            candidates.pop()
        candidates.append(right)

    # If no valid window was found, `best` still equals n+1.
    return best if best <= len(values) else 0
