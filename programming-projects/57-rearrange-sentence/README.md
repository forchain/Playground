# 57. Rearrange Sentence

> 难度与建议用时：Medium-1 30 mins

## 题目

给定一个由空格分隔的单词序列，每个单词中嵌有一个唯一数字（1-9），表示该词在结果句子中的位置。数字仅起位置标记作用，提取后需删除。返回按位置数字排序重组后的句子。

接口：`solution(sentence: str) -> str`

样例：`is2 Thi1s T4est 3a` → `This is a Test`；`is3 Cri1stiano 4the Rona2ldo 5best` → `Cristiano Ronaldo is the best`。

## 直观理解

把每个单词想象成一张"座位卡"，卡片上印着座位号（数字）和姓名（字母）。我们需要做的是：收走所有卡片，按座位号从小到大排好，再把座位号撕掉，最后把名字用空格连起来。

座位号只出现在每个单词中一次，且保证 1 到 k 连续不间断——所以这就是一道"提取键、排序、还原"的三步走问题。

## 关键观察

1. **数字即键**：每个单词中的数字就是该词在输出中的 1-based 位置，数字本身与字母部分正交。
2. **位置连续**：题目保证了数字是 1 到 k 的一个排列，不缺不漏，直接排序即可恢复顺序。
3. **线性提取**：提取数字和清除数字都只扫描一次字符，总成本与字符总数线性相关。

## 算法步骤

1. **分割**：按空格 split 得到单词列表。
2. **提取 (position, clean_word)**：对每个单词扫一遍字符，数字记录为 position，非数字字符保留为 clean_word。
3. **排序**：按 position 从小到大排序。
4. **拼接**：取 clean_word 用空格 join，即为结果。

## 举例走一遍

输入：`"is2 Thi1s T4est 3a"`

| 单词 | 提取数字 | 清除数字后 |
|------|---------|-----------|
| is2  | 2       | is        |
| Thi1s| 1       | This      |
| T4est| 4       | Test      |
| 3a   | 3       | a         |

按 position 排序：`[(1,This),(2,is),(3,a),(4,Test)]`

拼接：`"This is a Test"`。

## 复杂度推导

- **提取阶段**：每个字符恰好处理一次，设总字符数为 n，时间 O(n)，空间 O(n) 用于存放 placed 列表。
- **排序阶段**：k 个单词排序，时间 O(k log k)，空间 O(k)。
- **总时间**：O(n + k log k)。由于 n 与 k 同阶（每个词至少一个字符），可近似为 O(n)。
- **总空间**：O(n)（输入本身 + placed 列表）。

## 替代方案与权衡

- **希尔排序 / 插入排序**：对极小数据（k ≤ 5）更简单，但渐近复杂度更高。本题数据规模不确定，Python 内置 Timsort 是稳妥选择。
- **稳定排序保证**：若算法依赖相同 position 时的相对顺序，可用 `sorted(..., key=itemgetter(0))`（Python sort 天然稳定，但本题 position 不重复，无影响）。

## 代码与测试

实现见 `solution.py`，题目中的可执行样例见 `test_solution.py`。本地运行：

```bash
python3 -m unittest -v
```

---

← [上一题: 56. Eat the Number](../56-eat-the-number/README.md) | [下一题: 58. Column with Maximum Sum](../58-column-with-maximum-sum/README.md) →
