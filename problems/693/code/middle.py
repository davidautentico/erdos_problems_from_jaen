"""Finite checks for middle.md. Run with Python 3.9+ without -O.

Exact integer identities and tile laws come first. The last table is
floating-point exploration, with empirical means and finite cutoffs.
"""
from fractions import Fraction as F
from math import exp, fsum, gcd, isclose, log, pi, sin, sqrt

from edge_spectrum import hat
from overlap import CASES, hit_bits, position_data


def rolling(row, j):
    """Cyclic sum ending at each site."""
    total = sum(row[-j:])
    result = []
    for i, v in enumerate(row):
        total += v - row[i-j]
        result.append(total)
    return result


def squared(row):
    return sum(x*x for x in row)


def exact():
    for n, m, h, q, word in CASES:
        start = n*n-h-m+1
        original = hit_bits(n, start+1, n*n)
        alternate = list(map(int, word))
        assert position_data(original, h, q, start) == position_data(
            alternate, h, q, start)
        for bits in (original, alternate):
            z = [sum(bits[i:i+h]) for i in range(m)]
            assert z.count(0) == int(bits is alternate)
            weights = [3**(h-count) for count in z]
            for j in range(1, m//2+1):
                first = rolling(weights, j)
                b = rolling(first, j)
                assert sum(b) == j*j*sum(weights)
                assert all(j*x <= b[i]+b[(i+j) % m]
                           for i, x in enumerate(first))
                assert j*j*squared(first) <= 4*squared(b)
                diff = [x-b[i-1] for i, x in enumerate(b)]
                assert diff == [v-first[i-j] for i, v in enumerate(first)]
                assert j*j*squared(diff) <= 16*squared(b)
    print("Exact convolution checks passed for both pairs of words")

    # The complementary law counts zeros and the ordinary law counts ones.
    tests = 0
    for size in (32, 63, 128, 377):
        for beta in (F(1, 8), F(2, 13), F(1, 3)):
            for bias in (beta, 1-beta):
                v = size*bias
                a = int(v+1-bias)
                theta = v+1-bias-a
                law = {a: v*(1-theta)/a, a+1: v*theta/(a+1)}
                law[0] = 1-sum(law.values())
                assert law[0] > 0 and min(law.values()) >= 0
                assert sum(k*p for k, p in law.items()) == v
                assert sum(k*(k-1)*p for k, p in law.items()) == (
                    size*(size-1)*bias**2)
                tests += 1
    print("Exact count laws", tests)

    # Check the combined phase in short-transfer.md, with both shift signs.
    tests = 0
    for d in range(3, 17):
        for e in range(3, 17):
            for b in range(1, 10):
                if gcd(d, e) != 1 or gcd(d*e, b) != 1:
                    continue
                for c in range(b):
                    for a in (-9, -1, 1, 9):
                        j = ((c-a)*pow(e, -1, b)) % b
                        w = d*((a*pow(d, -1, b*e)+j*e*pow(d, -1, b)) % (b*e))
                        assert 0 <= w < b*d*e and w % b == c
                        assert w % d == 0 and (w-a) % e == 0
                        tests += 1
    print("Exact phase checks", tests)


def diagnostic(n, h, m, s):
    # All starts ending at n^2-h. No wrap in the divisor windows.
    first = n*n-h-m+1
    assert 2*first >= n*n
    hits = bytearray(n*n+1)
    for d in range(n+1, 2*n):
        for z in range(d, n*n+1, d):
            hits[z] = 1
    counts = [sum(hits[x+1:x+h+1]) for x in range(first, first+m)]
    avg = sum(counts)/m
    t = 2*log(m)/avg
    w = [exp(-t*z) for z in counts]
    mean_weight = fsum(w)/m
    rho = [v/mean_weight for v in w]
    a2 = [max(0, 1-z/avg)**2*v for z, v in zip(counts, rho)]
    a = list(map(sqrt, a2))
    assert squared([x-y for x, y in zip(a, a[1:])])/m <= (
        4/avg**2 + t*t*fsum(a2)/m + 1e-12)

    kernel = [2/(s+1)*sin(pi*(j+1)/(s+1))**2 for j in range(s)]
    spread = [sqrt(fsum(k*a2[i-j] for j, k in enumerate(kernel)))
              for i in range(m)]
    assert isclose(squared(spread), fsum(a2), rel_tol=1e-10)
    assert squared([v-spread[i-1] for i, v in enumerate(spread)]) <= (
        4*sin(pi/(2*(s+1)))**2*fsum(a2) + 1e-10)
    freq = [min(i, m-i)/m for i in range(m)]
    energy = [abs(v)**2 for v in hat(spread)]
    assert isclose(fsum(energy), fsum(a2)/m, rel_tol=1e-10)
    high = fsum(v for v, f in zip(energy, freq) if f > 2/s)/fsum(energy)
    assert high <= pi**2/64 + 1e-10
    power = [abs(v)**2 for v in hat(rho)]
    assert isclose(fsum(power), squared(rho)/m, rel_tol=1e-10)
    low = 4/m
    ratio = (fsum(v for v, f in zip(power, freq) if low < f <= 16/s)
             / fsum(v for v, f in zip(power, freq) if f <= low))
    print(n, h, m, s, min(counts),
          *(f"{v:.8f}" for v in (fsum(a2)/m, high, ratio)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable verification.")
    exact()
    print("n H M s min_N tail_energy high_share raw_ratio")
    for args in ((64, 16, 1024, 64), (216, 32, 16384, 128),
                 (811, 64, 65536, 256)):
        diagnostic(*args)
