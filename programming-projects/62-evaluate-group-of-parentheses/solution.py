def parentheses_score(text: str) -> int:
    # Stack: each entry holds the accumulated score for the current
    # nesting level.  The bottom entry (index 0) is the root scope.
    stack = [0]

    for char in text:
        if char == '(':
            # Enter a new nested scope; initialise its score to 0.
            stack.append(0)
        else:
            # Leaving the current scope: retrieve its final score.
            inside = stack.pop()
            if inside == 0:
                # Empty pair "()" contributes exactly 1.
                stack[-1] += 1
            else:
                # "(inside)" contributes twice the inner score.
                stack[-1] += 2 * inside

    # The root scope now holds the total score for the entire string.
    return stack[0]
