"""Reproduce the overlap experiments. With --fit also run the small SciPy LP."""
from fractions import Fraction
from itertools import combinations
from math import prod
from random import Random
import sys

from overlap import DATA, RHO, SIZE, check, edge_values, laws, moment
from more_overlap import SIX, distribution


def direct_check(filename, penalty=1):
    bounds, p, q, *weights = [
        list(map(int, row.split()))
        for row in (DATA / filename).read_text().splitlines()
    ]
    rng = Random(1186)
    words = [0, SIZE - 1] + [rng.randrange(SIZE) for _ in range(5000)]
    for level, coefficients in enumerate((p, q)):
        costs = edge_values(level, bounds[level], coefficients, weights, sum(p + q), penalty)
        r = 2 - level
        for word in words:
            z = [(-1)**int(bit) for bit in reversed(f"{word:021b}")]
            hits = sum(len(set(z[:4*d+1:d])) == 1 for d in range(1, 6))
            score = sum(c*z[0]*z[i] for i, c in enumerate(coefficients, 1))
            for *offsets, w in weights:
                h = offsets[-1]
                score += (-1)**level*w*(
                    z[0]*prod(z[r*j] for j in offsets)
                    + z[r*h]*prod(z[r*(h-j)] for j in offsets))
            check(costs[word] == 16*(score - penalty*hits*sum(p + q) - bounds[level]))
        del costs
    print(filename, "direct evaluations passed at both levels.")


def fit(periods, full=False):
    # Recover the optimum numerically on the supplied support, ignoring its
    # weights. Extra constraints here only test these particular periods.
    import numpy as np
    from scipy.optimize import linprog

    items = [(t, z) for t, law in enumerate(periods) for _, z in law]

    def matching(offsets):
        return [(-1)**t * float(moment([(1, z)], [(2-t)*h for h in offsets]))
                for t, z in items] + [0]

    rows = [[int(t == u) for t, _ in items] + [0] for u in (0, 1)]
    inequalities = [[-float(moment([(1, z)], (0, h))) if t == u else 0
                     for t, z in items] + [1]
                    for u in (0, 1) for h in range(1, 21)]
    for k in (2, 4):
        for rest in combinations(range(1, 11), k-1):
            rows.append(matching((0,) + rest))
    def solve(label):
        result = linprog([0]*len(items) + [-1], A_ub=inequalities, b_ub=np.zeros(40),
                         A_eq=rows, b_eq=[1, 1] + [0]*(len(rows)-2),
                         bounds=[(0, None)]*len(items) + [(None, None)])
        print(label, "restricted LP:", result.message,
              -result.fun if result.success else "")

    solve("fourth")
    rows.append(matching(SIX))
    solve("fourth + one sixth")
    if full:
        columns = [[(-1)**t * float(x) for x in distribution([(1, z)], 2-t)]
                   for t, z in items]
        rows.extend(list(row) + [0] for row in zip(*columns) if any(row))
        solve("full overlap")


if __name__ == "__main__":
    direct_check("scores.txt")
    direct_check("six-scores.txt")
    direct_check("full-scores.txt", penalty=10)
    periods = laws("optimal.txt")
    diff = moment(periods[0], [2*i for i in SIX]) - moment(periods[1], SIX)
    check(diff != 0)
    print("Sixth moment difference:", diff)
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
    host = prod(Fraction(p-1, p) for p in primes) / (2*177*174)
    ceiling = 3*(RHO/(1+RHO))**2/32
    check(RHO**2/4800 < ceiling < Fraction(943, 10**9) < Fraction(23, 10**7) < host)
    print("Interval estimate, ceiling, host:", float(RHO**2/4800), float(ceiling), float(host))
    if "--fit" in sys.argv:
        print("Original support")
        fit(periods)
        print("Combined supports")
        for name in ("six.txt", "full.txt"):
            for target, new in zip(periods, laws(name)):
                target.extend(new)
        fit(periods, full=True)
