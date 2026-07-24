# 14. Employees Earning More Than Manager

> Medium-2 20 mins

## 题目

数据库只有一张表：

- `employees`（员工表）
  - `emp_id`：整数，主键
  - `emp_name`：文本，员工姓名
  - `manager_id`：整数，员工经理的 `emp_id`，自引用外键
  - `salary`：整数，薪水

请查询薪水高于其直接经理的员工姓名，按 `emp_name` 升序排列。

## 直观理解

把 `employees` 想象成两份：一份当员工，一份当经理。通过 `manager_id` 把“员工”与其“经理”配对，然后比较两人的薪水即可。

## 关键观察

1. 同一张表需要自连接，分别用别名 `e`（员工）和 `m`（经理）。
2. 连接条件是 `m.emp_id = e.manager_id`。
3. 过滤条件 `e.salary > m.salary` 直接表达“员工赚得比经理多”。

## 查询步骤

1. 将 `employees` 自连接：`e JOIN employees AS m`。
2. `ON m.emp_id = e.manager_id` 建立员工-经理关系。
3. `WHERE e.salary > m.salary` 筛选目标员工。
4. `ORDER BY e.emp_name` 排序。

## 举例走一遍

样例 1：

| emp_id | emp_name | manager_id | salary |
|--------|----------|------------|--------|
| 1 | Alice | NULL | 50000 |
| 2 | Bob | 1 | 60000 |
| 3 | Carol | 1 | 45000 |
| 4 | David | 2 | 70000 |
| 5 | Eve | 2 | 55000 |

自连接后比较：

- Bob（60000）> Alice（50000），保留。
- Carol（45000）≤ Alice（50000），排除。
- David（70000）> Bob（60000），保留。
- Eve（55000）≤ Bob（60000），排除。

按姓名升序输出 `Bob`、`David`。

## 复杂度推导

- 时间复杂度：自连接产生 `E × E` 组合，最坏 `O(E²)`。若 `manager_id` 有索引，可优化到接近 `O(E)`。
- 空间复杂度：`O(E)` 用于结果。

## 替代方案与权衡

- 子查询：`WHERE salary > (SELECT salary FROM employees WHERE emp_id = e.manager_id)`。对每行执行一次子查询，在未优化时可能更慢；可读性见仁见智。
- 窗口函数 `LAG` / 递归 CTE：对“直接经理”这种一层关系 unnecessary，自连接最自然。

## SQL 答案

```sql
SELECT e.emp_name FROM employees AS e JOIN employees AS m ON m.emp_id = e.manager_id
WHERE e.salary > m.salary ORDER BY e.emp_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 13. Students Enrolled in Courses](../13-students-enrolled-in-courses/README.md) | [下一题: 15. Social Media Query](../15-social-media-query/README.md) →
