def solution(array: list[int]) -> int:
    """Return the minimum number of arbitrary swaps required to sort
    an array of distinct integers in ascending order.

    The algorithm treats the permutation induced by mapping each element
    to its sorted position, decomposes it into disjoint cycles, and adds
    (cycle_length - 1) for each cycle — the proven optimal count.
    """
    # Build a position lookup: value -> its index in the sorted array.
    # This tells us where every element "should go".
    target_positions = {value: i for i, value in enumerate(sorted(array))}

    # Track which indices have already been placed correctly so we
    # never start a new cycle from an already-visited position.
    visited = [False] * len(array)

    swaps = 0
    for start in range(len(array)):
        # Skip if already in place or already part of a processed cycle.
        if visited[start] or target_positions[array[start]] == start:
            continue

        # Walk the cycle that starts at `start`.  We follow the
        # "should-be" chain: from current index i we jump to the index
        # where the element currently at i ought to reside.
        cycle_size = 0
        i = start
        # A cycle of length m needs exactly m-1 swaps: each swap fixes
        # one element, and the last element is automatically correct.
        while not visited[i]:
            visited[i] = True
            # `array[i]` is the value sitting at position i; it belongs
            # at `target_positions[array[i]]` — jump there.
            i = target_positions[array[i]]
            cycle_size += 1
        swaps += cycle_size - 1
    return swaps
