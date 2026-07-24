# Spec: Detailed Algorithm Analysis & Comment Upgrade

Status: ready-for-agent

## Problem Statement

The rockling repository hosts 85 Python algorithm problems under `programming-projects/<NN>-<slug>/`, each composed of `README.md`, `solution.py`, and `test_solution.py`. Interview candidates work through these to drill classical algorithms. Today, the in-line algorithm analyses and the code comments are too thin:

- The current `## Python 解法` blocks (Style A, problems 01–81) have a one-line `思路`, a generic templated `正确性说明` paragraph that is reused verbatim across files, and a complexity line that states the bound without justifying it.
- The newer Chinese README format (Style B, problems 82–85) is even sparser — three short sections with no worked trace, no edge-case enumeration, no alternative-approach discussion.
- The `solution.py` files have at most one or two single-line `# ...` comments that explain *what* a line does, never *why* a choice was made.

The result is that interview candidates reading the materials see hints, not teachings: they can run the code but cannot easily follow the mental model, the loop invariants, the trade-offs, or the alternatives they would be expected to articulate in an interview.

## Solution

Upgrade every problem in `programming-projects/` so that a candidate reading the README plus the solution can:

1. State in plain language *why* the algorithm works (intuition + key observation).
2. Reproduce the algorithm from the prose steps without re-reading the code.
3. Walk through an example end-to-end and predict the next state.
4. Articulate the complexity derivation, including why it is what it is.
5. Name at least one alternative approach and explain why it was rejected.
6. Move linearly from one problem to the next via prev/next navigation.

## User Stories

1. As an interview candidate, I want a `直观理解` section in each problem's README so that I can build a mental model of the algorithm before reading any code.
2. As an interview candidate, I want a `关键观察` section that surfaces the "aha" moment in 1–3 bullets so that I can recall the algorithm's core trick quickly.
3. As an interview candidate, I want a numbered `算法步骤` list so that I can re-derive the implementation from prose alone.
4. As an interview candidate, I want a `举例走一遍` trace through one input/output pair with intermediate state so that I can verify my understanding against a worked example.
5. As an interview candidate, I want a `复杂度推导` section that explains why the bound is what it is so that I can defend the analysis if asked.
6. As an interview candidate, I want a `替代方案与权衡` section listing 2–3 alternatives so that I can speak to design choices when interviewed.
7. As an interview candidate, I want prev/next navigation at the bottom of each README so that I can move through the problem bank without typing paths.
8. As a maintainer, I want all 85 problems to share the same README structure so that the bank reads as a coherent curriculum, not as a mix of two eras.
9. As a maintainer, I want the algorithm body of every `solution.py` to remain byte-identical to its current form so that I do not have to re-validate test coverage.
10. As a maintainer, I want all 85 `test_solution.py` files to remain untouched so that the existing unit tests continue to be the contract.
11. As a reviewer, I want the new comments in `solution.py` to explain *why*, not *what*, so that they add value beyond the code itself.
12. As a reviewer, I want complex helper functions (nested functions, non-trivial predicates) to carry a 3–5 line docstring so that their contract is explicit without being verbose.
13. As a Chinese-speaking candidate, I want the analysis sections to be written in Chinese so that I can read the explanations at native speed.
14. As an English-speaking code reader, I want the inline code comments to remain in English so that they match the variable names and standard library conventions.
15. As a candidate, I want a problem whose H1 title is stable across README edits so that the prev/next navigation never breaks.
16. As a future contributor, I want the template structure documented in this spec so that adding new problems follows the same pattern without rediscovering it.
17. As an interviewer, I want candidates who have used the bank to be able to articulate the loop invariants / monotonicity / DP recurrence without prompting.
18. As a candidate, I want the algorithm analysis to be rich enough that I can use it as primary study material, not as a secondary reference.

## Implementation Decisions

### Decision: Per-problem directory is the seam

The natural unit of work is one problem directory under `programming-projects/<NN>-<slug>/`. Each directory is self-contained: it has its own README, solution, and tests, and there are no cross-directory dependencies for content. This is the highest seam available — no higher-level "module" or "package" abstraction is needed.

### Decision: Wave tickets bundle 9 problems each

Tickets group 9 adjacent problems into a "wave" so that one wave can be dispatched as a single batch of 9 parallel subagents. The pilot (`85-find-minimum-pages`) plus the 3 validation problems (`01-largest-word-length`, `33-longest-common-subsequence`, `82-reversing-a-linked-list`) are already done, leaving 81 problems split into 9 waves of 9. Each wave ticket lists the problems it covers along with the per-problem mode (`teaching` or `medium`). Waves are unblocked; all 9 may run in parallel.

### Decision: Locked template structure

The README for every problem follows exactly this section order, in Chinese, with no other sections:

1. `# <NN>. <Title>` — H1, sourced from the existing README or `programming-questions/<NN>-*.md`.
2. `## 题目` — problem restatement (input/output, constraints, examples).
3. `## 直观理解` — 2–4 sentences of intuition, ideally with a concrete analogy.
4. `## 关键观察` — 1–3 bullets, the "aha".
5. `## 算法步骤` — numbered steps, no prose.
6. `## 举例走一遍` — trace one input/output pair showing intermediate state.
7. `## 复杂度推导` — explain WHY the bound is what it is.
8. `## 替代方案与权衡` — 2–3 alternatives and why they were not picked.
9. `## 代码与测试` — point to files and how to run tests.
10. Horizontal one-line nav paragraph (preceded by `---`).

Two earlier-proposed sections — `## 正确性论证` and `## 边界用例` — were piloted and explicitly rejected by the user; they are out of scope.

### Decision: Per-problem density judgment

Each problem is independently classified as either:

- **Teaching mode** (full eight-section template above, with longer worked traces and richer alternatives discussion) — applied to problems where the algorithm is non-trivial and the candidate would benefit from a textbook-style walkthrough.
- **Medium mode** (same eight-section template, but with terser worked traces and minimal alternatives) — applied to problems whose algorithm is short and obvious.

The pilot `85-find-minimum-pages` is the teaching-mode exemplar. The classification is a per-ticket judgment made by the ticket implementer; the template structure does not change.

### Decision: Bilingual convention

- README analysis sections: Chinese.
- `solution.py` inline comments and docstrings: English.

The rationale is that the existing `## Python 解法` blocks in Style A are already Chinese, and the variable names / standard library idioms in `solution.py` are English; mixing the two would create friction for both audiences.

### Decision: Comment density

- Inline `#` per non-trivial line.
- 2–4 line block comments for non-obvious subexpressions or loop bodies.
- 3–5 line docstring only on non-trivial helper functions (nested functions, complex predicates). Skip docstrings on trivial one-liner top-level functions.

### Decision: Navigation format

A horizontal one-line paragraph preceded by `---`, with sibling links pulled from each sibling's `# N. Title` H1:

- Middle problem (02–84): `← [上一题: <NN-1>. <Title>](../<NN-1>-<slug>/README.md) | [下一题: <NN+1>. <Title>](../<NN+1>-<slug>/README.md) →`
- First problem (01): only the next link.
- Last problem (85): only the prev link.

Title source: each navigation link's title is read from the H1 of the target problem's README. The link text is therefore stable as long as the H1 is stable; if a sibling problem's H1 is later edited, the navigation title must be updated to match.

### Decision: Untouched files

- `test_solution.py` — never modified. The unit tests are the contract; the algorithm must remain byte-identical.
- The `solution.py` algorithm body — never modified. Only comments and docstrings may be added.
- Anything outside the target problem directory — never modified, except as read-only sources for nav titles.

### Decision: Branch

Work happens on branch `forchain/codex/detailed-algorithm-analysis` (already created). The pilot `85-find-minimum-pages` was the first commit; subsequent tickets land on the same branch.

## Testing Decisions

A good test for this feature is one that verifies the *external* contract of each upgraded problem: the README exists, follows the locked template, and the unit tests still pass. The feature is documentation, so there is no new logic to test — the test is "did we break the code, and did we follow the template?"

What counts as a good verification per ticket:

1. `cd programming-projects/<NN>-<slug> && python3 -m unittest -v` exits 0 — proves the algorithm body is still byte-compatible.
2. `git diff --stat programming-projects/<NN>-<slug>/` shows exactly two files modified: `README.md` and `solution.py` — proves the test file and the algorithm body were not touched.
3. The new README contains all nine required section headers in order (`## 题目`, `## 直观理解`, `## 关键观察`, `## 算法步骤`, `## 举例走一遍`, `## 复杂度推导`, `## 替代方案与权衡`, `## 代码与测试`) — proves template fidelity.
4. The new README does NOT contain `## 正确性论证` or `## 边界用例` — proves the rejected sections stay out.
5. The nav paragraph is present at the bottom with prev and/or next links pointing to existing sibling directories — proves the navigation works.

Prior art: the `test_solution.py` files in every problem directory use Python's `unittest` framework with `assertEqual` checks against hand-written expected outputs. They are the canonical contract; they remain the contract. No new test framework is introduced.

## Out of Scope

- Adding new problems.
- Modifying the algorithm body of any `solution.py`.
- Modifying any `test_solution.py`.
- Translating existing English problem statements into Chinese.
- Adding automated linting / CI checks for the new template structure (could be a follow-up).
- Rendering or build-time processing of the READMEs into a static site (the existing `tools/build_question_bank.py` already indexes them; that pipeline is unchanged).
- Style B → Style A reverse migration. Style B problems get rewritten to the new template structure but keep their Chinese-only problem statement where applicable.
- Restoring the rejected `## 正确性论证` and `## 边界用例` sections, even if a future contributor requests them.

## Further Notes

The pilot (`85-find-minimum-pages`) is the reference for tone and density. Any ticket that drifts from the pilot's voice should be rejected at review and re-implemented.

The 3 validation subagents already dispatched (problems 01, 33, 82) are running to validate the dispatch prompt against the template. Their outputs are not yet reviewed; once they complete, the prompt either stands as-is or is tightened before the remaining 81 problems are scheduled.