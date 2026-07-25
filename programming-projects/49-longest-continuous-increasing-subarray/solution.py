def longest_increasing_subarray(values: list[int]) -> int:
    """
    Return the length of the longest contiguous strictly increasing subarray.

    We track two lengths simultaneously as we scan once from left to right:
    - `current`: length of the increasing run ending at the current position.
    - `best`: longest run seen anywhere in the array so far.

    When the sequence breaks (values[i] <= values[i-1]), current resets to 1
    because the subarray starting at i has length 1 by definition.
    """
    best = current = 1
    for index in range(1, len(values)):
        # Extend the current run if the sequence is still rising;
        # otherwise restart from 1 (the element at `index` alone).
        current = current + 1 if values[index] > values[index - 1] else 1
        best = max(best, current)
    return best
