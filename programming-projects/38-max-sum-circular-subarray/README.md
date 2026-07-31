# 38. Max Sum Circular Subarray

> 难度与建议用时：Hard-2 45 mins

## 题目

给定非空环形整数数组 `array`，返回非空连续子数组的最大和。子数组可从数组末尾环绕到开头。`n <= 100`。

函数接口：`solution(array)`，直接返回答案整数，不读取标准输入。

样例：`[1,-2,3,-2] -> 3`（子数组 `[3]`）；`[5,-3,5] -> 10`（子数组 `[5,-3,5]`）；`[-3,-2,-1] -> -1`（整个数组）。

## 直观理解

把数组想象成一条首尾相接的环形赛道。要找「体力消耗最小的巡逻路段」，有两种可能：

1. 路段没有跨过连接点——就是普通的最大子数组，用 Kadane 算法。
2. 路段跨过连接点——相当于绕了一大圈，走了整个环的总和，但中间休息了一段（被排除的最小子数组）。

所以答案是 **「普通最大子数组」** 和 **「总和减去中间休息的最小子数组」** 两者中较大的。全是负数时，第二种会错误地选出空数组，必须兜底返回 Kadane 结果。

## 关键观察

1. **环形子数组分两类**：不跨边界的子数组（普通最大子数组）vs. 跨边界的子数组（总和 - 最小子数组）。这两类覆盖了所有合法答案。
2. **Kadane 可同时求最大和最小**：一次遍历中维护 `max_ending`/`min_ending` 与 `max_sum`/`min_sum`，`O(n)` 搞定。
3. **全负数的陷阱**：`total - min_sum` 当全部为负时会退化为 `0`（选了空数组），此时必须回退到普通 Kadane 的 `max_sum`。

## 算法步骤

1. **初始化**：设 `total = max_sum = min_sum = array[0]`，`max_ending = min_ending = array[0]`——表示以首元素结尾的最大/最小连续和以及全局最大/最小和。
2. **一次遍历**（从第二个元素开始）：
   - 更新 `max_ending = max(value, max_ending + value)`——以当前元素结尾的最大子数组和要么是新开始，要么是接上前面的。
   - 更新 `min_ending = min(value, min_ending + value)`——同理求最小。
   - 更新全局 `max_sum = max(max_sum, max_ending)` 和 `min_sum = min(min_sum, min_ending)`。
   - 累加到 `total`。
3. **返回答案**：
   - 若 `max_sum < 0`（全负数组），返回 `max_sum`。
   - 否则返回 `max(max_sum, total - min_sum)`——普通最大 vs. 环形最大，取较大者。

## 举例走一遍

输入：`array = [5, -3, 5]`，期望输出 `10`。

**Step 1**：`total = 5`，`max_sum = 5`，`min_sum = 5`，`max_ending = 5`，`min_ending = 5`。

**Step 2**：遍历 `array[1:] = [-3, 5]`。

| 步骤 | `value` | `max_ending` 计算 | `min_ending` 计算 | `max_sum` | `min_sum` | `total` |
|------|---------|------------------|------------------|----------|----------|--------|
| 初始化 | - | 5 | 5 | 5 | 5 | 5 |
| i=1 | -3 | `max(-3, 5+(-3)) = max(-3, 2) = 2` | `min(-3, 5+(-3)) = min(-3, 2) = -3` | `max(5, 2) = 5` | `min(5, -3) = -3` | `5 + (-3) = 2` |
| i=2 | 5 | `max(5, 2+5) = max(5, 7) = 7` | `min(5, -3+5) = min(5, 2) = 2` | `max(5, 7) = 7` | `min(-3, 2) = -3` | `2 + 5 = 7` |

**Step 3**：返回 `max_sum = 7`，`total - min_sum = 7 - (-3) = 10`，取较大者 `10` ✓。

此时环形最优子数组是 `[5, -3, 5]`（跨边界），普通 Kadane 得到的是 `[5]`（`max_sum=7`）。

## 复杂度推导

- **一次遍历**：`n-1` 次迭代，每次做常数次 `max/min` 和加法，故 **时间 O(n)**。
- **四个变量维护**：`total`、`max_ending`、`min_ending`、`max_sum`、`min_sum`，皆为 `O(1)` 额外空间，故 **空间 O(1)**（不计输入数组本身）。

## 替代方案与权衡

- **分两次遍历**：先跑 Kadane 求普通最大子数组，再单独跑一遍求最小子数组。逻辑更直观，但要多扫一遍数组；本题一次遍历中同时维护最大和最小，更紧凑。
- **前缀和 + 最小子数组**（变体）：用前缀和数组 + 最小值查询（如 RMQ）也能得到最小子数组，但需要 `O(n)` 额外空间且实现更繁琐。对于本题规模，直接维护 `min_ending` 更简洁高效。
- **枚举断点**：显式枚举「从哪里断开」再在两段上分别应用 Kadane，需要 `O(n²)`——完全没必要，本算法一次遍历搞定。

## 代码与测试

实现见 `solution.py`，可执行样例见 `test_solution.py`。本地运行：

```bash
cd programming-projects/38-max-sum-circular-subarray && python3 -m unittest -v
```

---

← [上一题: 37. Minimum Cost to Equalize](../37-minimum-cost-to-equalize/README.md) | [下一题: 39. Longest Prefix Suffix](../39-longest-prefix-suffix/README.md) →
