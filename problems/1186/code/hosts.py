"""Exact checks for the two bounds on weighted 178-term host progressions."""
from collections import defaultdict
from fractions import Fraction as F
from math import prod
from pathlib import Path

DATA = Path(__file__).with_name("endpoints")
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
P = prod(F(p-1, p) for p in PRIMES)
UNIT = 10**7
CUTOFF = 5000


def check(ok):
    if not ok:
        raise ValueError("invalid certificate")


def smooth(t):
    check(t > 0)
    for p in PRIMES:
        while t % p == 0:
            t //= p
    return t == 1


SMALL = [t for t in range(1, CUTOFF+1) if smooth(t)]
# Prefix sums rounded down individually, with an explicit error budget.
SCALE = 10**24
PREFIX = [0]
for k in range(1, 10001):
    PREFIX.append(PREFIX[-1] + SCALE // (2*(174*k+3)*(174*k+4)))


def integral(x, t, upper):
    """Integral of B(ts) for s >= 1/x, bounded in the chosen direction."""
    k = max(0, (x//t-4)//174)
    start = (174*(k+1)+3)*t
    whole = F(PREFIX[k] + (k if upper else 0), SCALE*t)
    return whole - F(k*t, 2*x*x) + F(max(x-start, 0)**2, 2*start*x*x)


def bands(name):
    prev = 177
    for line in (DATA / name).read_text().splitlines():
        x, y, *data = map(int, line.split())
        check(prev == x and x > 0 and (y > x or y == 0))
        weights = dict(zip(data[::2], data[1::2]))
        check(len(data) == 2*len(weights) and min(weights.values()) > 0)
        yield x, y, weights
        prev = y


def packing():
    value = F()
    for x, y, weights in bands("packing.txt"):
        check(y > x)
        loads = defaultdict(int)
        for t, w in weights.items():
            check(smooth(t))
            for j in range(1, 45):
                loads[t*j] += w
            value += w*(integral(y, t, False) - integral(x, t, True))
        check(max(loads.values()) <= UNIT)
    return P * value / UNIT


def cover():
    value = F()
    for x, y, prices in bands("cover.txt"):
        lo, hi = F(1, y) if y else F(), F(1, x)
        for t in SMALL:
            if not y or 177*t < y:
                credit = 174*prices.get(-t, 0)
                credit += sum((178-4*j)*prices.get(j*t, 0) for j in range(1, 45))
                check(credit >= 174*UNIT)
        for index, price in prices.items():
            check(smooth(abs(index)))
            if index < 0:
                t = -index
                area = integral(y, t, True) - integral(x, t, False) if y else hi/174
            else:
                end = min(hi, F(1, 4*index))
                area = max(F(), end-lo)*(1 - 2*index*(end+lo))/174
            value += price*area
    check(y == 0)
    tail_density = 1 - P*sum(F(1, t) for t in SMALL)
    k = len(PREFIX)-1
    total_area = F(PREFIX[k]+k, SCALE) + F(1, 2*174**2*k)
    return P*value/UNIT + tail_density*total_area


if __name__ == "__main__":
    lower, upper = packing(), cover()
    print("Packing lower bound", float(lower))
    print("Cover upper bound", float(upper))
    check(F(65, 10**7) < lower < upper < F(11, 10**6))
