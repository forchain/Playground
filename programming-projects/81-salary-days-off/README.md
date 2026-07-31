# 81. Salary Days Off

> 难度与建议用时：Medium-2 20 mins

## 题目

员工数据集 `dataset` 是一个字典列表，每个字典包含 `id`、`salary`、`manager`、`num_days_off`。要求返回一个二元组：全体员工的最高工资，以及所有经理的休假天数之和。接口 `solution(dataset)`。

题目示例：三名员工的工资分别为 3000、5000、6000，后两人为经理且休假 10、14 天，输出 `(6000, 24)`。

## 直观理解

把员工表想象成一张工资单和一张请假单叠在一起。我们要做的，是从工资单里找出最高工资，同时从请假单里挑出所有经理的休假天数加总。两个数各看一列，互不影响。

## 关键观察

1. **两个统计量完全独立**：一个扫描 `salary` 字段取最大值，另一个扫描 `manager` 为真时的 `num_days_off` 求和。
2. **不需要保留中间列表**：`max()` 和 `sum()` 配合生成器表达式可以边遍历边计算，仅保存几个标量结果。

## 算法步骤

1. 用 `max()` 生成器遍历 `dataset`，读取每个 `employee["salary"]`，得到 `max_sal`。
2. 用 `sum()` 生成器遍历 `dataset`，仅当 `employee["manager"]` 为真时累加 `employee["num_days_off"]`，得到 `total_num_days_off`。
3. 返回 `(max_sal, total_num_days_off)`。

## 举例走一遍

输入：

```python
dataset = [
    {"id": 1, "salary": 3000, "manager": False, "num_days_off": 5},
    {"id": 2, "salary": 5000, "manager": True,  "num_days_off": 10},
    {"id": 3, "salary": 6000, "manager": True,  "num_days_off": 14},
]
```

- `max_sal = max(3000, 5000, 6000) = 6000`。
- 经理的休假天数之和：`10 + 14 = 24`。
- 返回 `(6000, 24)` ✓。

## 复杂度推导

- **时间**：`max` 和 `sum` 各遍历 `dataset` 一次，每次 `O(n)`，总时间 `O(n)`。虽然走了两遍，但常数因子不影响渐近复杂度。
- **空间**：生成器不存储中间列表，只保存若干标量，额外空间 `O(1)`（不计输入 `dataset` 本身占用的 `O(n)` 空间）。

## 替代方案与权衡

- **单次循环同时计算两项**：只遍历一遍 dataset，在循环里同时更新最大值和经理休假和。代码稍微冗长，但在某些场景下缓存局部性更好；本题中 `max`/`sum` 由 C 实现，通常更快且更 Pythonic。
- **先过滤经理再求和**：`sum([e["num_days_off"] for e in dataset if e["manager"]])` 思路直观，但列表推导会额外占用 `O(n)` 空间，对大数据 unnecessary。

## 代码与测试

实现见 `solution.py`，题目中的可执行样例见 `test_solution.py`。本地运行：

```bash
python3 -m unittest -v
```

---

← [上一题: 80. Countries and Capitals](../80-countries-and-capitals/README.md) | [下一题: 82. Reversing a Linked List](../82-reversing-a-linked-list/README.md) →
