"""Exact size-class and signed-kernel checks at 331. Run with Python 3.10+."""

from itertools import combinations, product
from math import comb
from pathlib import Path

P = 331
J = tuple(range(2, 18))
W = {j: pow(j, -1, P) for j in J}
B = (2, 9, 14)
ALTS = [(38, 116, 77, 105), (38, 144, 77, 104)]


def ordinary(indices):
    g = [1] + [0] * (P - 1)
    for i, t in zip(indices, (1, 1, -1, -1)):
        g[i] = g[-i] = t
    return g


def seed(line, q, indices):
    """Return a common denominator and q cyclic coefficient vectors."""
    den, *a = map(int, line.split())
    assert den == 10**6
    if q == 2:
        assert len(a) == 165
        f = [0] + a + a[::-1]
        g = ordinary(indices)
        return 2*den, [[den*x + sign*y for x, y in zip(g, f)] for sign in (1, -1)]
    assert len(a) == 165*q
    g = [[0] * P for _ in range(q)]
    g[0][0] = den
    for j in range(q):
        for x in range(1, 166):
            t = a[165*j+x-1]
            g[j][x] += t
            g[-j][-x] += t
            g[j][0] -= t
            g[-j][0] -= t
    return den, g


def short(A, q, order=3):
    R = W.keys() - set(A)
    V = sum(W[j] for j in R)
    out = [[0]*P for _ in range(q)]
    for k in range(order+1):
        for T in combinations(R, k):
            x = sum(W[j] for j in T)
            out[k % q][x % P] += 1
            out[(len(R)-k) % q][(V-x) % P] += 1
    return out


def check_table(line, q, indices=None):
    den, g = seed(line, q, indices)
    assert all(row[x] == g[-j][-x] for j, row in enumerate(g) for x in range(P))
    totals = [sum(comb(13, k) for k in range(j, 14, q)) for j in range(q)]
    holes = {}
    seen = set()
    tight = noninteger = 0

    def visit(i, A, f):
        nonlocal tight, noninteger
        if i < len(J):
            h = W[J[i]]
            child = [[x+y for x, y in zip(row, f[j-1][-h:] + f[j-1][:-h])]
                     for j, row in enumerate(f)]
            visit(i+1, A, child)
            if len(A) < 3 and len(J)-i >= 3-len(A):
                visit(i+1, A+(J[i],), f)
            return
        if len(A) != 3:
            return
        seen.add(A)
        low = short(A, q)
        V = sum(W[j] for j in J if j not in A) % P
        for j, row in enumerate(f):
            assert sum(row) == totals[j]*den
            other = f[(13-j) % q]
            assert all(x == other[V-s] for s, x in enumerate(row))
            for x, y in zip(row, low[j]):
                assert x >= den*y
                tight += x == den*y
                noninteger += x % den != 0
        H = {x for x in range(P) if all(not row[x] for row in f)}
        if H:
            holes[A] = H

    visit(0, (), g)
    assert seen == set(combinations(J, 3))
    expected = {41, 241}
    if indices == ALTS[1]:
        expected.update((103, 179))
    assert holes == {B: expected}
    assert noninteger > 0
    assert tight == ((4 if indices == ALTS[0] else 18) if q == 2 else 2*q)
    print("q, alternative, tight, nonintegral", q, indices, tight, noninteger)


def small_signed(indices):
    """All symmetric lifts congruent to the given kernel mod 2, norm <= 13."""
    for signs in product((-1, 1), repeat=4):
        for center in (-5, -3, -1, 1, 3, 5):
            a = dict(zip(indices, signs))
            a[0] = center
            yield a
            if abs(center) != 1:
                continue
            for i in range(1, 166):
                for sign in (-1, 1):
                    if i not in a:
                        yield {**a, i: 2*sign}
                    elif sign == a[i]:
                        yield {**a, i: 3*sign}


def check_signed(indices):
    even, odd = [1] + [0]*(P-1), [0]*P
    for j in W.keys() - set(B):
        h = W[j]
        even, odd = ([x+odd[i-h] for i, x in enumerate(even)],
                     [x+even[i-h] for i, x in enumerate(odd)])
    D = [x-y for x, y in zip(even, odd)]
    K = [x+y for x, y in zip(even, odd)]
    g = ordinary(indices)
    e, o = short(B, 2)
    slack = [sum(a*K[x-s] for s, a in enumerate(g) if a)-e[x]-o[x] for x in range(P)]
    order = sorted(range(P), key=slack.__getitem__)
    assert slack[241] == 0 and min(slack) == 0
    tried = passed = 0
    for u in small_signed(indices):
        tried += 1
        assert abs(u[0]) + 2*sum(abs(a) for i, a in u.items() if i) <= 13
        for x in order:
            value = u[0]*D[x] + sum(t*(D[x-i]+D[(x+i) % P]) for i, t in u.items() if i)
            if abs(value-e[x]+o[x]) > slack[x]:
                break
        else:
            passed += 1
    print("signed kernels tested, passed at B", indices, tried, passed)
    assert tried == 10528 and not passed


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the certificate checks are enabled.")
    lines = Path(__file__).with_suffix(".txt").read_text().splitlines()
    assert len(lines) == 6 and -sum(W[j] for j in B) % P == 241
    for i, indices in enumerate(ALTS):
        check_signed(indices)
        check_table(lines[i], 2, indices)
    for q in range(3, 7):
        check_table(lines[q-1], q)
