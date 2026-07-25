def solution(matrix: list[list[int]]) -> int:
    """
    Returns the area of the largest rectangle containing only 1s in a
    binary matrix.  Each row is processed into a histogram of cumulative
    heights; a monotonic increasing stack then finds the largest rectangle
    in that histogram in O(m) time.
    """
    # Empty matrix or empty row → no rectangle possible.
    if not matrix or not matrix[0]:
        return 0

    # heights[c] holds the number of consecutive 1s ending at the current
    # row in column c.  Reset to 0 whenever a 0 is encountered.
    heights = [0] * len(matrix[0])
    answer = 0

    for row in matrix:
        # Update histogram heights: extend by 1 where row cell is 1,
        # collapse to 0 where row cell is 0.
        heights = [h + 1 if v == 1 else 0 for h, v in zip(heights, row)]

        # Monotonic increasing stack: indices whose heights are in
        # strictly increasing order from bottom to top of the stack.
        stack = []

        # Append a sentinel 0 so that every bar in the current histogram
        # is eventually popped and contributes to the answer.
        for i, height in enumerate(heights + [0]):
            # Pop bars taller than the current height; each popped bar
            # is the limiting (shortest) bar of its maximal rectangle.
            while stack and heights[stack[-1]] > height:
                h = heights[stack.pop()]
                # left boundary: one position to the right of the bar
                # now on top of the stack; if the stack is empty, the
                # rectangle stretches to the left edge (index 0).
                left = stack[-1] + 1 if stack else 0
                # width extends from `left` up to (but not including) i,
                # because heights[i] < h broke the increasing invariant.
                answer = max(answer, h * (i - left))
            stack.append(i)

    return answer
