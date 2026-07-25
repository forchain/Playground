def compare_and_merge(first: str, second: str) -> str:
    # Two pointers scan both strings left to right; each advances
    # only when the corresponding character has been consumed.
    i = j = 0
    result = []

    # Merge phase: pick the smaller leading character each step.
    # When characters are equal, first wins (per problem rule).
    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            result.append(first[i]); i += 1
        else:
            result.append(second[j]); j += 1

    # At least one string is exhausted. Append whatever remains;
    # the other slice is empty when its pointer reached the end.
    result.append(first[i:])
    result.append(second[j:])

    # Flatten the list of fragments into the final string.
    return ''.join(result)
