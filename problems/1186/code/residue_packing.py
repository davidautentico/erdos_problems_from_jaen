"""Integer and rational verifier for proofs/residue_packing.md. No optimizer."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import lcm
from pathlib import Path

from hosts import check, P, smooth, UNIT

SCALE = 10**26
MARKS = (177, 178, 179, 180, 182, 184)
PROFILES = (0, 33, 89, 145, 181, -1, -34, -90, -146, -182)
DEN = 4*lcm(*(abs(p) for p in PROFILES if p))


@lru_cache(None)
def costs(p):
    check(p in PROFILES)
    if p == 0:
        return (DEN,)*44+(0,)
    m, k = (185 if p > 0 else 186), abs(p)
    return tuple((DEN//(4*k))*min(k, m-4*j)*(3 if p < 0 and j % 2 else 4)
                 for j in range(1, 46))


@lru_cache(None)
def prefix(b, period):
    return [0]


def triangle_sum(x, u, b, period, upper):
    # Integral from 1/x upward of triangles with thresholds b, b+period, ...
    k = max(0, (x//u-1-b)//period+1)
    pref = prefix(b, period)
    while len(pref) <= k:
        v = b+(len(pref)-1)*period
        pref.append(pref[-1]+SCALE//(2*v*(v+1)))
    result = F(pref[k]+(k if upper else 0), SCALE*u)-F(k*u, 2*x*x)
    z = (b+k*period)*u
    if z < x:
        result += F((x-z)**2, 2*z*x*x)
    return result


def area(x, u, p, upper):
    if p == 0:
        check(x > 0)
        return sum(triangle_sum(x, u, b, 181, upper) for b in MARKS)
    m, k = (185 if p > 0 else 186), abs(p)
    if k == m-4:
        z = (m-1)*u
        if not x:
            return F(3, k*z)
        return F(3*max(0, x-z)**2, k*z*x*x)
    check(x > 0)
    return F(6, k)*sum(triangle_sum(x, u, m-1+i, m-4, upper) for i in range(k))


def verify():
    previous = 177
    total = base = entries = count = 0
    for line in Path(__file__).with_name('residue-packing.txt').read_text().splitlines():
        x, y, *data = map(int, line.split())
        check(previous == x and x > 0 and (y == 0 or y > x))
        previous = y
        check(data and len(data) % 3 == 0)
        loads = defaultdict(int)
        for u, p, w in zip(data[::3], data[1::3], data[2::3]):
            check(smooth(u) and w > 0)
            for j, a in enumerate(costs(p), 1):
                loads[j*u] += w*a
            value = area(y, u, p, False)-area(x, u, p, True)
            credit = (value*w*SCALE)//UNIT
            total += credit
            if p >= 0:
                base += credit
            entries += 1
        check(max(loads.values()) <= DEN*UNIT)
        count += 1
    check(previous == 0)
    print('bands', count, 'entries', entries)
    print('without negative profiles in this certificate', float(P*base/SCALE))
    lower = P*total/SCALE
    print('certified lower bound', lower, float(lower))
    return lower


if __name__ == '__main__':
    check(verify() > F(457145, 10**10))
