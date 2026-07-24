def solution(array: list[int]) -> int:
    """Return the minimum total cost to make all elements equal via unit increments/decrements."""
    # Empty array: no cost needed.
    if not array:
        return 0
    # Sort to place elements in order; the median is then directly accessible.
    ordered = sorted(array)
    # The sum of absolute deviations is minimized at any median.
    # For even-length arrays, the upper median (n//2) is chosen — any value
    # between the two middle elements yields the same minimum cost.
    median = ordered[len(ordered) // 2]
    return sum(abs(value - median) for value in ordered)
