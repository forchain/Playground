# 22. Products Above Average Revenue

> Hard-2 30 mins

## 题目

给定两张表：

- `orders`：`order_id`（主键）、`product_id`（外键）、`quantity`（订购数量）。
- `products`：`product_id`（主键）、`product_name`（产品名称）、`price`（单价）。

请编写 SQL，返回“总收益高于所有产品平均收益”的产品名称。单个产品的总收益为 `SUM(quantity * price)`。结果按 `product_name` 升序排列，只输出一列 `product_name`。

## 直观理解

就像一次“班级成绩排名”：先算出每个学生的总分，再算出全班平均分，最后把高于平均分的学生列出来。这里的关键是“平均分”是针对产品总收益而言，而不是针对订单行。

## 关键观察

- 必须先得到每个产品的总收益，再对这些收益求平均，因此查询包含两个聚合层级。
- 使用 CTE 把第一层聚合结果物化，使第二层求平均与最终过滤都清晰可读。
- 平均值是基于产品个数 `P`，而不是订单行数；不能把 `AVG(quantity * price)` 直接写在订单粒度上。

## 查询步骤

1. 定义 CTE `revenue`：将 `products` 与 `orders` 按 `product_id` 连接，按产品分组，计算 `SUM(o.quantity * p.price)` 作为 `total_revenue`。
2. 从 `revenue` 中选择 `product_name`，过滤条件为 `total_revenue > (SELECT AVG(total_revenue) FROM revenue)`。
3. 按 `product_name` 升序输出。

## 举例走一遍

样例 1：

| product     | price | orders     | total_revenue |
|-------------|-------|------------|---------------|
| Widget      | 100   | 10, 5      | 1500          |
| Gadget      | 200   | 2          | 400           |
| Thingamajig | 50    | 20         | 1000          |
| Doohickey   | 500   | 3          | 1500          |

平均收益 = `(1500 + 400 + 1000 + 1500) / 4 = 1100`。

高于平均值的产品为 Widget（1500）和 Doohickey（1500）。按名称升序输出：

```text
Doohickey
Widget
```

## 复杂度推导

设订单数为 `O`，产品数为 `P`。

- CTE 内连接并分组需要扫描订单表一次，时间 `O(O)`，空间 `O(P)`。
- 子查询 `SELECT AVG(total_revenue) FROM revenue` 再扫描一次 CTE 结果，时间 `O(P)`。
- 总体时间 `O(O + P)`，空间 `O(P)`。若建立 `product_id` 索引，连接可从 `O(O · P)` 优化到 `O(O log P)`。

## 替代方案与权衡

- **窗口函数**：在子查询里用 `AVG(SUM(...)) OVER ()` 并不合法，因为聚合函数不能直接嵌套在窗口函数中；仍需子查询/CTE。
- **派生表代替 CTE**：把 `revenue` 写成内联子查询 `(SELECT ... GROUP BY ...) AS r`。逻辑等价，但 CTE 的可读性更好，也便于复用。
- **相关子查询**：在 `HAVING` 中写 `SUM(o.quantity * p.price) > (SELECT AVG(...) FROM ...)`，需要让子查询引用外层聚合结果，表达复杂且可能被执行计划多次计算，不推荐。

## SQL 答案

```sql
-- Compute per-product revenue first so the average can be calculated over products, not orders.
WITH revenue AS (
  -- Carry product id and name through so the final select can return the name.
  SELECT p.product_id, p.product_name, SUM(o.quantity * p.price) AS total_revenue
  -- Match each order line to the product's price.
  FROM products AS p JOIN orders AS o ON o.product_id = p.product_id
  -- Produce exactly one revenue row per product.
  GROUP BY p.product_id, p.product_name
)
-- Keep products whose revenue beats the average product revenue.
SELECT product_name FROM revenue WHERE total_revenue > (SELECT AVG(total_revenue) FROM revenue)
-- Return names in alphabetical order.
ORDER BY product_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

测试文件会为每个样例创建独立的内存数据库；仓库根目录的 `database.sqlite3` 仅用于样例 1 初始化。

---

← [上一题: 21. Departmental Spending Breakdown](../21-departmental-spending-breakdown/README.md) | [下一题: 23. Departmental Top Scorer](../23-departmental-top-scorer/README.md) →
