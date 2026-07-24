# 6. Total Transaction Amounts Between Dates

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

任务：返回 2017 年 5 月 1 日至 2017 年 5 月 31 日之间所有交易的金额总和。

## 直观理解

想象把整月交易记录铺开在桌面上，我们要找出日期落在 5 月 1 日到 5 月 31 日之间的所有条目，并把它们的金额相加。SQLite 的日期以 ISO 文本存储，直接按字典序比较即可。

## 关键观察

- SQLite 的 `date` 列存储为 `YYYY-MM-DD` 文本，按字典序比较等价于按日期比较。
- `BETWEEN ... AND ...` 包含两端，正好覆盖 5 月 1 日至 5 月 31 日。
- 只涉及 `transactions` 表，无需连接。

## 查询步骤

1. 从 `transactions` 表中筛选日期在 `'2017-05-01'` 到 `'2017-05-31'` 之间的记录。
2. 对筛选后的 `amount` 求和并返回。

## 举例走一遍

以样例 1 为例：

`transactions`：

| transaction_id | amount | date |
|---|---|---|
| 1 | 1000 | 2017-05-27 |
| 2 | 200 | 2017-05-02 |
| 3 | 1500 | 2017-05-27 |
| 4 | 362 | 2017-05-27 |
| 5 | 1700 | 2017-05-21 |

步骤：

1. 5 条记录都在 5 月范围内，全部保留。
2. `SUM(amount) = 1000 + 200 + 1500 + 362 + 1700 = 4762`。

## 复杂度推导

- 设 `transactions` 有 `T` 行。
- 范围扫描的时间约为 `O(T)`；若 `date` 列有索引，可降至 `O(log T + R)`。
- 求和操作是结果集上的线性扫描，时间 `O(R)`，空间 `O(1)`。
- 总体时间由扫描或索引范围决定，空间可忽略。

## 替代方案与权衡

- 使用 `date >= '2017-05-01' AND date < '2017-06-01'`：与 `BETWEEN` 等价，且对带时间戳的日期更安全；本题日期精确到天，两种写法结果一致。
- 按天分组再求和：会产生每日小计，不符合题目要求的单一总额。

## SQL 答案

```sql
SELECT SUM(amount) FROM transactions WHERE date BETWEEN '2017-05-01' AND '2017-05-31';
```

## 运行测试

```bash
python3 -m unittest -v
```

`test_solution.py` 会为每个样例创建独立的内存数据库并执行 `solution.sql` 中的语句。

---

← [上一题: 05. Sum Of All Credit Transactions](../05-sum-of-all-credit-transactions/README.md) | [下一题: 07. Book Titles And Author Names](../07-book-titles-and-author-names/README.md) →
