from math import factorial

def solution(n: int, k: int) -> str:
    """Return the k-th lexicographic permutation of [1..n] (k is 1-indexed)."""
    # Candidate digits in ascending order; we pick them one by one.
    numbers = [str(value) for value in range(1, n + 1)]
    # Convert to 0-based index so that divmod aligns with block boundaries.
    k -= 1
    result = []

    # At each step the remaining positions determine the block size.
    # For `remaining` positions there are (remaining-1)! permutations per
    # distinct leading digit, so we can locate the correct digit via division.
    for remaining in range(n, 0, -1):
        block_size = factorial(remaining - 1)
        # index tells us which candidate to pick; remainder becomes the
        # rank within that block for the next iteration.
        index, k = divmod(k, block_size)
        # Append the selected digit and remove it from the pool so it
        # cannot appear again in later positions.
        result.append(numbers.pop(index))
    return "".join(result)
