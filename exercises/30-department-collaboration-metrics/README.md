# 30. Department Collaboration Metrics

> Expert-2 30 mins

## 题目

### Database Schema

You have two tables: `departments` and `collaborations`.

### Table: `departments`

- integer column `dept_id` (primary key)
- text column `dept_name` (name of the department)

### Table: `collaborations`

- integer column `collab_id` (primary key)
- integer column `dept_id_1` (ID of the first department, references `departments.dept_id`)
- integer column `dept_id_2` (ID of the second department, references `departments.dept_id`)
- integer column `hours_worked` (total hours worked together by the two departments)

### User Task

Write an SQL query to calculate the **collaboration metrics** for each department:

1. For each department, find:
   - `total_hours` worked with other departments (sum of all hours where the department was either `dept_id_1` or `dept_id_2`).
   - `unique_collaborations` count (number of distinct departments this department collaborated with).
2. A department should only be included in the results if:
   - It has collaborated with **at least 3 distinct departments**.
   - It has contributed to **at least 100 total hours** of collaboration.

The output should include:

- `dept_name`
- `total_hours`
- `unique_collaborations`

### Constraints:

- Sort the results by:
  1. `total_hours` in descending order.
  2. `dept_name` alphabetically in case of ties.

## 直观理解

协作表把每次合作记录为一条“无向边”：部门 A 和部门 B 一起工作了若干小时。但对每个部门来说，它可能出现在 `dept_id_1` 列，也可能出现在 `dept_id_2` 列。为了按部门统计，我们需要先把每条无向边拆成两条有向边：A→B 和 B→A。然后对每个部门，统计它所有出边的工时总和，以及它合作过的不同部门数量。

## 关键观察

- 由于协作关系没有方向性，单条记录 `(A, B, h)` 对 A 和 B 都应计入 `h` 小时。`UNION ALL` 把原始行复制并翻转方向，是处理无向图统计的标准技巧。
- `COUNT(DISTINCT other_id)` 用于计算“不同合作部门数”。如果同一对部门有多次合作记录，只算一个唯一合作方。
- 两个过滤条件都是组级条件：至少 3 个不同合作部门、至少 100 小时。因此它们必须放在 `HAVING` 中，而不是 `WHERE` 中。

## 查询步骤

1. 在 `pairs` CTE 中，把每条协作记录拆成两个方向，保持 `hours_worked` 不变。
2. 将 `pairs` 与 `departments` 连接，获取部门名称。
3. 按 `dept_id, dept_name` 分组。
4. 计算 `SUM(p.hours_worked)` 得到 `total_hours`。
5. 计算 `COUNT(DISTINCT p.other_id)` 得到 `unique_collaborations`。
6. 用 `HAVING` 过滤掉不满足条件的部门。
7. 按 `total_hours DESC, dept_name` 排序输出。

## 举例走一遍

以样例 1 为例：

**departments**

| dept_id | dept_name |
|---|---|
| 1 | HR |
| 2 | IT |
| 3 | Finance |
| 4 | Marketing |
| 5 | Operations |

**collaborations**

| collab_id | dept_id_1 | dept_id_2 | hours_worked |
|---|---|---|---|
| 1 | 1 | 2 | 40 |
| 2 | 1 | 3 | 60 |
| 3 | 1 | 4 | 20 |
| 4 | 2 | 3 | 50 |
| 5 | 2 | 5 | 30 |
| 6 | 3 | 4 | 40 |
| 7 | 4 | 5 | 70 |

**第一步：CTE `pairs`**

每条记录拆成两个方向：

| dept_id | other_id | hours_worked |
|---|---|---|
| 1 | 2 | 40 |
| 2 | 1 | 40 |
| 1 | 3 | 60 |
| 3 | 1 | 60 |
| 1 | 4 | 20 |
| 4 | 1 | 20 |
| 2 | 3 | 50 |
| 3 | 2 | 50 |
| 2 | 5 | 30 |
| 5 | 2 | 30 |
| 3 | 4 | 40 |
| 4 | 3 | 40 |
| 4 | 5 | 70 |
| 5 | 4 | 70 |

**第二步：分组聚合**

| dept_name | total_hours | unique_collaborations |
|---|---|---|
| HR | 120 | 3 |
| IT | 120 | 3 |
| Finance | 150 | 3 |
| Marketing | 130 | 3 |
| Operations | 100 | 2 |

**第三步：`HAVING` 过滤**

Operations 虽然总工时为 100，但只与 2 个不同部门合作，不满足“至少 3 个”的条件，被剔除。

**第四步：最终排序**

按 `total_hours DESC, dept_name` 输出：

| dept_name | total_hours | unique_collaborations |
|---|---|---|
| Finance | 150 | 3 |
| Marketing | 130 | 3 |
| HR | 120 | 3 |
| IT | 120 | 3 |

HR 和 IT 总工时相同，按名称升序 HR 在前。

## 复杂度推导

设 `collaborations` 表有 `C` 行，部门表有 `D` 行。

- `UNION ALL` 把 `C` 行翻倍为 `2C` 行，时间复杂度为 `O(C)`。
- 与 `departments` 连接，时间复杂度约为 `O(C log D)`（有索引）或 `O(C · D)`（嵌套循环）。
- 分组聚合需要对 `2C` 行按部门分组，时间复杂度为 `O(C log C)` 或 `O(C)`（哈希聚合）。
- `COUNT(DISTINCT other_id)` 需要在每个分组内去重，最坏情况下额外代价为 `O(C)`。
- 总体时间复杂度为 `O(C log C)`，空间复杂度为 `O(D)` 用于存储分组结果。

## 替代方案与权衡

- **`OR` 条件 + 条件聚合**：可以先用 `WHERE dept_id_1 = X OR dept_id_2 = X` 的方式为每个部门查询，但需要为每个部门单独执行一次查询，效率低下，不适合一次性统计所有部门。
- **两次聚合再合并**：可以分别按 `dept_id_1` 和 `dept_id_2` 聚合，再用 `UNION ALL` 合并结果。这种方法与当前方案本质相同，但 CTE 更清晰地把“无向边转有向边”这一意图表达出来。
- **`JOIN` 替代 `UNION ALL`**：可以通过自连接或条件连接把两个方向合并，但通常不如 `UNION ALL` 直观，且容易引入重复行或遗漏。

## SQL 答案

```sql
WITH pairs AS (
  SELECT dept_id_1 AS dept_id, dept_id_2 AS other_id, hours_worked FROM collaborations
  UNION ALL SELECT dept_id_2, dept_id_1, hours_worked FROM collaborations
)
SELECT d.dept_name, SUM(p.hours_worked) AS total_hours,
COUNT(DISTINCT p.other_id) AS unique_collaborations
FROM departments AS d JOIN pairs AS p ON p.dept_id = d.dept_id
GROUP BY d.dept_id, d.dept_name HAVING COUNT(DISTINCT p.other_id) >= 3 AND SUM(p.hours_worked) >= 100
ORDER BY total_hours DESC, d.dept_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 29. Recursive Hierarchy Insights](../29-recursive-hierarchy-insights/README.md) | [下一题: 31. Highest Sales By Product](../31-highest-sales-by-product/README.md) →
