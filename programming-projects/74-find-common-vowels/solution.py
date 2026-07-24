def solution(string1, string2):
    # Build membership sets for both strings so that existence tests
    # become average-O(1) lookups instead of linear scans.
    first, second = set(string1), set(string2)

    # Iterate over the fixed vowel alphabet in ascending order, keeping
    # only vowels present in both sets. This naturally yields a sorted,
    # deduplicated result without extra post-processing.
    return "".join(vowel for vowel in "aeiou" if vowel in first and vowel in second)
