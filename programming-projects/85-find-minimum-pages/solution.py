def solution(n, m, arr):
    # Defensive copy limited to the first n entries so that any extra
    # trailing items in `arr` cannot influence the answer.
    pages = arr[:n]

    # Each student must receive at least one book, so we cannot allocate
    # when there are more students than books. A non-positive m is also
    # undefined behaviour per the problem statement.
    if m > n or m <= 0:
        return -1

    def students_needed(limit):
        # Greedy feasibility check for a candidate upper bound `limit`.
        # Returns the minimum number of students required so that no
        # student is assigned more than `limit` pages; books must stay
        # in their original order and form contiguous segments.
        #
        # Why greedy is optimal: keep filling the current student until
        # the next book would overflow; only then start a new student.
        # Any other partition that uses fewer students would have to
        # leave the current student with a strict prefix of what the
        # greedy assigns, pushing at least one book onto a later
        # student and never reducing the total count.
        students, current = 1, 0
        for book in pages:
            if current + book > limit:
                # Opening a new student; the overflowing book is the
                # first item in the new segment by construction.
                students += 1
                current = book
            else:
                current += book
        return students

    # Search space for the answer: at minimum one student must carry
    # the heaviest single book (max(arr)), and at most one student
    # carries everything (sum(arr)). The true optimum lies in this
    # inclusive interval.
    low, high = max(pages), sum(pages)

    # Classic binary search on a monotone predicate: the predicate
    # "f(X) <= m" is monotone non-decreasing in X, so the smallest
    # X for which it holds is what we want.
    while low < high:
        middle = (low + high) // 2

        # If `middle` is already feasible, the true optimum cannot be
        # larger than `middle`, so shrink the upper bound. Otherwise,
        # `middle` (and everything below it) is provably infeasible,
        # so jump `low` strictly above it.
        if students_needed(middle) <= m:
            high = middle
        else:
            low = middle + 1

    # Invariant at loop exit: low == high, and this value is the
    # smallest X such that students_needed(X) <= m.
    return low