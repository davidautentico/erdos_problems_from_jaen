"""Exact witness, packing and local-relaxation checks for rare.md.

Rerun rare.cpp for the exhaustive part. No search is performed here.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

from hosts import CUTOFF, P, SCALE, UNIT, bands, check, cover, smooth

HERE = Path(__file__).parent
EXAMPLE = (
    "011011110111100010111010010000100001110100010110111101101000"
    "101110000100001001011101000101101111011010001011101001000010"
    "0001110100011110111101111000101110000100001001011101000111101"
)


def hits(w):
    check(set(w) <= set("01"))
    return [(i+1, d) for d in range(1, (len(w)-1)//4+1)
            for i in range(len(w)-4*d) if len(set(w[i:i+4*d+1:d])) == 1]


def witnesses():
    expected = {(1, 7): 12210, (2, 15): 5516, (2, 27): 796, (1, 29): 2450,
                (2, 37): 4400, (1, 44): 193624}
    expected.update({(179-a-4*d, d): c for (a, d), c in expected.items()})
    first, *rows, last = (HERE / "rare-178.txt").read_text().splitlines()
    check(first == "Fixed hits 0 seeds 66554 leaves 122184")
    check(last == "Verified 178 and both one-point extensions")
    total = 0
    for line in rows:
        a, d, count, word = line.split()
        loc = int(a), int(d)
        check(len(word) == 178 and hits(word) == [loc])
        check(int(count) == expected.pop(loc))
        total += int(count)
    check(not expected and total == 437992)
    check(len(EXAMPLE) == 181)
    for m in range(177, 182):
        check(hits(EXAMPLE[:m]) == [(i, 44) for i in range(2, m-175)])
    print("Verified 12 single-hit witnesses and all five prefixes")


def packing_bound(m, minimum):
    a = m-4
    prefix = [0]

    def integral(x, u, upper):
        k = max(0, (x//u-4)//a)
        while len(prefix) <= k:
            c = a*len(prefix)+3
            prefix.append(prefix[-1] + SCALE//(2*c*(c+1)))
        z = (a*(k+1)+3)*u
        whole = F(prefix[k]+(k if upper else 0), SCALE*u)
        return whole - F(k*u, 2*x*x) + F(max(x-z, 0)**2, 2*z*x*x)

    value = F()
    for x, y, row in bands("packing.txt"):
        check(y > x)
        loads = defaultdict(int)
        for u, weight in row.items():
            check(smooth(u))
            for j in range(1, 45):
                loads[j*u] += weight
            value += weight*(integral(y, u, False)-integral(x, u, True))
        check(max(loads.values()) <= UNIT)
    return minimum*P*value/UNIT


def ceilings():
    for x, y, prices in bands("cover.txt"):
        for i, price in prices.items():
            if i < 0:
                check(-i <= CUTOFF and price <= UNIT)
            else:
                check(5*price <= 174*UNIT)
    base = cover()
    check(base < F(10972, 10**9))
    for h, limit in [(2, 222), (4, 454), (5, 573)]:
        a = 173 if h == 5 else 174
        cost = h*base + sum(range(h))*F(5, 4*a**3)
        check(cost < F(limit, 10**7))
        print("Local ceiling for", h, float(cost))


if __name__ == "__main__":
    witnesses()
    for m, target in enumerate([650, 1285, 1905, 2510, 2481, 3065], 178):
        lower = packing_bound(m, m-177 if m <= 181 else m-178)
        check(lower > F(target, 10**8))
        print("Interval lower bound from", m, float(lower))
    ceilings()
