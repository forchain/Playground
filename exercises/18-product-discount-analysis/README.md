# 18. Product Discount Analysis

> Hard-2 30 mins

## 题目

给定三张表：

- `products`：`product_id`（主键）、`product_name`（产品名称）、`price`（单价）。
- `sales`：`sale_id`（主键）、`product_id`（外键）、`quantity`（销售数量）、`sale_date`（销售日期）。
- `discounts`：`discount_id`（主键）、`product_id`（外键）、`discount_percentage`（折扣百分比）、`start_date`、`end_date`（折扣有效期）。

请找出在折扣力度不少于 **20%** 的促销期间，总折后收入超过 **50,000** 的产品。折后收入公式为：

```
quantity * price * (100 - discount_percentage) / 100.0
```

结果用 `CAST(... AS INTEGER)` 转为整数。返回 `product_name` 与 `total_revenue`，按 `total_revenue` 降序排列，收入相同则按 `product_name` 升序排列。

## 直观理解

想象你正在做一次“大促复盘”：只关心那些打了至少八折（即折扣 ≥ 20%）的销售，并且这笔销售必须落在该折扣的有效期内；把同一产品的所有折后收入加起来，超过 50,000 的产品才上榜。

## 关键观察

- 销售与折扣的关联不仅要匹配 `product_id`，还要满足日期落在 `[start_date, end_date]` 区间，否则会把正价销售也误算进来。
- 必须用 `100.0` 而不是 `100` 做除法，避免整数截断，最后再按题目要求 `CAST` 为整数。
- `HAVING` 中重复了收入表达式，因为聚合过滤里不能安全地复用 `SELECT` 列别名（不同 SQL 引擎行为不一）。

## 查询步骤

1. 将 `products`、`sales`、`discounts` 三表连接：`products-sales` 按 `product_id`，`sales-discounts` 按 `product_id` 且 `sale_date` 在有效期内。
2. 使用 `WHERE d.discount_percentage >= 20` 过滤出深度折扣的销售。
3. 按 `product_id`、`product_name` 分组，把同一产品的促销销售折叠成一行。
4. 计算折后总收入并 `CAST` 为整数。
5. 用 `HAVING` 保留总收入 > 50,000 的产品。
6. 按 `total_revenue DESC, product_name ASC` 排序。

## 举例走一遍

样例 2：

| product | price | discount | sale quantity/date | 折后收入 |
|---------|-------|----------|--------------------|----------|
| TV      | 3000  | 30%（2/28–3/10） | 25 台 / 3/1        | 25 * 3000 * 70 / 100 = 52500 |
| Refrigerator | 2000 | 20%（3/5–3/15） | 40 台 / 3/10    | 40 * 2000 * 80 / 100 = 64000 |

两者均超过 50,000；按收入降序，Refrigerator（64000）排在 TV（52500）之前。

样例 1 的折扣虽然达到 20% 以上，但销量较小，折后收入不足 50,000，因此结果为空集。

## 复杂度推导

设产品数 `P`，销售记录数 `S`，折扣记录数 `D`。

- 三表连接时，若折扣区间大量重叠，最坏情况下中间结果可达 `O(S · D)`。
- 无索引时 SQLite 多采用嵌套循环连接，时间约为 `O(P · S · D)`；建立 `product_id` 与日期索引后可显著降低到接近 `O(S log D)`。
- 分组聚合额外需要 `O(S)` 时间与 `O(P)` 空间。

## 替代方案与权衡

- **先过滤折扣再连接**：把 `discount_percentage >= 20` 提到 CTE 中。SQLite 优化器通常会自动下推该过滤，但显式写出可读性更好。
- **在子查询中计算收入**：把折后收入先算好放在子查询里，外层只需 `WHERE total_revenue > 50000`。这样避免在 `HAVING` 重复表达式，但会多一层嵌套。

## SQL 答案

```sql
-- Return the product name alongside its discounted revenue.
SELECT p.product_name,
-- Cast to integer because the task asks for an integer revenue figure and avoids floating-point result.
CAST(SUM(s.quantity * p.price * (100 - d.discount_percentage) / 100.0) AS INTEGER) AS total_revenue
-- Link products to their sales records.
FROM products AS p JOIN sales AS s ON s.product_id = p.product_id
-- Restrict to sales that occurred inside an applicable discount window for that product.
JOIN discounts AS d ON d.product_id = p.product_id AND s.sale_date BETWEEN d.start_date AND d.end_date
-- Keep only deep-discount periods and aggregate revenue per product.
WHERE d.discount_percentage >= 20 GROUP BY p.product_id, p.product_name
-- Filter to products whose total discounted revenue exceeded $50,000.
HAVING SUM(s.quantity * p.price * (100 - d.discount_percentage) / 100.0) > 50000
-- Rank by revenue descending, then name ascending.
ORDER BY total_revenue DESC, p.product_name;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

测试文件会为每个样例创建独立的内存数据库；仓库根目录的 `database.sqlite3` 仅用于样例 1 初始化。

---

← [上一题: 17. Departmental Overspending](../17-departmental-overspending/README.md) | [下一题: 19. Departmental Expense Analysis](../19-departmental-expense-analysis/README.md) →
