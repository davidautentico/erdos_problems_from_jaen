"""Sharp minimum common hit probability for two overlapping count constraints."""
from fractions import Fraction as F
from itertools import product

from conditioned import check


# q is the miss probability. At the threshold 23 q^2 - 473 q + 408 = 0.
def polynomial(q):
    return 23*q*q-473*q+408


def column(a, b, c):
    return (1, a, b+c, a*(a-1), b*(b-1)+c*(c-1), a*(b+c), b*c)


SUPPORT = [(0, 2, 8), (0, 8, 8), (50, 1, 8), (50, 5, 8), (50, 8, 8), (51, 7, 7)]


def solve():
    # Two right sides, one for each of 1 and q after reducing q^2.
    rhs = [(1, 0), (0, 56), (0, 16)]
    rhs += [(F(-408*w, 23), F(473*w, 23)) for w in (56*55, 112, 56*16, 64)]
    rows = [list(map(F, row+target)) for row, target in
            zip(zip(*(column(*pt) for pt in SUPPORT)), rhs)]
    for i in range(6):
        k = next(k for k in range(i, 7) if rows[k][i])
        rows[k], rows[i] = rows[i], rows[k]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for k in range(7):
            if k != i:
                rows[k] = [x-rows[k][i]*y for x, y in zip(rows[k], rows[i])]
    check(not any(rows[6]))
    weights = [tuple(row[-2:]) for row in rows[:6]]
    for i, target in enumerate(rhs):
        check(tuple(sum(w[k]*column(*pt)[i] for w, pt in zip(weights, SUPPORT))
                    for k in (0, 1)) == target)
    return weights


if __name__ == "__main__":
    lo, hi = F(902155020, 10**9), F(902155021, 10**9)
    check(polynomial(lo) > 0 > polynomial(hi))
    for pt, (a, b) in zip(SUPPORT, solve()):
        check(pt[0]+max(pt[1:]) <= 58)
        check(min(a+b*lo, a+b*hi) > 0)
        print(pt, a, b)
    for x, y, z in product(range(57), range(9), range(9)):
        if x+min(y, z) >= 6:
            check((56-x)*(6-x) <= 51*y*z)
    print("Sharp two-window threshold between", 1-hi, "and", 1-lo)
