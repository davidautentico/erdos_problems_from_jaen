"""Optional numerical discovery of the window packing in residue-packing.txt."""
from functools import lru_cache
import sys
import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from hosts import SMALL, P, UNIT, smooth

# Profile 0 takes consecutive 185-term windows overlapping in four,
# then uses the strongest single remaining minimum.
MARKS = (177, 178, 179, 180, 182, 184)


@lru_cache(None)
def series(b, r):
    a = np.arange(b, 1150000, r, dtype=float)
    return np.r_[0., np.cumsum(.5/(a*(a+1)))]


def area(x, u, b, r):
    # Integrated triangles with marks b, b+r, ... at smooth step u.
    k = max(0, (x//u-1-b)//r+1)
    z = (b+k*r)*u
    return series(b, r)[k]/u-k*u/(2*x*x)+max(x-z, 0)**2/(2*z*x*x)


def value(x, u, p):
    if x == 0:
        assert p in (-182, 181)
        return 3/((abs(p)+3)*u*abs(p))
    if p == 0:
        return sum(area(x, u, b, 181) for b in MARKS)
    m = 185 if p > 0 else 186
    r = m-4
    if abs(p) == r:
        z = (m-1)*u
        return 6*max(x-z, 0)**2/(2*z*x*x*r)
    return 6*sum(area(x, u, m-1+i, r) for i in range(abs(p)))/abs(p)


def loads(p):
    j = np.arange(1, 46)
    if p == 0:
        return (j <= 44).astype(float)
    m = 185 if p > 0 else 186
    return np.minimum(1, (m-4*j)/abs(p))*np.where((p < 0) & (j % 2 == 1), 3/4, 1)


def solve(x, y, use_parity=True):
    us = [u for u in SMALL if 177*u < y]
    profiles = [0, 181]
    if use_parity:
        profiles.append(-182)
    if y == 0:
        us = [u for u in range(1, 60001) if smooth(u)]
        profiles.remove(0)
    elif y <= 16000:
        profiles += [33, 89, 145]
        if use_parity:
            profiles += [-1, -34, -90, -146]
    v, rows = np.unique((np.array(us)[:, None]*np.arange(1, 46)).ravel(), return_inverse=True)
    cols = np.repeat(np.arange(len(us)), 45)
    parts, gains, keys = [], [], []
    for p in profiles:
        parts.append(sparse.csr_matrix((np.tile(loads(p), len(us)), (rows, cols)),
                                       shape=(len(v), len(us))))
        for u in us:
            gains.append(value(y, u, p)-value(x, u, p))
            keys.append((u, p))
    mat = sparse.hstack(parts, format='csr')
    keep = mat.getnnz(axis=1) > 1
    fit = linprog(-np.array(gains)*1e12, A_ub=mat[keep], b_ub=np.ones(keep.sum()),
                  bounds=(0, 1), method='highs-ipm')
    if not fit.success:
        raise ValueError(fit.message)
    weights = np.maximum(0., fit.x)
    w = np.floor(weights*UNIT/max(1., (mat@weights).max())*(1-1.e-10)).astype(int)
    return float(np.dot(w, gains))/UNIT, [(u, p, a) for (u, p), a in zip(keys, w) if a > 0]


if __name__ == '__main__':
    total, x = 0, 177
    while x:
        y = int(x*(1.025 if x < 16000 else 1.15)+.5) if x < 1000000 else 0
        val, row = solve(x, y, '--no-parity' not in sys.argv)
        print(x, y, *(z for item in row for z in item), flush=True)
        total += val*float(P)
        print(y, len(row), total, file=sys.stderr, flush=True)
        x = y
