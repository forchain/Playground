def solution(s: str) -> int:
    """
    Return the length of the longest proper prefix that is also a suffix,
    under the constraint that the two occurrences do not overlap.
    """
    # prefix[i] stores the length of the longest proper border of the
    # substring s[0..i] (i.e., the longest prefix that is also a suffix
    # of s[0..i]).  This is the classic KMP prefix function.
    prefix = [0] * len(s)

    # `matched` is the current border length while scanning s left-to-right.
    # Invariant: s[0:matched] == s[i-matched+1:i+1] for the previous position.
    matched = 0
    for i in range(1, len(s)):
        # Mismatch: follow the failure link (the core of KMP) to the next
        # shorter border that might match at this position.
        while matched and s[i] != s[matched]:
            matched = prefix[matched - 1]
        # If characters match, extend the current border by one.
        if s[i] == s[matched]:
            matched += 1
        # Record the border length for this position.
        prefix[i] = matched

    # The longest border of the entire string lives at prefix[-1].
    length = prefix[-1] if s else 0

    # Walk the failure-link chain to find the first border that does NOT
    # overlap with the suffix.  Overlap occurs exactly when 2*length > n,
    # because the prefix occupies positions [0, length-1] and the suffix
    # occupies [n-length, n-1]; they intersect iff length > n - length.
    while length * 2 > len(s):
        length = prefix[length - 1]
    return length
