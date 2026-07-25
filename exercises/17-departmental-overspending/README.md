# 17. Departmental Overspending

> Hard-1 20 mins

## 题目

给定两张表：

- `departments`：`dept_id`（主键）、`dept_name`（部门名称）、`annual_budget`（年度预算）。
- `expenses`：`expense_id`（主键）、`dept_id`（外键）、`amount`（费用金额）、`expense_date`（费用日期）。

请编写 SQL，找出年度总费用超过年度预算的部门。对每家部门：

1. 计算 `total_expenses`（费用总额）。
2. 计算 `overspend = total_expenses - annual_budget`（超支金额）。

只保留 `total_expenses > annual_budget` 的部门，结果按 `overspend` 降序排列，超支相同则按 `dept_name` 字母升序排列。输出列为 `dept_name`、`total_expenses`、`overspend`。

## 直观理解

把每个部门当成一个记账本：先把属于该部门的所有支出加起来得到总花费，再与年初预算比较；如果超支，就把部门名、总花费和超支额列出来。核心思路就是“先汇总，再比较”。

## 关键观察

- `GROUP BY` 必须包含 `dept_id`、`dept_name` 和 `annual_budget`，这样预算才能在聚合后仍稳定地出现在每一行。
- 过滤条件依赖聚合结果 `SUM(e.amount)`，因此必须用 `HAVING`，不能用 `WHERE`。
- `overspend` 的计算表达式与 `HAVING` 中使用的求和表达式一致，避免引入多余子查询。

## 查询步骤

1. 通过 `dept_id` 将 `departments` 与 `expenses` 连接，让每一笔费用都带上该部门预算。
2. 按 `dept_id`、`dept_name`、`annual_budget` 分组，把一个部门的所有费用折叠成一行。
3. 计算 `SUM(e.amount)` 得到 `total_expenses`，再用它减去 `annual_budget` 得到 `overspend`。
4. 使用 `HAVING SUM(e.amount) > d.annual_budget` 排除未超支部门。
5. 按 `overspend DESC, d.dept_name ASC` 排序输出。

## 举例走一遍

样例 1：

| dept_name | annual_budget | expenses       | total_expenses | overspend |
|-----------|---------------|----------------|----------------|-----------|
| HR        | 50000         | 20000, 40000   | 60000          | 10000     |
| IT        | 80000         | 50000, 40000   | 90000          | 10000     |
| Marketing | 60000         | 25000, 30000   | 55000          | 未超支     |

Marketing 未超支被过滤，HR 与 IT 超支额相同，按名称字母 HR 在前、IT 在后。结果：

```text
HR,    60000, 10000
IT,    90000, 10000
```

## 复杂度推导

设部门数为 `D`，费用记录数为 `E`。

- 连接操作：在 SQLite 默认无索引时通常采用嵌套循环或扫描，时间约为 `O(D + E)`（哈希连接）或 `O(E · log D)`（排序合并）。
- 分组聚合需要遍历所有费用一次并维护 `D` 个分组，时间为 `O(E)`，额外空间 `O(D)`。
- 总时间约为 `O(D + E)`，空间 `O(D)`。

## 替代方案与权衡

- **子查询方式**：先用子查询得到每个部门的 `total_expenses`，再在外层过滤并计算 `overspend`。可读性更好，但 SQLite 可能需要物化中间结果，通常不如 `HAVING` 直接。
- **LEFT JOIN 包含零费用部门**：可以列出没有费用的部门，但它们的总费用不可能超过预算，对结果无益，反而增加计算量。

## SQL 答案

```sql
-- Attach the annual budget to every expense row via the department key.
SELECT d.dept_name, SUM(e.amount) AS total_expenses,
-- Derive overspend from the same aggregate so the value matches the filter.
SUM(e.amount) - d.annual_budget AS overspend
FROM departments AS d JOIN expenses AS e ON e.dept_id = d.dept_id
-- Aggregate per department and immediately filter out departments that stayed within budget.
GROUP BY d.dept_id, d.dept_name, d.annual_budget HAVING SUM(e.amount) > d.annual_budget
-- Show the largest overspenders first, and alphabetize departments with the same overspend.
ORDER BY overspend DESC, d.dept_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

测试文件会为每个样例创建独立的内存数据库；仓库根目录的 `database.sqlite3` 仅用于样例 1 初始化。

---

← [上一题: 16. Regional Spending Analysis](../16-regional-spending-analysis/README.md) | [下一题: 18. Product Discount Analysis](../18-product-discount-analysis/README.md) →
