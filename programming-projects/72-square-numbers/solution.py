def solution(n):
    # A negative integer cannot match the decimal suffix of its own square,
    # because the square of any integer is non-negative.
    if n < 0:
        return 0

    # Count the decimal digits of n. Zero has length 1; positive numbers
    # use the length of their string form. This d determines how many
    # trailing digits of n^2 we need to keep: 10^d.
    digits = 1 if n == 0 else len(str(n))

    # Keep the last `digits` decimal places of n^2 and compare to n.
    # int(...) converts the boolean equality check into 1 or 0.
    return int((n * n) % (10 ** digits) == n)
