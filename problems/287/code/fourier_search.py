"""Optional numerical discovery at 449. See fourier.py for exact verification."""

from itertools import combinations
from math import tau

import numpy as np
from fpylll import CVP, IntegerMatrix, LLL
from scipy.optimize import linprog

from fourier import certificate, verify
from moment_holes import B, J, P, W, check

FREQ = np.arange(1, 225)
TEST = np.array([min(24*i % P, -24*i % P) for i in range(1, 20, 2)])
COS = np.cos(tau*((np.arange(225)[:, None]*FREQ) % P)/P)
DIST = 110  # distance from 187 to the center 297


def factor(i):
    """Fourier multiplier of a centered two-point sum."""
    half = W[i]*pow(2, -1, P) % P
    return 2*np.cos(tau*((half*FREQ) % P)/P)


def profile():
    base = np.prod([factor(i) for i in B], axis=0)
    pairs = [B] + [A for A in combinations(J, 2) if A != B]
    full = np.array([base/(factor(i)*factor(j)) for i, j in pairs])
    # Choose modes whose transport has small maximum amplification.
    size = 60
    pick = np.argsort(np.max(abs(full), axis=0))[:size]
    modes = COS[:, pick]
    mult = full[:, pick]
    eq = np.array([modes[DIST]] + [np.float64(pick == j-1) for j in TEST])
    rhs = np.r_[-1, np.zeros(len(TEST))]
    active = np.delete(modes, DIST, axis=0)
    for step in range(60):
        # Minimize the maximum deficit from the uniform reference.
        fit = linprog(np.r_[np.zeros(size), 1],
                      np.c_[-active, -np.ones(len(active))], np.zeros(len(active)),
                      np.c_[eq, np.zeros(len(eq))], rhs,
                      bounds=[(-2, 2)]*size + [(0, 100)])
        if not fit.success:
            raise RuntimeError(fit.message)
        coef = fit.x[:-1]
        loss = -(mult*coef) @ modes.T
        loss[0, DIST] = -1
        if loss.max() < .98:
            print("LP rounds", step+1, "worst deficit", loss.max())
            weights = np.zeros(224)
            weights[pick] = coef
            return 2**35/P*(1+COS @ weights)
        i, x = np.where(loss > min((fit.fun+loss.max())/2, 1.0))
        take = np.argsort(loss[i, x])[::-1][:80]
        active = np.r_[active, mult[i[take]]*modes[x[take]]]
    raise RuntimeError("No suitable profile in 60 rounds")


def propose(actual):
    ref = profile()
    truth = np.array(actual)[:, (np.arange(225)+297) % P]
    f = truth-truth[:, DIST, None]
    f += P*np.rint((ref-f)/P).astype(np.int64)
    f[:, 0] += 2**35-f[:, 0]-2*f[:, 1:].sum(1)

    # Move the first 32 pairs in the even class. Each unit step
    # adds P at both positions and subtracts 2P at the center.
    idx = TEST-1
    cap = np.prod([abs(factor(i)[idx]) for i in J if i not in B], axis=0)
    current = (f[:, 0].sum()+2*f[:, 1:].sum(0) @ COS[1:, :][:, idx])/cap
    dim, scale = 32, 30000
    shifts = np.arange(1, dim+1)
    delta = 2*P*(COS[shifts][:, idx]-1)/cap
    basis = np.c_[1000*np.eye(dim, dtype=int), np.rint(delta*scale).astype(np.int64)]
    lattice = IntegerMatrix.from_matrix(basis.tolist())
    LLL.reduction(lattice)
    target = [0]*dim + np.rint(-current*scale).astype(np.int64).tolist()
    solution = np.array(CVP.babai(lattice, target)[:dim])//1000
    f[0, shifts] += P*solution
    f[0, 0] -= 2*P*solution.sum()
    rows = f.tolist()
    print("Matches archived integers", rows == certificate())
    return verify(actual, rows)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check(propose)
