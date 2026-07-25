def count_subarrays(values: list[int], target: int) -> int:
    # Base case: the empty prefix (before the first element) has sum 0.
    # This accounts for subarrays that start at index 0.
    seen = {0: 1}

    prefix = 0   # cumulative sum up to the current position
    answer = 0   # total count of subarrays with sum equal to target

    for value in values:
        prefix += value

        # If a previous prefix sum was (prefix - target), then the subarray
        # ending at the current index has sum exactly `target`.
        # Add however many times that value has appeared to our answer.
        answer += seen.get(prefix - target, 0)

        # Record the current prefix sum so it can serve as a left endpoint
        # for future subarrays.
        seen[prefix] = seen.get(prefix, 0) + 1

    return answer
