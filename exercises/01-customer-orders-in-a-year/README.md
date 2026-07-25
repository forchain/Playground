# 1. Customer Orders In A Year

> Medium-1 15 mins

## 题目

数据库包含两张表：`customers` 和 `orders`。

`customers` 表：
- `customer_id`：整数，主键
- `customer_name`：文本

`orders` 表：
- `order_id`：整数，主键
- `customer_id`：整数，外键，关联 `customers.customer_id`
- `order_total`：整数
- `order_date`：日期

任务：查询 2023 年内所有订单的 `customer_name` 与 `order_total`。要求不能使用 `YEAR()` 函数；结果先按 `customer_name` 升序排列，同一客户的多笔订单再按 `order_total` 升序排列。

## 直观理解

想象每个客户都有一本 2023 年的购物小票册，我们要把所有小票抽出来，先按客户姓名归档，再按金额从小到大贴好。关键不是“有没有 2023 字样”，而是日期必须落在 2023-01-01 到 2024-01-01 这个左闭右开区间内。

## 关键观察

- 使用 `order_date >= '2023-01-01' AND order_date < '2024-01-01'` 可以避开 `YEAR()` 函数，同时让可能存在的索引生效。
- 排序是两级的：主键是 `customer_name`，同一客户内部再按 `order_total` 排序。
- 内连接 `JOIN` 只保留有订单的客户，题目要求返回“所有订单”，因此不会漏掉任何订单行。

## 查询步骤

1. 从 `customers` 和 `orders` 两张表出发，按 `customer_id` 做内连接，把客户名拼到每笔订单上。
2. 用日期范围过滤，只保留 2023 年的订单。
3. 按 `customer_name` 升序、`order_total` 升序输出结果。

## 举例走一遍

以样例 1 为例：

`customers`：

| customer_id | customer_name |
|---|---|
| 1 | Alice Johnson |
| 2 | Eva Parker |
| 3 | Carl Weber |

`orders`：

| order_id | customer_id | order_total | order_date |
|---|---|---|---|
| 1 | 1 | 200 | 2023-03-10 |
| 2 | 1 | 400 | 2023-04-05 |
| 3 | 2 | 500 | 2022-12-15 |
| 4 | 2 | 300 | 2023-01-20 |
| 5 | 3 | 100 | 2023-07-01 |
| 6 | 3 | 100 | 2023-07-02 |

步骤：

1. 连接后得到 6 行（每笔订单都带上客户名）。
2. 过滤掉 `order_id=3`（2022 年），剩 5 行。
3. 排序后：

| customer_name | order_total |
|---|---|
| Alice Johnson | 200 |
| Alice Johnson | 400 |
| Carl Weber | 100 |
| Carl Weber | 100 |
| Eva Parker | 300 |

## 复杂度推导

- 设 `customers` 有 `C` 行，`orders` 有 `O` 行。
- 内连接需要匹配 `orders.customer_id`，最优情况下数据库会走索引，复杂度约为 `O(O log C)`；若无索引则为嵌套循环 `O(O·C)`。
- 过滤和排序在结果集 `R` 行上进行，排序复杂度 `O(R log R)`，空间 `O(R)`。
- 总体时间由连接与排序主导，空间为结果集大小。

## 替代方案与权衡

- 使用 `WHERE strftime('%Y', order_date) = '2023'`：可读性好，但函数作用在日期列上会让索引失效，且违反题目限制。
- 使用 `BETWEEN '2023-01-01' AND '2023-12-31'`：包含 2023 年最后一天，但若日期含时间部分可能包含 2023-12-31 之后的数据；左闭右开更稳妥。

## SQL 答案

```sql
SELECT c.customer_name, o.order_total
FROM customers AS c JOIN orders AS o ON o.customer_id = c.customer_id
WHERE o.order_date >= '2023-01-01' AND o.order_date < '2024-01-01'
ORDER BY c.customer_name, o.order_total;
```

## 运行测试

```bash
python3 -m unittest -v
```

`test_solution.py` 会为每个样例创建独立的内存数据库并执行 `solution.sql` 中的语句。

---

[下一题: 02. Books Which Start With L](../02-books-which-start-with-l/README.md) →
