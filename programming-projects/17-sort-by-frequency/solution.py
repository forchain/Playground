from collections import Counter

def solution(n, arr):
    # Count how many times each value appears in the array.
    # O(n) time, O(k) space where k is the number of distinct values.
    counts = Counter(arr)

    # Sort by (-frequency, value):
    #   - Negative frequency makes higher counts come first  (descending freq).
    #   - Ties are broken by raw value ascending (smaller value first).
    return sorted(arr, key=lambda value: (-counts[value], value))
