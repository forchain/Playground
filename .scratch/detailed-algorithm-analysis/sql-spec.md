# Spec Addendum: Detailed SQL Analysis & Comment Upgrade

Status: ready-for-agent

## Problem Statement

The rockling repository hosts 32 SQL exercises under `exercises/<NN>-<slug>/`, each composed of `README.md`, `solution.sql`, and `test_solution.py`. After upgrading the 85 programming problems to a detailed Chinese analysis template, the SQL exercises now look comparatively thin:

- The current `## 解析` blocks are short one-paragraph hints.
- There is no structured intuition, key observation, step-by-step query plan, worked example, complexity derivation, or alternative-approach discussion.
- `solution.sql` files contain the final query with little or no commentary.
- There is no prev/next navigation between SQL problems.

Interview candidates studying SQL need the same depth of explanation as the programming candidates.

## Solution

Upgrade every problem in `exercises/` so that a candidate reading the README plus the solution can:

1. State in plain language *why* the query works (intuition + key observation).
2. Reproduce the query plan from the prose steps without re-reading the SQL.
3. Walk through an example end-to-end and predict the next intermediate result set.
4. Articulate the complexity / cost derivation, including why it is what it is.
5. Name at least one alternative approach and explain why it was rejected.
6. Move linearly from one SQL problem to the next via prev/next navigation.

## Template Structure

Every SQL README follows exactly this section order, in Chinese, with no other sections:

1. `# <NN>. <Title>` — H1, sourced from the existing README.
2. `## 题目` — problem restatement, database schema, and user task.
3. `## 直观理解` — 2–4 sentences of intuition, ideally with a concrete analogy.
4. `## 关键观察` — 1–3 bullets, the "aha" moment of the query design.
5. `## 查询步骤` — numbered SQL construction steps, no prose paragraphs.
6. `## 举例走一遍` — trace one input/output pair showing intermediate result sets or clause-by-clause output.
7. `## 复杂度推导` — explain WHY the time/space cost is what it is (table scans, indexes, join order, window functions, etc.).
8. `## 替代方案与权衡` — 2–3 alternatives and why they were not picked.
9. `## SQL 答案` — the final query (same query as `solution.sql`).
10. `## 运行测试` — how to run tests and any test-data notes.
11. Horizontal one-line nav paragraph (preceded by `---`).

## Bilingual Convention

- README analysis sections: Chinese.
- `solution.sql` inline comments: English (`-- ` style), explaining *why* each clause or CTE exists rather than restating *what* it does.

## Untouched Files

- `test_solution.py` — never modified.
- The `solution.sql` query body — never modified. Only `-- ` comments may be added.
- Anything outside the target exercise directory — never modified, except as read-only sources for nav titles.

## Navigation Format

A horizontal one-line paragraph preceded by `---`, with sibling links pulled from each sibling's `# N. Title` H1. Navigation stays within SQL problems only (01–32):

- Middle problem (02–31): `← [上一题: <NN-1>. <Title>](../<NN-1>-<slug>/README.md) | [下一题: <NN+1>. <Title>](../<NN+1>-<slug>/README.md) →`
- First problem (01): only the next link.
- Last problem (32): only the prev link.

## Per-problem Acceptance

- `cd exercises/<slug>/ && python3 -m unittest -v` exits 0.
- `git diff --stat exercises/<slug>/` shows exactly two files modified: `README.md` and `solution.sql`.
- New `README.md` contains all required section headers in order.
- New `README.md` ends with a horizontal nav paragraph on its own line, preceded by `---`.
- `solution.sql` query body is byte-identical to the pre-upgrade version; only `-- ` comments were added.
- All comments in `solution.sql` are in English.

## Waves

32 problems split into 4 waves of 8 problems each. Waves may run in parallel; problems inside a wave may run in parallel.

- Wave SQL-01: 01–08
- Wave SQL-02: 09–16
- Wave SQL-03: 17–24
- Wave SQL-04: 25–32
