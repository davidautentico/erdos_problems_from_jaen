"""Optional numerical experiment. Refit the host programs from the band endpoints.

Requires NumPy and SciPy. Ignores all stored weights and never writes certificates.
Use hosts.py for the proof, which is independent of optimization software.
"""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from hosts import SMALL, P, bands, integral


def incidence():
    # A row index is a possible smooth part v of a test step.
    steps = np.array(SMALL)
    quotients = np.arange(1, 45)
    products, rows = np.unique((steps[:, None]*quotients).ravel(), return_inverse=True)
    data = np.tile((178-4*quotients)/174, len(steps))
    cols = np.repeat(np.arange(len(steps)), 44)
    matrix = sparse.csr_matrix((data, (rows, cols)), shape=(len(products), len(steps)))
    return steps, products, matrix


def maximal_rows(matrix):
    # For the packing only, coefficients are all one. Discard contained rows.
    supports = {tuple(matrix.indices[i:j]) for i, j in
                zip(matrix.indptr, matrix.indptr[1:]) if j-i > 1}
    selected = []
    containing = [set() for _ in SMALL]
    for support in sorted(supports, key=lambda s: (-len(s), s)):
        if set.intersection(*(containing[j] for j in support)):
            continue
        for j in support:
            containing[j].add(len(selected))
        selected.append(support)
    rows, cols = zip(*((i, j) for i, support in enumerate(selected) for j in support))
    return sparse.csr_matrix((np.ones(len(rows)), (rows, cols)),
                             shape=(len(selected), len(SMALL)))


def fit():
    steps, v, matrix = incidence()
    unit_rows = maximal_rows(matrix)
    total = 0
    for x, y, _ in bands("packing.txt"):
        n = int(np.sum(177*steps < y))
        gains = np.array([float(integral(y, u, False)-integral(x, u, False))
                          for u in SMALL[:n]])
        a = unit_rows[:, :n]
        a = a[a.getnnz(axis=1) > 1]
        fit = linprog(-gains*1e11, A_ub=a, b_ub=np.ones(a.shape[0]), bounds=(0, 1))
        if not fit.success:
            raise RuntimeError(fit.message)
        total -= fit.fun/1e11
    print("Numerical packing coefficient", total*float(P), flush=True)

    total = 0
    for x, y, _ in bands("cover.txt"):
        n = int(np.sum(177*steps < y)) if y else len(steps)
        a = matrix[:, :n]
        rows = a.getnnz(axis=1) > 1
        lo, hi = 1/y if y else 0, 1/x
        end = np.minimum(hi, 1/(4*v[rows]))
        capacities = (end-lo)*(1-2*v[rows]*(end+lo))/(hi-lo)
        own = [174*float(integral(y, u, False)-integral(x, u, False))/(hi-lo)
               if y else 1 for u in SMALL[:n]]
        fit = linprog(-np.ones(n), A_ub=a[rows], b_ub=capacities,
                      bounds=np.c_[np.zeros(n), own])
        if not fit.success:
            raise RuntimeError(fit.message)
        total -= fit.fun*(hi-lo)/174
    print("Numerical cover before the tail", total*float(P))


if __name__ == "__main__":
    fit()
