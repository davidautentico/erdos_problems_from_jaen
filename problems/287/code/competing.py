"""Cross-list gcds and local inclusion requests for Erdős #287. Python 3.10+."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import comb, gcd, lcm, prod

from forbidden import arithmetic
from propagation import read_case
from rows import Row


def cleared_lists(J, pins, a, b):
    D = lcm(*J)
    values = {sum(D // j for j in pins)}
    for j in J - pins - {a, b}:
        values |= {v + D // j for v in values}
    x, y = D // a, D // b
    return tuple({v + t for v in values} for t in (x, y, x + y))


def divisor_products(lists, primes):
    Q = prod(primes)

    def hits(values):
        residue = 1
        for v in values:
            residue = residue * v % Q
        return gcd(Q, residue)

    A, B, C = lists
    x, y, z = map(hits, lists)
    both = gcd(x, y)
    conflict = both // gcd(both, z)
    shared = gcd(conflict, hits(A & B))
    return x, y, z, both, conflict, conflict // shared


def test(row, pins, a, b):
    w = row.weights
    bits = row.residues(w.keys() - pins - {a, b})
    target = -sum(w[t] for t in pins)

    def possible(cost):
        return bool(bits >> ((target - cost) % row.modulus) & 1)

    A, B, C = map(possible, (w[a], w[b], w[a] + w[b]))
    return A, B, C, A and B, A and B and not C


def separated(q, J, pins, a, b):
    """Match exact sums by residues on two halves of the free cofactors."""
    D = lcm(*J)
    free = sorted(J - pins - {a, b})
    n = len(free) // 2

    def values(seq):
        sums = {0}
        for j in seq:
            sums |= {s + D // j for s in sums}
        return sums

    base = sum(D // j for j in pins)
    left = values(free[:n])
    right = defaultdict(list)
    for t in values(free[n:]):
        right[t % q].append(t)

    def hits(j):
        return {s + t for v in left for s in [base + v + D // j] for t in right[-s % q]}

    A, B = hits(a), hits(b)
    assert A and B
    return A.isdisjoint(B)


def majorant():
    """Exact Bernstein certificate at d = 1/64, separate from the path counts."""
    # T_j(cos x) = cos(jx), coefficients in ascending order.
    terms = [[1], [0, 1]]
    for _ in range(2, 7):
        nxt = [0] + [2 * c for c in terms[-1]]
        for k, c in enumerate(terms[-2]):
            nxt[k] -= c
        terms.append(nxt)
    # 256 (G - f) = 127 + 69 T4 + 60 T6 - 126 T5 - 130 T1.
    poly = [0] * 7
    for degree, factor in [(0, 127), (4, 69), (6, 60), (5, -126), (1, -130)]:
        for k, c in enumerate(terms[degree]):
            poly[k] += factor * c
    assert sum(poly) == 0
    q = [sum(poly[:k+1]) for k in range(6)]  # divide by (1 - y)
    assert q == [136, -624, -96, 2424, 96, -1920]

    def coefficient(i, k):
        # 10 * 16^5 times Bernstein coefficient k on [i/16, (i+1)/16].
        return sum(q[j] * comb(j, r) * i**(j-r) * 16**(5-j)
                   * comb(k, r) * (10 // comb(5, r))
                   for r in range(k+1) for j in range(r, 6))

    low = min(coefficient(i, k) for i in range(-16, 16) for k in range(6))
    assert low == 990208
    print("minimum scaled Bernstein coefficient", low)


def main():
    majorant()
    m, M, path, fixed = read_case()
    owner = arithmetic(m, M)

    def interval(q):
        return (m + q - 1) // q, M // q

    @cache
    def row(q):
        lo, hi = interval(q)
        return Row(q, {j: pow(j, -1, q) for j in range(lo, hi + 1)})

    @cache
    def requests(q):
        forced, live = set(), set()
        for j in row(q).weights:
            for y in (j*q - 1, j*q + 1):
                if y in owner:
                    r = owner[y]
                    assert q != r
                    if row(r).allows({y // r}):
                        live.add(j)
                    else:
                        forced.add(j)
        return forced, live

    counts = Counter()

    def add(category, flags):
        for i, bit in enumerate((True, *flags)):
            counts[category, i] += int(bit)

    by_interval = {}
    for q in set(owner.values()):
        by_interval.setdefault(interval(q), []).append(q)
    pool = set()
    for x, y in path:
        p = owner[x]
        assert owner[y] == p and x != y
        a, b = x // p, y // p
        J = set(row(p).weights)
        pins = {z // p for z, _ in fixed if z % p == 0}
        assert pins <= J - {a, b}
        primes = by_interval[interval(p)]
        pool.update(primes)
        lists = cleared_lists(J, pins, a, b)
        products = divisor_products(lists, primes)
        for q in primes:
            assert max(J) < q
            flags = tuple(xq % q == 0 for xq in products)
            assert test(row(q), pins, a, b) == flags[:5]
            add("templates", flags)
            forced, live = requests(q)
            if pins <= forced:
                add("supported pins", flags)
                if {a, b} <= live:
                    add("also live", flags)
            if q == p:
                assert flags[-1] and pins <= forced and {a, b} <= live
                add("original", flags)

    seen = defaultdict(set)
    for q in sorted(pool):
        r = row(q)
        forced, live = requests(q)
        for label, pins, eligible in (
            ("no pins", set(), r.weights.keys()),
            ("all forced", forced, r.weights.keys() - forced),
            ("live unforced", forced, live - forced),
        ):
            for a, b in combinations(sorted(eligible), 2):
                flags = test(r, pins, a, b)
                distinct = flags[-1] and separated(q, set(r.weights), pins, a, b)
                add(label, (*flags, distinct))
                if distinct:
                    seen[label].add(q)

    print(m, M, "distinct primes", len(pool), "intervals", len(set(map(interval, pool))))
    expected = {
        "templates": (1110, 851, 847, 811, 684, 153, 147),
        "supported pins": (384, 288, 298, 263, 234, 85, 83),
        "also live": (146, 118, 120, 74, 106, 63, 61),
        "original": (55, 55, 55, 0, 55, 55, 55),
        "no pins": (69183, 67442, 67643, 67752, 66370, 847, 825),
        "all forced": (16205, 4302, 4120, 4090, 2674, 593, 583),
        "live unforced": (7908, 2171, 2155, 2083, 1338, 319, 313),
    }
    assert len(pool) == 357 and len(set(map(interval, pool))) == 22
    print("trials, A, B, C, both, conflicts, separated")
    for label, totals in expected.items():
        result = tuple(counts[label, i] for i in range(7))
        print(label, result)
        assert result == totals
    rows = {label: len(values) for label, values in seen.items()}
    print("rows with separated conflicts", rows)
    assert rows == {"no pins": 92, "all forced": 54, "live unforced": 47}


if __name__ == "__main__":
    main()
