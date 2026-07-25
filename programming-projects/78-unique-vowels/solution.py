def solution(array_str, n):
    # The universe of vowels is fixed to {a, e, i, o, u}. Representing it as
    # a set makes membership testing and intersection average O(1).
    vowels = set("aeiou")  # distinct vowel alphabet

    # For each string, build the set of distinct characters, intersect it with
    # the vowel set, and count the string only when the intersection size is
    # exactly n. The generator expression inside sum avoids creating an extra list.
    return sum(1 for text in array_str if len(set(text) & vowels) == n)
