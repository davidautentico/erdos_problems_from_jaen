"""Exact small checks of conditional repetition and factorial coefficients.

Python 3.10+ without -O. This uses all masks at each size instead of sampling.
"""
from collections import Counter
from itertools import combinations
from math import comb

from hidden_pairs import bits
from pair_partitions import markings


def check(n, k):
    full = (1 << n)-1
    aps = [(sum(1 << (i+j*d) for j in range(k)), d)
           for i in range(n) for d in range(1, n)
           if i+(k-1)*d < n]
    vs = [[(e, d) for e, d in aps if not e & ~x] for x in range(full+1)]
    free = {x for x in range(full+1) if not vs[x]}
    available = {x: sum(i for i in bits(full) if x | i in free) for x in free}
    W, moments, empty, upper = Counter(), Counter(), Counter(), Counter()
    seen = significant = 0

    for violations in vs:
        if violations:
            for matching in markings(violations):
                for d in frozenset.intersection(*(ds for _, ds in matching)):
                    W[d, len(matching)] += 1

    for x in free:
        # Which two-bit changes have exactly three permissible fillings?
        pairs = {}
        for i, j in combinations(bits(full), 2):
            b = i | j
            rest = x & ~b
            if rest | i in free and rest | j in free and x | b not in free:
                pairs[b] = {d for e, d in vs[x | b]}
        e = Counter(d for labels in pairs.values() for d in labels)
        M = Counter(d for b, d in aps if not b & ~available[x])
        for d, m in M.items():
            for j in range(1, min(m, n//2)+1):
                upper[d, j] += comb(m, j)
        good = 0
        for mask in range(full+1):
            # Directly find constraints surviving in the conditional completion problem.
            y = x & ~mask
            possible = y | (available[y] & mask)
            labels = [(b & mask, d) for b, d in aps if not b & ~possible]
            isolated = {(b, d) for b, d in labels if b.bit_count() == 2 and
                        all(not b & c or b == c for c, _ in labels)}
            J, zeros = Counter(), Counter()
            for b, d in isolated:
                assert d in pairs[b]
                J[d] += 1
                if not x & b:
                    assert y | b not in free
                    assert any(c & ~x == b and not c & ~available[x]
                               for c, step in aps if step == d)
                    zeros[d] += 1
            size = mask.bit_count()
            seen += 1
            if max(J.values(), default=0) < 2:
                good += 2**(n-size)
            for d, count in J.items():
                for j in range(1, count+1):
                    moments[d, j, size] += comb(count, j)
                    empty[d, j, size] += comb(zeros[d], j)

        # Product lower bound for l=2 and p=1/3, using all pair choices
        # as a numeric upper bound on the number of disjoint matchings.
        single = sum(v for v in e.values() if v > 9)
        double = sum(comb(v, 2) for v in e.values() if v <= 9)
        assert good * 9**single * 81**double >= 3**n * 8**single * 80**double
        significant += good < 3**n

    for (d, j), count in W.items():
        assert moments[d, j, 2*j] == 3**j * count
    for (d, j, size), count in moments.items():
        assert 2*j <= size
        assert count <= 3**j * W[d, j] * comb(n-2*j, size-2*j)
        assert count == 3**j * empty[d, j, size]
        assert empty[d, j, size] <= upper[d, j] * comb(n-2*j, size-2*j)
    return len(free), seen, significant, len(W), len(moments)


if __name__ == "__main__":
    print("k n F sample_mask_pairs rows_admitting_repetition coefficients moments_by_size")
    for k in (3, 4, 5):
        for n in range(k, 11):
            print(k, n, *check(n, k), flush=True)
