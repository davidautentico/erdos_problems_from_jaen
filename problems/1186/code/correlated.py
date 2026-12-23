"""Sharp correlated laws, including the small-family color constraints."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

from three_windows import SIZES, check

P = F(3, 32)
LAW = {
    178: [(8, (6, 0, 0, 0, 0)), (12, (5, 1, 0, 1, 0)), (12, (5, 0, 1, 0, 1))],
    185: [(3, (6, 0, 0, 0, 0, 0)), (3, (5, 1, 0, 0, 1, 1)),
          (5, (5, 1, 0, 1, 0, 0)), (5, (5, 0, 1, 0, 1, 0)),
          (16, (4, 1, 1, 1, 1, 0))]
}
FILE = Path(__file__).with_name("local-triples.txt")


def moments(m):
    sizes = SIZES[m]
    law = LAW[m]
    check(sum(w for w, x in law) == 32)
    for w, x in law:
        check(w >= 0 and all(0 <= i <= t for i, t in zip(x, sizes)))
        k, a, b, c, d, e = (*x, 0) if m == 178 else x
        check(k+a+b == k+b+c+e == k+c+d == 6)
        check((w, (k, d, c, b, a, e)[:len(x)]) in law)
    for i, size in enumerate(sizes):
        check(sum(w*x[i] for w, x in law) == 32*P*size)
    y = {}
    for i, j in combinations_with_replacement(range(len(sizes)), 2):
        denom = 32*sizes[i]*(sizes[j]-(i == j))
        num = sum(w*x[i]*(x[j]-(i == j)) for w, x in law)
        y[i, j] = F(num, denom) if denom else F(0)
    check(max(y.values()) == P/(8 if m == 185 else 4))
    return y


def profiles(sizes):
    for tail in product(*(range(1+i) for i in sizes[1:])):
        if sum(tail) <= 11 and (tail[0], tail[1]) <= (tail[3], tail[2]):
            yield (11-sum(tail),)+tail


def entries(u, y):
    return {(i, j): y[i, j]*u[i]*(u[j]-(i == j))/(1+(i == j))
            for i, j in y}


def incidence(x, e):
    i, j = e
    return x[i]*(x[j]-(i == j))//(1+(i == j))


def remaining(u, y, triples):
    # Mass on exact pairs after accounting for the proposed triple atoms.
    pairs = entries(u, y)
    singles = [P*v for v in u]
    for x, w in triples:
        check(len(x) == len(u) and sum(x) == 3 and w > 0)
        check(all(0 <= v <= b for v, b in zip(x, u)))
        for e in pairs:
            pairs[e] -= w*incidence(x, e)
        for i, v in enumerate(x):
            singles[i] -= w*v
    for (i, j), w in pairs.items():
        singles[i] -= w
        singles[j] -= w
    empty = 1-sum(w for x, w in triples)-sum(pairs.values())-sum(singles)
    return min(empty, min(pairs.values()), min(singles)) >= 0


def fit(u, y):
    if remaining(u, y, []):
        return []
    import numpy as np
    from scipy.optimize import linprog
    from three_windows import solve
    pairs = entries(u, y)
    candidates = []
    for t in combinations_with_replacement(range(len(u)), 3):
        x = tuple(t.count(i) for i in range(len(u)))
        if all(v <= b for v, b in zip(x, u)) and all(w or not incidence(x, e)
                                                       for e, w in pairs.items()):
            candidates.append(x)
    rows = [[incidence(x, e) for x in candidates] for e in pairs]
    rhs = list(pairs.values())
    for i in range(len(u)):
        rows.append([-x[i] for x in candidates])
        rhs.append(P*u[i]-sum(e.count(i)*w for e, w in pairs.items()))
    rows.append([1]*len(candidates))
    rhs.append(1-11*P+sum(pairs.values()))
    r = linprog(np.ones(len(candidates)), A_ub=rows, b_ub=list(map(float, rhs)))
    check(r.success)
    active = [i for i, value in enumerate(r.x) if value > 1e-8]
    tight = [i for i, value in enumerate(r.slack) if abs(value) < 1e-8]
    matrix = [[rows[i][j] for j in active] for i in tight]
    w = solve(matrix, [(rhs[i], 0) for i in tight])
    sol = [(candidates[j], z[0]) for j, z in zip(active, w)]
    check(remaining(u, y, sol))
    return sol


def encode(u):
    return ','.join(map(str, u))


def decode(code):
    return tuple(map(int, code.split(',')))


def run(fitting=False):
    data = {}
    if not fitting:
        for line in FILE.read_text().splitlines():
            tag, *items = line.split()
            check(tag not in data and len(items) % 2 == 0)
            data[tag] = [(decode(x), F(w)) for x, w in zip(items[::2], items[1::2])]
    for m in SIZES:
        y = moments(m)
        checked = nonempty = 0
        for u in profiles(SIZES[m]):
            checked += 1
            if fitting:
                sol = fit(u, y)
                if sol:
                    print(encode(u), *(token for x, w in sol for token in (encode(x), str(w))))
            else:
                sol = data.pop(encode(u), [])
                check(remaining(u, y, sol))
                nonempty += bool(sol)
        if not fitting:
            print(m, "profiles", checked, "using triples", nonempty, "max conditional", max(y.values())/P)
    check(not data)


if __name__ == "__main__":
    run("--fit" in sys.argv)
