def solution(n, items, bags):
    """Return True iff items[:n] can be packed into at most `bags` bins of capacity 10."""
    # Sort heaviest-first: placing heavy items first leaves maximum
    # flexibility for lighter items to fill the remaining gaps.
    weights = sorted(items[:n], reverse=True)

    # Quick impossibility checks: total weight or item count exceeds
    # what the bags can physically hold (each bag needs at least 1 item).
    if len(weights) > bags * 10 or sum(weights) > bags * 10:
        return False

    # One bin per bag, each starts with 10 kg of free space.
    remaining = [10] * bags

    def place(index):
        # All items placed successfully.
        if index == len(weights):
            return True

        weight = weights[index]

        # Track which remaining capacities we have already tried at this
        # recursion level; bags with identical free space are equivalent,
        # so trying more than one wastes time without new outcomes.
        tried = set()
        for i, capacity in enumerate(remaining):
            if capacity >= weight and capacity not in tried:
                tried.add(capacity)
                remaining[i] -= weight
                if place(index + 1):
                    return True
                # Backtrack: restore the bag's free space before trying
                # the next candidate bag.
                remaining[i] += weight
        return False

    return place(0)
