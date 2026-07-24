def solution(nums: list[int]) -> int:
    """Return the minimum number of splits needed to make the sequence non-decreasing."""
    operations = 0
    # The rightmost element is already in its final position; it sets the
    # upper bound for every element to its left.
    upper_bound = nums[-1]

    # Scan right-to-left; each element must not exceed the current upper_bound.
    # If it does, we must split it into at least `parts` pieces.
    for value in reversed(nums[:-1]):
        # Smallest integer `parts` such that value/parts <= upper_bound,
        # i.e. parts >= value / upper_bound, which is ceil(value / upper_bound).
        # Formula (value + upper_bound - 1) // upper_bound avoids floating point.
        parts = (value + upper_bound - 1) // upper_bound
        # Each split creates one extra element, so `parts - 1` operations.
        operations += parts - 1
        # Distribute value as evenly as possible: each part ≈ value/parts.
        # The leftmost part has value floor(value/parts) and becomes the new
        # upper bound for elements further to the left.  This choice maximises
        # the leftmost part (hence the loosest possible bound for the prefix),
        # ensuring no extra splits are forced prematurely.
        upper_bound = value // parts

    return operations
