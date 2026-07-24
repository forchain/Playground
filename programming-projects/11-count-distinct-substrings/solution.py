def solution(s):
    # Enumerate every non-empty contiguous interval [i, j).
    # A Python set stores only one copy of each distinct substring,
    # so len(set) directly gives the answer.
    return len({s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1)})
