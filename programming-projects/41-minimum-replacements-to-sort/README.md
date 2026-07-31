# 41. Minimum Replacements to Sort

> 难度与建议用时：Expert-1 60 mins

## 题目

给定正整数数组。一次操作可把一个元素替换为两个和等于原值的元素，求使整个数组非递减所需的最少操作。`n <= 100`，元素不超过 `10^9`。

函数接口：`solution(...)`，直接返回题目要求的结果，不读取标准输入。

## 直观理解

把数组想象成从右到左依次安顿的「座位要求」。最右侧的元素已经是最后一位，无需调整；它决定了前方元素能分到的最大值（不能比它大，否则排不回去）。对于每个前面的值，如果它超限，就必须拆成多份——拆成越多份，每份越小，就越容易塞进缝隙里。每次拆分都要付出一次操作的代价。

## 关键观察

1. **从右向左的单调上界**：遍历从 `nums[-1]` 开始，它为左侧元素设了上限 `upper_bound`。
2. **最少拆分数公式**：`parts = ceil(value / upper_bound) = (value + upper_bound - 1) // upper_bound`，这个下取整上取整是避免任何一份超过上界的唯一办法。
3. **均分最大化左侧空间**：在满足约束的最少份数下，各份取平均值 `value // parts`，这样最左一份最大，从而给更左侧留下最宽松的上界。

## 算法步骤

1. 初始化 `operations = 0`，`upper_bound = nums[-1]`。
2. 倒序遍历 `nums[:-1]`（从倒数第二个向前）：
   - 计算最少需要的份数：`parts = (value + upper_bound - 1) // upper_bound`（即 `ceil(value / upper_bound)`）。
   - 操作数累加：`operations += parts - 1`。
   - 更新上界为均分后的左侧最大值：`upper_bound = value // parts`。
3. 返回 `operations`。

## 举例走一遍

输入：`[3, 9, 3]`，期望输出 `2`。

**Step 1**：从最右 `3` 开始，`upper_bound = 3`。

**Step 2**：处理 `9`（倒序第一个）：
- `parts = ceil(9 / 3) = 3`，操作数 `+2`，`upper_bound = 9 // 3 = 3`。

**Step 3**：处理 `3`（倒序第二个）：
- `parts = ceil(3 / 3) = 1`，操作数 `+0`，`upper_bound = 3 // 1 = 3`。

总共 `2` 次操作（`9 → 3,3,3`），数组变为 `[3,3,3,3]`，非递减 ✓。

另一个例子：`[1,3,2,4,5]`，期望 `1`。

- `upper_bound = 5`。
- `2：` `parts = ceil(2/5) = 1`，`op=0`，`upper=2`。
- `3：` `parts = ceil(3/2) = 2`，`op=1`，`upper=3//2=1`。
- `1：` `parts = ceil(1/1) = 1`，`op=1`，`upper=1`。

操作数 = `1`（只需拆分 `3 → 1,2` 或 `3 → 2,1`），数组变为 `[1,1,2,4,5]` 或类似，非递减 ✓。

## 复杂度推导

- 整个过程只遍历一次数组，时间 `O(n)`。
- 只使用了若干整数变量，空间 `O(1)`（不计输入数组本身）。

## 替代方案与权衡

- **从左到右的递归尝试**：直观但需要维护「已保证的非递减前缀」，且回溯代价高，复杂度指数级。
- **模拟所有拆分可能**：拆分的组合空间极大（每个元素可拆成任意份），无法穷举。
- **从右向左的贪心**：是唯一能在线性时间完成且保证最优的策略——因为右侧的上界一旦确定，向左推进时没有回头路。

## 代码与测试

实现见 `solution.py`，题目中的可执行样例见 `test_solution.py`。本地运行：

```bash
cd programming-projects/41-minimum-replacements-to-sort && python3 -m unittest -v
```

---

← [上一题: 40. Permutation Sequence](../40-permutation-sequence/README.md) | [下一题: 42. Closest Palindrome](../42-closest-palindrome/README.md) →
