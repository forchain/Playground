# 47. Money Bill Count

> 难度与建议用时：Medium-2 30 mins

## 题目

给定金额 `amount` 和一组互不相同的币值 `coins`，求凑出 `amount` 所需的最少硬币数。每枚硬币可重复使用。

接口：`minimum_bill_count(amount, coins)`。

样例：`amount=101, coins=[1,10,20]` 输出 `6`（5枚20 + 1枚1）；`amount=1050, coins=[1,10,20,100]` 输出 `13`；`amount=55, coins=[1,5,10,50]` 输出 `2`（1枚50 + 1枚5）。

## 直观理解

把每种面额想象成一种工具，凑金额就像用最少的工具数量把「钱堆」搭到指定高度。动态规划从底部往上垒：先算出凑出 `0` 元需要 `0` 枚硬币，再算 `1` 元、 `2` 元……直到算出 `amount`。每一步都问自己：「用上这枚硬币，会不会比之前算出的方案少用一枚？」

## 关键观察

1. **无界选择**：每种硬币可用无限次，所以是「完全背包」类问题。
2. **最优子结构**：`dp[v]` 依赖 `dp[v - coin]`，即「凑出 v 的最优方案」去掉最后一枚硬币后，必然是「凑出 v - coin 的最优方案」。
3. **初始化哨兵**：`dp[v]` 初始化为 `amount + 1`（比任何可行解都大），表示「尚未找到方案」；`dp[0] = 0` 是唯一已知的起点。

## 算法步骤

1. 创建数组 `dp[0..amount]`，全部初始化为 `amount + 1`，`dp[0] = 0`。
2. 遍历 `value` 从 `1` 到 `amount`（从小到大，因为硬币可重复使用）。
3. 对每个 `value`，遍历所有 `coin`：
   - 若 `coin <= value`，则 `dp[value] = min(dp[value], dp[value - coin] + 1)`。
4. 返回 `dp[amount]`。

## 举例走一遍

`amount=55, coins=[1,5,10,50]`。

| value | 尝试的 coin | 更新结果 |
|-------|------------|---------|
| 1 | 1 | dp[1]=1 |
| 5 | 1,5 | dp[5]=1（5×1） |
| 10 | 1,5,10 | dp[10]=1（10×1） |
| 50 | 1,5,10,50 | dp[50]=1（50×1） |
| 55 | 1,5,10,50 | dp[55]=min(dp[54]+1, dp[50]+1, ...) = min(54+1, 1+1, ...) = 2（50+5） |

返回 `2` ✓。

## 复杂度推导

- 外层循环遍历 `value = 1..amount`，共 `O(amount)` 步。
- 内层对每个 `value` 遍历所有 `coin`，共 `O(len(coins))` 步。
- 总时间 `O(amount · len(coins))`，总空间 `O(amount)`（dp 数组）。

## 替代方案与权衡

- **贪心（先花大面额）**：若硬币面额满足某种规范（如标准人民币），贪心确实最优；但题目未保证面额满足此性质，通用性不如 DP。
- **DFS / BFS 暴力搜索**：状态数指数爆炸，只适合极小 `amount`；无法应对实际规模。

## 代码与测试

实现见 `solution.py`，测试用例见 `test_solution.py`。本地运行：

```bash
python3 -m unittest -v
```

---

← [上一题: 46. Smallest Subarray](../46-smallest-subarray/README.md) | [下一题: 48. Subarray's Sum Equal To Value](../48-subarray-s-sum-equal-to-value/README.md) →
