# 23. Departmental Top Scorer

> Expert-1 40 mins

## 题目

给定两张表：

- `employees`：`emp_id`（主键）、`emp_name`（员工姓名）、`department`（部门名称）。
- `performance`：`record_id`（主键）、`emp_id`（外键）、`score`（绩效分数 1–100）、`hours_worked`（工时）。

请为每个部门选出表现最好的员工，规则如下：

1. 按员工所有绩效记录的 `score` 总和 `total_score` 最高者胜出。
2. 若 `total_score` 相同，则 `total_hours`（所有记录工时总和）更高者胜出。
3. 若仍相同，则选择 `emp_name` 字母更前者。

返回 `department`、`emp_name`、`total_score`、`total_hours`，按 `department` 升序排列。

## 直观理解

把每个部门当成一场比赛：先按员工把多次成绩和工时分别加总，得到每位选手的“总分”和“总工时”；然后在部门内部按“总分 → 总工时 → 姓名”的规则排序，取第一名。

## 关键观察

- 必须先对员工聚合，因为 `performance` 表中同一员工有多条记录。
- 使用 `ROW_NUMBER()` 并按部门分区、按三级规则排序，可以一次性确定每部门唯一的 Top 1。
- 选用 `ROW_NUMBER` 而非 `RANK`，因为 `RANK` 会让并列者共享名次，而题目要求用姓名再次决出唯一胜者。

## 查询步骤

1. 定义 CTE `totals`：将 `employees` 与 `performance` 按 `emp_id` 连接，按 `emp_id`、`emp_name`、`department` 分组，计算 `SUM(score)` 与 `SUM(hours_worked)`。
2. 定义 CTE `ranked`：在 `totals` 基础上，用 `ROW_NUMBER() OVER (PARTITION BY department ORDER BY total_score DESC, total_hours DESC, emp_name)` 为每个部门的员工编号。
3. 从 `ranked` 中选择 `rn = 1` 的行，输出 `department`、`emp_name`、`total_score`、`total_hours`。
4. 按 `department` 升序输出。

## 举例走一遍

样例 1 的员工聚合结果：

| department  | emp_name | total_score | total_hours |
|-------------|----------|-------------|-------------|
| Engineering | Alice    | 185         | 90          |
| Engineering | Bob      | 190         | 100         |
| HR          | Cathy    | 165         | 110         |

Engineering 中 Bob 的总分高于 Alice，因此 Bob 胜出；HR 只有 Cathy。最终输出：

```text
Engineering, Bob,   190, 100
HR,          Cathy, 165, 110
```

样例 2 中 Sales 的 Frank 与 Ethan 总分均为 180，但 Frank 总工时 95 高于 Ethan 的 70，因此 Frank 入选。

## 复杂度推导

设绩效记录数为 `R`，员工数为 `E`，部门数为 `D`。

- 聚合阶段需要扫描 `performance` 一次并维护 `E` 个分组，时间 `O(R)`，空间 `O(E)`。
- 窗口函数 `ROW_NUMBER` 按部门分区排序，时间约为 `O(E log E)`（每个部门内排序），空间 `O(E)`。
- 总体时间 `O(R + E log E)`，空间 `O(E)`。

## 替代方案与权衡

- **相关子查询**：对每位员工检查是否存在同部门员工按规则更优。时间复杂度 `O(E^2)`，在数据量大时远不如窗口函数。
- **两次聚合 + 自连接**：先算每部门最大总分，再找出最大工时，再用姓名决胜。逻辑分散，代码冗长，容易遗漏并列处理。
- **`RANK` + 外层去并列**：用 `RANK` 得到部门第一梯队，再按姓名取最小。可行，但 `ROW_NUMBER` 已经把决胜规则内聚到排序中，更直接。

## SQL 答案

```sql
-- Aggregate each employee's performance records into totals.
WITH totals AS (
  -- Keep identifying columns so we can report department and employee name later.
  SELECT e.emp_id, e.emp_name, e.department, SUM(p.score) AS total_score, SUM(p.hours_worked) AS total_hours
  -- Link performance rows to their employee.
  FROM employees AS e JOIN performance AS p ON p.emp_id = e.emp_id
  -- One summary row per employee.
  GROUP BY e.emp_id, e.emp_name, e.department
), ranked AS (
  -- Assign a deterministic rank within each department using the required tie-breakers.
  SELECT *, ROW_NUMBER() OVER (PARTITION BY department ORDER BY total_score DESC, total_hours DESC, emp_name) AS rn FROM totals
)
-- Keep only the top-ranked employee per department and sort by department name.
SELECT department, emp_name, total_score, total_hours FROM ranked WHERE rn = 1 ORDER BY department;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

测试文件会为每个样例创建独立的内存数据库；仓库根目录的 `database.sqlite3` 仅用于样例 1 初始化。

---

← [上一题: 22. Products Above Average Revenue](../22-products-above-average-revenue/README.md) | [下一题: 24. Employee With Most Working Hours](../24-employee-with-most-working-hours/README.md) →
