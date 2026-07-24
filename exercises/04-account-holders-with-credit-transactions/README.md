# 4. Account Holders With Credit Transactions

> Medium-1 15 mins

## 题目

数据库包含三张表：`city`、`accounts`、`transactions`。

`city` 表：
- `city_id`：整数，主键
- `name`：文本

`accounts` 表：
- `account_id`：整数，主键
- `account_name`：文本
- `account_type`：文本
- `city_id`：整数，外键，关联 `city.city_id`

`transactions` 表：
- `transaction_id`：整数，主键
- `account_id`：整数，外键，关联 `accounts.account_id`
- `transaction_type`：文本
- `amount`：整数
- `date`：日期

任务：返回满足以下条件的账户持有人姓名：账户类型为 `Savings`，居住在 `New York`，且信用交易（`transaction_type = 'Credit'`）次数超过 1 次。结果按 `account_id` 升序排列。

## 直观理解

想象我们要从一堆账户里找出“住在纽约的储蓄账户用户”，再翻开他们的交易流水，只数标记为 Credit 的条目，最后把 Credit 次数大于 1 的人挑出来并按账户编号排队。

## 关键观察

- 需要先按城市和账户类型过滤，再按交易类型过滤，最后按账户分组计数。
- 由于 `account_name` 不在 `transactions` 表中，必须通过连接 `accounts` 表拿到姓名。
- `GROUP BY` 后使用 `HAVING` 对聚合结果（交易次数）做二次过滤。

## 查询步骤

1. 将 `accounts`、`city`、`transactions` 三张表按相关键连接。
2. 在 `WHERE` 中过滤 `Savings`、`New York`、`Credit` 三个条件。
3. 按 `account_id` 与 `account_name` 分组，用 `HAVING COUNT(*) > 1` 筛选交易次数超过 1 的账户。
4. 按 `account_id` 升序输出账户名。

## 举例走一遍

以样例 1 为例：

`city`：

| city_id | name |
|---|---|
| 1 | New York |
| 2 | Los Angeles |
| 3 | Austin |

`accounts`：

| account_id | account_name | account_type | city_id |
|---|---|---|---|
| 1 | Nathan | Savings | 1 |
| 2 | Maria | Current | 2 |
| 3 | Rachel | Savings | 1 |
| 4 | Rose | Savings | 3 |
| 5 | Roger | Current | 1 |

`transactions`：

| transaction_id | account_id | transaction_type |
|---|---|---|
| 1 | 1 | Credit |
| 2 | 1 | Credit |
| 3 | 3 | Credit |
| 4 | 2 | Savings |
| 5 | 3 | Credit |

步骤：

1. 三表连接后得到 5 行。
2. `WHERE` 过滤后剩 4 行（Nathan 2 条 Credit、Rachel 2 条 Credit）。
3. 分组并计数：Nathan 2 条，Rachel 2 条，均大于 1。
4. 按 `account_id` 排序输出 `Nathan`、`Rachel`。

## 复杂度推导

- 设 `accounts`、`city`、`transactions` 分别有 `A`、`C`、`T` 行。
- 三表连接的成本约为 `O(T log A log C)`（走主键索引）或 `O(T·A·C)`（无索引时）。
- 过滤后分组计数可用哈希聚合，时间 `O(R)`；排序时间 `O(G log G)`，其中 `G` 为分组数。
- 空间主要由结果集与分组哈希表决定，为 `O(R + G)`。

## 替代方案与权衡

- 使用子查询先统计每个账户的 Credit 次数，再与 `accounts`、`city` 连接：逻辑清晰，但多了一个临时结果集。
- 把城市与账户类型过滤放到 `HAVING` 之后：会先聚合大量无关行，增加不必要计算。

## SQL 答案

```sql
SELECT a.account_name FROM accounts AS a
JOIN city AS c ON c.city_id = a.city_id
JOIN transactions AS t ON t.account_id = a.account_id
WHERE a.account_type = 'Savings' AND c.name = 'New York' AND t.transaction_type = 'Credit'
GROUP BY a.account_id, a.account_name HAVING COUNT(*) > 1 ORDER BY a.account_id;
```

## 运行测试

```bash
python3 -m unittest -v
```

`test_solution.py` 会为每个样例创建独立的内存数据库并执行 `solution.sql` 中的语句。

---

← [上一题: 03. Books Issued To A User](../03-books-issued-to-a-user/README.md) | [下一题: 05. Sum Of All Credit Transactions](../05-sum-of-all-credit-transactions/README.md) →
