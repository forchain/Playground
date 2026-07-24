# 32. Department Task Load Analysis

> Expert-2 30 mins

## 题目

### Database Schema

You manage a task tracking system with two tables: `departments` and `tasks`.

### Table: `departments`

- integer column `dept_id` (primary key)
- text column `dept_name` (name of the department)

### Table: `tasks`

- integer column `task_id` (primary key)
- integer column `dept_id` (foreign key referencing `departments.dept_id`)
- text column `task_type` (type of the task; e.g., 'critical', 'major', 'minor')
- integer column `task_count` (number of tasks of this type assigned to the department)

### User Task

Write an SQL query to calculate the **task distribution metrics** for each department, with the following requirements:

1. **Total Tasks**: Calculate the total number of tasks assigned to each department.
2. **Distinct Task Types**: Count the number of distinct task types (`task_type`) in each department.
3. **Largest Task Type**: Identify the task type with the highest `task_count` in each department.
   - If two task types have the same `task_count`, choose the one that comes first alphabetically.

Include only departments where:

- The **total number of tasks** is greater than `50`.

The output should include:

- `dept_name`
- `total_tasks`
- `distinct_task_types`
- `largest_task_type`
- `largest_task_count`

### Constraints:

- Sort the results by `total_tasks` in descending order. If there is a tie, sort alphabetically by `dept_name`.

## 直观理解

把每个部门的任务按类型先合并一次，然后同时做三件事：算总任务数、数有几种类型、找出数量最多的那一种类型。这就像盘点仓库：先按品类码货，再同时统计总件数、品类数和最大品类的件数。最后只保留总件数超过 50 的部门，并按总件数从高到低排列。

## 关键观察

- 同一部门同一 `task_type` 可能出现多条记录，因此需要先按 `dept_id, task_type` 聚合一次，得到每个部门每种任务类型的准确数量。
- `total_tasks` 和 `distinct_task_types` 可以从 `type_totals` 再按 `dept_id` 聚合得到。
- 最大任务类型需要用 `ROW_NUMBER()` 在每个部门内按 `type_count DESC, task_type` 编号，取 `rn = 1`。`task_type` 升序用于打破并列。
- 总任务数大于 50 的过滤是组级条件，应放在 `WHERE m.total_tasks > 50`（在 `metrics` 聚合后）或 `HAVING` 中。这里因为 `metrics` 已经聚合好，用 `WHERE` 过滤即可。

## 查询步骤

1. 在 `type_totals` CTE 中，按 `dept_id, task_type` 聚合 `task_count`。
2. 在 `metrics` CTE 中，按 `dept_id` 聚合 `type_totals`，得到 `total_tasks` 和 `distinct_task_types`。
3. 在 `ranked` CTE 中，对 `type_totals` 使用 `ROW_NUMBER()` 按 `type_count DESC, task_type` 编号，得到每个部门的最大任务类型。
4. 将 `metrics` 与 `ranked` 连接，取 `rn = 1`；再与 `departments` 连接获取部门名称。
5. 过滤 `total_tasks > 50` 的部门。
6. 按 `total_tasks DESC, dept_name` 输出。

## 举例走一遍

以样例 1 为例，`tasks` 表如下：

| dept_id | task_type | task_count |
|---|---|---|
| 1 | critical | 30 |
| 1 | major | 20 |
| 1 | minor | 10 |
| 2 | critical | 25 |
| 2 | major | 30 |
| 2 | minor | 5 |
| 3 | critical | 20 |
| 3 | major | 15 |

`type_totals` 与输入相同（已去重）。`metrics` 得到：

| dept_id | total_tasks | distinct_task_types |
|---|---|---|
| 1 | 60 | 3 |
| 2 | 60 | 3 |
| 3 | 35 | 2 |

部门 3 总任务数 35，不满足 > 50，被剔除。

`ranked` 中各部门的最大任务类型：

| dept_id | largest_task_type | largest_task_count |
|---|---|---|
| 1 | critical | 30 |
| 2 | major | 30 |

最终输出：

| dept_name | total_tasks | distinct_task_types | largest_task_type | largest_task_count |
|---|---|---|---|---|
| Development | 60 | 3 | major | 30 |
| Research | 60 | 3 | critical | 30 |

Development 和 Research 总任务数相同，按名称升序 Development 在前。

## 复杂度推导

设 `tasks` 表有 `T` 行，部门数为 `D`，任务类型种类数为 `K`。

- `type_totals` 聚合：时间复杂度为 `O(T)` 或 `O(T log T)`。
- `metrics` 聚合：在 `type_totals` 上按部门聚合，规模为 `D·K`，时间复杂度为 `O(D·K)` 或 `O(D·K log(D·K))`。
- `ranked` 窗口函数：在每个部门内对任务类型排序，总规模为 `D·K`，时间复杂度为 `O(D·K log(D·K))`。
- 最终连接和过滤：时间复杂度为 `O(D)`。
- 总体时间复杂度为 `O(T + D·K log(D·K))`，空间复杂度为 `O(D·K)`。

## 替代方案与权衡

- **单次分组 + 窗口函数**：可以尝试在一次 `GROUP BY dept_id, task_type` 后同时用聚合函数和窗口函数计算所有指标，但 `COUNT(DISTINCT task_type)` 与 `ROW_NUMBER()` 的语义混在一起会降低可读性，拆成三个 CTE 更清晰。
- **相关子查询找最大任务类型**：对每个部门用子查询找出最大 `task_count` 的任务类型，但并列时仍需按名称排序，子查询写法冗长且性能通常不如 `ROW_NUMBER()`。

## SQL 答案

```sql
WITH type_totals AS (
  SELECT dept_id, task_type, SUM(task_count) AS type_count FROM tasks GROUP BY dept_id, task_type
), metrics AS (
  SELECT dept_id, SUM(type_count) AS total_tasks, COUNT(*) AS distinct_task_types FROM type_totals GROUP BY dept_id
), ranked AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY type_count DESC, task_type) AS rn FROM type_totals
)
SELECT d.dept_name, m.total_tasks, m.distinct_task_types,
r.task_type AS largest_task_type, r.type_count AS largest_task_count
FROM metrics AS m JOIN ranked AS r ON r.dept_id = m.dept_id AND r.rn = 1
JOIN departments AS d ON d.dept_id = m.dept_id WHERE m.total_tasks > 50
ORDER BY m.total_tasks DESC, d.dept_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 31. Highest Sales By Product](../31-highest-sales-by-product/README.md)
