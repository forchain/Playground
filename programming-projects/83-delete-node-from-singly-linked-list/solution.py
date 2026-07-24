class Node:
    # Lightweight singly-linked list node used by the test harness.
    def __init__(self, data, next=None):
        # Store the payload.
        self.data = data
        # Link to the next node; None marks the tail.
        self.next = next

def deleteNode(head, k):
    # Delete the k-th node (1-indexed) from the list headed at `head`.
    # A singly linked list gives us no backward pointer, so we must
    # reach the node just before the target and reroute its `next`.

    if k == 1:
        # The head itself is the target; promote the second node.
        return head.next

    # Start `previous` at the first node, which is the predecessor of node 2.
    previous = head
    # Advance exactly k-2 times so that `previous` lands on node k-1.
    for _ in range(k - 2):
        # Move the predecessor pointer one step forward.
        previous = previous.next

    # Skip the k-th node by linking node k-1 directly to node k+1.
    previous.next = previous.next.next

    # For k > 1 the head pointer is unchanged.
    return head
