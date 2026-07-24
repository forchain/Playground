def count_fair_removals(weights: list[int]) -> int:
    # Precompute the sum of elements at even and odd positions in the
    # original array, so each candidate deletion can be evaluated in O(1).
    total_even = sum(weights[::2])
    total_odd = sum(weights[1::2])

    # left_even / left_odd: cumulative sums of the already-visited prefix.
    # answer: number of indices whose removal makes the remaining sums equal.
    left_even = left_odd = answer = 0

    for index, weight in enumerate(weights):
        # After removing weights[index], every element to its right shifts
        # one position left, flipping its parity: original evens become
        # odds and vice versa.  Therefore the "right half" contribution to
        # the new even positions is the original odd sum of that suffix.
        #
        # right_even = original even-sum of suffix minus current element
        #   (current element is part of total_even only if index is even).
        # right_odd  = original odd-sum of suffix minus current element
        #   (current element is part of total_odd only if index is odd).
        right_even = total_even - left_even - (weight if index % 2 == 0 else 0)
        right_odd = total_odd - left_odd - (weight if index % 2 else 0)

        # New even-sum = left_even (unchanged) + right_odd (flipped).
        # New odd-sum  = left_odd  (unchanged) + right_even (flipped).
        if left_even + right_odd == left_odd + right_even:
            answer += 1

        # Grow the prefix by the current element, classified by its parity.
        if index % 2 == 0:
            left_even += weight
        else:
            left_odd += weight

    return answer
