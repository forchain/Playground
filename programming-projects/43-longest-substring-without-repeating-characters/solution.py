def solution(s: str) -> int:
    """Return the length of the longest substring without repeating characters."""
    # last_seen[char] = most recent index where char was observed
    last_seen = {}
    # left: start index of the current valid window; answer: max length seen
    left = answer = 0
    for right, char in enumerate(s):
        # Only shrink the window when char was seen inside the current window.
        # last_seen[char] >= left means the previous occurrence is still present,
        # so we must move left just past it to restore uniqueness.
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        # Record the latest (rightmost) position of char.
        last_seen[char] = right
        # Length of the current window; update the running maximum.
        answer = max(answer, right - left + 1)
    return answer
