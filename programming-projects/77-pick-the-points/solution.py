def solution(numOfsets, arr):
    # Greedy strategy: process intervals in order of increasing right endpoint.
    # Whenever the current interval is not covered by the last selected point,
    # we must pick a new point; choosing the current right endpoint covers this
    # interval and leaves the maximum possible room for later intervals.
    segments = sorted(arr[:numOfsets], key=lambda segment: segment[1])  # sort intervals by right endpoint; slice limits input to the first numOfsets entries
    selected = None  # coordinate of the last chosen point; None means no point has been selected yet
    count = 0  # total number of selected points
    for start, end in segments:  # iterate intervals ordered by increasing right endpoint
        if selected is None or selected < start:  # current interval is not covered by the last chosen point
            selected = end  # place the point at the interval's right end to maximize coverage of future intervals
            count += 1  # one more point selected
    return count  # minimal number of points covering all intervals
