def solution(arr: list[int]) -> int:
    """Return the maximum possible sum of segment maxima after partitioning."""
    if not arr:
        return 0

    # Sum of all positive elements: each positive element is best kept in its
    # own segment so it contributes its full value to the total. A non-positive
    # element never increases a segment's maximum when attached to a positive
    # segment, so the optimal total is exactly the sum of all positives.
    positive_sum = sum(value for value in arr if value > 0)

    # If there is at least one positive, the answer is their sum.
    # Otherwise every partition has a non-positive maximum; picking the single
    # segment (the whole array) gives the least negative result.
    return positive_sum if positive_sum else max(arr)
