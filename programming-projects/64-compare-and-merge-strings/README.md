# 64. Compare and Merge Strings

> 难度与建议用时：Medium-2 30 mins

## 题目

给定两串仅含大写字母的字符串 `string1`、`string2`，按以下规则构造第三串 `string3`：

1. 比较两串当前首字母，取较小者；相等时取 `string1` 的字母。
2. 所取字母从原串中移除并追加到 `string3`。
3. 重复直到两串均空。

接口 `compare_and_merge(string1, string2)`。

样例：`"ACA" + "BCF" → "ABCACF"`；`"RAJ" + "RAVI" → "RAJRAVI"`。

## 直观理解

把两串想象成食堂排队打饭的两个窗口，顾客（输出串）每次只挑**当前排在队首的两个人中字母更小的那位**——如果两人撞衫（字母相同），排前面的窗口（`string1`）优先。每挑走一人，该窗口补上新的人，直到两队都清空。这个过程和归并排序的"二路归并"几乎一样，只是比较规则从数字大小换成了字母序。

## 关键观察

1. **两指针扫一遍**：每个指针只向右走，不回退，因此整个过程最多 `O(n+m)` 步。
2. **贪心正确性**：每一步选最小字母（相等时选 `string1`）是题目规则的直接实现，无需回溯。
3. **剩余后缀自动有序**：某串耗尽后，另一串的剩余部分必须全部按顺序追加——没有选择余地。

## 算法步骤

1. 初始化双指针 `i = 0`（指向 `string1`）、`j = 0`（指向 `string2`），结果列表 `result = []`。
2. 循环 while 两指针均未越界：
   - 若 `string1[i] <= string2[j]`：取 `string1[i]` 追加到 `result`，`i += 1`。
   - 否则：取 `string2[j]` 追加到 `result`，`j += 1`。
3. 循环结束后，分别追加 `string1[i:]` 和 `string2[j:]` 的剩余后缀（必有一者为空）。
4. `''.join(result)` 返回拼接后的字符串。

## 举例走一遍

输入：`string1 = "ACA"`, `string2 = "BCF"`.

| 步骤 | i 指向 | j 指向 | 比较 | 选中 | result      |
|------|--------|--------|------|------|-------------|
| 1    | A(C A) | B(C F) | A vs B | A   | A           |
| 2    | C(A)   | B(C F) | C vs B | B   | AB          |
| 3    | C(A)   | C(F)   | C vs C | C（取 string1） | ABC  |
| 4    | A      | C(F)   | A vs C | A   | ABCA        |
| string1 空，追加 string2 剩余 "CF" → `ABCACF` |

## 复杂度推导

- 两指针各自最多移动 `n` 和 `m` 步，循环内每步 `O(1)`，总时间 `O(n+m)`。
- 结果列表长 `n+m`，`join` 操作也 `O(n+m)`，整体 `O(n+m)` 时间、`O(n+m)` 额外空间（输出本身的大小量级）。

## 替代方案与权衡

- **递归版**：每次比较后递归处理子串，逻辑直观但调用栈 `O(n+m)`，对极长输入有栈溢出风险。
- **直接字符串拼接**：每次 `+=` 触发新字符串分配，累计 `O(n²)` 时间；用列表 `append` 再 `join` 是避免该开销的标准做法。

## 代码与测试

实现见 `solution.py`，题目中的可执行样例见 `test_solution.py`。本地运行：

```bash
python3 -m unittest -v
```

---

← [上一题: 63. Unique Triplets Whose Sum Equals n](../63-unique-triplets-whose-sum-equals-n/README.md) | [下一题: 65. Packing Bags](../65-packing-bags/README.md) →
