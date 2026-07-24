# 28. Store Sales Leaderboard

> Expert-2 30 mins

## 题目

### Database Schema

You manage a sales system with two tables: `stores` and `sales`.

### Table: `stores`

- integer column `store_id` (primary key)
- text column `store_name` (name of the store)
- text column `region` (region of the store)

### Table: `sales`

- integer column `sale_id` (primary key)
- integer column `store_id` (foreign key referencing `stores.store_id`)
- integer column `amount` (amount of the sale in dollars)

### User Task

Write an SQL query to calculate a **regional sales leaderboard** for all stores. For each store in every region:

1. Assign a **rank** to each store based on their total sales within the region (highest to lowest). If two stores have the same total sales, rank them alphabetically by their name.
2. Calculate the **cumulative sales** for each region, up to the current store's rank.
3. Include only stores where the **total sales** are greater than `5000`.

The output should include:

- `region`
- `store_name`
- `rank`
- `total_sales`
- `cumulative_sales`

### Constraints:

- Sort the output by `region` alphabetically, then by `rank` in ascending order.

## 直观理解

想象每个大区都有一块白板，你要把所有门店按销售额从高到低写在白板上；销售额相同的门店，按名字字母顺序排。写完以后，你还要在每行旁边写下“从第一名到我这一名的累计销售额”。不过，销售额不超过 5000 的门店连上板的资格都没有。

## 关键观察

- 必须先按门店聚合销售额，并且过滤掉 `total_sales <= 5000` 的门店，再计算排名和累计销售额。因为窗口函数是在 `totals` CTE 的结果上运行，过滤必须在前。
- 排名和累计销售额都需要同一个排序顺序：按 `total_sales DESC, store_name`。`ROW_NUMBER()` 给出确定性名次，`SUM(...) OVER (... ROWS UNBOUNDED PRECEDING)` 给出逐行累计。
- `ROWS UNBOUNDED PRECEDING` 表示从分区第一行累加到当前行，因此累计值会按排名顺序逐步增加。

## 查询步骤

1. 将 `stores` 与 `sales` 按 `store_id` 连接，按门店分组，计算每个门店的总销售额。
2. 用 `HAVING SUM(x.amount) > 5000` 剔除总销售额不足的门店。
3. 在 `board` CTE 中，使用 `ROW_NUMBER()` 为每个大区内的门店按销售额和名称排名。
4. 同时使用 `SUM(total_sales) OVER (... ROWS UNBOUNDED PRECEDING)` 计算大区内的累计销售额。
5. 选择需要的列，按 `region, rank` 输出。

## 举例走一遍

以样例 1 为例：

**stores**

| store_id | store_name | region |
|---|---|---|
| 1 | Alpha Mart | North |
| 2 | Beta Bazaar | North |
| 3 | Gamma Goods | North |
| 4 | Delta Deals | South |
| 5 | Omega Outlet | South |

**sales**

| store_id | amount |
|---|---|
| 1 | 3000 |
| 1 | 4000 |
| 2 | 2000 |
| 2 | 6000 |
| 3 | 8000 |
| 4 | 7000 |
| 5 | 2000 |
| 5 | 5000 |

**第一步：CTE `totals`**

聚合并过滤：

| store_id | store_name | region | total_sales |
|---|---|---|---|
| 1 | Alpha Mart | North | 7000 |
| 2 | Beta Bazaar | North | 8000 |
| 3 | Gamma Goods | North | 8000 |
| 4 | Delta Deals | South | 7000 |
| 5 | Omega Outlet | South | 7000 |

所有门店销售额都大于 5000，全部保留。

**第二步：CTE `board`**

在 North 大区按 `total_sales DESC, store_name` 排名和累计：

| region | store_name | rank | total_sales | cumulative_sales |
|---|---|---|---|---|
| North | Beta Bazaar | 1 | 8000 | 8000 |
| North | Gamma Goods | 2 | 8000 | 16000 |
| North | Alpha Mart | 3 | 7000 | 23000 |

South 大区：

| region | store_name | rank | total_sales | cumulative_sales |
|---|---|---|---|---|
| South | Delta Deals | 1 | 7000 | 7000 |
| South | Omega Outlet | 2 | 7000 | 14000 |

Beta Bazaar 和 Gamma Goods 销售额相同，按名称字母顺序 Beta 在前，因此 Beta 排名 1，Gamma 排名 2。

**第三步：最终输出**

按 `region, rank` 排序，得到期望结果：

| region | store_name | rank | total_sales | cumulative_sales |
|---|---|---|---|---|
| North | Beta Bazaar | 1 | 8000 | 8000 |
| North | Gamma Goods | 2 | 8000 | 16000 |
| North | Alpha Mart | 3 | 7000 | 23000 |
| South | Delta Deals | 1 | 7000 | 7000 |
| South | Omega Outlet | 2 | 7000 | 14000 |

## 复杂度推导

设 `sales` 表有 `S` 行，`stores` 表有 `T` 行。

- 连接和聚合：扫描 `sales` 并与 `stores` 连接，时间复杂度约为 `O(S log T)`（有索引）或 `O(S · T)`（嵌套循环）。
- `HAVING` 过滤：在聚合后的 `T` 行上进行，时间复杂度为 `O(T)`。
- 两个窗口函数共享同一个 `PARTITION BY region ORDER BY total_sales DESC, store_name`，数据库通常会一次排序完成两个窗口计算。排序总大小为 `T`，时间复杂度为 `O(T log T)`。
- 最终输出排序为 `O(T log T)`。
- 总体时间复杂度为 `O(S + T log T)`，空间复杂度为 `O(T)`。

## 替代方案与权衡

- **先排名再过滤**：如果先对所有门店排名、累计，再过滤 `total_sales > 5000`，会导致被淘汰门店仍参与窗口计算，改变排名和累计值，结果错误。因此过滤必须在窗口函数之前完成。
- **子查询 + 自连接实现累计**：可以用相关子查询对每个门店计算“同大区里排名不大于自己的门店销售额之和”，但时间复杂度会退化为 `O(T^2)`，且代码冗长。
- **`RANK()` 代替 `ROW_NUMBER()`**：若用 `RANK()`，两个并列第一的门店都会得到 rank 1，下一名 rank 3，会破坏后续累计行的顺序一致性，也不符合题意“按名称排”的确定性要求。

## SQL 答案

```sql
WITH totals AS (
  SELECT s.store_id, s.store_name, s.region, SUM(x.amount) AS total_sales
  FROM stores AS s JOIN sales AS x ON x.store_id = s.store_id
  GROUP BY s.store_id, s.store_name, s.region HAVING SUM(x.amount) > 5000
), board AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY region ORDER BY total_sales DESC, store_name) AS rank,
  SUM(total_sales) OVER (PARTITION BY region ORDER BY total_sales DESC, store_name ROWS UNBOUNDED PRECEDING) AS cumulative_sales
  FROM totals
)
SELECT region, store_name, rank, total_sales, cumulative_sales FROM board ORDER BY region, rank;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 27. Top Performers by Department](../27-top-performers-by-department/README.md) | [下一题: 29. Recursive Hierarchy Insights](../29-recursive-hierarchy-insights/README.md) →
