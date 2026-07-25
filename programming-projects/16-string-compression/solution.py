def solution(s):
    # Build the compressed result as a list of fragments, then join once at the end.
    # `start` marks the first index of the current run of identical characters.
    result, start = [], 0
    for i in range(1, len(s) + 1):
        # A run ends when we hit the string boundary or encounter a different character.
        if i == len(s) or s[i] != s[start]:
            count = i - start
            # Follow the written rule: omit the count for a single character.
            result.append(s[start] + (str(count) if count > 1 else ''))
            start = i
    return ''.join(result)
