# 15. Social Media Query

> Medium-2 20 mins

## 题目

数据库包含三张表：

- `users`（用户表）
  - `user_id`：整数，主键
  - `username`：文本，用户名
- `posts`（帖子表）
  - `post_id`：整数，主键
  - `user_id`：整数，外键，关联 `users.user_id`
  - `post_content`：文本，帖子内容
- `likes`（点赞表）
  - `like_id`：整数，主键
  - `user_id`：整数，外键，关联 `users.user_id`
  - `post_id`：整数，外键，关联 `posts.post_id`

请查询点赞了用户 `Harry` 发布的**所有**帖子的用户用户名，按 `user_id` 升序排列。

## 直观理解

这是一个“关系除法”问题：把 Harry 的所有帖子看成一个集合，找出那些点赞集合包含该集合的用户。换句话说，不存在任何一篇 Harry 的帖子是该用户没有点赞的。

## 关键观察

1. 双重 `NOT EXISTS` 是表达“全部”的经典方式：不存在 Harry 的某篇帖子，该用户没有点赞。
2. 外层 `EXISTS` 子查询用于处理 Harry 没有任何帖子的边界情况，避免空真返回所有用户。
3. 排序使用 `users.user_id`，而非 `username`。

## 查询步骤

1. 从 `users` 中筛选候选用户 `u`。
2. 外层 `EXISTS` 确保 Harry 至少发布了一篇帖子。
3. 内层 `NOT EXISTS` 检查：对 Harry 的每一篇帖子 `p`，都不存在“该用户未点赞 p”的情况。
4. `ORDER BY u.user_id` 输出。

## 举例走一遍

样例 1：

- Harry 的帖子：`Post A`（post_id 1）、`Post B`（post_id 2）。
- 用户点赞情况：
  - George：点赞 1、2 → 符合。
  - Charles：点赞 1、2、3 → 符合。
  - Meghan：点赞 1、2、3 → 符合。
  - Kate：未点赞 1 或 2 → 排除。

按 `user_id` 排序后输出 `George`、`Charles`、`Meghan`。

## 复杂度推导

- 时间复杂度：设 Harry 有 `P` 篇帖子，候选用户 `U` 人，总点赞 `L`。双重 `NOT EXISTS` 最坏 `O(U × P × L)`。若 `post_id`、`user_id` 有索引，可显著降低。
- 空间复杂度：`O(1)` 额外空间（不使用中间结果集）。

## 替代方案与权衡

- `GROUP BY` + `HAVING COUNT(DISTINCT post_id) = (Harry 的帖子数)`：思路直观，但需要构造“Harry 的帖子总数”子查询，并对点赞表做分组聚合。
- 使用 `LEFT JOIN` + `IS NULL` 找未点赞用户再取反：等价但表达更绕。

## SQL 答案

```sql
SELECT u.username FROM users AS u
WHERE NOT EXISTS (SELECT 1 FROM posts AS p JOIN users AS h ON h.user_id = p.user_id
                  WHERE h.username = 'Harry' AND NOT EXISTS
                    (SELECT 1 FROM likes AS l WHERE l.user_id = u.user_id AND l.post_id = p.post_id))
AND EXISTS (SELECT 1 FROM posts AS p JOIN users AS h ON h.user_id = p.user_id WHERE h.username = 'Harry')
ORDER BY u.user_id;
```

## 运行测试

```bash
python3 -m unittest -v test_solution.py
```

`database.sqlite3` 使用样例 1 初始化；测试文件会为每个样例创建独立的内存数据库。

---

← [上一题: 14. Employees Earning More Than Manager](../14-employees-earning-more-than-manager/README.md) | [下一题: 16. Regional Spending Analysis](../16-regional-spending-analysis/README.md) →
