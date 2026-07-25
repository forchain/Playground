def solution(s):
    # Pre-computed set for O(1) membership checks; covers both cases.
    vowels = set('aeiouAEIOU')
    # Filter: keep ch only if it is NOT a vowel.
    # The generator yields characters in original order, preserving
    # spaces and punctuation verbatim.
    return ''.join(ch for ch in s if ch not in vowels)
