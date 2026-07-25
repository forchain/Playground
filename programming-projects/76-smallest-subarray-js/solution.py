def minSubarrayLength(n, arr):
    # Defensive copy: only the first n elements are part of the problem
    # instance, so ignore any trailing items in the input list.
    values = arr[:n]

    # The required subarray must contain at least one global minimum and
    # one global maximum, so identify those two target values first.
    minimum, maximum = min(values), max(values)

    # If every element is the same, any single-element subarray already
    # contains both the minimum and the maximum, so the answer is 1.
    if minimum == maximum:
        return 1

    # Start with the worst possible length (the whole array) and track the
    # most recent positions where each target value has been seen.
    answer, last_min, last_max = n, -1, -1

    # Single left-to-right scan: whenever both targets have appeared at
    # least once, the distance between their latest occurrences plus one
    # gives a candidate length for the shortest valid subarray ending near
    # the current position.
    for i, value in enumerate(values):
        if value == minimum:
            last_min = i
        if value == maximum:
            last_max = i
        if last_min != -1 and last_max != -1:
            # Both required values are now present somewhere up to index i;
            # the shortest such window uses their most recent occurrences.
            answer = min(answer, abs(last_min - last_max) + 1)
    return answer
