"""Independent check of the packing in proofs/residue_packing.md.

Enumerate circular overlaps for each profile. Integrate the resulting
guarantees by splitting at changes of chain length. Only the integer
certificate is shared with the other verifier.
"""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import gcd, prod
from pathlib import Path


TABLE = Path(__file__).with_name("residue-packing.txt")
UNIT = 10**7
SCALE = 10**36
PRIMES = [q for q in range(2, 46) if all(q % i for i in range(2, q))]
MODULUS = prod(PRIMES)
DENSITY = prod(Fraction(q-1, q) for q in PRIMES)


def check(condition):
    if not condition:
        raise ValueError("invalid packing certificate")


def smooth(u):
    check(u > 0)
    while u > 1:
        factor = gcd(u, MODULUS)
        if factor == 1:
            return False
        u //= factor
    return True


@cache
def charges(p):
    """Maximum charge per relative step, before the table multiplier."""
    if p == 0:
        # Successive windows share at most four points and omit step 45.
        return (1,)*44 + (0,)
    m = 185 if p > 0 else 186
    period, k = m-4, abs(p)
    check(1 <= k <= period)
    result = []
    for j in range(1, 46):
        # A test at rank r fits in windows starting at r-a for 0 <= a < m-4j.
        # Allow windows beyond the chain ends and try every phase of r.
        copies = max(sum((r-a) % period < k for a in range(m-4*j))
                     for r in range(period))
        charge = Fraction(copies, k)
        if p < 0 and j % 2:
            charge *= Fraction(3, 4)
        result.append(charge)
    return tuple(result)


def reward(length, p):
    """Guaranteed reward for one chain, multiplied by k (k=1 for p=0)."""
    if p == 0:
        full = max(0, (length-4)//181)
        suffix = length - 181*full
        check(suffix < 185)
        return 6*full + sum(suffix >= m for m in (178, 179, 180, 181, 183))
    m = 185 if p > 0 else 186
    # In each complete period of possible starts we take the first k.
    cycles, remainder = divmod(max(0, length-m+1), m-4)
    return 6*(cycles*abs(p) + min(remainder, abs(p)))


def height(x, u, p):
    """Return x*k times the normalized guarantee G(1/x)."""
    # For s=d/n=1/x, the step is t=du. Of the t chains (including empty
    # ones), a fraction (u-r)/x of n have length q and r/x have length q+1.
    # In general these proportions are (q+1)us-1 and 1-qus, affine in s
    # until q=floor(1/(us)) changes.
    q, r = divmod(x, u)
    return (u-r)*reward(q, p) + r*reward(q+1, p)


def integral(x, y, u, p, w):
    """Round down each trapezoid of w*G on [1/y, 1/x] in units 1/SCALE."""
    k = abs(p) or 1
    if k == (181 if p > 0 else 182):
        # All fitting windows are selected. After clipping to the support
        # s <= 1/((m-1)u), G is affine with limiting value 6/k at zero.
        m = 185 if p > 0 else 186
        x = max(x, (m-1)*u)
        if y and y <= x:
            return 0
        if not y:
            return SCALE*w*(height(x, u, p) + 6*x)//(2*k*x*x)
        breaks = ()
    else:
        check(y > 0)
        # Changes of chain length occur at s=1/(qu) for positive integers q.
        breaks = range(x-x%u+u, y, u)

    area = 0
    a = x
    left = height(a, u, p)
    for b in (*breaks, y):
        right = height(b, u, p)
        # Width (b-a)/(ab), mean height (left/a + right/b)/(2k).
        area += SCALE*w*(left*b + right*a)*(b-a)//(2*k*a*a*b*b)
        a, left = b, right
    return area


def verify(path=TABLE):
    expected = 177
    total = entries = largest = 0
    for bands, line in enumerate(path.read_text().splitlines(), 1):
        x, y, *data = map(int, line.split())
        check(x == expected and x > 0 and (y > x or y == 0))
        check(data and len(data) % 3 == 0)
        expected = y
        loads = defaultdict(int)
        for i in range(0, len(data), 3):
            u, p, w = data[i:i+3]
            check(smooth(u) and w > 0)
            for j, c in enumerate(charges(p), 1):
                loads[u*j] += w*c
            total += integral(x, y, u, p, w)
            entries += 1
        largest = max(largest, max(loads.values()))
        check(largest <= UNIT)
    check(expected == 0)
    lower = DENSITY*total/(SCALE*UNIT)
    print("bands", bands, "entries", entries)
    print("largest charge", Fraction(largest, UNIT))
    print("certified lower bound", lower, float(lower))
    check(lower > Fraction(457145, 10**10))
    return lower


if __name__ == "__main__":
    verify()
