# 16. Regional Spending Analysis

> Hard-1 20 mins

## 题目

数据库包含两张表：

- `users`（用户表）
  - `user_id`：整数，主键
  - `user_name`：文本，用户名
  - `region`：文本，地区
- `transactions`（交易表）
  - `transaction_id`：整数，主键
  - `user_id`：整数，外键，关联 `users.user_id`
  - `amount`：整数，交易金额
  - `transaction_date`：日期，交易日期

请按地区汇总每个用户的消费情况：输出 `region`、`user_name`、`total_spending`（累计消费）和 `last_transaction_date`（最后交易日期）。只保留累计消费严格大于 10000 的用户。

结果按 `region` 字母升序、`total_spending` 降序、`last_transaction_date` 降序排列。

## 直观理解

先把每个用户的所有交易“拢”到一起，算出总花费和最近消费日期，再刷掉消费不足 10000 的用户。最后按地区、金额、日期三层排序，形成一份区域消费排行榜。

## 关键观察

1. 按用户聚合：需要 `SUM(amount)` 和 `MAX(transaction_date)`。
2. `GROUP BY` 中必须包含 `region`，因为输出需要按地区分组；同时包含 `user_id`、`user_name` 保证每用户一行。
3. 过滤总消费大于 10000 必须用 `HAVING`，因为聚合结果在 `WHERE` 阶段尚未产生。

## 查询步骤

1. `JOIN users` 与 `transactions`。
2. `GROUP BY u.user_id, u.region, u.user_name` 按用户+地区聚合。
3. `HAVING SUM(t.amount) > 10000` 筛选高消费用户。
4. `ORDER BY u.region, total_spending DESC, last_transaction_date DESC` 完成排序。

## 举例走一遍

样例 1：

| user_id | user_name | region | 交易金额 | 最后日期 |
|---------|-----------|--------|----------|----------|
| 1 | Alice | North | 5000 + 7000 = 12000 | 2024-02-20 |
| 2 | Bob | North | 8000 | — |
| 3 | Carol | South | 6000 + 6000 = 12000 | 2024-03-01 |
| 4 | Dave | West | 4000 | — |

- Bob、Dave 未超过 10000，排除。
- 剩余 Alice（North，12000）和 Carol（South，12000）。
- 按 region 升序：North < South，输出 Alice、Carol。

## 复杂度推导

- 时间复杂度：连接后在 `user_id` 有索引时为 `O(T + U)`；否则嵌套循环 `O(T × U)`。聚合 `O(T)`，排序 `O(U log U)`。
- 空间复杂度：`O(U)` 用于分组和排序缓冲区。

## 替代方案与权衡

- CTE 先聚合再过滤：把 `SUM`、`MAX` 放在 CTE 中，外层用 `WHERE` 过滤。可读性更好，但 SQLite 会内联执行，性能等价。
- 窗口函数 `SUM() OVER (PARTITION BY u.user_id)`： unnecessary，因为题目不需要保留原始行，聚合即可。

## SQL 答案

```sql
SELECT u.region, u.user_name, SUM(t.amount) AS total_spending,
MAX(t.transaction_date) AS last_transaction_date
FROM users AS u JOIN transactions AS t ON t.user_id = u.user_id
GROUP BY u.user_id, u.region, u.user_name HAVING SUM(t.amount) > 10000
ORDER BY u.region, total_spending DESC, last_transaction_date DESC;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 15. Social Media Query](../15-social-media-query/README.md) | [下一题: 17. Departmental Overspending](../17-departmental-overspending/README.md) →
