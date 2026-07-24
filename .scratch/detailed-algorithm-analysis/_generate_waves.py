#!/usr/bin/env python3
"""Generate wave tickets (5-10 problems per wave) for the spec.

Each wave ticket is one vertical slice covering N problems dispatched in
parallel. Each problem carries a mode tag: `teaching` (full template, long
walkthrough) or `medium` (same template, terser walkthrough, minimal
alternatives).
"""

from pathlib import Path

OUT_DIR = Path(__file__).parent / "issues"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Slugs in canonical problem order. Skip the pilot (85) and the 3 already
# dispatched in the validation batch (01, 33, 82).
DONE = {"85-find-minimum-pages", "01-largest-word-length",
        "33-longest-common-subsequence", "82-reversing-a-linked-list"}

ALL = [
    "01-largest-word-length", "02-sum-of-digits", "03-sum-of-unique-chars",
    "04-remove-all-vowels", "05-rotate-array-steps", "06-second-largest-element",
    "07-find-missing-number", "08-kth-largest-element", "09-max-xor-subarray",
    "10-max-product-subarray", "11-count-distinct-substrings",
    "12-find-majority-element", "13-rearrange-alternately",
    "14-string-rotation-check", "15-max-sum-substring", "16-string-compression",
    "17-sort-by-frequency", "18-longest-unique-substring", "19-longest-prefix-match",
    "20-smallest-unique-substring", "21-longest-zigzag-path",
    "22-count-palindromic-substrings", "23-max-sum-increasing-subsequence",
    "24-max-sum-non-adjacent", "25-minimum-jumps-to-end", "26-max-sum-partition",
    "27-minimum-swaps-to-sort-array", "28-find-longest-repeating-substring",
    "29-longest-bitonic-subsequence", "30-max-sum-path-in-grid",
    "31-longest-palindromic-subsequence", "32-merge-overlapping-intervals",
    "33-longest-common-subsequence", "34-maximal-rectangle-area",
    "35-maximize-array-sum", "36-maximal-square-area",
    "37-minimum-cost-to-equalize", "38-max-sum-circular-subarray",
    "39-longest-prefix-suffix", "40-permutation-sequence",
    "41-minimum-replacements-to-sort", "42-closest-palindrome",
    "43-longest-substring-without-repeating-characters", "44-toffees-in-a-packet",
    "45-balanced-word", "46-smallest-subarray", "47-money-bill-count",
    "48-subarray-s-sum-equal-to-value",
    "49-longest-continuous-increasing-subarray",
    "50-longest-set-of-consecutive-people-wearing-white-shirts",
    "51-sum-of-weights-of-the-mangoes",
    "52-smallest-subarray-with-sum-greater-than-x", "53-expensive-words",
    "54-number-string", "55-message-encoding", "56-eat-the-number",
    "57-rearrange-sentence", "58-column-with-maximum-sum", "59-encoding",
    "60-valid-coupon", "61-compress-string",
    "62-evaluate-group-of-parentheses",
    "63-unique-triplets-whose-sum-equals-n", "64-compare-and-merge-strings",
    "65-packing-bags", "66-subarray-sum-modulo", "67-cut-and-add",
    "68-partition-array", "69-prison-break", "70-perfect-numbers",
    "71-remove-white-spaces", "72-square-numbers",
    "73-roots-of-quadratic-equation", "74-find-common-vowels",
    "75-inversion-count", "76-smallest-subarray-js", "77-pick-the-points",
    "78-unique-vowels", "79-countries-and-states", "80-countries-and-capitals",
    "81-salary-days-off", "82-reversing-a-linked-list",
    "83-delete-node-from-singly-linked-list",
    "84-detect-cycle-in-a-linked-list", "85-find-minimum-pages",
]

# Mode per slug. `teaching` = full eight-section template with longer worked
# trace and richer alternatives discussion (pilot 85 is the exemplar).
# `medium` = same template, terser trace, minimal alternatives.
TEACHING = frozenset({
    "09-max-xor-subarray",
    "10-max-product-subarray",
    "11-count-distinct-substrings",
    "18-longest-unique-substring",
    "21-longest-zigzag-path",
    "23-max-sum-increasing-subsequence",
    "25-minimum-jumps-to-end",
    "26-max-sum-partition",
    "27-minimum-swaps-to-sort-array",
    "28-find-longest-repeating-substring",
    "29-longest-bitonic-subsequence",
    "30-max-sum-path-in-grid",
    "31-longest-palindromic-subsequence",
    "34-maximal-rectangle-area",
    "36-maximal-square-area",
    "38-max-sum-circular-subarray",
    "39-longest-prefix-suffix",
    "42-closest-palindrome",
    "43-longest-substring-without-repeating-characters",
    "63-unique-triplets-whose-sum-equals-n",
    "66-subarray-sum-modulo",
    "75-inversion-count",
    "84-detect-cycle-in-a-linked-list",
})


def title_for(slug: str) -> str:
    return slug.split("-", 1)[1].replace("-", " ").title()


def problem_index(slug: str) -> str:
    return slug.split("-", 1)[0]


def mode_for(slug: str) -> str:
    return "teaching" if slug in TEACHING else "medium"


def build_waves() -> list[list[str]]:
    """Group remaining slugs into waves of 5-10 problems each, preserving order."""
    remaining = [s for s in ALL if s not in DONE]
    waves: list[list[str]] = []
    i = 0
    target = 9
    while i < len(remaining):
        # Last wave absorbs the remainder, but keep size >= 5 by
        # stealing from the previous wave when the tail would be too small.
        remaining_count = len(remaining) - i
        if remaining_count <= target:
            # Fold the tail into the previous wave if it still fits, else start
            # a new wave. Both outcomes land the tail cleanly between 5 and 10.
            if waves and len(waves[-1]) + remaining_count <= 10:
                waves[-1].extend(remaining[i:])
            else:
                waves.append(remaining[i:])
            break
        size = min(target, remaining_count)
        waves.append(remaining[i:i + size])
        i += size
    return waves


TEMPLATE = """# Wave {wave_nn} — Upgrade problems {problem_range} ({count} problems)

**What to build:** Upgrade {count} problem directories in
`programming-projects/` so each gets a structured Chinese algorithm
analysis in `README.md` and medium-density English comments in
`solution.py`. The algorithm body and the `test_solution.py` of every
problem remain byte-identical. The pilot at
`programming-projects/85-find-minimum-pages/` is the template reference.

**Blocked by:** None — can start immediately. This wave may run in
parallel with any other wave; the problems inside this wave may be
dispatched to N parallel subagents, one per problem.

**Status:** ready-for-agent

## Problems in this wave

| # | Slug | Mode |
|---|------|------|
{table}

## Per-problem acceptance (apply to each row above)

- [ ] `cd programming-projects/<slug>/ && python3 -m unittest -v` exits 0
- [ ] `git diff --stat programming-projects/<slug>/` shows exactly two files modified: `README.md` and `solution.py`
- [ ] New `README.md` contains all nine required section headers in this order: `## 题目`, `## 直观理解`, `## 关键观察`, `## 算法步骤`, `## 举例走一遍`, `## 复杂度推导`, `## 替代方案与权衡`, `## 代码与测试`
- [ ] New `README.md` does NOT contain `## 正确性论证` or `## 边界用例` (these were piloted and rejected)
- [ ] New `README.md` ends with a horizontal nav paragraph on its own line, preceded by `---`
- [ ] `solution.py` algorithm body is byte-identical to the pre-upgrade version; only comments and docstrings were added
- [ ] All comments and docstrings in `solution.py` are in English

## Mode guidance

- `teaching` — full eight-section template with longer worked trace
  (multi-step table where useful) and richer `替代方案与权衡` discussion.
  Use the pilot (`85-find-minimum-pages`) as the voice reference.
- `medium` — same eight-section template, but with terser walkthrough
  (one short paragraph is enough) and minimal alternatives (1–2 bullets).

## Cross-wave check

After all problems in this wave pass, the prev/next nav links of every
problem in this wave must point at README.md files that either exist
locally (already upgraded by an earlier or concurrent wave) or are
scheduled in a known later wave. Verify by sampling 3 problems per wave
at review time.
"""


def main() -> None:
    waves = build_waves()
    for idx, wave in enumerate(waves, start=1):
        wave_nn = f"{idx:02d}"
        first_idx = problem_index(wave[0])
        last_idx = problem_index(wave[-1])
        problem_range = f"{first_idx}–{last_idx}"
        rows = "\n".join(
            f"| {problem_index(s)} | {s} | {mode_for(s)} |"
            for s in wave
        )
        body = TEMPLATE.format(
            wave_nn=wave_nn,
            problem_range=problem_range,
            count=len(wave),
            table=rows,
        )
        (OUT_DIR / f"{wave_nn}-wave-{first_idx}-{last_idx}.md").write_text(body)
    print(f"Wrote {len(waves)} wave tickets to {OUT_DIR}")
    for idx, wave in enumerate(waves, start=1):
        first = problem_index(wave[0])
        last = problem_index(wave[-1])
        teaching = sum(1 for s in wave if mode_for(s) == "teaching")
        medium = len(wave) - teaching
        print(f"  Wave {idx:02d}: {first}–{last} ({len(wave)} problems, "
              f"{teaching} teaching, {medium} medium)")


if __name__ == "__main__":
    main()