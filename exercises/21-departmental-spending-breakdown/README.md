# 21. Departmental Spending Breakdown

> Hard-2 30 mins

## 题目

给定两张表：

- `departments`：`dept_id`（主键）、`dept_name`（部门名称）。
- `expenses`：`expense_id`（主键）、`dept_id`（外键）、`amount`（金额）、`expense_type`（费用类型，如 'Travel'、'Supplies'、'Miscellaneous'）。

请找出同时满足以下条件的部门：

1. 差旅费用（`expense_type = 'Travel'`）至少占部门总费用的 **50%**。
2. 部门拥有至少 **2 种不同的费用类型**。

返回 `dept_name`、`travel_expenses`、`total_expenses`、`distinct_expense_types`，按 `distinct_expense_types` 降序排列，相同则按 `dept_name` 升序排列。

## 直观理解

把每个部门的费用清单拿来：先算出“花了多少钱在差旅上”和“一共花了多少钱”，再看费用种类是否足够丰富。只有“差旅占大头”且“不只有一类开销”的部门才入选。

## 关键观察

- 用条件聚合 `SUM(CASE WHEN ... THEN amount ELSE 0 END)` 可以把差旅费用从总费用中单独提出来，同时保持只扫描一次费用表。
- 比较“差旅 ≥ 50%”时，用整数比较 `2 * travel >= total` 代替除法，避免浮点精度问题。
- `COUNT(DISTINCT expense_type)` 用于保证费用多样性。

## 查询步骤

1. 将 `departments` 与 `expenses` 按 `dept_id` 连接。
2. 按 `dept_id`、`dept_name` 分组。
3. 计算 `travel_expenses`：仅对 `expense_type = 'Travel'` 的金额求和。
4. 计算 `total_expenses`：对所有金额求和。
5. 计算 `distinct_expense_types`：不同费用类型的数量。
6. 使用 `HAVING` 同时要求 `2 * travel_expenses >= total_expenses` 且 `distinct_expense_types >= 2`。
7. 按 `distinct_expense_types DESC, dept_name ASC` 排序。

## 举例走一遍

样例 1 各部门汇总：

| dept_name | Travel | Supplies | Miscellaneous | total | travel_expenses | distinct_expense_types | 2*travel >= total? |
|-----------|--------|----------|---------------|-------|-----------------|------------------------|-------------------|
| HR        | 5000   | 2000     | 3000          | 10000 | 5000            | 3                      | 10000 >= 10000 ✓ |
| IT        | 10000  | 8000     | —             | 18000 | 10000           | 2                      | 20000 >= 18000 ✓ |
| Finance   | 2000   | 10000    | —             | 12000 | 2000            | 2                      | 4000 >= 12000 ✗ |

Finance 差旅占比不足被过滤。HR 与 IT 入选，按 `distinct_expense_types` 降序，HR（3 种）排在 IT（2 种）之前。

## 复杂度推导

设部门数 `D`，费用记录数 `E`。

- 连接与分组需要遍历费用表一次，时间为 `O(E)`。
- `COUNT(DISTINCT expense_type)` 在每个分组内维护一个集合，所有分组加起来仍是 `O(E)`，额外空间 `O(E)` 用于去重（最坏每种类型都出现）。
- 总体时间 `O(E)`，空间 `O(D + T)`，`T` 为费用类型集合大小。

## 替代方案与权衡

- **使用浮点百分比**：`HAVING CAST(travel AS REAL) / total >= 0.5`。写法直观，但引入 `REAL` 后可能因精度产生边界误判，整数比较更精确。
- **CTE 分别计算差旅和总额**：先分组得到 total，再单独计算 travel，最后连接。可读性提升，但多了一次扫描或物化。
- **`SUM(expense_type = 'Travel')`（SQLite 布尔转整数）**：`SUM(e.expense_type = 'Travel')` 对计数有效，对金额求和无效；金额仍需 `CASE`，因此统一用 `CASE` 更稳妥。

## SQL 答案

```sql
-- Return department name plus its travel, total, and diversity metrics.
SELECT d.dept_name,
-- Compute travel spending while leaving non-travel rows as zero so the total stays correct.
SUM(CASE WHEN e.expense_type = 'Travel' THEN e.amount ELSE 0 END) AS travel_expenses,
-- Compute overall spending and the number of distinct expense categories.
SUM(e.amount) AS total_expenses, COUNT(DISTINCT e.expense_type) AS distinct_expense_types
FROM departments AS d JOIN expenses AS e ON e.dept_id = d.dept_id
-- Summarize each department in a single row.
GROUP BY d.dept_id, d.dept_name
-- Require travel to be at least half of all spending (integer form avoids floating-point comparison).
HAVING 2 * SUM(CASE WHEN e.expense_type = 'Travel' THEN e.amount ELSE 0 END) >= SUM(e.amount)
-- Also require at least two different expense types.
AND COUNT(DISTINCT e.expense_type) >= 2
-- Rank by diversity descending, then department name.
ORDER BY distinct_expense_types DESC, d.dept_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

测试文件会为每个样例创建独立的内存数据库；仓库根目录的 `database.sqlite3` 仅用于样例 1 初始化。

---

← [上一题: 20. Employee Distribution by Salary Range](../20-employee-distribution-by-salary-range/README.md) | [下一题: 22. Products Above Average Revenue](../22-products-above-average-revenue/README.md) →
