# 7. Book Titles And Author Names

> Medium-1 15 mins

## 题目

数据库包含一张表 `books`：

- `id`：整数，主键
- `title`：文本
- `author`：文本

任务：写两条独立的查询：
1. 返回所有书名，按字母顺序排序。
2. 返回所有作者，按字母顺序排序。

## 直观理解

想象 `books` 表是一本书目卡片盒。题目要求两次独立的翻阅：第一次把所有书名抽出来按字母排好，第二次把所有作者抽出来按字母排好。两次翻阅互不干扰，因此需要两条查询语句。

## 关键观察

- 两条查询分别关注不同列，但都从同一张表读取。
- 按字母顺序排序在 SQLite 中直接对文本列 `ORDER BY` 即可。
- 测试会依次执行 `solution.sql` 中以分号分隔的语句，并将所有结果行合并比较，因此顺序要保持与样例一致。

## 查询步骤

1. 第一条查询从 `books` 中选择 `title` 并按 `title` 升序排列。
2. 第二条查询从 `books` 中选择 `author` 并按 `author` 升序排列。

## 举例走一遍

以样例 1 为例：

`books`：

| id | title | author |
|---|---|---|
| 1 | Alice in Wonderland | Lewis Carroll |
| 2 | Romeo and Juliet | William Shakespeare |
| 3 | The Emperor's New Mind | Roger Penrose |
| 4 | The Extended Phenotype | Richard Dawkins |
| 5 | Flatland: A Romance of Many Dimensions | Edwin Abbott Abbott |
| 6 | Elements | Euclid |
| 7 | Philosophiæ Naturalis Principia Mathematica | Isaac Newton |

步骤：

1. 第一条查询按 `title` 排序输出全部书名。
2. 第二条查询按 `author` 排序输出全部作者名。
3. 测试把两条结果依次拼接，得到 `[Alice..., Elements, ..., Romeo..., ..., authors...]`。

## 复杂度推导

- 设 `books` 有 `B` 行。
- 每条查询都是一次表扫描加排序，时间 `O(B log B)`，空间 `O(B)`。
- 两条查询独立执行，总时间 `O(B log B)`，空间 `O(B)`。

## 替代方案与权衡

- 使用 `UNION ALL` 把两条结果合并成一列：会丢失题目要求的“两个独立结果集”语义。
- 用一条查询同时选 `title` 和 `author` 再排序：会产生二维结果，与测试期望的一维拼接输出不符。

## SQL 答案

```sql
SELECT title FROM books ORDER BY title;

SELECT author FROM books ORDER BY author;
```

## 运行测试

```bash
python3 -m unittest -v
```

`test_solution.py` 会为每个样例创建独立的内存数据库并执行 `solution.sql` 中的语句。

---

← [上一题: 06. Total Transaction Amounts Between Dates](../06-total-transaction-amounts-between-dates/README.md) | [下一题: 08. Books Issued Between Dates](../08-books-issued-between-dates/README.md) →
