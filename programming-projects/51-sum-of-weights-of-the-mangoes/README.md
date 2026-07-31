# 51. Sum of Weights of the Mangoes

> 难度与建议用时：Hard-1 45 mins

## 题目

给定一个整数数组 `weights`，每个元素代表一个芒果的重量。求从数组中**恰好删除一个元素**后，使得剩余数组的**偶数位之和等于奇数位之和**的删除方案数。

删除后偶/奇位按新数组的下标重新确定（从 0 开始）。若没有合法删除方案，返回 0。

## 直观理解

把芒果想象成一排带编号的箱子 `[w0, w1, w2, …]`。删掉第 `i` 个箱子后，`i+1` 及之后的箱子会整体向左挤，原来的 `i+1` 变成新的偶数位、`i+2` 变成新的奇数位——也就是说，**删除点右侧的奇偶性全部翻转**。所以要判断删除 `i` 是否公平，只需把「左侧不变」和「右侧翻转」拼起来看两半的和是否相等。

## 关键观察

- **预计算奇偶总和**：整个数组的偶位和 `total_even` 与奇位和 `total_odd` 可以提前算好。
- **删除后左侧不变、右侧翻转**：对删除点左侧，下标奇偶性不变；对右侧，原本的偶位变成奇位、奇位变成偶位。
- **单次 O(1) 判断**：利用预计算结果，可以直接算出删除任意 `i` 后的「新偶数和」与「新奇数和」，无需重建数组。

## 算法步骤

1. **预计算**：`total_even = sum(weights[::2])`，`total_odd = sum(weights[1::2])`。
2. **初始化左窗口累计和** `left_even = 0`，`left_odd = 0`，`answer = 0`。
3. **遍历每个下标 `i`**：
   - 计算右侧当前偶/奇和：`right_even`、`right_odd`（用总量减去左侧和与当前元素）。
   - 若 `left_even + right_odd == left_odd + right_even`，则删除 `i` 合法，`answer += 1`。
   - 将当前元素加入左侧累计和（奇偶由 `i` 决定）。
4. 返回 `answer`。

## 举例走一遍

输入 `weights = [3, 1, 7, 4]`。

**Step 1**：`total_even = 3 + 7 = 10`，`total_odd = 1 + 4 = 5`。

**Step 2**：遍历。

| `i` | `left_even` | `left_odd` | 右侧偶/奇和 | 判断 | `answer` |
|----|------------|------------|-----------|------|---------|
| 0  | 0          | 0          | `right_even = 10 - 0 - 3 = 7`，`right_odd = 5 - 0 = 5` | `0+5 == 0+7` → 否 | 0 |
| 1  | `left_even=0, left_odd=1` | `right_even = 10-0-1=9`，`right_odd=5-1-1=3` | `0+3 == 1+9` → 否 | 0 |
| 2  | `left_even=3, left_odd=1` | `right_even = 10-3-7=0`，`right_odd=5-1=4` | `3+4 == 1+0` → **是** | 1 |
| 3  | `left_even=10, left_odd=1` | `right_even=0, right_odd=0` | `10+0 == 1+0` → 否 | 1 |

删除 `i=2`（即原 `weights[2]=7`）后剩余 `[3,1,4]`，偶位 `3+4=7`、奇位 `1=1` —— 相等，只有这一种合法方案，返回 `1`。

## 复杂度推导

- **时间**：预计算 O(n)，单次遍历 O(n)，总计 **O(n)**。
- **空间**：仅维护常数个整数变量，**O(1)** 额外空间。
- **为何 O(1)**：没有使用与 n 成正比的辅助结构，每次判断都是通过预计算总量减去已知量直接得出。

## 替代方案与权衡

- **重建数组法**：枚举每个删除位置，将剩余部分复制到新数组再比较——时间 O(n²)，逻辑直观但会超时。
- **前缀和预处理**：分别维护偶/奇前缀和数组，可将每次判断降至 O(1)，代价是多 O(n) 预处理空间；本题解法通过总量相减免去了预处理。

## 代码与测试

实现见 `solution.py`，题目中的可执行样例见 `test_solution.py`。本地运行：

```bash
python3 -m unittest -v
```

---

← [上一题: 50. Longest Set of Consecutive People Wearing White Shirts](../50-longest-set-of-consecutive-people-wearing-white-shirts/README.md) | [下一题: 52. Smallest Subarray with Sum Greater Than x](../52-smallest-subarray-with-sum-greater-than-x/README.md) →
