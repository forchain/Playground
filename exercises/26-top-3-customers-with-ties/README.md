# 26. Top 3 Customers (with ties)

> Expert-1 30 mins

## 题目

### Database Schema

You have a single table, `orders`:

### Table: `orders`

- integer column `order_id` (primary key)
- integer column `customer_id` (ID of the customer who placed the order)
- date column `order_date` (date when the order was placed)
- integer column `order_amount` (amount of the order in dollars)

### User Task

Write an SQL query to find the **top 3 customers** who have spent the highest total amount across all their orders, along with the total amount spent. If there is a tie for the third position, include all customers who tied.

- Sort the results by the `total_amount` in descending order. In case of a tie, sort by `customer_id` in ascending order.

The output should have the following columns:

- `customer_id`
- `total_amount`

## 直观理解

把每个顾客的所有订单金额相加，得到“总消费金额”；然后给顾客按总消费从高到低排名，取前三名。这里的排名要像体育比赛一样处理并列：如果有两人并列第三，就把他们全部包含进来，而不是只取一个。这就像一个颁奖典礼，第三名站着好几个人，颁奖人会把他们都请上台。

## 关键观察

- 必须先聚合再排名：每个顾客可能有多条订单记录，必须先 `GROUP BY customer_id` 算出总消费，否则窗口函数会对原始行进行排名。
- 并列第三必须保留，因此排名函数要用 `RANK()` 而不是 `ROW_NUMBER()`。`RANK()` 允许并列名次并占用相应名次位置，例如两个第一名之后下一个名次是第三名。
- 输出排序要与窗口排序一致，并在金额相同时按 `customer_id` 升序打破平局。

## 查询步骤

1. 在 `orders` 表中按 `customer_id` 分组，计算每个顾客的 `SUM(order_amount)`，得到每个顾客的总消费。
2. 在这个聚合结果上，使用 `RANK() OVER (ORDER BY total_amount DESC)` 给顾客按总消费降序排名。
3. 用 `WHERE spending_rank <= 3` 保留排名在前三名的顾客（含并列）。
4. 按 `total_amount DESC, customer_id ASC` 输出结果。

## 举例走一遍

以样例 2 为例，订单数据如下：

| order_id | customer_id | order_amount |
|---|---|---|
| 1 | 201 | 500 |
| 2 | 202 | 300 |
| 3 | 203 | 300 |
| 4 | 204 | 200 |
| 5 | 205 | 300 |
| 6 | 202 | 200 |

**第一步：CTE `totals`**

按 `customer_id` 聚合：

| customer_id | total_amount |
|---|---|
| 201 | 500 |
| 202 | 500 |
| 203 | 300 |
| 204 | 200 |
| 205 | 300 |

**第二步：CTE `ranked`**

按 `total_amount DESC` 排名：

| customer_id | total_amount | spending_rank |
|---|---|---|
| 201 | 500 | 1 |
| 202 | 500 | 1 |
| 203 | 300 | 3 |
| 205 | 300 | 3 |
| 204 | 200 | 5 |

注意：201 和 202 并列第一，因此 203 和 205 的排名是 3 而不是 2。

**第三步：最终筛选**

`spending_rank <= 3` 保留 201、202、203、205，然后按金额降序、`customer_id` 升序输出：

| customer_id | total_amount |
|---|---|
| 201 | 500 |
| 202 | 500 |
| 203 | 300 |
| 205 | 300 |

## 复杂度推导

设订单表有 `N` 行，顾客数为 `C`。

- 聚合阶段 `GROUP BY customer_id` 需要扫描 `orders` 一次，时间复杂度为 `O(N)`（若使用哈希聚合）或 `O(N log N)`（若使用排序聚合）。
- 窗口函数 `RANK()` 需要在聚合后的 `C` 行上排序，时间复杂度为 `O(C log C)`。
- 最终筛选是线性扫描，时间复杂度为 `O(C)`。
- 总体时间复杂度为 `O(N + C log C)`；由于 `C <= N`，通常简化为 `O(N log N)`。空间复杂度为 `O(C)`，用于存储聚合和排序结果。

## 替代方案与权衡

- **`DENSE_RANK()`**：`DENSE_RANK()` 会把并列第一之后的名次记为 2 而不是 3，因此可能引入不该进入前三名的顾客。例如两个第一名、四个第二名时，`DENSE_RANK() <= 3` 会包含大量第二名顾客，不符合题意。
- **`ROW_NUMBER()`**：`ROW_NUMBER()` 会强行给并列者不同名次，导致并列第三的顾客只保留一人，违反“包含所有并列者”的要求。
- **子查询 + `ORDER BY ... LIMIT 3`**：SQLite 的 `LIMIT` 无法处理并列第三的情况，会随机截断并列者，因此不适用。
- **相关子查询**：可以用 `WHERE total_amount >= (SELECT DISTINCT total_amount ... ORDER BY ... LIMIT 1 OFFSET 2)` 找出第三名的金额门槛，但写法复杂、可读性差，且性能通常不如 `RANK()`。

## SQL 答案

```sql
WITH totals AS (
  SELECT customer_id, SUM(order_amount) AS total_amount FROM orders GROUP BY customer_id
), ranked AS (
  SELECT *, RANK() OVER (ORDER BY total_amount DESC) AS spending_rank FROM totals
)
SELECT customer_id, total_amount FROM ranked WHERE spending_rank <= 3
ORDER BY total_amount DESC, customer_id;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 25. Department Max Salaries](../25-department-max-salaries/README.md) | [下一题: 27. Top Performers by Department](../27-top-performers-by-department/README.md) →
