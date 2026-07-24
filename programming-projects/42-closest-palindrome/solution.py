def solution(n: str) -> str:
    """Return the palindrome whose numeric value is closest to n (n itself excluded)."""
    # Parse the input string into an integer and record its length.
    value = int(n)
    length = len(n)

    # The left half (plus the middle digit for odd-length numbers) uniquely
    # determines a palindrome.  Its length is ceil(length / 2).
    prefix_length = (length + 1) // 2
    # Extract the left half as an integer; this is the "pivot" prefix.
    prefix = int(n[:prefix_length])

    # Boundary candidates for the case where we must change the number of
    # digits: 99...9  (length-1 nines) and 100...001  (length+1 digits).
    # These are the only length-changing palindromes that can be optimal.
    candidates = {10 ** (length - 1) - 1, 10 ** length + 1}

    # Enumerate the three prefixes nearest to the original: prefix-1, prefix,
    # and prefix+1.  The optimal palindrome's prefix cannot be farther than
    # this from the original prefix (otherwise moving 1 step closer yields a
    # strictly better candidate with the same length).
    for candidate_prefix in (prefix - 1, prefix, prefix + 1):
        if candidate_prefix < 0:
            continue
        left = str(candidate_prefix)
        # Mirror the left half onto the right half:
        #   - For odd length: drop the middle character before mirroring.
        #   - For even length: mirror the entire left half.
        # Slicing by a negative step reverses the string.
        mirrored = left + left[-(2 if length % 2 else 1)::-1]
        candidates.add(int(mirrored))

    # The input itself is in the set; discard it because the problem asks
    # for a different palindrome.
    candidates.discard(value)

    # Choose the candidate with minimal (absolute distance, value) so that
    # ties are broken by preferring the smaller number.
    return str(min(candidates, key=lambda candidate: (abs(candidate - value), candidate)))
