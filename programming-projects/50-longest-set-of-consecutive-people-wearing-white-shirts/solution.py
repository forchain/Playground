def longest_white_run(binary: str) -> int:
    # Total number of 1's available in the entire string; no swap can
    # create more consecutive 1's than this global supply.
    total_ones = binary.count('1')

    # Sliding window invariants:
    #   - zeros <= 1  (at most one 0 inside the window at any time)
    #   - left points to the first character of the current window
    #   - right is the current iteration index (inclusive)
    left = zeros = best = 0

    for right, char in enumerate(binary):
        # Expand window to include the new character.
        zeros += char == '0'

        # Shrink from the left until the window contains at most one 0.
        while zeros > 1:
            zeros -= binary[left] == '0'
            left += 1

        # A swap cannot manufacture new 1's; the window length is also
        # capped by the total number of 1's in the whole string.
        # Taking the minimum accounts for edge cases where the window
        # extends beyond the available supply of 1's.
        best = max(best, min(right - left + 1, total_ones))

    return best
