def solution(s: str) -> int:
    """Return the number of distinct palindromic substrings in s."""
    palindromes = set()
    n = len(s)

    # Enumerate all possible centers: n odd-length (each character) +
    # (n-1) even-length (each adjacent pair), i.e. 2*n-1 total.
    for center in range(2 * n - 1):
        # For an odd-length center, left == right == center // 2.
        # For an even-length center, left and right are the two
        # characters flanking the gap: left = center // 2,
        # right = left + 1.
        left = center // 2
        right = left + center % 2

        # Expand outward as long as characters match.
        while left >= 0 and right < n and s[left] == s[right]:
            palindromes.add(s[left:right + 1])
            left -= 1
            right += 1

    return len(palindromes)
