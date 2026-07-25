# 19. Departmental Expense Analysis

> Hard-2 30 mins

## 题目

给定三张表：

- `departments`：`dept_id`（主键）、`dept_name`（部门名称）。
- `employees`：`emp_id`（主键）、`dept_id`（外键）、`emp_name`（员工姓名）。
- `expenses`：`expense_id`（主键）、`emp_id`（外键）、`amount`（费用金额）、`expense_date`。

请编写 SQL，找出满足以下两个条件的部门：

1. 部门总费用 `total_expenses` 超过 50,000。
2. 该部门至少有一名员工的单笔费用达到或超过 10,000。

返回 `dept_name`、`total_expenses`、`max_individual_expense`，按 `total_expenses` 降序排列，总额相同则按 `dept_name` 升序排列。

## 直观理解

把部门的账本摊开：既要看整个部门“一共花了多少钱”，也要看“最大的一笔花销有多大”。只有两个门槛同时满足，部门才会被纳入报告。

## 关键观察

- `SUM` 与 `MAX` 可以在同一个 `GROUP BY` 里同时计算，不需要拆分子查询。
- 两个过滤条件都作用于聚合结果，因此必须放在 `HAVING` 中。
- 连接路径是 `departments → employees → expenses`，通过员工把费用归属到部门。

## 查询步骤

1. 将 `departments` 与 `employees` 按 `dept_id` 连接，再与 `expenses` 按 `emp_id` 连接。
2. 按 `dept_id`、`dept_name` 分组，把同一部门的所有费用折叠成一行。
3. 计算 `SUM(x.amount)` 作为 `total_expenses`，`MAX(x.amount)` 作为 `max_individual_expense`。
4. 使用 `HAVING` 同时要求 `SUM(x.amount) > 50000` 且 `MAX(x.amount) >= 10000`。
5. 按 `total_expenses DESC, dept_name ASC` 排序输出。

## 举例走一遍

样例 1：

- HR：Alice 20000、Bob 40000、Bob 5000，总费用 `65000`，最大单笔 `40000`。
- IT：Carol 25000、David 30000，总费用 `55000`，最大单笔 `30000`。

两个部门都满足条件，结果：

```text
HR,  65000, 40000
IT,  55000, 30000
```

样例 2 中 Operations 虽然有一笔 10000 的单笔费用，但部门总费用不足 50000，因此未出现。

## 复杂度推导

设部门数 `D`、员工数 `M`、费用记录数 `E`。

- 连接操作最坏需要遍历 `departments × employees × expenses`，但通过 `dept_id` 与 `emp_id` 等值连接，实际可视为 `O(D + M + E)`（哈希连接）或带对数因子的排序合并。
- 分组聚合只需一次遍历费用记录，时间为 `O(E)`，分组空间 `O(D)`。
- 总体时间 `O(D + M + E)`，空间 `O(D)`。

## 替代方案与权衡

- **CTE 先按员工聚合**：先把每个员工的费用加总并取最大单笔，再按部门聚合。逻辑更清晰，但会多一次物化步骤，效率相近。
- **在 WHERE 中过滤单笔 ≥10000**：如果先用 `WHERE x.amount >= 10000` 过滤，会丢失小额费用，导致 `total_expenses` 偏小，结果错误。因此单笔门槛必须放在 `HAVING` 的 `MAX` 中。

## SQL 答案

```sql
-- Report department name with both total and maximum single expense.
SELECT d.dept_name, SUM(x.amount) AS total_expenses, MAX(x.amount) AS max_individual_expense
-- Walk from departments to employees to their expense records.
FROM departments AS d JOIN employees AS e ON e.dept_id = d.dept_id
-- Connect expenses and collapse rows into one summary per department.
JOIN expenses AS x ON x.emp_id = e.emp_id GROUP BY d.dept_id, d.dept_name
-- Enforce both thresholds: department total > 50,000 and at least one expense >= 10,000.
HAVING SUM(x.amount) > 50000 AND MAX(x.amount) >= 10000
-- Show the highest spenders first, and break ties alphabetically.
ORDER BY total_expenses DESC, d.dept_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

测试文件会为每个样例创建独立的内存数据库；仓库根目录的 `database.sqlite3` 仅用于样例 1 初始化。

---

← [上一题: 18. Product Discount Analysis](../18-product-discount-analysis/README.md) | [下一题: 20. Employee Distribution by Salary Range](../20-employee-distribution-by-salary-range/README.md) →
