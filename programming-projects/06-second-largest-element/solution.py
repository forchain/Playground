def solution(n, arr):
    # `largest` holds the maximum seen so far; `second` holds the largest
    # value that is strictly less than `largest`. Both start as None so
    # that the first element unconditionally initializes `largest`.
    largest = second = None

    for value in arr:
        if largest is None or value > largest:
            # A new maximum found: the old largest (if any) becomes the
            # second largest, and `value` becomes the new largest.
            # Only perform the handoff when `value` differs from the old
            # largest -- otherwise `value` is a duplicate maximum and
            # should not disturb `second`.
            if value != largest:
                second, largest = largest, value
        elif value != largest and (second is None or value > second):
            # `value` is not the maximum but is a candidate for second:
            # it must be distinct from `largest` and strictly larger than
            # any previously seen second candidate (or no candidate exists).
            second = value

    # If `second` was never updated, all elements were identical.
    return -1 if second is None else second
