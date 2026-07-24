# 27. Top Performers by Department

> Expert-1 30 mins

## 题目

### Database Schema

You have two database tables, `departments` and `employees`:

### Table: `departments`

- integer column `dept_id` (primary key)
- text column `dept_name` (name of the department)

### Table: `employees`

- integer column `emp_id` (primary key)
- text column `emp_name` (name of the employee)
- integer column `dept_id` (foreign key referencing `departments.dept_id`)
- integer column `performance_score` (employee's performance score)

### User Task

Write an SQL query to find the **top two performers** from each department based on their `performance_score`.

- If there is a tie in `performance_score`, sort the results by `emp_name` alphabetically.
- Include the department name, employee name, and their performance score in the result.

The output should have the following columns:

- `dept_name`
- `emp_name`
- `performance_score`

Sort the results by `dept_name` alphabetically and, within each department, by `performance_score` in descending order, then by `emp_name` alphabetically.

## 直观理解

想象每个部门都是一个小赛场，我们要给每个赛场的前两名发奖牌。做法是：先按部门把员工分开，在每个部门内部按绩效从高到低排队；如果两人分数相同，就按姓名字母顺序决定先后。最后每个部门只保留排在前两名的员工，再把所有部门的结果按部门名和绩效整理好。

## 关键观察

- 排名必须“每个部门内部独立进行”，因此窗口函数需要 `PARTITION BY d.dept_id`，而不是在整个表上排名。
- 部门间的结果排序与窗口内的排序不同：窗口内排序决定取谁，最终 `ORDER BY` 决定输出顺序。
- 题目要求“前两名”，并列时按姓名排序只保留两人，因此使用 `ROW_NUMBER()` 而不是 `RANK()`。`ROW_NUMBER()` 会按 `performance_score DESC, emp_name` 给出唯一编号，正好满足“前两名”的精确限制。

## 查询步骤

1. 将 `departments` 与 `employees` 按 `dept_id` 连接，获得部门名称和员工绩效。
2. 使用 `ROW_NUMBER() OVER (PARTITION BY d.dept_id ORDER BY e.performance_score DESC, e.emp_name)` 为每个部门内的员工编号。
3. 筛选出编号 `rn <= 2` 的员工。
4. 按 `dept_name, performance_score DESC, emp_name` 输出最终结果。

## 举例走一遍

以样例 1 为例，员工数据如下：

| emp_name | dept_name | performance_score |
|---|---|---|
| Alice | Engineering | 85 |
| Bob | Engineering | 92 |
| Carol | Engineering | 85 |
| David | HR | 88 |
| Eve | HR | 80 |
| Frank | HR | 88 |
| Grace | Marketing | 90 |
| Hannah | Marketing | 85 |
| Ian | Marketing | 75 |

**第一步：CTE `ranked`**

在每个部门内按绩效降序、姓名升序编号：

| dept_name | emp_name | performance_score | rn |
|---|---|---|---|
| Engineering | Bob | 92 | 1 |
| Engineering | Alice | 85 | 2 |
| Engineering | Carol | 85 | 3 |
| HR | David | 88 | 1 |
| HR | Frank | 88 | 2 |
| HR | Eve | 80 | 3 |
| Marketing | Grace | 90 | 1 |
| Marketing | Hannah | 85 | 2 |
| Marketing | Ian | 75 | 3 |

Engineering 中 Alice 和 Carol 并列 85，按姓名升序 Alice 在前，因此 Alice 获得编号 2，Carol 编号 3。

**第二步：筛选 `rn <= 2`**

保留每个部门的前两名。

**第三步：最终排序**

按部门名、绩效降序、姓名升序输出：

| dept_name | emp_name | performance_score |
|---|---|---|
| Engineering | Bob | 92 |
| Engineering | Alice | 85 |
| HR | David | 88 |
| HR | Frank | 88 |
| Marketing | Grace | 90 |
| Marketing | Hannah | 85 |

## 复杂度推导

设员工表有 `E` 行，部门表有 `D` 行。

- 连接操作 `departments JOIN employees` 需要扫描两个表，时间复杂度约为 `O(E log D)`（有索引）或 `O(E · D)`（嵌套循环）。
- 窗口函数 `ROW_NUMBER()` 在每个部门分区上排序，所有分区总大小为 `E`，总排序代价为 `O(E log E)`。
- 最终筛选和排序代价为 `O(E)` 和 `O(E log E)`。
- 总体时间复杂度可视为 `O(E log E)`，空间复杂度为 `O(E)`，用于存储窗口编号和排序。

## 替代方案与权衡

- **`RANK()` 或 `DENSE_RANK()`**：这两种函数会保留并列者，导致一个部门可能出现超过两人。例如 Engineering 中 Bob 第一、Alice 和 Carol 并列第二，若用 `RANK()` 会保留三人，不符合“top two”的精确要求。
- **相关子查询**：对每个员工，用子查询统计同部门中绩效更高或绩效相同但姓名更小的员工数量，然后筛选数量小于 2 的行。这种写法在标准 SQL 中可行，但可读性差，且性能通常低于窗口函数，尤其在数据量大时。
- **`GROUP_CONCAT` + 字符串处理**：可以先聚合，再用字符串函数取前两名。这种方法既依赖数据库特定函数，又难以保证排序和并列逻辑，不推荐。

## SQL 答案

```sql
WITH ranked AS (
  SELECT d.dept_name, e.emp_name, e.performance_score,
  ROW_NUMBER() OVER (PARTITION BY d.dept_id ORDER BY e.performance_score DESC, e.emp_name) AS rn
  FROM departments AS d JOIN employees AS e ON e.dept_id = d.dept_id
)
SELECT dept_name, emp_name, performance_score FROM ranked WHERE rn <= 2
ORDER BY dept_name, performance_score DESC, emp_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 26. Top 3 Customers (with ties)](../26-top-3-customers-with-ties/README.md) | [下一题: 28. Store Sales Leaderboard](../28-store-sales-leaderboard/README.md) →
