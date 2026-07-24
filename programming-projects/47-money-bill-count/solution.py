def minimum_bill_count(amount: int, coins: list[int]) -> int:
    """
    Unbounded knapsack (complete DP) for minimum coin count.

    dp[v] = minimum coins needed to make amount v.
    Transition: try adding each coin; if coin <= v, the best way to reach v
    is the best way to reach v - coin plus this coin.
    """
    # Sentinel: any value > amount means "not reachable yet".  amount + 1
    # is a safe upper bound because the worst case uses all 1-value coins.
    dp = [amount + 1] * (amount + 1)
    # Base case: zero amount requires zero coins.
    dp[0] = 0

    # Build up solutions for every value from 1 to amount.
    for value in range(1, amount + 1):
        for coin in coins:
            # Only consider this coin if it does not exceed the target value.
            if coin <= value:
                # Adding one coin to an optimal way of making (value - coin).
                dp[value] = min(dp[value], dp[value - coin] + 1)

    # dp[amount] holds the answer; the problem guarantees it is reachable.
    return dp[amount]
