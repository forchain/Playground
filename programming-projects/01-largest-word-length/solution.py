def solution(s):
    # split() treats any consecutive whitespace as one separator,
    # returning a list of word tokens. With default=0, max() returns
    # 0 for an empty list instead of raising ValueError.
    return max((len(word) for word in s.split()), default=0)
