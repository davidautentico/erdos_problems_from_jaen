"""Optional numerical reconstruction of the first 66 joint-cover rows.

Requires NumPy and SciPy. The proof uses the supplied gzip and joint.py alone.
"""
from bisect import bisect_right

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from hosts import SMALL, UNIT, bands
from joint import LIMIT, MARKS, PERIOD


def triangle_prefix():
    # The numerical fit used the coarser cutoff 177 for all first-period marks.
    c = [177]*MARKS + [PERIOD*r+3-i for r in range(2, 5002) for i in reversed(range(MARKS))]
    sums = np.cumsum([0.] + [1/(2*z*(z+1)) for z in c])

    def area(x, u):
        k = bisect_right(c, x//u-1)
        value = sums[k]/u-k*u/(2*x*x)
        while c[k]*u < x:
            z = c[k]*u
            value += (x-z)**2/(2*z*x*x)
            k += 1
        return value

    return area


def fit(x, y, area):
    parts = np.array([t for t in SMALL if t*177 < y], dtype=int)
    lo, hi = 1/y, 1/x
    steps = np.arange(1, 45)
    products = parts[:, None]*steps[None, :]
    v, indices = np.unique(products.ravel(), return_inverse=True)
    indices = indices.ravel()
    end = np.minimum(hi, 1/(4*v))
    cost = (end-lo)*(1-2*v*(end+lo))/(hi-lo)
    benefit = np.minimum(185-4*steps, 1.2*(178-4*steps))/PERIOD
    mark_cost = np.array([(area(y, int(u))-area(x, int(u)))*PERIOD/MARKS/(hi-lo)
                          for u in parts])
    gains = np.bincount(indices, weights=np.outer(mark_cost, benefit).ravel())
    useful = gains > cost
    n = len(parts)
    matrix = sparse.csr_matrix((np.tile(benefit, n), (np.repeat(np.arange(n), 44), indices)),
                               shape=(n, len(v)))[:, useful]
    result = linprog(np.r_[cost[useful], mark_cost],
                     A_ub=-sparse.hstack([matrix, sparse.eye(n)]), b_ub=-np.ones(n),
                     bounds=(0, PERIOD/MARKS), method="highs-ipm")
    if not result.success:
        raise ValueError(result.message)
    return {int(t): min(LIMIT, int(np.ceil(p*UNIT)))
            for t, p in zip(v[useful], result.x) if p > 1e-8}


if __name__ == "__main__":
    integral = triangle_prefix()
    for x, y, _ in bands("cover.txt"):
        if not y:
            break
        row = fit(x, y, integral)
        print(x, y, *(z for item in row.items() for z in item), flush=True)
