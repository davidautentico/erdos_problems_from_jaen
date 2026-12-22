"""Rational bounds and local compatibility checks for joint.md."""
from fractions import Fraction as F
from bisect import bisect_right
from pathlib import Path
import gzip

from hosts import P, PRIMES, SCALE, UNIT, check, smooth

# Number of test indicators on which a genuine common coloring is required.
WIDTH = 11
PERIOD = 181
HITS = 6
MARKS = WIDTH*HITS
LIMIT = PERIOD*UNIT//MARKS


def singleton():
    # r immediate neighbors forced blue, z short and k longer red constraints,
    # a, b, c disjoint tests with respectively two, one or zero forced blues.
    low = F(1)
    for r in range(3):
        for z in range(WIDTH-r):
            for k in range(WIDTH-r-z):
                for a in range(WIDTH-r-z-k if r == 2 else 1):
                    for b in range(WIDTH-r-z-k-a if r else 1):
                        for c in range(WIDTH-r-z-k-a-b):
                            D = F(31, 32)**c
                            p = F(3, 4)**z*(F(7, 8)**a + F(7, 8)**k*D - 1)
                            p += F(15, 16)**b*D - 1
                            low = min(low, p)
    print("Singleton probability lower bound", low)
    check(low >= F(1, 512))


# Bound the price of marked ranks per step. For each of the 66 shifts
# use the length cutoff for its block and shift.
# For all later blocks use the actual ranks. Each summand is a triangle.
K = 10000
C = sorted([177]*55+[184]*11+[PERIOD*r+3-i for r in range(2, K+1) for i in range(MARKS)])
prefix = [0]
for c in C:
    prefix.append(prefix[-1] + SCALE//(2*c*(c+1)))


def integral(x, u, upper):
    """Integral of the sum of mark triangles at us, from s=1/x to infinity."""
    k = bisect_right(C, x//u-1)
    value = F(prefix[k]+(k if upper else 0), SCALE*u)-F(k*u, 2*x*x)
    while k < len(C) and C[k]*u < x:
        z = C[k]*u
        value += F((x-z)**2, 2*z*x*x)
        k += 1
    if upper and x > (PERIOD*(K+1)+4-MARKS)*u:
        value += F(MARKS, 2*PERIOD**2*(K-1)*u)
    return value


TARIFF = [(j, min(5*(185-4*j), 6*(178-4*j))) for j in range(1,45)]
DEN = 5*PERIOD
DATA = Path(__file__).with_name("joint-cover.txt.gz")


def smooth_parts(cutoff):
    parts = [1]
    for p in PRIMES:
        for u in parts:
            if p*u <= cutoff:
                parts.append(p*u)
    return sorted(parts)


def prices():
    with gzip.open(DATA, "rt") as f:
        last = 177
        for line in f:
            x, y, *row = map(int, line.split())
            check(last == x and x > 0 and (y == 0 or y > x))
            coeff = dict(zip(row[::2], row[1::2]))
            check(2*len(coeff) == len(row))
            last = y
            yield x, y, coeff
    check(last == 0)


def upper_bound():
    xlast, _, _ = list(prices())[-1]
    parts = smooth_parts((xlast-1)//177)
    cost = F()
    for x, y, coeff in prices():
        hi = F(1, x)
        marked = uniform = 0
        for v, price in coeff.items():
            check(smooth(v) and 0 < price <= LIMIT)
            # Round the area * price upwards, including the final unbounded row.
            if y and 4*v >= y:
                continue
            if 4*v <= x:
                num = (y-x)*(x*y-2*v*(y+x)) if y else x-2*v
                den = x*x*y*y if y else x*x
            else:
                num = (y-4*v)**2 if y else 1
                den = 8*v*y*y if y else 8*v
            uniform += (price*num*SCALE+den-1)//den
        for u in parts:
            if y and 177*u >= y:
                break
            credit = sum(b*coeff.get(j*u, 0) for j,b in TARIFF)
            residual = max(0, DEN*UNIT-credit)
            if residual:
                # The mark price is (residual / DEN) in integer table units.
                area = integral(y, u, True)-integral(x, u, False) if y else hi*MARKS/174
                marked += (residual*area.numerator*SCALE+area.denominator-1)//area.denominator
        cost += F(marked, WIDTH*DEN)+F(uniform*HITS, PERIOD)
    density = 1-P*sum(F(1, t) for t in parts)
    total = F(prefix[-1]+len(C), SCALE) + F(MARKS, 2*PERIOD**2*(K-1))
    print("Components",float(P*cost/UNIT/SCALE),float(density*total/WIDTH))
    return P*cost/(UNIT*SCALE) + density*total/WIDTH


if __name__ == "__main__":
    singleton()
    upper = upper_bound()
    check(upper < F(5707, 10**8))
    print("Joint upper", float(upper))
