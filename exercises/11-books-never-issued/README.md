# 11. Books Never Issued

> Medium-2 15 mins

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

请返回从未被借出过（在 `books_issued` 中没有出现）的书名，按 `book_id` 升序排列。

## 直观理解

把 `books` 看作图书馆全部藏书，`books_issued` 是借出记录。要找“从未借出”的书，就是从全部藏书里去掉有借出记录的书。`LEFT JOIN` 让无匹配的书籍以 `NULL` 形式保留下来，再用 `IS NULL` 挑选即可。

## 关键观察

1. 必须用 `LEFT JOIN` 而不是 `INNER JOIN`，否则没有借阅记录的书会在连接时丢失。
2. 判断“无匹配” safest 的列是 `books_issued.book_id`，因为它是连接条件中的列且不可为空。
3. 排序用 `books.book_id`，保持与输入顺序一致。

## 查询步骤

1. 以 `books` 为左表做 `LEFT JOIN books_issued`。
2. `WHERE bi.book_id IS NULL` 筛选无借阅记录的书籍。
3. `SELECT b.book_name` 并 `ORDER BY b.book_id`。

## 举例走一遍

样例 1：

| book_id | book_name |
|---------|-----------|
| 1 | The Power of Now |
| 2 | Lean In |
| 3 | The Electronic Swagman |
| 4 | Life Lessons |

`books_issued` 中出现了 book_id 1、2、3，未出现 4。

LEFT JOIN 后：

| b.book_id | b.book_name | bi.book_id |
|-----------|-------------|------------|
| 1 | The Power of Now | 1 |
| 2 | Lean In | 2 |
| 3 | The Electronic Swagman | 3 |
| 4 | Life Lessons | NULL |

过滤 `bi.book_id IS NULL`，得到 `Life Lessons`。

## 复杂度推导

- 时间复杂度：与 10 类似，`LEFT JOIN` 的代价在 `book_id` 有索引时为 `O(B + I)`，否则嵌套循环 `O(B × I)`。排序 `O(B log B)`。
- 空间复杂度：`O(B)`。

## 替代方案与权衡

- `NOT EXISTS (SELECT 1 FROM books_issued WHERE book_id = b.book_id)`：语义等价，通常被优化成 anti-join，可读性也不错。
- `book_id NOT IN (...)`：在子查询结果含 `NULL` 时有陷阱，不推荐。

## SQL 答案

```sql
SELECT b.book_name FROM books AS b LEFT JOIN books_issued AS bi ON bi.book_id = b.book_id
WHERE bi.book_id IS NULL ORDER BY b.book_id;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 10. Books Issued With User Details](../10-books-issued-with-user-details/README.md) | [下一题: 12. Maximum Orders](../12-maximum-orders/README.md) →
