# Wave SQL-04 — Upgrade SQL exercises 25–32 (8 problems)

**What to build:** Upgrade the SQL exercise directories below in `exercises/`
so each gets a structured Chinese query analysis in `README.md` and
medium-density English `-- ` comments in `solution.sql`. The SQL query body
and the `test_solution.py` of every problem remain byte-identical. See the
SQL spec addendum at `.scratch/detailed-algorithm-analysis/sql-spec.md` for
the locked template and acceptance criteria.

**Blocked by:** None — can start immediately. This wave may run in
parallel with any other wave; the problems inside this wave may be
dispatched to N parallel subagents, one per problem.

**Status:** ready-for-agent

## Problems in this wave

| # | Slug | Mode |
|---|------|------|
| 25 | 25-department-max-salaries | medium |
| 26 | 26-top-3-customers-with-ties | teaching |
| 27 | 27-top-performers-by-department | teaching |
| 28 | 28-store-sales-leaderboard | teaching |
| 29 | 29-recursive-hierarchy-insights | teaching |
| 30 | 30-department-collaboration-metrics | teaching |
| 31 | 31-highest-sales-by-product | medium |
| 32 | 32-department-task-load-analysis | medium |

## Per-problem acceptance (apply to each row above)

- [ ] `cd exercises/<slug>/ && python3 -m unittest -v` exits 0
- [ ] `git diff --stat exercises/<slug>/` shows exactly two files modified: `README.md` and `solution.sql`
- [ ] New `README.md` contains all required section headers in this order: `## 题目`, `## 直观理解`, `## 关键观察`, `## 查询步骤`, `## 举例走一遍`, `## 复杂度推导`, `## 替代方案与权衡`, `## SQL 答案`, `## 运行测试`
- [ ] New `README.md` ends with a horizontal nav paragraph on its own line, preceded by `---`
- [ ] `solution.sql` query body is byte-identical to the pre-upgrade version; only `-- ` comments were added
- [ ] All comments in `solution.sql` are in English

## Mode guidance

- `teaching` — full template with longer worked trace (show intermediate result
  sets where useful) and richer `替代方案与权衡` discussion.
- `medium` — same template, but with a terser walkthrough (one short paragraph
  or a small table) and minimal alternatives (1–2 bullets).

## Cross-wave check

After all problems in this wave pass, the prev/next nav links of every
problem in this wave must point at README.md files that either exist
locally (already upgraded by an earlier or concurrent wave) or are
scheduled in a known later wave. Verify by sampling 3 problems per wave
at review time.
