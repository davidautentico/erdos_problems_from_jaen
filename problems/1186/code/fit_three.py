"""Optional discovery LP. The proof uses three_windows.py on saved supports."""
from math import lcm
import sys

import numpy as np
from scipy.optimize import linprog

from three_windows import SIZES, feasible, features, solve


def discover(m, sizes):
    vector, degrees = features(sizes)
    points = np.array(list(feasible(sizes, half=True)))
    matrix = np.asarray([vector(row) for row in points.tolist()], dtype=float)
    a, b, c = np.eye(3)[degrees].T * vector(sizes)
    # Start with a sparse set of columns. Add any pricing violations.
    active = np.where((points[:, 0] < 10) | (points[:, 0] >= sizes[0]-1))[0][::5]
    p = .098 if m == 185 else .0995
    for _ in range(10):
        for _ in range(80):
            # Substitute the tangent 2 p t - p^2 for t^2, minimizing t.
            result = linprog(np.r_[np.zeros(len(active)), 1],
                             A_eq=np.c_[matrix[active].T, -b-2*p*c],
                             b_eq=a-p**2*c, method='highs-ds',
                             options={'dual_feasibility_tolerance': 1e-9,
                                      'primal_feasibility_tolerance': 1e-9})
            if not result.success:
                raise RuntimeError(result.message)
            prices = matrix @ result.eqlin.marginals
            if prices.max() < 1e-7:
                break
            extra = np.argpartition(prices, -50)[-50:]
            active = np.unique(np.r_[active, extra[prices[extra] > 1e-8]])
        else:
            raise RuntimeError('Pricing did not converge')
        print(m, result.fun, 'residual', prices.max(), file=sys.stderr)
        if abs(p-result.fun) < 1e-11:
            break
        p = result.fun
    else:
        raise RuntimeError('Tangent iteration did not converge')
    rows = points[active[result.x[:-1] > 1e-10]].tolist()
    for pt in rows:
        print(*pt)
    # Recover a candidate integer normal, fixing the last coefficient to 1.
    mat = [vector(row) for row in rows]
    normal = [v for v, _ in solve([row[:-1] for row in mat],
                                  [(-row[-1], 0) for row in mat])] + [1]
    scale = lcm(*(v.denominator for v in normal)) * (1 if normal[0] > 0 else -1)
    print('candidate dual', *(int(v*scale) for v in normal), file=sys.stderr)


if __name__ == '__main__':
    for length, sizes in SIZES.items():
        discover(length, sizes)
