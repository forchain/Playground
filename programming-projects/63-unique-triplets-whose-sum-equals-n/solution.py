def count_unique_triplets(values: list[int], target: int) -> int:
    # Sorting turns the "find a pair with a given sum" subproblem into a
    # two-pointer scan, avoiding an O(n^2) hash-based search.
    ordered = sorted(values)

    # Store canonical value triples so that different index permutations of
    # the same three numbers are counted only once.
    found = set()

    # Fix the smallest element of the triplet. The other two must lie to
    # its right, so we shrink the search space as `first` advances.
    for first in range(len(ordered) - 2):
        left, right = first + 1, len(ordered) - 1

        # Two-pointer scan: because the slice is sorted, moving `left` up
        # increases the sum and moving `right` down decreases it.
        while left < right:
            total = ordered[first] + ordered[left] + ordered[right]
            if total == target:
                found.add((ordered[first], ordered[left], ordered[right]))
                # Skip past the current pair; duplicates in value will be
                # collapsed by the set, but advancing both pointers keeps
                # the scan O(n) overall.
                left += 1
                right -= 1
            elif total < target:
                left += 1
            else:
                right -= 1

    return len(found)
