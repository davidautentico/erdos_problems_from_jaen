"""Interval certificate using a choice of lengths in each residue chain."""
from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction as F

from hosts import P, SCALE, UNIT, bands, check, smooth

# The cost of a new window is its length minus the shared four terms.
ITEMS = [(174, 1), (175, 2), (176, 3), (177, 4), (179, 5), (181, 6)]


def values(end):
    dp = [0]*(end+1)
    for k in range(174, end+1):
        dp[k] = max(dp[k-1], *(dp[k-w]+p for w, p in ITEMS if w <= k))
    return [dp[max(0, length-4)] for length in range(end+1)]


def packing_bound():
    rows = list(bands("packing.txt"))
    end = rows[-1][1]
    g = values(end)
    c = []
    pref = [0]
    for k in range(1, end+1):
        for _ in range(g[k]-g[k-1]):
            c.append(k-1)
            pref.append(pref[-1]+SCALE//(2*k*(k-1)))

    def area(x, u, upper):
        k = bisect_right(c, x//u-1)
        value = F(pref[k]+(k if upper else 0), SCALE*u)-F(k*u, 2*x*x)
        while k < len(c) and c[k]*u < x:
            z = c[k]*u
            value += F((x-z)**2, 2*z*x*x)
            k += 1
        return value

    value = F()
    for x, y, weights in rows:
        check(0 < x < y)
        loads = defaultdict(int)
        for u, w in weights.items():
            check(smooth(u))
            for j in range(1, 45):
                loads[j*u] += w
            value += w*(area(y,u,False)-area(x,u,True))
        check(max(loads.values()) <= UNIT)
    return P*value/UNIT


if __name__ == "__main__":
    lower = packing_bound()
    check(lower > F(3733, 10**8))
    print("Joint packing lower", float(lower))
