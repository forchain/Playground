# 12. Maximum Orders

> Medium-2 15 mins

## 题目

数据库包含两张表：

- `customers`（客户表）
  - `id`：整数，客户 ID
  - `name`：文本，客户姓名
- `orders`（订单表）
  - `id`：整数，订单 ID
  - `amount`：整数，订单金额
  - `customer_id`：整数，外键，关联 `customers.id`

请找出订单数量最多的客户姓名。若出现并列，取 `customers.id` 较小的客户。

## 直观理解

先数每个客户下了多少单，然后按订单数从高到低排序，取第一名。`customer_id` 作为并列时的决胜规则，让结果唯一且可预测。

## 关键观察

1. 需要 `GROUP BY` 按客户聚合订单数量。
2. `COUNT(*)` 统计每个客户的订单行数。
3. `ORDER BY COUNT(*) DESC, c.id LIMIT 1` 同时处理“最多”和“并列”两种情况。

## 查询步骤

1. `JOIN customers` 与 `orders`，把订单与客户关联。
2. `GROUP BY c.id, c.name` 按客户聚合。
3. `ORDER BY COUNT(*) DESC, c.id` 降序排列订单数，并列时按客户 ID 升序。
4. `LIMIT 1` 取 top-1。

## 举例走一遍

样例 1：

| customer_id | 订单数 |
|-------------|--------|
| 1 | 2 |
| 2 | 3 |
| 3 | 2 |
| 4 | 2 |
| 5 | 1 |

按订单数降序、id 升序后，第一行是 `2, Isaac Newton`，故输出 `Isaac Newton`。

## 复杂度推导

- 时间复杂度：连接后在 `customer_id` 有索引时为 `O(O + C)`；否则嵌套循环 `O(O × C)`。聚合 `O(O)`，排序 `O(C log C)`。
- 空间复杂度：`O(C)` 用于分组结果。

## 替代方案与权衡

- 窗口函数 `RANK() OVER (ORDER BY cnt DESC)`：适合需要返回并列全部客户，但本题只取一人，`LIMIT` 更简洁。
- 子查询 `HAVING COUNT(*) = (SELECT MAX(...))`：可读性较差，且并列处理不如 `ORDER BY ... LIMIT 1` 直接。

## SQL 答案

```sql
SELECT c.name FROM customers AS c JOIN orders AS o ON o.customer_id = c.id
GROUP BY c.id, c.name ORDER BY COUNT(*) DESC, c.id LIMIT 1;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 11. Books Never Issued](../11-books-never-issued/README.md) | [下一题: 13. Students Enrolled in Courses](../13-students-enrolled-in-courses/README.md) →
