class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


def reverseList(head):
    # Invariant: `previous` is the head of the already-reversed prefix,
    # and `current` is the head of the untouched suffix.
    # We move one node at a time from the suffix into the prefix.
    previous = None
    current = head
    while current is not None:
        # Must capture the successor BEFORE rewiring current.next,
        # otherwise the rest of the list is unreachable.
        following = current.next
        current.next = previous
        previous = current
        current = following
    # When the loop ends, `current` is None and `previous` sits at the
    # last processed node — which is the original tail, now the new head.
    return previous
