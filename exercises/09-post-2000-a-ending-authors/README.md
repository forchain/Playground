# 9. Post-2000 A-Ending Authors

> Medium-1 15 mins

## 题目

数据库包含两张表：

- `authors`（作者表）
  - `author_id`：整数，主键
  - `author_name`：文本，作者姓名
- `books`（书籍表）
  - `book_id`：整数，主键
  - `author_id`：整数，外键，关联 `authors.author_id`
  - `title`：文本，书名
  - `year_published`：整数，出版年份

请查询所有在 2000 年之后出版、且作者姓名以字母 `'a'` 结尾的书名。结果先按 `author_name` 升序排列，同一作者的书再按 `title` 升序排列。

## 直观理解

想象图书馆管理员要整理一份“2000 年后出版的、女作家（或名字以 a 结尾的作家）书单”。她需要同时查看书籍信息和作者信息，确认两条规则：出版年份足够新，作者名字符合后缀要求，最后按作者和书名排好顺序。

## 关键观察

1. 两个筛选条件分别来自两张表：出版年份在 `books`，作者名后缀在 `authors`，因此必须通过 `author_id` 把两表连接起来。
2. `LIKE '%a'` 是表达“以 a 结尾”的最直接方式，`%` 匹配任意前缀。
3. 排序需要用到 `authors.author_name`，这再次说明连接不可或缺。

## 查询步骤

1. 用 `JOIN` 把 `books` 和 `authors` 通过 `author_id` 关联起来。
2. 在 `WHERE` 中同时施加两个过滤条件：`year_published > 2000` 和 `author_name LIKE '%a'`。
3. 用 `ORDER BY a.author_name, b.title` 完成双层升序排序。

## 举例走一遍

样例 1：

| author_id | author_name |
|-----------|-------------|
| 1 | Emma |
| 2 | Sophia |
| 3 | Mark |

| book_id | author_id | title | year_published |
|---------|-----------|-------|----------------|
| 1 | 1 | Life After Life | 2013 |
| 2 | 1 | Under the Apple Tree | 1995 |
| 3 | 2 | Another Day | 2001 |
| 4 | 3 | Z is for Zebra | 2010 |

- 连接后得到 4 条记录。
- 过滤：Mark 不以 a 结尾，排除 `Z is for Zebra`；`Under the Apple Tree` 出版于 1995，排除。
- 剩余 `Life After Life`（Emma）和 `Another Day`（Sophia）。
- 按作者名排序：Emma < Sophia，故输出 `Life After Life`、`Another Day`。

## 复杂度推导

- 时间复杂度：取决于表扫描与连接实现。若两张表都按 `author_id` 建有索引，连接为 `O(B + A)`；否则为嵌套循环 `O(B × A)`。过滤与排序额外消耗 `O(B log B)`。
- 空间复杂度： mainly 结果集与排序缓冲区，最坏 `O(B)`。

## 替代方案与权衡

- 子查询写法：先用子查询找出符合条件的 `author_id`，再回表查 `books`。语义等价，但多数优化器会把它重写成连接，代码反而更长。
- 正则表达式 `author_name REGEXP 'a$'`：功能相同，但 SQLite 需要加载正则扩展，可移植性差。

## SQL 答案

```sql
SELECT b.title FROM books AS b JOIN authors AS a ON a.author_id = b.author_id
WHERE b.year_published > 2000 AND a.author_name LIKE '%a'
ORDER BY a.author_name, b.title;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 08. Books Issued Between Dates](../08-books-issued-between-dates/README.md) | [下一题: 10. Books Issued With User Details](../10-books-issued-with-user-details/README.md) →
