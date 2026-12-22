"""Exact verifier for the length-four chain estimate. Python 3 and NumPy."""
from fractions import Fraction as F
import numpy as np


def require(ok):
    if not ok:
        raise ArithmeticError("certificate check failed")


def energies():
    # State stores 12 preceding bits. The new bit is the low bit.
    words = np.arange(8192, dtype=np.int64)
    coeff = []
    for h in (1, 2, 4):
        count = sum((words >> (i*h)) & 1 for i in range(4))
        coeff.append((3*h, (count % 2 == 0).astype(np.int64),
                      (abs(count - 2) == 2).astype(np.int64)))
    return coeff


def minima(s, length, coeff):
    # Return costs in units of 1/(10*s). At t=0 use s=None, scale 10.
    den = s or 1
    old = np.zeros(4096, dtype=np.int64)
    edge = np.zeros(8192, dtype=np.int64)
    out = [0]
    for i in range(length):
        if i in (3, 6, 12):
            _, even, mono = coeff[(i//3).bit_length()-1]
            w = max(0, 11*(den-(4*i//3 if s else 0)))
            edge += w*even + 4*(10*den-w)*mono
        costs = np.repeat(old, 2) + edge
        old = np.minimum(costs[:4096], costs[4096:])
        out.append(F(int(old.min()), 10*den))
    return out


def integrate(width, a, b, x, y):
    """Integral of the product of two lines given endpoint values."""
    return width * (2*a*x + a*y + b*x + 2*b*y) / 6


def verify(T=256):
    require(32 <= T <= 2048)
    coeff = energies()
    table = {s: minima(s, s+1, coeff) for s in range(6, T+1)}
    main = F(0)
    for l in range(6, T):
        a, b = F(1, l+1), F(1, l)
        for j in (l, l+1):
            main += integrate(b-a, 0 if j == l else a, b if j == l else 0,
                              table[l+1][j], table[l][j])
    # Each chain contributes at least floor(length / r) full disjoint blocks.
    at_zero = minima(None, T, coeff)
    tail, r = max((integrate(F(1, T), F(1, r), F(1, r)-F(1, T),
                             at_zero[r], table[T][r]), r)
                  for r in range(1, T+1))
    result = (main+tail)*F(4, 7)
    print("Main, tail, block size", float(main), float(tail), r)
    print("Residual lower bound", float(result))
    return result


if __name__ == "__main__":
    require(verify() > F(1715, 100000))
