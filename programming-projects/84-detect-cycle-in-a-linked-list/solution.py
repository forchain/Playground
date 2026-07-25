class Node:
    # Lightweight linked-list node carrying a payload and a
    # reference to the next node; None marks the tail.
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

def detectLoop(head):
    # Floyd's cycle-finding algorithm (tortoise and hare).
    # `slow` advances one node per iteration, `fast` advances two.
    # If the list contains a cycle they must eventually reference
    # the same node object; otherwise `fast` reaches the tail first.
    slow = fast = head

    # Guard both `fast` and `fast.next` before the double step so
    # we never dereference a null link on an acyclic list.
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        # Use `is` (identity), not `==` (equality): we need to know
        # whether the two pointers arrived at the exact same node
        # object, not merely two nodes with equal payload.
        if slow is fast:
            return True

    # The loop terminated because `fast` ran off the end: no cycle.
    return False
