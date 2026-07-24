# 5. Sum Of All Credit Transactions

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

任务：返回 2017 年 5 月 27 日所有 `Credit` 交易的金额总和。

## 直观理解

想象交易流水是一张长长的账单表，每一行写着交易类型、金额和日期。我们只需要把“类型为 Credit 且日期为 2017-05-27”的行抽出来，然后把金额加起来。

## 关键观察

- 只需要 `transactions` 表即可完成任务，城市和账户信息是干扰项。
- 等值过滤 `transaction_type = 'Credit' AND date = '2017-05-27'` 能显著减少参与聚合的行数。
- `SUM(amount)` 会在过滤后的结果集上直接计算，若无匹配返回 `NULL`。

## 查询步骤

1. 从 `transactions` 表中筛选 `transaction_type = 'Credit'` 且 `date = '2017-05-27'` 的记录。
2. 对筛选后的 `amount` 求和并返回。

## 举例走一遍

以样例 1 为例：

`transactions`：

| transaction_id | transaction_type | amount | date |
|---|---|---|---|
| 1 | Credit | 1000 | 2017-05-27 |
| 2 | Credit | 200 | 2017-05-27 |
| 3 | Credit | 1500 | 2017-05-27 |
| 4 | Savings | 332 | 2017-02-23 |
| 5 | Credit | 1700 | 2017-05-21 |

步骤：

1. 过滤后剩 3 行（transaction_id 1、2、3）。
2. `SUM(amount) = 1000 + 200 + 1500 = 2700`。

## 复杂度推导

- 设 `transactions` 有 `T` 行。
- 过滤操作需要扫描全表或利用索引，时间 `O(T)`。
- 求和是结果集上的线性累积，时间 `O(R)`。
- 总体时间 `O(T)`，空间 `O(1)`（仅保存累加器）。

## 替代方案与权衡

- 使用子查询 `SELECT SUM(amount) FROM transactions WHERE ...` 与外层连接： unnecessary，直接聚合更简洁。
- 先按日期分组再过滤类型：会增加分组成本，对单日期求和没有优势。

## SQL 答案

```sql
SELECT SUM(amount) FROM transactions WHERE transaction_type = 'Credit' AND date = '2017-05-27';
```

## 运行测试

```bash
python3 -m unittest -v
```

`test_solution.py` 会为每个样例创建独立的内存数据库并执行 `solution.sql` 中的语句。

---

← [上一题: 04. Account Holders With Credit Transactions](../04-account-holders-with-credit-transactions/README.md) | [下一题: 06. Total Transaction Amounts Between Dates](../06-total-transaction-amounts-between-dates/README.md) →
