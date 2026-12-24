"""Exact collision comparisons for Erdős 287. Python 3.10+."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, isqrt, lcm

from fourier import certificate
from moment_holes import B, J, P, expand, lift


def primes(first, last):
    return [p for p in range(first, last+1)
            if p >= 2 and all(p % j for j in range(2, isqrt(p)+1))]


def collisions(f, shift=0):
    return sum(value*f[x-shift] for x, value in f.items())


def excess():
    """Compare modular merging with counting prime divisors of differences."""
    sites = range(4, 16)
    q = lcm(*sites)
    sums = [0]
    for i in sites:
        sums += [x+q//i for x in sums]
    f = Counter(sums)
    band = primes(10000, 20000)
    assert q % 11 == 0 and all(q % p for p in band)
    # Work in units of 1/q throughout.
    shifts = (0, 1)
    rational = [collisions(f, z) for z in shifts]
    totals = [0, 0]
    divisor_sum = [0, 0]
    forced = rejected = 0
    mass = len(sums)
    for p in band:
        g = Counter(x % p for x in sums)
        modular = [sum(v*g[(x-z) % p] for x, v in g.items()) for z in shifts]
        forced += g[0] == 1
        # The mixture 3/4 true + 1/4 uniform has energy
        # 9/16 times the original plus 7/(16p), using probabilities.
        rejected += 9*p*modular[0]+7*mass**2 < 16*p*rational[0]
        for j, z in enumerate(shifts):
            assert modular[j] >= rational[j]
            totals[j] += modular[j]-rational[j]
    # A nonzero integer of size at most max(sums)+1 < 10000^2
    # has at most one divisor in this band.
    assert max(sums)+1 < 10000**2
    multiples = {x for p in band for x in range(p, max(sums)+2, p)}
    for x, a in f.items():
        for y, b in f.items():
            if abs(x-y) in multiples:
                divisor_sum[0] += a*b
            if abs(x-y-1) in multiples:
                divisor_sum[1] += a*b
    assert divisor_sum == totals
    print("Rational sites, mass, distinct sums", len(sites), mass, len(f))
    print("Primes, no nonempty zero, mixtures rejected", len(band), forced, rejected)
    print("Rational ordered counts, excess totals", rational, totals)


def block():
    """Pack coefficients into base 2^96 and use a guard bit to check signs."""
    a, d, b = 16, 4, 400
    indices = range(a, 3*a+1)
    bits = 96
    width = sum(indices)+2*b+1
    high = ((1 << (bits*width))-1)//((1 << bits)-1) << (bits-1)
    scale = 2*b*b*(1 << (2*a+4))
    # After scaling (5), even an absolute sum of all contributions
    # at one coefficient stays below the guard.
    assert (scale+8*b*b+4)*2**len(indices) < 1 << (bits-1)

    def visit(i, deleted, poly):
        if i <= 3*a:
            visit(i+1, deleted, poly + (poly << (bits*i)))
            if deleted < d:
                visit(i+1, deleted+1, poly)
            return
        if deleted != d:
            return
        center = poly << (bits*b)
        near = (center << bits)+(center >> bits)
        far = (center << (bits*b))+poly
        result = scale*center+2*b*b*(2*center-near)-(2*center-far)
        assert ((high+result) & high) == high
        # Without the long shifts, x=-1 has negative coefficient.
        assert ((high+scale*center+2*b*b*(2*center-near)) & high) != high
        nonlocal checked
        checked += 1

    checked = 0
    visit(a, 0, 1)
    assert checked == comb(len(indices), d)
    print("Block, shift, four deletions checked", (a, 3*a), b, checked)


def compare_449():
    """Compare the archived alternative with actual modular energies."""
    true = [1]+[0]*(P-1)
    for i in J:
        true = lift(true, i, 1)
    rows = certificate()
    f = [sum(row[min((x-297) % P, (297-x) % P)] for row in rows) for x in range(P)]
    for i in B:
        f = lift(f, i, 1)
    U, K = expand(f, 1), expand(true, 1)
    ratios = {}
    for A, actual in K.items():
        candidate = U[A]
        assert min(candidate) >= 0 and sum(candidate) == sum(actual)
        ratios[A] = Fraction(sum(x*x for x in candidate), sum(x*x for x in actual))
    assert len(ratios) == 742 and min(ratios, key=ratios.get) == ()
    assert min(ratios.values()) > Fraction(2001, 2000)
    print("449 nodes, smallest energy ratio", len(ratios), ratios[()])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    excess()
    block()
    compare_449()
