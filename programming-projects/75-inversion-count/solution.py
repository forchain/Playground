def solution(n, arr):
    # Work on a snapshot of the first n elements so trailing items in arr
    # cannot affect the count.
    values = list(arr[:n])

    def sort_count(left, right):
        # Recursively sort values[left:right] and count inversions inside
        # this segment, including split pairs created across the midpoint.
        if right - left <= 1:
            return 0
        middle = (left + right) // 2          # split point between halves
        count = sort_count(left, middle) + sort_count(middle, right)  # internal inversions
        merged, i, j = [], left, middle       # output buffer and two pointers
        while i < middle and j < right:       # merge until one half is exhausted
            if values[i] <= values[j]:
                merged.append(values[i]); i += 1
            else:
                merged.append(values[j]); j += 1
                # Every remaining element in the left half is greater than
                # the right element just placed, so add all of them at once.
                count += middle - i
        merged.extend(values[i:middle]); merged.extend(values[j:right])  # drain remainder
        values[left:right] = merged           # write the sorted segment back
        return count

    return sort_count(0, len(values))
