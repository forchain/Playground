def eat_numbers(values: list[int]) -> list[int]:
    eater = values[0]  # Leftmost element "eats" smaller neighbors.
    index = 1           # Scan position; stops when a non-smaller neighbor is hit.
    # Greedy linear scan: eat while the current neighbor is strictly smaller.
    # eater only grows, so each element is examined at most once.
    while index < len(values) and values[index] < eater:
        eater += values[index]  # Absorb the smaller neighbor.
        index += 1             # Advance to the next position.
    # Return eater (with everything it ate) + the untouched suffix.
    return [eater] + values[index:]
