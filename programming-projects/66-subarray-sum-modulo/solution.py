from bisect import bisect_left, bisect_right


def solution(n, m, arr):
    # Build the prefix-modulo sequence.  Each entry is the cumulative sum of
    # arr[0..i] taken modulo m, so any subarray sum can be written as
    # (prefix[j] - prefix[i]) mod m for some i < j.
    prefix_values = []
    prefix = 0
    for value in arr[:n]:
        prefix = (prefix + value) % m
        prefix_values.append(prefix)

    # Coordinate compression: Fenwick-tree indices must be dense integers,
    # so map every distinct prefix value (plus the sentinel 0) to a rank.
    coordinates = sorted(set([0] + prefix_values))
    # The BIT is 1-based internally; the extra slot simplifies traversal.
    tree = [0] * (len(coordinates) + 1)

    def add(index):
        # Increment the frequency at `index` and propagate to ancestors.
        index += 1
        while index < len(tree):
            tree[index] += 1
            index += index & -index

    def count_through(index):
        # Return the number of inserted prefix values whose rank is <= `index`.
        count = 0
        index += 1
        while index:
            count += tree[index]
            index -= index & -index
        return count

    def index_of_kth(k):
        """Return the compressed-coordinate rank of the k-th inserted prefix.

        k is 1-based.  This is the standard Fenwick-tree "find by order"
        walk: greedily jump to the largest prefix whose cumulative count is
        still strictly smaller than k.
        """
        index = 0
        # Start with the highest power of two not exceeding the tree size.
        step = 1 << (len(tree).bit_length() - 1)
        while step:
            candidate = index + step
            if candidate < len(tree) and tree[candidate] < k:
                index = candidate
                k -= tree[candidate]
            step >>= 1
        return index

    # Insert the sentinel prefix 0, representing the empty subarray before
    # the first element.
    add(bisect_left(coordinates, 0))
    inserted = 1
    answer = 0
    for prefix in prefix_values:
        # A subarray starting at index 0 has sum equal to the current prefix.
        answer = max(answer, prefix)

        # Count how many previously inserted prefixes are <= the current one.
        right = bisect_right(coordinates, prefix) - 1
        not_greater = count_through(right)

        if not_greater < inserted:
            # The (not_greater+1)-th smallest inserted prefix is the smallest
            # previous value strictly larger than `prefix`; subtracting it
            # yields the largest possible wrap-around modulo value.
            successor = coordinates[index_of_kth(not_greater + 1)]
            answer = max(answer, (prefix - successor) % m)

        # Record the current prefix so it can serve as a left endpoint later.
        add(bisect_left(coordinates, prefix))
        inserted += 1
    return answer
