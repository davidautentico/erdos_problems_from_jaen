"""Finite diagnostics for the marked ranks and the gap between local rules."""
from functools import lru_cache

from hosts import CUTOFF, PRIMES, UNIT, bands, check

ROWS = list(bands("cover.txt"))
DEN = 174*UNIT


@lru_cache(None)
def prices(n, t):
    b = t
    for p in PRIMES:
        while b % p == 0:
            b //= p
    u = t//b
    row = next((w for x, y, w in ROWS if x*b <= n and (not y or n < y*b)), {})
    return (UNIT if u > CUTOFF else row.get(-u, 0)), row.get(u, 0)


def value(n, i, t, h):
    # One-based starts, in units of 1/DEN.
    a, c = prices(n, t)
    marked = ((i-1)//t) % 174 >= 174-h
    return min(DEN, h*c+174*a*marked)


def check_ranks():
    cases = 0
    for t in (1, 2, 7, 45, 59, 120):
        for size in (173, 177, 178, 179, 351, 352, 353, 522, 999):
            n = t*size+t//2
            counts = [0]*174
            for i in range(1, n-4*t+1):
                counts[((i-1)//t) % 174] += 1
            for shift in range(5):
                triangles = sum(min(t, max(0, n-(174*r+3-shift)*t))
                                for r in range(1, n//(174*t)+2))
                check(triangles == counts[173-shift])
                cases += 1
    print(cases, "marked-rank counts")


def check_hosts():
    cases = 0
    for n in (178, 179, 180, 181, 355, 532, 778, 1000, 10000, 900001):
        steps = list(range(1, min(10, (n-1)//177)+1))
        if n > 900000:
            steps += [47, 4988, 5040]  # 5040 is smooth and above the cutoff
        for d in steps:
            starts = {1, n-177*d, (n-177*d+1)//2, min(174*d+1, n-177*d)}
            for i in starts:
                for h in (2, 4, 5):
                    total = sum(value(n, i+k*d, j*d, h)
                                for j in range(1, 45) for k in range(178-4*j))
                    check(total >= h*DEN)
                    cases += 1
    print(cases, "direct weighted host sums")


def check_abstract_patterns():
    # These are hit indicators, with no underlying coloring assumed.
    for n, tests in [(179, [(2, 44)]), (182, [(i, 1) for i in range(6, 10)]),
                     (185, [(i, 1) for i in range(8, 13)])]:
        for m in range(178, n+1):
            for start in range(1, n-m+2):
                inside = [(i-start+1, d) for i, d in tests
                          if start <= i and i+4*d < start+m]
                if n == 179:
                    if m == 178:
                        check(inside in ([(1, 44)], [(2, 44)]))
                    else:
                        check(len(inside) < 2)
                else:
                    check(len(inside) == (4 if n == 182 else 5))
    print("Verified local patterns at 179, 182 and 185")


if __name__ == "__main__":
    check_ranks()
    check_hosts()
    check_abstract_patterns()
