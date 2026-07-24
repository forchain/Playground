def solution(n, arr):
    # Track the max/min product of subarrays ending at the previous
    # position, plus the global best seen so far.  Initialising all three
    # to arr[0] covers the single-element subarray case.
    max_here = min_here = answer = arr[0]

    for value in arr[1:]:
        # All products that can be formed by extending the previous
        # subarray (or starting a new one at `value`):
        #   1. value               – start fresh
        #   2. max_here * value    – extend the subarray with the
        #                             current max product (may be large
        #                             positive or small negative)
        #   3. min_here * value    – extend the subarray with the
        #                             current min product; this matters
        #                             because a negative min multiplied
        #                             by a negative value becomes large
        #                             positive, i.e. the "flip" case.
        candidates = (value, max_here * value, min_here * value)

        # After the flip, the roles of max and min swap for the next
        # iteration, which the simultaneous assignment handles correctly.
        max_here, min_here = max(candidates), min(candidates)

        # Keep the best product seen across all positions processed so far.
        answer = max(answer, max_here)

    return answer
