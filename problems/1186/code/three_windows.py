"""Exact dual and primal certificates for three_windows.md."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd
from pathlib import Path

from conditioned import LABEL, check, label

SIZES = {178: (56, 4, 4, 4, 4), 185: (49, 8, 7, 7, 8, 1)}
DUAL = {
    178: (672, -61, 0, 0, 1, 0, 0, 0, 0, -102, 0, 0, -51),
    185: (3417771756, -320251590, -3887415, -176740638, -162474984,
          5945341, -368424, 193392, -1473696, 0, 3134313, -271566283,
          1297611, -52259360, 27877405, -50761070, 67053168),
}
POLY = {178: (42, -427, 79), 185: (854442939, -8561543340, -1190572582)}
LOW = {178: 100218880799, 185: 98452215617}
SUPPORT = Path(__file__).with_name("three-windows.txt")


def geometry(m):
    n, step, starts = ((207, 1, (1, 12, 23)) if m == 185 else (378, 2, (2, 12, 24)))
    # No test at exponent >= 1 can be primary in this interval.
    check(n < 1+11*177)
    def host(a, length):
        check(a+step*(length-1) <= n)
        return {(a+i*step, j*step) for j in range(1, 45) if j % 11
                for i in range(length-4*j) if label(a+i*step, j*step) == LABEL}
    blocks = [host(a, m) for a in starts]
    region = [7, 1, 3, 6, 4, 2]
    u = set.union(*blocks)
    counts = [sum(sum(1 << i for i in range(3) if v in blocks[i]) == mask
                  for v in u) for mask in region]
    check(tuple(counts) == SIZES[m]+((0,) if m == 178 else ()))
    if m == 185:
        # Extend the interval for the separate five-window inequality.
        n = 229
        five = [host(1+11*i, 185) for i in range(5)]
        cores = [set.intersection(*five[i:i+3]) for i in range(3)]
        check(all(len(x & y) == 42 for x, y in zip(cores, cores[1:])))
        n = 207
        for length in range(178, 186):
            for a in range(1, n-length+2):
                block = host(a, length)
                check(block <= u and any(s <= block for s in blocks))


def features(s):
    flip = (0, 4, 3, 2, 1, 5)[:len(s)]
    singles = [(i, j) for i, j in enumerate(flip) if i <= j]
    pairs = [(i, j, flip[i], flip[j])
             for i, j in combinations_with_replacement(range(len(s)), 2)
             if (i, j) <= tuple(sorted((flip[i], flip[j]))) and not i == j == 5]
    def vector(v):
        return ([1] + [v[i]+v[j] for i, j in singles]
                + [v[i]*(v[j]-(i == j))+v[k]*(v[l]-(k == l)) for i, j, k, l in pairs])
    return vector, [0]+[1]*len(singles)+[2]*len(pairs)


def feasible(s, half=False):
    for a, b, c, d, e in product(*(range(1+i) for i in s[1:5]),
                                range(2 if len(s) == 6 else 1)):
        if half and (a, b) > (d, c):
            continue
        for k in range(max(0, 6-min(a+b, b+c+e, c+d)), s[0]+1):
            yield (k, a, b, c, d, e)[:len(s)]


def solve(matrix, targets):
    """Solve an overdetermined system with independent columns and two RHS."""
    rows = [list(map(F, list(row)+list(rhs))) for row, rhs in zip(matrix, targets)]
    w = len(matrix[0])
    for i in range(w):
        j = next(j for j in range(i, len(rows)) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for j in range(len(rows)):
            if j != i and rows[j][i]:
                rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i])]
    weights = [row[-2:] for row in rows[:w]]
    for row, rhs in zip(matrix, targets):
        check(all(sum(x*w[k] for x, w in zip(row, weights)) == rhs[k] for k in (0, 1)))
    return weights


def verify(m):
    s = SIZES[m]
    vector, degrees = features(s)
    dual = DUAL[m]
    check(len(dual) == len(degrees))
    total = tight = 0
    for v in feasible(s):
        value = sum(a*b for a, b in zip(vector(v), dual))
        check(value <= 0)
        if m == 185:
            k, _, b, c, _, _ = v
            if k < 49:
                check(-value >= 247000*(k-2)*(k-6))
                if k >= 42:
                    check(-value >= 499408644)
            elif b == c == 7:
                check(-value >= 4505212684)
        total += 1
        tight += value == 0
    check(total == (501327 if m == 185 else 33512))
    poly = tuple(sum(x*y for x, y, d in zip(vector(s), dual, degrees) if d == j)
                 for j in range(3))
    check(tuple(x//gcd(*poly) for x in poly) == POLY[m])
    a, b, c = POLY[m]
    if m == 185:
        lower = F(98454622947, 10**12)
        check(247000*47*43 <= 499408644)
        check(12*(a+b*lower+c*lower**2)+247000*(2352*lower**2-343*lower+12) > 0)
        check(b < 0 and 12*c+247000*2352 < 0)
    lo, hi = (F(LOW[m]+i, 10**12) for i in range(2))
    check(a+b*lo+c*lo**2 > 0 > a+b*hi+c*hi**2 and b+max(0, 2*c*hi) < 0)
    pts = [tuple(map(int, row.split())) for row in SUPPORT.read_text().splitlines()
           if len(row.split()) == len(s)]
    check(len(pts) == len(dual)-1)
    for pt in pts:
        check(all(0 <= i <= bound for i, bound in zip(pt, s)))
        k, u, v, w, z, e = (*pt, 0) if m == 178 else pt
        check(k+min(u+v, v+w+e, w+z) >= 6)
    mat = list(zip(*(vector(pt) for pt in pts)))
    basis = [(1, 0), (0, 1), (F(-a, c), F(-b, c))]
    rhs = [tuple(t*f for f in basis[d]) for t, d in zip(vector(s), degrees)]
    weights = solve(mat, rhs)
    check(all(min(u+v*lo, u+v*hi) > 0 for u, v in weights))
    print(m, "counts", total, "tight", tight, "polynomial", POLY[m],
          "support", len(pts), "lower endpoint", float(lo))


if __name__ == "__main__":
    for length in SIZES:
        geometry(length)
        verify(length)
