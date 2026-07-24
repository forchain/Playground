# 20. Employee Distribution by Salary Range

> Hard-2 20 mins

## 题目

给定两张表：

- `departments`：`dept_id`（主键）、`dept_name`（部门名称）。
- `employees`：`emp_id`（主键）、`emp_name`（员工姓名）、`salary`（薪水）、`dept_id`（外键）。

请为每个部门计算：

- `total_employees`：部门总人数。
- `mid_salary_employees`：薪水在 40000 到 60000 之间（含）的人数。
- `high_salary_employees`：薪水高于 60000 的人数。

只保留“中薪或高薪员工合计不少于 2 人”的部门。结果按 `dept_name` 字母升序排列。

## 直观理解

想象每个部门门口放三个篮子：全部员工、中薪员工（4 万–6 万）、高薪员工（6 万以上）。遍历每个员工，把他投进对应的篮子；最后只把拥有至少两名非低薪员工的部门列出来。

## 关键观察

- 用 `SUM(CASE WHEN ... THEN 1 ELSE 0 END)` 这种条件聚合，可以在一次扫描中同时得到三个计数。
- `HAVING` 中的判断 `salary >= 40000` 正好等于“中薪 + 高薪”，因此与前面的两个计数保持一致。
- 过滤不是基于单个员工，而是基于聚合后的计数，所以必须用 `HAVING`。

## 查询步骤

1. 将 `departments` 与 `employees` 按 `dept_id` 连接。
2. 按 `dept_id`、`dept_name` 分组。
3. `COUNT(e.emp_id)` 得到部门总人数。
4. `SUM(CASE WHEN e.salary BETWEEN 40000 AND 60000 THEN 1 ELSE 0 END)` 得到中薪人数。
5. `SUM(CASE WHEN e.salary > 60000 THEN 1 ELSE 0 END)` 得到高薪人数。
6. `HAVING SUM(CASE WHEN e.salary >= 40000 THEN 1 ELSE 0 END) >= 2` 过滤掉低薪员工过多的部门。
7. 按 `dept_name` 升序输出。

## 举例走一遍

样例 1 先把员工分类：

| emp_name | salary | 区间   | 部门          |
|----------|--------|--------|---------------|
| Alice    | 60000  | mid    | Engineering   |
| Bob      | 55000  | mid    | Engineering   |
| Carol    | 40000  | mid    | Engineering   |
| David    | 45000  | mid    | HR            |
| Eve      | 50000  | mid    | HR            |
| Frank    | 48000  | mid    | Marketing     |
| Grace    | 52000  | mid    | Marketing     |

汇总：

| dept_name   | total | mid | high | mid+high |
|-------------|-------|-----|------|----------|
| Engineering | 3     | 3   | 0    | 3        |
| HR          | 2     | 2   | 0    | 2        |
| Marketing   | 2     | 2   | 0    | 2        |

三个部门均满足 ≥2，按名称升序输出 Engineering、HR、Marketing。

## 复杂度推导

设员工数为 `E`，部门数为 `D`。

- 连接后只需对员工表做一次扫描，三个条件聚合同步完成，时间为 `O(E)`。
- 维护 `D` 个分组的状态，额外空间 `O(D)`。
- 总体时间 `O(E)`，空间 `O(D)`。无索引时仍然是全表扫描，性能主要由员工表大小决定。

## 替代方案与权衡

- **先打标签再聚合**：用 CTE 先把每个员工标为 `'low' / 'mid' / 'high'`，外层再用 `SUM`/`COUNT` 聚合。可读性更好，但需要多一次遍历。
- **使用 `FILTER` 子句**（SQLite 3.30+）：如 `COUNT(*) FILTER (WHERE salary BETWEEN 40000 AND 60000)`，语义清晰，但可移植性不如 `CASE`。
- **拆成三个子查询**：分别统计 total、mid、high，再用部门连接。写法冗余，且可能多次扫描员工表，效率更低。

## SQL 答案

```sql
-- Output the department and its salary-range headcounts.
SELECT d.dept_name, COUNT(e.emp_id) AS total_employees,
-- Count employees whose salary falls in the middle bracket [40000, 60000].
SUM(CASE WHEN e.salary BETWEEN 40000 AND 60000 THEN 1 ELSE 0 END) AS mid_salary_employees,
-- Count employees whose salary exceeds the middle bracket.
SUM(CASE WHEN e.salary > 60000 THEN 1 ELSE 0 END) AS high_salary_employees
FROM departments AS d JOIN employees AS e ON e.dept_id = d.dept_id
-- Collapse to one row per department.
GROUP BY d.dept_id, d.dept_name
-- Keep departments with at least two mid- or high-salary employees, then sort by name.
HAVING SUM(CASE WHEN e.salary >= 40000 THEN 1 ELSE 0 END) >= 2 ORDER BY d.dept_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

测试文件会为每个样例创建独立的内存数据库；仓库根目录的 `database.sqlite3` 仅用于样例 1 初始化。

---

← [上一题: 19. Departmental Expense Analysis](../19-departmental-expense-analysis/README.md) | [下一题: 21. Departmental Spending Breakdown](../21-departmental-spending-breakdown/README.md) →
