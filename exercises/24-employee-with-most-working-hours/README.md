# 24. Employee With Most Working Hours

> Expert-1 20 mins

## 题目

给定两张表：

- `employees`：`emp_id`（主键）、`emp_name`（员工姓名）、`department`（部门）。
- `projects`：`project_id`（主键）、`emp_id`（外键）、`project_name`（项目名称）、`hours_worked`（工时）、`start_date`（项目开始日期）。

请编写 SQL，找出在项目开始日期 **晚于 2023-01-01** 的项目中，总工时最多的 **前 3 名员工**。

返回 `emp_name`、`total_hours`、`project_count`：

- `total_hours`：员工在这些项目上的工时总和。
- `project_count`：员工参与的不同项目数。

若总工时相同，先按 `project_count` 降序排列，再按 `emp_name` 字母升序排列。

## 直观理解

像一次“年度加班榜”：先筛掉 2023 年 1 月 1 日之前启动的老项目，再把每位员工的近期工时和项目数汇总，最后按工时、项目数、姓名依次排序，取前三名。

## 关键观察

- 日期过滤必须在聚合之前完成：若放在 `HAVING` 中，老项目的工时会先被计入总和，导致结果错误。
- 用 `COUNT(DISTINCT project_id)` 统计参与的不同项目数，避免同一项目多行记录被重复计数。
- `LIMIT 3` 放在排序之后，直接得到前三名。

## 查询步骤

1. 将 `employees` 与 `projects` 按 `emp_id` 连接。
2. 使用 `WHERE p.start_date > '2023-01-01'` 过滤近期项目。
3. 按 `emp_id`、`emp_name` 分组，汇总每个员工的数据。
4. 计算 `SUM(p.hours_worked)` 作为 `total_hours`。
5. 计算 `COUNT(DISTINCT p.project_id)` 作为 `project_count`。
6. 按 `total_hours DESC, project_count DESC, emp_name ASC` 排序。
7. 使用 `LIMIT 3` 取前三名。

## 举例走一遍

样例 1 中，先过滤掉 David 的 Infrastructure（开始日期 2022-12-15），剩余项目：

| emp_name | 项目                 | hours | project_count |
|----------|----------------------|-------|---------------|
| Alice    | Recruitment, Training| 50    | 2             |
| Bob      | DevOps               | 50    | 1             |
| Carol    | Auditing, Budgeting  | 55    | 2             |

排序：Carol（55, 2）第一；Alice 与 Bob 总工时都是 50，Alice 项目数 2 多于 Bob 的 1，因此 Alice 第二、Bob 第三。结果：

```text
Carol, 55, 2
Alice, 50, 2
Bob,   50, 1
```

## 复杂度推导

设项目数为 `P`，员工数为 `E`。

- `WHERE` 过滤需要扫描项目表一次，时间 `O(P)`。
- 分组聚合在过滤后的结果上进行，时间 `O(P)`，空间 `O(E)`。
- 排序取前三的时间为 `O(E log E)`；理论上可用堆优化到 `O(E)`，但 SQL 引擎通常直接排序。
- 总体时间 `O(P + E log E)`，空间 `O(E)`。`emp_id` 与 `start_date` 索引可加速过滤和连接。

## 替代方案与权衡

- **窗口函数 `ROW_NUMBER`**：先计算聚合，再用 `ROW_NUMBER() OVER (ORDER BY ...)` 排名并取 `rn <= 3`。适用于需要保留完整排名的场景，但本题的 `ORDER BY + LIMIT` 更简洁。
- **把日期过滤放到 HAVING**：`HAVING MIN(start_date) > '2023-01-01'` 语义错误，会保留老项目，不应采用。
- **先按员工聚合全部项目，再过滤日期**：同样会先把老项目工时算进 `total_hours`，结果偏大。

## SQL 答案

```sql
-- Return employee name, recent total hours, and number of distinct projects worked on.
SELECT e.emp_name, SUM(p.hours_worked) AS total_hours,
-- Count distinct projects in case multiple rows exist for the same project.
COUNT(DISTINCT p.project_id) AS project_count
FROM employees AS e JOIN projects AS p ON p.emp_id = e.emp_id WHERE p.start_date > '2023-01-01'
-- Group by employee and sort by the three tie-breakers, keeping only the top three.
GROUP BY e.emp_id, e.emp_name ORDER BY total_hours DESC, project_count DESC, e.emp_name LIMIT 3;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

测试文件会为每个样例创建独立的内存数据库；仓库根目录的 `database.sqlite3` 仅用于样例 1 初始化。

---

← [上一题: 23. Departmental Top Scorer](../23-departmental-top-scorer/README.md) | [下一题: 25. Department Max Salaries](../25-department-max-salaries/README.md) →
