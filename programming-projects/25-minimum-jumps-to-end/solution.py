def solution(arr: list[int]) -> int:
    """返回到达最后一个下标的最少跳跃次数，不可达时返回 -1。"""
    n = len(arr)
    # Already at or before the last index — no jump needed.
    if n <= 1:
        return 0
    jumps = 0          # Number of jumps used so far (layer count).
    current_end = 0   # Rightmost index reachable with `jumps` jumps.
    farthest = 0      # Rightmost index reachable with `jumps + 1` jumps.
    for i in range(n - 1):
        # Extend the reachable window of the *next* jump by one step.
        # From position i we can reach at most i + arr[i].
        farthest = max(farthest, i + arr[i])
        # When we have scanned all positions reachable with the current
        # number of jumps, the next jump must be taken to extend the range.
        if i == current_end:
            # Cannot move forward — the end of this layer equals the
            # farthest we can reach, so every path from here is dead.
            if farthest == current_end:
                return -1
            # Commit to the next jump: its coverage starts at `farthest`.
            jumps += 1
            current_end = farthest
            # If the new layer already reaches or passes the last index,
            # the current jump count is sufficient.
            if current_end >= n - 1:
                return jumps
    # Loop exhausted without reaching the last index.
    return -1
