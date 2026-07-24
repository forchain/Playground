# 8. Books Issued Between Dates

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

任务：返回 2017-02-01 至 2022-02-28 之间被借阅过的不同书名，并按 `book_id` 升序排列。

## 直观理解

想象我们要从借阅记录里找出某段时间内所有被借过的书，但同一本书可能被借多次，书名会重复出现。所以先按日期圈出记录，再去重书名，最后按书籍编号排好队。

## 关键观察

- 同一本书可能对应多条借阅记录，因此需要用 `DISTINCT` 去重。
- 排序字段 `book_id` 来自 `books` 表，所以必须先连接 `books` 表。
- `BETWEEN` 是包含边界的范围查询，正好覆盖起止日期。

## 查询步骤

1. 将 `books` 与 `books_issued` 按 `book_id` 连接，获取书名与借阅日期。
2. 用 `BETWEEN` 筛选日期范围。
3. 用 `DISTINCT` 去除重复书名。
4. 按 `book_id` 升序输出。

## 举例走一遍

以样例 1 为例：

`books`：

| book_id | book_name |
|---|---|
| 1 | The Power of Now |
| 2 | Lean In |
| 3 | The Electronic Swagman |
| 4 | Brutal Simplicity of thought |
| 5 | Life Lessons |

`books_issued`：

| issue_id | book_id | date_of_issue |
|---|---|---|
| 1 | 1 | 2017-04-15 |
| 2 | 1 | 2019-07-19 |
| 3 | 2 | 2022-11-23 |
| 4 | 3 | 2022-04-15 |
| 5 | 1 | 2022-02-18 |

步骤：

1. 连接后得到 5 行。
2. 日期过滤后，`book_id=2` 的记录（2022-11-23）被排除，剩 4 行。
3. 去重后只剩 `The Power of Now`（`book_id=1`）。
4. 按 `book_id` 排序输出。

## 复杂度推导

- 设 `books` 有 `B` 行，`books_issued` 有 `I` 行。
- 连接成本约为 `O(I log B)`（走 `books.book_id` 主键索引）或 `O(I·B)`（无索引时）。
- 范围过滤与去重是结果集上的线性或排序操作，时间 `O(R log R)`，空间 `O(R)`。
- 总体由连接与去重主导。

## 替代方案与权衡

- 使用 `GROUP BY b.book_name` 代替 `DISTINCT`：语义等价，但 GROUP BY 会让聚合语义变重，DISTINCT 更直接。
- 先过滤 `books_issued` 再连接 `books`：可以减少连接输入，但现代查询优化器通常会自动重排。

## SQL 答案

```sql
SELECT DISTINCT b.book_name FROM books AS b JOIN books_issued AS bi ON bi.book_id = b.book_id
WHERE bi.date_of_issue BETWEEN '2017-02-01' AND '2022-02-28' ORDER BY b.book_id;
```

## 运行测试

```bash
python3 -m unittest -v
```

`test_solution.py` 会为每个样例创建独立的内存数据库并执行 `solution.sql` 中的语句。

---

← [上一题: 07. Book Titles And Author Names](../07-book-titles-and-author-names/README.md) | [下一题: 09. Post-2000 A-Ending Authors](../09-post-2000-a-ending-authors/README.md) →
