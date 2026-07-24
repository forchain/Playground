#!/usr/bin/env python3
"""Generate per-problem ticket files for the detailed-algorithm-analysis spec.

Each ticket is one vertical slice: a complete upgrade of one
programming-projects/<NN>-<slug>/ directory. The pilot at
85-find-minimum-pages is the template reference.
"""

from pathlib import Path

OUT_DIR = Path(__file__).parent / "issues"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 85 problems in canonical order. Skip the pilot (85) and the 3 validation runs
# already dispatched (01, 33, 82). The remaining 81 problems each get one ticket.
DONE = {"85-find-minimum-pages", "01-largest-word-length",
        "33-longest-common-subsequence", "82-reversing-a-linked-list"}

ALL = [
    "01-largest-word-length",
    "02-sum-of-digits",
    "03-sum-of-unique-chars",
    "04-remove-all-vowels",
    "05-rotate-array-steps",
    "06-second-largest-element",
    "07-find-missing-number",
    "08-kth-largest-element",
    "09-max-xor-subarray",
    "10-max-product-subarray",
    "11-count-distinct-substrings",
    "12-find-majority-element",
    "13-rearrange-alternately",
    "14-string-rotation-check",
    "15-max-sum-substring",
    "16-string-compression",
    "17-sort-by-frequency",
    "18-longest-unique-substring",
    "19-longest-prefix-match",
    "20-smallest-unique-substring",
    "21-longest-zigzag-path",
    "22-count-palindromic-substrings",
    "23-max-sum-increasing-subsequence",
    "24-max-sum-non-adjacent",
    "25-minimum-jumps-to-end",
    "26-max-sum-partition",
    "27-minimum-swaps-to-sort-array",
    "28-find-longest-repeating-substring",
    "29-longest-bitonic-subsequence",
    "30-max-sum-path-in-grid",
    "31-longest-palindromic-subsequence",
    "32-merge-overlapping-intervals",
    "33-longest-common-subsequence",
    "34-maximal-rectangle-area",
    "35-maximize-array-sum",
    "36-maximal-square-area",
    "37-minimum-cost-to-equalize",
    "38-max-sum-circular-subarray",
    "39-longest-prefix-suffix",
    "40-permutation-sequence",
    "41-minimum-replacements-to-sort",
    "42-closest-palindrome",
    "43-longest-substring-without-repeating-characters",
    "44-toffees-in-a-packet",
    "45-balanced-word",
    "46-smallest-subarray",
    "47-money-bill-count",
    "48-subarray-s-sum-equal-to-value",
    "49-longest-continuous-increasing-subarray",
    "50-longest-set-of-consecutive-people-wearing-white-shirts",
    "51-sum-of-weights-of-the-mangoes",
    "52-smallest-subarray-with-sum-greater-than-x",
    "53-expensive-words",
    "54-number-string",
    "55-message-encoding",
    "56-eat-the-number",
    "57-rearrange-sentence",
    "58-column-with-maximum-sum",
    "59-encoding",
    "60-valid-coupon",
    "61-compress-string",
    "62-evaluate-group-of-parentheses",
    "63-unique-triplets-whose-sum-equals-n",
    "64-compare-and-merge-strings",
    "65-packing-bags",
    "66-subarray-sum-modulo",
    "67-cut-and-add",
    "68-partition-array",
    "69-prison-break",
    "70-perfect-numbers",
    "71-remove-white-spaces",
    "72-square-numbers",
    "73-roots-of-quadratic-equation",
    "74-find-common-vowels",
    "75-inversion-count",
    "76-smallest-subarray-js",
    "77-pick-the-points",
    "78-unique-vowels",
    "79-countries-and-states",
    "80-countries-and-capitals",
    "81-salary-days-off",
    "82-reversing-a-linked-list",
    "83-delete-node-from-singly-linked-list",
    "84-detect-cycle-in-a-linked-list",
    "85-find-minimum-pages",
]


def title_for(slug: str) -> str:
    """Title-case the slug. Naive but adequate for our problem names."""
    return slug.split("-", 1)[1].replace("-", " ").title()


def problem_index(slug: str) -> str:
    """Return the numeric prefix as a string (e.g. '02')."""
    return slug.split("-", 1)[0]


def siblings_for(slug: str) -> str:
    """Find prev/next sibling slugs in canonical order."""
    i = ALL.index(slug)
    prev_slug = ALL[i - 1] if i > 0 else None
    next_slug = ALL[i + 1] if i < len(ALL) - 1 else None
    parts = []
    if prev_slug is not None:
        parts.append(
            f"← [上一题: {problem_index(prev_slug)}. {title_for(prev_slug)}]"
            f"(../{prev_slug}/README.md)"
        )
    if next_slug is not None:
        parts.append(
            f"[下一题: {problem_index(next_slug)}. {title_for(next_slug)}]"
            f"(../{next_slug}/README.md) →"
        )
    if not parts:
        return "(no siblings)"
    return " | ".join(parts)


TEMPLATE = """# {ticket_nn} — Upgrade problem {problem_index}. {title}

**What to build:** Upgrade the problem directory
`programming-projects/{slug}/` so that the README.md delivers a structured
algorithm analysis in Chinese and the solution.py carries medium-density
English comments. The algorithm body and the test_solution.py file remain
byte-identical to their current form. The pilot at
`programming-projects/85-find-minimum-pages/` is the template reference.

**Blocked by:** None — can start immediately. (Multiple tickets in this batch
can run in parallel without ordering constraints; they each operate on a
disjoint problem directory.)

**Status:** ready-for-agent

- [ ] `cd programming-projects/{slug}/ && python3 -m unittest -v` exits 0
- [ ] `git diff --stat programming-projects/{slug}/` shows exactly two files modified: `README.md` and `solution.py`
- [ ] New `README.md` contains all nine required section headers in this order: `## 题目`, `## 直观理解`, `## 关键观察`, `## 算法步骤`, `## 举例走一遍`, `## 复杂度推导`, `## 替代方案与权衡`, `## 代码与测试`
- [ ] New `README.md` does NOT contain `## 正确性论证` or `## 边界用例` (these were piloted and rejected)
- [ ] New `README.md` ends with a horizontal nav paragraph on its own line, preceded by `---`. For middle problems the format is: {nav_preview}
- [ ] `solution.py` algorithm body is byte-identical to the pre-upgrade version; only comments and docstrings were added
- [ ] All comments and docstrings in `solution.py` are in English
"""


def main() -> None:
    n = 0
    for slug in ALL:
        if slug in DONE:
            continue
        n += 1
        problem_idx = problem_index(slug)
        title = title_for(slug)
        nav_preview = siblings_for(slug)
        # Ticket number is sequential, not the problem index.
        ticket_nn = f"{n:02d}"
        body = TEMPLATE.format(
            ticket_nn=ticket_nn,
            problem_index=problem_idx,
            title=title,
            slug=slug,
            nav_preview=nav_preview,
        )
        (OUT_DIR / f"{ticket_nn}-{slug}.md").write_text(body)
    print(f"Wrote {n} ticket files to {OUT_DIR}")


if __name__ == "__main__":
    main()