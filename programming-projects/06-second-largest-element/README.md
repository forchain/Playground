# 6. Second Largest Element

> 难度与建议用时：Medium-1 30 mins

## 题目

给定整数数组 `arr`，返回其中第二大的**不同**元素；若不存在（即所有元素相同），返回 `-1`。

## 直观理解

想象一次短跑比赛记录排名：裁判报一个成绩，**记录当前冠军和亚军**。报完所有人，冠军一定无误，亚军只可能在「与当前冠军不同且比现有亚军更大」的人中出现——这正好对应一次遍历维护两个变量。

## 关键观察

1. **答案只可能是「与最大不同的次大值」**：等于最大值的数对结果没有任何影响。
2. **一次遍历足以找到答案**：遍历过程中维护 `(largest, second)` 两个变量即可，无需排序或额外空间。
3. **边界在于「所有元素相同」**：当第二大的值从未被更新过（始终为 `None`），说明不存在不同元素。

## 算法步骤

1. 初始化 `largest = None`，`second = None`。
2. 遍历数组中每个 `value`：
   - 若 `value > largest`：原来最大变为第二大，更新 `second = largest`，`largest = value`。
   - 否则若 `value != largest` 且 (`second is None` 或 `value > second`)：更新 `second = value`。
3. 遍历结束后，若 `second` 仍为 `None` 返回 `-1`，否则返回 `second`。

## 举例走一遍

输入：`arr = [2, 3, 6, 6, 5]`

| 步骤 | value | largest | second | 说明 |
|------|-------|---------|--------|------|
| 1 | 2 | 2 | None | 首个值初始化 largest |
| 2 | 3 | 3 | 2 | 3 > 2，更新 largest；旧 largest 降为 second |
| 3 | 6 | 6 | 3 | 6 > 3，更新 largest；旧 largest 降为 second |
| 4 | 6 | 6 | 3 | 6 == largest，跳过（等于最大值的数无效） |
| 5 | 5 | 6 | 5 | 5 < largest 但 5 > second（3），更新 second |

结果：`5` ✓。若输入为 `[10, 10, 10]`，则 second 始终为 None，返回 `-1`。

## 复杂度推导

- **时间复杂度**：`O(n)`，仅遍历数组一次。
- **空间复杂度**：`O(1)`，只用了两个额外变量，与输入规模无关。

## 替代方案与权衡

- **先排序后取第二大**：对数组排序（`O(n log n)`）后线性扫描找第二大值；对 `n ≤ 100` 的小数据更直观，但本题约束下不必要。
- **两遍扫描**：第一遍找最大值，第二遍找「不等于最大值且最大」的元素，同样 `O(n)` 时间、`O(1)` 空间；与一次遍历思路等价，但多走一遍数组。

## 代码与测试

实现见 `solution.py`，题目中的可执行样例见 `test_solution.py`。本地运行：

```bash
python3 -m unittest -v
```

---

← [上一题: 5. Rotate Array Steps](../05-rotate-array-steps/README.md) | [下一题: 7. Find Missing Number](../07-find-missing-number/README.md) →
