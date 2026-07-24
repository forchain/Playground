# 31. Highest Sales By Product

> Expert-2 30 mins

## 题目

### Database Schema

You have a table `sales` that tracks daily sales across various stores:

### Table: `sales`

- integer column `store_id` (ID of the store)
- text column `product` (name of the product sold)
- integer column `quantity` (quantity of the product sold)
- date column `sale_date` (date of the sale)

### User Task

Write an SQL query to find the store(s) with the highest total sales (in terms of `quantity`) for each product during the last week of recorded sales in the database.

- If multiple stores have the same highest total sales for a product, include all of them.
- Sort the output by `product` in ascending order and then by `store_id` in ascending order.

The output should have the following columns:

- `product`
- `store_id`
- `total_sales`

## 直观理解

先找到数据中最晚的日期，然后把这个日期及往前推六天共七天作为“最后一周”。对每个产品，统计每家门店在这一周内的总销量，再找出每种产品的销量冠军门店；如果有几家门店并列冠军，就全部列出。

## 关键观察

- “最后一周”不是固定日历周，而是由数据中的最大日期决定的七天窗口，因此必须先计算 `MAX(sale_date)`。
- 七天窗口用 `sale_date >= date(d, '-6 days') AND sale_date <= d` 表达，包含最大日期当天。
- 同一产品的并列冠军必须全部保留，因此使用 `DENSE_RANK()` 而不是 `ROW_NUMBER()`；`DENSE_RANK() = 1` 会选中所有最高销量门店。

## 查询步骤

1. 计算 `sales` 表中的最大日期 `d`。
2. 在七天窗口内，按 `product, store_id` 分组，求 `SUM(quantity)` 得到 `total_sales`。
3. 对每个产品使用 `DENSE_RANK() OVER (PARTITION BY product ORDER BY total_sales DESC)` 排名。
4. 筛选 `rn = 1` 的行，即每种产品的冠军门店。
5. 按 `product, store_id` 升序输出。

## 举例走一遍

以样例 1 为例，`sales` 中最晚日期为 2024-12-22，因此窗口为 2024-12-16 至 2024-12-22。聚合后：

| product | store_id | total_sales |
|---|---|---|
| Apples | 1 | 60 |
| Apples | 2 | 60 |
| Apples | 3 | 60 |
| Oranges | 2 | 50 |

Apples 在三家门店销量均为 60，并列第一，因此全部保留；Oranges 只有 Store 2 售出 50。最终输出按 `product, store_id` 排序。

## 复杂度推导

设 `sales` 表有 `N` 行，产品数为 `P`，门店数为 `S`。

- 计算 `MAX(sale_date)` 为 `O(N)`。
- 过滤七天窗口为 `O(N)`。
- 按 `product, store_id` 聚合为 `O(N)` 或 `O(N log N)`。
- 每个产品分区上使用 `DENSE_RANK()` 排序，总排序规模为 `P·S`，时间复杂度为 `O(P·S log(P·S))`。
- 总体时间复杂度为 `O(N + P·S log(P·S))`，空间复杂度为 `O(P·S)`。

## 替代方案与权衡

- **子查询找最大值门槛**：可以先计算每种产品的最大 `total_sales`，再用 `JOIN` 筛选。这种方法与 `DENSE_RANK()` 语义等价，但当并列冠军较多时，子查询写法更冗长，且可能去重不当。
- **`ROW_NUMBER()`**：会随机保留一个冠军门店，无法处理并列，不符合题意。

## SQL 答案

```sql
WITH last_date AS (SELECT MAX(sale_date) AS d FROM sales), totals AS (
  SELECT product, store_id, SUM(quantity) AS total_sales FROM sales, last_date
  WHERE sale_date >= date(d, '-6 days') AND sale_date <= d GROUP BY product, store_id
), ranked AS (
  SELECT *, DENSE_RANK() OVER (PARTITION BY product ORDER BY total_sales DESC) AS rn FROM totals
)
SELECT product, store_id, total_sales FROM ranked WHERE rn = 1 ORDER BY product, store_id;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 30. Department Collaboration Metrics](../30-department-collaboration-metrics/README.md) | [下一题: 32. Department Task Load Analysis](../32-department-task-load-analysis/README.md) →
