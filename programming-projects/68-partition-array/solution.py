def solution(n, arr):
    """Return the smallest index whose value equals the product of all other elements.

    Iterates over each candidate index in order and computes the product of
    every other element. The first match is returned; if none exists, -1.
    """

    # Defensive copy: only the first n entries participate in the problem.
    # Extra trailing items in arr are ignored per the problem statement.
    values = arr[:n]

    # Try each index as the partition point, in increasing order.
    for chosen in range(n):
        # Recompute the product of all elements except the chosen one.
        # Resetting to 1 for each candidate keeps the logic self-contained.
        product = 1

        for i, value in enumerate(values):
            if i != chosen:
                # Include every element whose position is not the candidate.
                product *= value

        # The first candidate that satisfies the condition is the answer
        # because we scan from left to right.
        if product == values[chosen]:
            return chosen

    # No index makes the chosen value equal to the product of the rest.
    return -1
