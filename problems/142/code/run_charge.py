"""Finite tests for run-charge.md, Python 3.9+. No external packages."""
from collections import Counter, defaultdict
from math import log2
from pathlib import Path
from tree import edges


def size(x):
    return bin(x).count("1")


def entropy(p):
    return 0. if p == 0 or p == 1 else -p*log2(p)-(1-p)*log2(1-p)


def coefficient(k, z, t, f):
    rho = t/(1+t)
    total = 0.
    for u in range(1, k):
        x = z*t*((1+1/t)**u-1)
        total += (1+x/rho)*f(x/(1+x/rho))
    return total


def systems(n, k):
    free, single = [], []
    aps = edges(n, k)
    for x in range(1 << n):
        found = [e for e in aps if e & x == e]
        if not found:
            free.append(x)
        elif len(found) == 1:
            edge = found[0]
            step = (edge.bit_length()-(edge & -edge).bit_length())//(k-1)
            single.append((x, edge, step))
    return free, single


def check(n, k, free, single, a, b):
    # All masses use a single denominator b^n, for activity t=a/b.
    mass = [a**j * b**(n-j) for j in range(n+1)]
    z = sum(mass[size(x)] for x in free)
    g = Counter()
    for x, _, d in single:
        g[d] += mass[size(x)]
    q_totals = Counter()
    w = 0.
    for i in range(n):
        bit = 1 << i
        prefix = bit-1
        counts = defaultdict(lambda: [0, 0])
        for x in free:
            counts[x & prefix][bool(x & bit)] += mass[size(x)]
        events = defaultdict(Counter)
        for y, edge, d in single:
            if edge & bit:
                u = size(edge >> (i+1))
                if u:
                    x = y ^ bit
                    key = x & prefix
                    events[key][d, u] += mass[size(x)]
                    q_totals[d, u] += mass[size(x)]
                    run = 0
                    while i >= (run+1)*d and (key >> (i-(run+1)*d)) & 1:
                        run += 1
                    assert run == k-1-u
        assert events.keys() <= counts.keys()
        for key, (absent, present) in counts.items():
            items = events[key]
            assert a*sum(items.values()) <= a*absent-b*present
            assert len(items) == len({d for d, u in items})
            for (d, u), q in items.items():
                # x_u = ((a+b)^u - a^u)/(b a^(u-1)).
                assert q*((a+b)**u-a**u) <= present*b*a**(u-1)
            if a == b:
                w += (absent-present)*log2((absent+present)/absent)
    for d in g:
        for u in range(1, k):
            assert q_totals[d, u]*a == g[d]*b

    t = a/b
    rho = t/(1+t)
    mean = sum(size(x)*mass[size(x)] for x in free)/z
    f = lambda p: entropy(p) - p*entropy(rho)/rho
    budget = log2(z)-n*log2(b)-mean*log2(1+t)/rho
    sharp = coefficient(k, 1, t, f)
    lhs = sharp*max(g.values())/(t*z)
    assert lhs <= budget+1e-10
    if n == k:
        assert abs(budget-lhs) < 1e-10
    if a == b:
        assert abs(sharp-((2**k-1)*log2(2**k-1)-2*k*(2**(k-1)-1))) < 1e-10
        for fun, bound in [(f, budget), (lambda p: -(1-2*p)*log2(1-p), w/z)]:
            ordered = sorted(g.values(), reverse=True)
            for s in range(1, len(ordered)+1):
                assert coefficient(k, 1/s, 1, fun)*sum(ordered[:s]) <= bound*z+1e-8
            weighted = sum(coefficient(k, v/sum(ordered), 1, fun)*v for v in ordered)
            assert weighted <= bound*z+1e-8
            if n == k:
                assert abs(weighted-bound*z) < 1e-8
    return len(q_totals)


def exact_table():
    # Verify b_3 max G_d <= F log F - 2 sum |X| exactly by an equivalent
    # logarithmic comparison using certified rational intervals.
    from fractions import Fraction

    def log_interval(x):
        j = x.bit_length()-1
        z = Fraction(x-2**j, x+2**j)
        # Natural log(x / 2^j), with positive geometric remainder.
        lo = 2*sum(z**i/i for i in range(1, 25, 2))
        return j, lo, lo+2*z**25/(25*(1-z*z))

    z = Fraction(1, 3)
    ln2 = 2*sum(z**i/i for i in range(1, 25, 2))
    ln2_hi = ln2+2*z**25/(25*(1-z*z))

    def lower(x):
        j, lo, _ = log_interval(x)
        return j + lo/ln2_hi

    def upper(x):
        j, _, hi = log_interval(x)
        return j + hi/ln2

    folder = Path(__file__).parent
    hist = [list(map(int, row.split())) for row in (folder/'counts3.txt').read_text().splitlines()]
    span = [list(map(int, row.split())) for row in (folder/'triples.txt').read_text().splitlines()]
    print('n peak_G/F B/b3')
    for k, n, *counts in hist[2:]:
        assert k == 3 and n == span[n-1][0] and sum(counts) == span[n-1][1]
        f = sum(counts)
        total_size = sum(j*c for j, c in enumerate(counts))
        gs = [0]*((n-1)//2)
        for width, _, _, *row in span[:n]:
            for i, count in enumerate(row):
                gs[i] += (n+1-width)*count
        assert sum(gs) == span[n-1][2]
        peak = max(gs)
        if n == 3:
            assert (f, total_size, peak) == (7, 9, 1)
        else:
            assert peak*(7*upper(7)-18) <= f*lower(f)-2*total_size
        if n % 10 == 0 or n == 3 or n == hist[-1][1]:
            print(n, round(peak/f, 7), round((log2(f)-2*total_size/f)/(7*log2(7)-18), 7))


if __name__ == '__main__':
    tests = 0
    for k in (3, 4, 5):
        for n in range(k, 15):
            free, single = systems(n, k)
            for a, b in ((1, 2), (1, 1), (3, 2), (2, 1), (3, 1)):
                tests += check(n, k, free, single, a, b)
    print('Step/position identities', tests)
    exact_table()
