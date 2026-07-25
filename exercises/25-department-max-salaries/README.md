# 25. Department Max Salaries

> Expert-1 30 mins

## 题目

### Database Schema

You have two database tables, `departments` and `employees`:

### Table: `departments`

- integer column `dept_id` (primary key)
- text column `dept_name`

### Table: `employees`

- integer column `emp_id` (primary key)
- text column `emp_name`
- integer column `salary`
- integer column `dept_id` (foreign key referencing `departments.dept_id`)

### User Task

Write an SQL query that returns each department's name and the **maximum salary** of its employees who earn more than 50000.

- Only include departments where at least two employees meet this salary condition.
- Sort the results by the maximum salary in ascending order.

## 直观理解

想象你在整理一份“高薪榜”：先把所有员工按部门分组，只留下年薪超过 5 万的员工；然后只保留那些合格员工不少于两人的部门，并写下该部门合格员工中的最高工资。最终把各部门按最高工资从低到高排列，就像把一摞卡片按金额从小到大叠好。

## 关键观察

- 这道题有两个过滤条件：行级过滤（`salary > 50000`）和组级过滤（合格员工不少于两人）。行级过滤必须在聚合之前完成，组级过滤必须在聚合之后完成。
- 最大工资只需要在“通过行级过滤”的数据上计算，因此 `WHERE` 必须出现在 `GROUP BY` 之前，而 `HAVING` 用于在分组结果上剔除人数不足的部门。
- 结果需要按 `max_salary` 升序输出，可以直接使用查询列别名排序。

## 查询步骤

1. 从 `employees` 表中过滤出 `salary > 50000` 的员工。
2. 将这些员工通过 `dept_id` 与 `departments` 表连接，获得部门名称。
3. 按 `dept_id` 和 `dept_name` 分组，保证每个部门只生成一行。
4. 用 `MAX(e.salary)` 计算每个部门的最高合格工资。
5. 用 `HAVING COUNT(*) >= 2` 剔除合格员工不足两人的部门。
6. 按 `max_salary` 升序排列结果。

## 举例走一遍

以样例 1 为例：

| emp_name | salary | dept_name |
|---|---|---|
| Alice Johnson | 60000 | Marketing |
| Bob Williams | 70000 | Marketing |
| Carol Smith | 52000 | Engineering |
| David Andrews | 48000 | Engineering |
| Ellen Reeves | 75000 | Finance |
| Frank Nelson | 76000 | Finance |
| Gary Thompson | 55000 | Finance |

先执行 `WHERE e.salary > 50000`，David Andrews 被剔除：

- Marketing：Alice（60000）、Bob（70000），共 2 人，最高 70000
- Engineering：Carol（52000），共 1 人，不足 2 人，整组剔除
- Finance：Ellen（75000）、Frank（76000）、Gary（55000），共 3 人，最高 76000

最终按最高工资升序得到：

| dept_name | max_salary |
|---|---|
| Marketing | 70000 |
| Finance | 76000 |

## 复杂度推导

设员工表有 `E` 行，部门表有 `D` 行。

- 行级过滤 `WHERE e.salary > 50000` 需要扫描 `employees` 一次，代价为 `O(E)`。
- 与 `departments` 的等值连接代价约为 `O(E log D)` 或 `O(E)`（若 `dept_id` 上有索引）。
- 分组聚合需要对过滤后的员工行进行分组，最坏情况下需要排序或哈希，代价为 `O(E log E)` 或 `O(E)`。
- 因此整体时间复杂度可视为 `O(E log E)`，空间复杂度为 `O(D)` 用于存储分组结果。

## 替代方案与权衡

- **子查询 + 派生表**：可以先用子查询过滤出 `salary > 50000` 的员工，再分组。语义等价，但多一层嵌套可读性稍差；现代优化器通常会把它展开为相同的执行计划。
- **先 `GROUP BY` 再 `HAVING MAX(salary) > 50000`**：这种写法错误，因为 `HAVING MAX(salary) > 50000` 只要求部门里有人工资超过 5 万，并不能保证所有参与 `MAX` 计算的人都满足 `salary > 50000`，也无法表达“至少两人”的条件。
- **窗口函数 `COUNT(*) OVER (PARTITION BY dept_id)`**：可以先过滤再开窗计数，最后筛选，但窗口函数方案通常比 `HAVING` 更冗长，且没有性能优势。

## SQL 答案

```sql
SELECT d.dept_name, MAX(e.salary) AS max_salary
FROM departments AS d JOIN employees AS e ON e.dept_id = d.dept_id WHERE e.salary > 50000
GROUP BY d.dept_id, d.dept_name HAVING COUNT(*) >= 2 ORDER BY max_salary;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 24. Employee With Most Working Hours](../24-employee-with-most-working-hours/README.md) | [下一题: 26. Top 3 Customers (with ties)](../26-top-3-customers-with-ties/README.md) →
