# 3. Books Issued To A User

> Medium-1 15 mins

## 题目

数据库包含三张表：`users`、`books`、`books_issued`。

`users` 表：
- `user_id`：整数，主键
- `name`：文本
- `email`：文本
- `phone_number`：整数

`books` 表：
- `book_id`：整数，主键
- `book_name`：文本

`books_issued` 表：
- `issue_id`：整数，主键
- `book_id`：整数，外键，关联 `books.book_id`
- `user_id`：整数，外键，关联 `users.user_id`
- `return_status`：文本
- `date_of_issue`：日期

任务：返回用户 `Willian Mathew` 已借阅书籍的数量。

## 直观理解

想象借阅记录是一本流水账，每条记录写着“谁在什么时候借了哪本书”。我们不用关心书名，只需要翻到所有姓名是 `Willian Mathew` 的记录，数一下有多少条即可。

## 关键观察

- `COUNT(*)` 会自动统计匹配行数；如果没有匹配记录，返回 `0` 而不是空结果。
- 连接 `users` 表是为了把 `user_id` 翻译成姓名 `Willian Mathew`。
- 虽然 `books` 表存在，但题目只问数量，因此不需要连接它。

## 查询步骤

1. 从 `books_issued` 出发，按 `user_id` 连接 `users` 表。
2. 过滤 `name = 'Willian Mathew'` 的记录。
3. 对结果行数计数并返回。

## 举例走一遍

以样例 2 为例：

`users`（节选）：

| user_id | name |
|---|---|
| 2 | Willian Mathew |

`books_issued`：

| issue_id | book_id | user_id | return_status | date_of_issue |
|---|---|---|---|---|
| 1 | 1 | 2 | Yes | 2017-04-15 |
| 2 | 1 | 2 | No | 2019-07-19 |
| 3 | 2 | 2 | No | 2022-11-23 |
| 4 | 3 | 3 | Yes | 2022-04-15 |
| 5 | 1 | 2 | Yes | 2022-02-18 |

步骤：

1. 连接后得到 5 行。
2. 过滤 `name = 'Willian Mathew'` 后剩 4 行（`user_id=2` 的记录）。
3. `COUNT(*)` 返回 `4`。

## 复杂度推导

- 设 `books_issued` 有 `I` 行，`users` 有 `U` 行。
- 连接成本约为 `O(I log U)`（走 `users.user_id` 主键索引）或 `O(I·U)`（嵌套循环）。
- 过滤和计数都是结果集上的线性扫描，时间 `O(I)`。
- 空间主要是结果集，为 `O(I)`。

## 替代方案与权衡

- 先 `SELECT user_id FROM users WHERE name = 'Willian Mathew'` 再子查询统计：可读性分两步，但会执行两次扫描，不如一次连接直观。
- 连接 `books` 表再计数：会引入不需要的书名信息，增加连接成本，对结果无影响。

## SQL 答案

```sql
SELECT COUNT(*) FROM books_issued AS bi
JOIN users AS u ON u.user_id = bi.user_id
WHERE u.name = 'Willian Mathew';
```

## 运行测试

```bash
python3 -m unittest -v
```

`test_solution.py` 会为每个样例创建独立的内存数据库并执行 `solution.sql` 中的语句。

---

← [上一题: 02. Books Which Start With L](../02-books-which-start-with-l/README.md) | [下一题: 04. Account Holders With Credit Transactions](../04-account-holders-with-credit-transactions/README.md) →
