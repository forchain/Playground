def solution(s):
    # Seed with the first digit; a valid decreasing substring always
    # contains at least one character, so starting here is safe.
    best = running = int(s[0])

    # Scan adjacent pairs: (previous digit, current digit).
    # The zip produces n-1 pairs for a string of length n.
    for previous, current in zip(s, s[1:]):
        digit = int(current)

        # If strictly decreasing, extend the current substring.
        # Otherwise, the decreasing chain is broken; start fresh
        # from the current digit (a single-char substring).
        running = running + digit if previous > current else digit

        # After each update, record the best sum seen so far.
        best = max(best, running)

    return best
