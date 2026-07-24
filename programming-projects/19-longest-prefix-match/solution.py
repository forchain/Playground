def solution(s1, s2):
    """
    Return the longest common prefix of two strings.

    Scans both strings left-to-right in a single pass; the first position
    where the characters differ is the end of the common prefix.
    """
    index = 0
    # Loop while both indices are in bounds and characters match.
    # index stops at the first mismatch or when the shorter string ends.
    while index < min(len(s1), len(s2)) and s1[index] == s2[index]:
        index += 1
    # Slice up to (but not including) the first differing position.
    return s1[:index]
