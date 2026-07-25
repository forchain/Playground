def solution(n):
    # divisor_sums[i] will hold the sum of proper divisors of i.
    divisor_sums = [0] * (n + 1)

    # Sieve-style accumulation: every d is a proper divisor of each multiple
    # of d that is strictly larger than d. Add d to all such multiples in
    # one pass, counting each proper divisor exactly once.
    for d in range(1, n // 2 + 1):
        for multiple in range(d * 2, n + 1, d):
            divisor_sums[multiple] += d

    # Collect every integer in [2, n] whose proper divisor sum equals itself.
    return " ".join(str(x) for x in range(2, n + 1) if divisor_sums[x] == x)
