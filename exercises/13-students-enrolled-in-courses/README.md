# 13. Students Enrolled in Courses

> Medium-2 20 mins

## 题目

数据库包含两张表：

- `students`（学生表）
  - `student_id`：整数，主键
  - `student_name`：文本，学生姓名
  - `age`：整数，年龄
- `courses`（课程表）
  - `course_id`：整数，主键
  - `student_id`：整数，外键，关联 `students.student_id`
  - `course_name`：文本，课程名
  - `grade`：整数，成绩

请查询同时满足以下条件的学生姓名：

1. 选修课程数量大于 1；
2. 所有课程成绩均不低于 80 分。

结果按 `student_name` 升序排列。

## 直观理解

把每个学生的课程成绩“打包”成一个组，先检查组内课程数量是否超过一门，再检查组内最低成绩是否达标。两个条件同时成立才保留。

## 关键观察

1. `COUNT(*) > 1` 表达“选课超过一门”。
2. `MIN(grade) >= 80` 等价于“所有课程成绩都 ≥ 80”，比逐行判断更紧凑。
3. 由于输出只有 `student_name`，但可能存在同名学生，`GROUP BY` 中保留 `student_id` 可避免意外合并。

## 查询步骤

1. `JOIN students` 与 `courses`。
2. `GROUP BY s.student_id, s.student_name` 按学生聚合。
3. `HAVING COUNT(*) > 1 AND MIN(c.grade) >= 80` 施加组级过滤。
4. `ORDER BY s.student_name` 排序输出。

## 举例走一遍

样例 1：

| student_id | student_name | 课程数 | 最低成绩 |
|------------|--------------|--------|----------|
| 1 | Alice | 2 | 85 |
| 2 | Bob | 2 | 75 |
| 3 | Carol | 1 | 88 |

- Alice：课程数 2 > 1 且最低 85 ≥ 80，保留。
- Bob：最低 75 < 80，排除。
- Carol：课程数 1，排除。

输出 `Alice`。

## 复杂度推导

- 时间复杂度：连接后按 `student_id` 聚合。有索引时 `O(C + S)`，否则嵌套循环 `O(C × S)`。聚合 `O(C)`，排序 `O(S log S)`。
- 空间复杂度：`O(S)` 用于分组结果。

## 替代方案与权衡

- 使用 `ALL`：`WHERE grade >= 80` 配合 `GROUP BY ... HAVING COUNT(*) > 1`。但 `MIN(grade) >= 80` 直接对应“全部达标”，更直观。
- 子查询排除有低于 80 分的学生：`WHERE student_id NOT IN (SELECT student_id FROM courses WHERE grade < 80)`。语义等价，但多一次扫描。

## SQL 答案

```sql
SELECT s.student_name FROM students AS s JOIN courses AS c ON c.student_id = s.student_id
GROUP BY s.student_id, s.student_name HAVING COUNT(*) > 1 AND MIN(c.grade) >= 80
ORDER BY s.student_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 12. Maximum Orders](../12-maximum-orders/README.md) | [下一题: 14. Employees Earning More Than Manager](../14-employees-earning-more-than-manager/README.md) →
