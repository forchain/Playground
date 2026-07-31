# 56. Eat the Number

> 难度与建议用时：Medium-1 30 mins

## 题目

给定数组 `arr`，最左元素（称为 eater）可以吃掉右侧**严格小于**它的相邻元素，吃掉后自身变为两者之和。重复此过程，直到 eater 右侧相邻元素不再小于它为止。返回最终的数组。

输入：第一行 `n`，第二行 `n` 个整数。
输出：一个数组。

样例：`[5, 3, 7, 30]` 最终 `[15, 30]`；`[5, 1, 4]` 最终 `[10]`。

## 直观理解

想象一个贪吃蛇，最左边的格子（eater）只吃**紧邻的、比自己小的**邻居。每次吃掉后，它变大一点，继续向右看下一个邻居。一旦遇到一个不比自己小的邻居，整个过程立即结束——这个更大的邻居及其右边所有元素都保持不变，因为 eater 再也无法越过它。

## 关键观察

1. **过程最多遍历数组一次**：eater 每吃掉一个元素就向右移动一格（index += 1），永不回退。
2. **终止条件即最终答案**：当 `values[index] < eater` 不再成立时，停止；返回 `[eater] + values[index:]`。
3. **无需模拟多次迭代**：eater 只会变大，永远不会变小，所以只要一次从左到右的线性扫描即可。

## 算法步骤

1. 初始化 `eater = values[0]`，`index = 1`。
2. 当 `index < len(values)` 且 `values[index] < eater` 时：
   - `eater += values[index]`（吃掉邻居）
   - `index += 1`（向右推进）
3. 返回 `[eater] + values[index:]`（eater 加上剩余未Eat的后缀）。

## 举例走一遍

输入：`[5, 3, 7, 30]`

- `eater = 5`，`index = 1`。`values[1] = 3 < 5` → `eater = 8`，`index = 2`。
- `values[2] = 7 < 8` → `eater = 15`，`index = 3`。
- `values[3] = 30 < 15`？不成立，停止。
- 返回 `[15] + [30] = [15, 30]`。

输入：`[5, 1, 4]`

- `eater = 5`，`index = 1`。`values[1] = 1 < 5` → `eater = 6`，`index = 2`。
- `values[2] = 4 < 6` → `eater = 10`，`index = 3`。
- `index == len`，退出。
- 返回 `[10]`。

## 复杂度推导

- **时间**：每一步要么吃掉一个元素（`index += 1`），要么终止。最多 `n` 步，故 `O(n)`。
- **空间**：返回的数组最多 `n` 个元素（eater 吞不掉任何元素时），`O(n)`。

## 替代方案与权衡

- **每次迭代重新扫描**：不原地更新，直接用新列表重新构造，逻辑等效但更慢（`O(n²)`）。
- **栈模拟**：通用版本（中意的 eater 向右吃，遇到更大则入栈）可以处理任意起始位置，但本题结构简单，线性扫描已是最优。

## 代码与测试

实现见 `solution.py`，题目中的可执行样例见 `test_solution.py`。本地运行：

```bash
python3 -m unittest -v
```

---

← [上一题: 55. Message Encoding](../55-message-encoding/README.md) | [下一题: 57. Rearrange Sentence](../57-rearrange-sentence/README.md) →
