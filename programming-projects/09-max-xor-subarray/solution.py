class _TrieNode:
    def __init__(self):
        # Each node has two children: index 0 for bit 0, index 1 for bit 1.
        self.child = [None, None]

def solution(n, arr):
    root = _TrieNode()

    def insert(value):
        # Insert a 32-bit integer into the trie, one bit per level.
        # Starting from the most significant bit (bit 31) down to bit 0.
        node = root
        for bit in range(31, -1, -1):
            b = (value >> bit) & 1      # Extract the current bit (0 or 1).
            if node.child[b] is None:   # Create the path if it doesn't exist.
                node.child[b] = _TrieNode()
            node = node.child[b]        # Descend to the child representing this bit.

    def best_xor(value):
        # Find the maximum XOR of `value` with any value already in the trie.
        # Greedy per-bit: at each level we prefer the branch that flips the
        # current bit to 1 in the result (i.e., the opposite bit of `value`).
        node, answer = root, 0
        for bit in range(31, -1, -1):
            b = (value >> bit) & 1
            # The bit that would give us a 1 at this position in the XOR result.
            preferred = b ^ 1
            if node.child[preferred] is not None:
                # We can set this result bit to 1 — take the opposite-bit branch.
                answer |= 1 << bit
                node = node.child[preferred]
            else:
                # No opposite-bit branch; forced to follow the same-bit branch.
                node = node.child[b]
        return answer

    # prefix holds XOR of all elements seen so far (pref[i] = arr[0]^...^arr[i]).
    prefix = answer = 0
    insert(0)        # Insert the empty-prefix (subarray starting at index 0).
    for value in arr:
        prefix ^= value                       # Update running prefix XOR.
        answer = max(answer, best_xor(prefix)) # Record best subarray ending here.
        insert(prefix)                        # Make this prefix available for future queries.
    return answer
