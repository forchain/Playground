# 10. Books Issued With User Details

> Medium-1 15 mins

## 题目

数据库包含三张表：

- `users`（用户表）
  - `user_id`：整数，主键
  - `name`：文本，用户名
  - `email`：文本，邮箱
  - `phone_number`：整数，电话号码
- `books`（书籍表）
  - `book_id`：整数，主键
  - `book_name`：文本，书名
- `books_issued`（借阅记录表）
  - `issue_id`：整数，主键
  - `book_id`：整数，外键，关联 `books.book_id`
  - `user_id`：整数，外键，关联 `users.user_id`
  - `return_status`：文本，归还状态
  - `date_of_return`：日期，归还日期

请返回所有已借出书籍的书名以及借阅者的姓名，按 `user_id` 升序排列；同一用户多笔借阅再按 `issue_id` 升序排列。

## 直观理解

`books_issued` 是“事实表”，记录了谁借了哪本书。要得到“书名 + 人名”，需要把它同时与书籍表、用户表连接，补全人类可读的名称信息。

## 关键观察

1. 一次借阅涉及两个维度：书和用户，因此需要两次 `JOIN`。
2. 排序键 `user_id` 来自 `books_issued`，但通常连接后表别名仍可引用。
3. 加入 `issue_id` 作为第二排序键，保证同一用户的多次借阅顺序稳定且符合测试预期。

## 查询步骤

1. 从 `books_issued` 出发，避免遗漏任何借阅记录。
2. `JOIN books` 补全书名，`JOIN users` 补全用户名。
3. `SELECT` 只保留 `book_name` 与 `name`。
4. `ORDER BY user_id, issue_id` 输出结果。

## 举例走一遍

样例 1 中 `books_issued`：

| issue_id | book_id | user_id |
|----------|---------|---------|
| 1 | 1 | 1 |
| 2 | 1 | 2 |
| 3 | 2 | 2 |
| 4 | 3 | 3 |
| 5 | 1 | 1 |

连接后按 `user_id, issue_id` 排序：

| book_name | name |
|-----------|------|
| The Power of Now | Alfreds Futterkiste |
| The Power of Now | Alfreds Futterkiste |
| The Power of Now | Willian Mathew |
| Leo | Willian Mathew |
| The Electronic Swagman | David Smith |

## 复杂度推导

- 时间复杂度：`books_issued` 有 `I` 条记录，与 `books`、`users` 连接。在 `book_id`、`user_id` 有索引时为 `O(I + B + U)`；否则最坏 `O(I × B × U)`。排序额外 `O(I log I)`。
- 空间复杂度：结果集 `O(I)`。

## 替代方案与权衡

- 使用 `USING(book_id)` / `USING(user_id)`：可省略 `ON` 子句，但题目使用显式 `ON` 更直观，也避免列名在不同表中语义冲突。
- 先 `JOIN` 两张维度表再与事实表连接：执行计划通常被优化器重排，手写顺序不影响结果。

## SQL 答案

```sql
SELECT b.book_name, u.name FROM books_issued AS bi
JOIN books AS b ON b.book_id = bi.book_id JOIN users AS u ON u.user_id = bi.user_id
ORDER BY u.user_id, bi.issue_id;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 09. Post-2000 A-Ending Authors](../09-post-2000-a-ending-authors/README.md) | [下一题: 11. Books Never Issued](../11-books-never-issued/README.md) →
