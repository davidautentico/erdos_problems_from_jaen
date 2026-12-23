"""Exact checks for arbitrary block pairs and arithmetic windows."""
from fractions import Fraction as F
from pathlib import Path
import sys

from conditioned import check, label, LABEL, P
from threshold import column

FILE = Path(__file__).with_name("couplings.txt")
# a p^2 + b p + c, lower endpoint in billionths, cost cutoff in billionths.
ROOTS = {56: (23, 427, -42, 97844979, 115613),
         60: (133, -195, 18, 98991302, 116968),
         59: (1036, -1888, 177, 99143717, 117148)}
ASYM = {
    57: "2,4,3 2,4,7 4,2,2 5,1,0 6,0,1 6,0,2 6,1,0 6,2,3 44,2,0 44,7,2",
    60: "4,2,1 5,1,0 5,1,2 6,0,0 6,0,1 6,0,2 6,1,0 41,2,4 54,1,1 60,4,1",
}


def root(h):
    return 56 if h <= 56 else (59 if h == 59 else 60)


def interval(key):
    a, b, c, low, cutoff = ROOTS[key]
    lo, hi = F(low, 10**9), F(low+1, 10**9)
    check((a*lo*lo+b*lo+c)*(a*hi*hi+b*hi+c) < 0 and P < lo < hi < F(1, 10))
    bound = hi*F(89891996707529, 798809066890689855)/P
    check(bound < F(cutoff, 10**9))
    return lo, hi


def equations(h, asymmetric):
    t = 64-h
    if asymmetric:
        def col(x, y, z):
            return 1, x, y, z, x*(x-1), y*(y-1), z*(z-1), x*y, x*z, y*z
        return col, (h, t, t), (h*(h-1), t*(t-1), t*(t-1), h*t, h*t, t*t)
    return column, (h, 2*t), (h*(h-1), 2*t*(t-1), 2*h*t, t*t)


def solve(h, support, asymmetric=False):
    key = 56 if asymmetric else root(h)
    lo, hi = interval(key)
    a, b, c, _, _ = ROOTS[key]
    for x, y, z in support:
        check(0 <= x <= h and 0 <= y <= 64-h and 0 <= z <= 64-h)
        check(x+y >= 6 and (x+z >= 5 if asymmetric else y <= z))
    col, first, second = equations(h, asymmetric)
    rhs = [(1, 0)] + [(0, m) for m in first]
    rhs += [(F(-c*m, a), F(-b*m, a)) for m in second]
    n = len(rhs)
    check(1 <= len(support) <= n)
    matrix = list(zip(*(col(*pt) for pt in support)))
    rows = [list(map(F, row+target)) for row, target in zip(matrix, rhs)]
    for i in range(len(support)):
        k = next(k for k in range(i, n) if rows[k][i])
        rows[k], rows[i] = rows[i], rows[k]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for k in range(n):
            if k != i:
                rows[k] = [x-rows[k][i]*y for x, y in zip(rows[k], rows[i])]
    weights = [row[-2:] for row in rows[:len(support)]]
    for u, v in weights:
        check(min(u+v*lo, u+v*hi) >= 0)
    for row, target in zip(matrix, rhs):
        check(tuple(sum(w[k]*x for w, x in zip(weights, row))
                    for k in (0, 1)) == target)


def fit():
    # Optional floating-point support discovery. Solutions need not be unique.
    from math import sqrt
    import numpy as np
    from scipy.optimize import linprog
    for h in range(1, 64):
        t = 64-h
        a, b, c, _, _ = ROOTS[root(h)]
        p = -2*c/(b+sqrt(b*b-4*a*c)) if b > 0 else 2*c/(-b+sqrt(b*b-4*a*c))
        pts = [(x, y, z) for x in range(h+1) for y in range(max(6-x, 0), t+1)
               for z in range(y, t+1)]
        M = np.array([column(*pt) for pt in pts], float).T
        rhs = [1, h*p, 2*t*p, h*(h-1)*p*p, 2*t*(t-1)*p*p, 2*h*t*p*p, t*t*p*p]
        r = linprog(np.zeros(len(pts)), A_eq=M, b_eq=rhs, method="highs")
        check(r.success)
        print(h, *[','.join(map(str, pt)) for pt, w in zip(pts, r.x) if w > 1e-8])


def overlaps():
    counts = {}
    for m in range(1, 186):
        for d in range(1, 45):
            if d % 11 and 4*d < m:
                key = label(m-1-4*d, d)
                counts[key] = counts.get(key, 0)+1
        check(all(n <= 56 or n in (57, 60, 64, 68, 72) for n in counts.values()))
        if m <= 93:
            check(max(counts.values(), default=0) <= 56)
    check(len(counts) == 55 and list(counts.values()).count(64) == 1)
    check(all(n in (64, 68, 72) for n in counts.values()))
    # A shift by at least 11 leaves at most the initial 174 terms.
    rare = next(k for k in counts if counts[k] == 64)
    check(sum(label(i, d) == rare for d in range(1, 45) if d % 11
              for i in range(174-4*d)) <= 56)
    def host(a):
        return {(a+2*i, 2*d) for d in range(1, 45) if d % 11
                for i in range(178-4*d) if label(a+2*i, 2*d) == LABEL}
    u, v = host(2), host(12)
    check((len(u), len(v), len(u & v)) == (64, 64, 60))


def triples():
    from collections import Counter
    from itertools import product
    from conditioned import window

    def profile(sets):
        return Counter(sum(1 << i for i, block in enumerate(sets) if v in block)
                       for v in set.union(*sets))

    check(profile([window(a) for a in (1, 12, 23)]) ==
          {1: 8, 2: 1, 4: 8, 3: 7, 6: 7, 7: 49})
    lo, hi = interval(56)
    check(57**2*(3080*lo**2-560*hi+30) >
          51*50*(4032*hi**2-704*lo+36))
    for k, b, c, e in product(range(50), range(8), range(8), range(2)):
        x, y, m = k+b, k+c, k+b+c+e
        if m < 6:
            continue
        u = 51*max(0, 6-x)*(c+e)-(56-x)*(6-x)
        v = 51*max(0, 6-y)*(b+e)-(56-y)*(6-y)
        check(1083*((x-5)*(x-6)+(y-5)*(y-6)) <= 1700*(m-6)**2+1875*(u+v))
    p = F(97879, 10**6)
    check(2568*p*p+37724*p-3717 < 0)
    groups = [{(a+2*i, 2*d) for d in range(1, 45) if d % 11
               for i in range(178-4*d) if label(a+2*i, 2*d) == LABEL}
              for a in (2, 12, 24)]
    check(profile(groups) == {1: 4, 3: 4, 6: 4, 4: 4, 7: 56})
    for k in range(57):
        for a, b, c, d in product(range(5), repeat=4):
            if k+min(a+b, b+c, c+d) < 6:
                continue
            u = 55*a*c-(60-k-b)*(6-k-b)
            v = 55*b*d-(60-k-c)*(6-k-c)
            q = 2*a*d-2*a*b-2*c*d+a*c+b*d
            check(6*(u+v)+25*(q-(b-c)**2) >= 0)
    check(793*F(99433, 10**6)**2-1165*F(99433, 10**6)+108 > 0)


def four_tests():
    tests = [(241, 3), (241, 14), (118, 33), (151, 33)]
    sets = []
    keep = []
    for a, d in tests:
        terms = {a+i*d for i in range(5)}
        check(terms <= set(range(118, 303)))
        s = 11 if d % 11 == 0 else 1
        check(terms <= set(range(8 if s == 11 else 118, 1956, s)))
        keep.append(label(a//s, d//s) == LABEL)
        sets.append(terms)
    check(keep == [True, True, True, False])
    A, B, C, D = sets
    check((A & B) == {241} and (A & C) == {250} and D <= A | B | C)


if __name__ == "__main__":
    if "--fit" in sys.argv:
        fit()
    else:
        check(interval(56)[1] < interval(60)[0] < interval(60)[1] < interval(59)[0])
        for h, row in enumerate(FILE.read_text().splitlines(), 1):
            size, *support = row.split()
            check(int(size) == h)
            solve(h, [tuple(map(int, pt.split(','))) for pt in support])
        check(h == 63)
        for h, row in ASYM.items():
            solve(h, [tuple(map(int, pt.split(','))) for pt in row.split()], True)
        overlaps()
        triples()
        four_tests()
        print("All overlaps, cost cutoffs and four-test example passed")
