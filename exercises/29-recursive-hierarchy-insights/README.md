# 29. Recursive Hierarchy Insights

> Expert-2 30 mins

## 题目

### Database Schema

You have two tables: `employees` and `hierarchy`.

### Table: `employees`

- integer column `emp_id` (primary key)
- text column `emp_name` (name of the employee)

### Table: `hierarchy`

- integer column `emp_id` (ID of the employee; references `employees.emp_id`)
- integer column `manager_id` (ID of the employee's manager; references `employees.emp_id`)

### User Task

Write an SQL query to calculate the **total number of employees reporting directly and indirectly** to each manager, including the manager themselves. For simplicity:

- A manager is anyone who has at least one direct report in the `hierarchy` table.
- Include managers who report to another manager (mid-level managers).

The output should include:

- `manager_id`
- `manager_name`
- `total_reports` (total employees directly and indirectly reporting to the manager, including the manager).

### Constraints:

- Sort the results by `total_reports` in descending order, and in case of ties, by `manager_name` alphabetically.

## 直观理解

想象每个经理都是一棵树的根节点，他的直接下属是树枝，下属的下属是更小的树枝，一直延伸到叶子。我们要数每棵树下有多少人，包括树根自己。递归 CTE 就像一只沿着树枝不断往下爬的松鼠：先站在树根上，然后一级一级往下走，把所有遇到的员工都记下来。

## 关键观察

- 递归 CTE 需要两个部分：锚定成员（起始点）和递归成员（向下延伸）。锚定成员应把所有经理自己先加入结果集，这样最终计数才能包含经理本人。
- 递归成员把当前已找到的员工当作“上级”，在 `hierarchy` 中查找以他们为经理的员工，从而一层层扩展。
- 最终用 `COUNT(*)` 对 `manager_id` 分组，即可得到每个经理下的所有节点数（含自己）。

## 查询步骤

1. 锚定成员：从 `hierarchy` 中找出所有 `manager_id`（即有直接下属的经理），并把 `(manager_id, manager_id)` 加入 `reports`。
2. 递归成员：将 `reports` 与 `hierarchy` 连接，条件是 `hierarchy.manager_id = reports.emp_id`，从而把当前员工的下属也加入 `reports`，同时保持原始的 `manager_id`。
3. 递归结束后，`reports` 表中每个经理对应多行，每行代表该经理下属树中的一个员工（含经理自己）。
4. 与 `employees` 表连接，获取经理姓名。
5. 按 `manager_id` 和 `manager_name` 分组，计算每个经理对应的行数，即 `total_reports`。
6. 按 `total_reports DESC, manager_name` 排序输出。

## 举例走一遍

以样例 1 为例：

**employees**

| emp_id | emp_name |
|---|---|
| 1 | Alice |
| 2 | Bob |
| 3 | Carol |
| 4 | David |
| 5 | Ethan |
| 6 | Frank |

**hierarchy**

| emp_id | manager_id |
|---|---|
| 2 | 1 |
| 3 | 1 |
| 4 | 2 |
| 5 | 2 |
| 6 | 3 |

对应的树结构为：

```
      1 Alice
     / \
    2   3
   / \   \
  4   5   6
```

**第一步：锚定成员**

`SELECT manager_id, manager_id FROM hierarchy GROUP BY manager_id` 得到：

| manager_id | emp_id |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |

**第二步：第一次递归**

把每个经理的直接下属加入：

| manager_id | emp_id |
|---|---|
| 1 | 2 |
| 1 | 3 |
| 2 | 4 |
| 2 | 5 |
| 3 | 6 |

**第三步：第二次递归**

检查新加入的员工（2、3）是否还有下属：

- 2 的下属是 4、5，已在第一次递归中加入，无需新增。
- 3 的下属是 6，已在第一次递归中加入，无需新增。

递归结束。

**第四步：聚合**

按 `manager_id` 分组计数：

| manager_id | manager_name | total_reports |
|---|---|---|
| 1 | Alice | 6 |
| 2 | Bob | 3 |
| 3 | Carol | 2 |

按 `total_reports DESC, manager_name` 输出：

| manager_id | manager_name | total_reports |
|---|---|---|
| 1 | Alice | 6 |
| 2 | Bob | 3 |
| 3 | Carol | 2 |

## 复杂度推导

设 `hierarchy` 表有 `H` 行，员工表有 `E` 行，管理层级深度为 `L`。

- 锚定成员扫描 `hierarchy` 一次，时间复杂度为 `O(H)`。
- 每一层递归扩展相当于在当前结果集上做一次连接，每层连接代价约为 `O(H)`。
- 递归最多执行 `L` 层，因此总时间复杂度为 `O(H · L)`。
- 最终聚合需要扫描 `reports` 表，表大小等于所有经理下属树节点数之和，最坏情况下为 `O(H · L)`，因此聚合代价为 `O(H · L)`。
- 总体时间复杂度为 `O(H · L)`，空间复杂度为 `O(H · L)`，用于存储递归结果。

## 替代方案与权衡

- **自连接多次展开**：如果已知层级深度上限，可以用多层自连接替代递归。但这种方法不通用，层级加深时需要改写查询，且性能会随层级指数下降。
- **路径枚举/闭包表**：可以在数据模型层面维护一个“祖先-后代”闭包表，查询时直接聚合，时间复杂度为 `O(1)` 或 `O(H)`。但这需要预先计算和额外存储，不适合临时分析。
- **`WITH RECURSIVE` 的循环保护**：SQLite 默认会在结果集不再变化时停止递归，但如果数据存在环，递归可能无限循环。本题假设层级无环，因此不需要额外处理。生产环境中可考虑在递归中记录深度并限制层级。

## SQL 答案

```sql
WITH RECURSIVE reports(manager_id, emp_id) AS (
  SELECT manager_id, manager_id FROM hierarchy GROUP BY manager_id
  UNION ALL
  SELECT r.manager_id, h.emp_id FROM reports AS r JOIN hierarchy AS h ON h.manager_id = r.emp_id
)
SELECT r.manager_id, e.emp_name AS manager_name, COUNT(*) AS total_reports
FROM reports AS r JOIN employees AS e ON e.emp_id = r.manager_id
GROUP BY r.manager_id, e.emp_name ORDER BY total_reports DESC, manager_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 28. Store Sales Leaderboard](../28-store-sales-leaderboard/README.md) | [下一题: 30. Department Collaboration Metrics](../30-department-collaboration-metrics/README.md) →
