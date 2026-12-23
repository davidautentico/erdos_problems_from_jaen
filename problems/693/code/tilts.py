"""Finite tests of the score, likelihood comparison and integer moment barrier."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, log, prod


def tilted(hist, base):
    a, b, c = (sum(w * base**i * i**j for i, w in hist.items()) for j in range(3))
    return a, b/a, c/a-(b/a)**2


def score(a, n, small, large):
    # Finite examples use one small prime and a specified list of large primes.
    pattern = [p for p in small if a % p == 0]
    if len(pattern) != 1:
        return 0
    return sum(a % p == 0 and (n < p < 2*n or n < p*pattern[0] < 2*n)
               for p in large)


def period_check():
    n, H = 40, 2
    small, large = (3, 5), (11, 17, 23)
    primes = small+large
    period = prod(primes)
    values = [score(a, n, small, large) for a in range(1, period+1)]
    single = Counter(values)
    observed = Counter(values[i-1]+values[i] for i in range(period))
    # Enumerate only CRT choices of no shift or one selected shift per prime.
    crt = Counter()
    for assignment in product(range(H+1), repeat=len(primes)):
        count = prod(p-H if not i else 1 for p, i in zip(primes, assignment))
        sites = [prod(p for p, j in zip(primes, assignment) if i == j)
                 for i in range(1, H+1)]
        crt[sum(score(a, n, small, large) for a in sites)] += count
    assert observed == crt and sum(crt.values()) == period
    ratio_second = Q(1)
    for p in primes:
        no = Q(p-H, p)**2 / Q(p-1, p)**H
        one = Q(H, p) / Q(p-1, p)**(H-1)
        ratio_second *= no+one
    print("CRT period", period, "histogram", sorted(crt.items()))
    for v in (Q(0), Q(1, 4), Q(1, 2), Q(1)):
        actual = tilted(observed, v)[0]/period
        independent = (tilted(single, v)[0]/period)**H
        assert actual**2 <= ratio_second*(tilted(single, v*v)[0]/period)**H
        print("base and period/independent", v, float(actual/independent))


def moment_check(r, b):
    # Interpolate at zero using 2r+1 sites with spacing b about b^2.
    # This example tests integer moment matching, not the arithmetic mass lemma.
    center = b*b
    grid = range(b-r, b+r+1)
    coefficients = [prod(Q(-j, i-j) for j in grid if i != j) for i in grid]
    assert all(c.denominator == 1 for c in coefficients)
    regular = {i*b: 2*abs(int(c)) for i, c in zip(grid, coefficients)}
    sparse = {i*b: regular[i*b]-int(c) for i, c in zip(grid, coefficients)}
    sparse[0] = 1
    for j in range(2*r+1):
        assert sum(w*comb(i, j) for i, w in regular.items()) == sum(
            w*comb(i, j) for i, w in sparse.items())
    # Reflect the interpolation rule about the center. All odd centered
    # moments agree by symmetry, so this also tests degree 2r+1.
    symmetric = {i*b: regular[i*b]+regular[(2*b-i)*b] for i in grid}
    tails = {i*b: sparse[i*b]+sparse[(2*b-i)*b] for i in grid}
    tails[0] = tails[2*center] = 1
    for j in range(2*r+2):
        assert sum(w*comb(i, j) for i, w in symmetric.items()) == sum(
            w*comb(i, j) for i, w in tails.items())
    mass = sum(regular.values())
    mean = float(tilted(regular, Q(1))[1])
    target = mean**2/(2*log(mass))
    assert (r*b)**2 < target and mean > center/2

    def variance(u):
        weights = [(i, w*exp(-u*i/mean)) for i, w in sparse.items()]
        total = sum(w for _, w in weights)
        mid = sum(i*w for i, w in weights)/total
        return sum((i-mid)**2*w for i, w in weights)/total

    lo, hi = 0., log(mass)
    assert variance(lo) < target < variance(hi)
    for _ in range(50):
        mid = (lo+hi)/2
        if variance(mid) < target:
            lo = mid
        else:
            hi = mid
    print("r b mass crossing scale offset", r, b, mass,
          round(hi, 5), round(hi-r*log(mean)+log(log(mass)), 5))


def primes_below(n):
    sieve = bytearray([1])*n
    for i in range(2, n):
        if sieve[i]:
            yield i
            for j in range(i*i, n, i):
                sieve[j] = 0


def block_check():
    n, H = 16384, 16
    first, M = 3*n*n//4, 2**17
    primes = list(primes_below(2*n))
    small = [p for p in primes if H < p <= 31]
    large = [p for p in primes if p*31 > n]
    # Mark multiples of each eligible prime and each divisor separately.
    length = M+H-1
    large_count = [0]*length
    hits = bytearray(length)
    for p in large:
        for i in range(-first % p, length, p):
            a = first+i
            pattern = [d for d in small if a % d == 0]
            if len(pattern) == 1 and (n < p < 2*n or n < p*pattern[0] < 2*n):
                large_count[i] += 1
    for d in range(n+1, 2*n):
        for i in range(-first % d, length, d):
            hits[i] = 1
    for i in range(length):
        assert large_count[i] <= 2*hits[i]
        if i % 521 == 0:
            assert large_count[i] == score(first+i, n, small, large)
            assert hits[i] == any((first+i) % d == 0 for d in range(n+1, 2*n))
    for label, sequence in (("hit", hits), ("score", large_count)):
        hist = Counter(sum(sequence[i:i+H]) for i in range(M))
        print(label, "empty", hist[0], "of", M)
        for base in (Q(1), Q(1, 2), Q(1, 4)):
            z, mean, var = tilted(hist, base)
            print("base mean variance zero_mass", base, float(mean), float(var),
                  float(hist[0]/z))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    period_check()
    for order in (1, 2, 3):
        for size in (64, 256, 1024):
            moment_check(order, size)
    block_check()
