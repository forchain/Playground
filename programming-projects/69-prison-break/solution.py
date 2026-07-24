# Count how many prisoners can be released from a linear row of cells.
# Walking strictly left-to-right, we may enter a cell only when its
# current state is 0 (unlocked). Each release flips every cell in the
# row, so we track the parity of flips instead of mutating the array.
def countReleasedPrisoner(cells):
    # Empty row or a locked starting cell: we cannot move at all.
    if not cells or cells[0] == 1:
        return 0

    released = 0   # prisoners released so far
    flipped = 0    # parity of global flips (0 = even, 1 = odd)

    for cell in cells:
        # The actual lock state is the original value combined with all
        # global flips performed up to this point. Because every release
        # flips every cell, only the parity matters.
        if cell ^ flipped == 0:
            released += 1
            # A release toggles the parity, which inverts the perceived
            # state of every remaining cell in the row.
            flipped ^= 1

    return released
