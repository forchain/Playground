# 2. Books Which Start With L

> Medium-1 15 mins

## 题目

数据库包含一张表 `books`：

- `book_id`：整数，主键
- `book_name`：文本

任务：返回所有书名以字母 `L` 开头的书籍名称，并按 `book_id` 升序排列。

## 直观理解

想象书架上每本书都贴有编号标签。我们要把标签上书名以“L”开头的书挑出来，并按编号从小到大排成一队。字符串匹配里的前缀判断正好对应“以某字符开头”。

## 关键观察

- `LIKE 'L%'` 专门用于前缀匹配，`%` 通配任意后续字符。
- 排序字段 `book_id` 是主键，通常自带索引，排序成本很低。
- 只需返回 `book_name` 一列，不需要连接其他表。

## 查询步骤

1. 从 `books` 表中筛选 `book_name LIKE 'L%'` 的记录。
2. 按 `book_id` 升序返回 `book_name`。

## 举例走一遍

以样例 2 为例：

`books`：

| book_id | book_name |
|---|---|
| 1 | The Power of Now |
| 2 | Lean In |
| 3 | The Electronic Swagman |
| 4 | Leo Sign |
| 5 | Life Lessons |

步骤：

1. `LIKE 'L%'` 筛选出 `Lean In`、`Leo Sign`、`Life Lessons`。
2. 按 `book_id` 排序后得到：

| book_name |
|---|
| Lean In |
| Leo Sign |
| Life Lessons |

## 复杂度推导

- 设 `books` 有 `B` 行。
- `LIKE 'L%'` 过滤需要全表扫描或 `book_name` 索引前缀扫描，时间 `O(B)`。
- `book_id` 是主键，排序可利用索引，时间 `O(B log B)`（最坏），空间 `O(B)` 用于结果集。
- 总体为线性或近线性。

## 替代方案与权衡

- 使用 `substr(book_name, 1, 1) = 'L'`：语义等价，但函数调用通常比 `LIKE` 前缀匹配更难利用索引。
- 使用正则 `book_name REGEXP '^L'`：功能强大，但会引入额外依赖，且对简单前缀匹配来说杀鸡用牛刀。

## SQL 答案

```sql
SELECT book_name FROM books WHERE book_name LIKE 'L%' ORDER BY book_id;
```

## 运行测试

```bash
python3 -m unittest -v
```

`test_solution.py` 会为每个样例创建独立的内存数据库并执行 `solution.sql` 中的语句。

---

← [上一题: 01. Customer Orders In A Year](../01-customer-orders-in-a-year/README.md) | [下一题: 03. Books Issued To A User](../03-books-issued-to-a-user/README.md) →
