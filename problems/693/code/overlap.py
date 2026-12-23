"""Exact finite checks for overlap.md and projected.md. Run without -O."""

from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod


# Candidate words found with search_overlap.cpp, decoded left to right.
CASES = (
    (169, 192, 14, 1,
     "0010011010010010000101100111000001001010110001101010001000100111"
     "0001001001001001101000101101000001100100010010100110001010001100"
     "0100100010111000000000000001110010001100011000000100110100100011"
     "0011000111010"),
    (216, 120, 8, 2,
     "1000011100010110001001010010010010011100100110100000000111001001"
     "100011101010010101100000101100011000111000110010101100101010011"),
)


def hit_bits(n, lo, hi):
    return [int(any(z % d == 0 for d in range(n+1, 2*n)))
            for z in range(lo, hi+1)]


def position_data(bits, h, q, first):
    # Directly count each one-position and two-position product,
    # including the diagonal, with no wrap-around.
    return tuple(sum(bits[x+i]*bits[x+j]
                     for x in range((a-first) % q, len(bits)-h+1, q))
                 for a in range(q) for i in range(h) for j in range(i, h))


def histogram(bits, h):
    return Counter(sum(bits[x:x+h]) for x in range(len(bits)-h+1))


def variance(counts, base):
    raw = [sum(v * j**k * base**j for j, v in counts.items()) for k in range(3)]
    return raw[2]/raw[0] - (raw[1]/raw[0])**2


def uniform_bound(counts):
    # For every positive base the variance is a weighted average
    # of the ratios conditioned on the sum of two independent counts.
    num, den = Counter(), Counter()
    for i, u in counts.items():
        for j, v in counts.items():
            num[i+j] += (i-j)**2 * u*v
            den[i+j] += 2*u*v
    return max(F(num[k], den[k]) for k in den)


def check_cases():
    for n, m, h, q, word in CASES:
        first = n*n+1-m-h
        assert first*2 >= n*n and set(word) == set("01")
        original = hit_bits(n, first+1, n*n)
        alternate = list(map(int, word))
        assert len(alternate) == len(original) == m+h-1
        assert original[:h] == alternate[:h] and original[-h:] == alternate[-h:]
        assert position_data(original, h, q, first) == position_data(alternate, h, q, first)
        a, b = histogram(original, h), histogram(alternate, h)
        mean = F(sum(j*v for j, v in a.items()), m)
        assert a[0] == 0 and b[0] == 1
        assert variance(a, F(1)) == variance(b, F(1))
        # 5/2 < e < 3 gives 4 < log(m) < 6.
        assert 3**4 < m < F(5, 2)**6
        bound = uniform_bound(a)
        witness = variance(b, F(1, 3))
        assert bound < mean**2/12 < mean**2/8 < witness
        print("Full hits", n, "classes", q, "mean", mean,
              "all-base upper bound", bound, "alternative at 1/3", witness)
        if q == 2:
            windows = [[sum(bits[j:j+h]) for j in range(m)]
                       for bits in (original, alternate)]
            assert first + windows[1].index(0) == 46576
            even, other = (Counter(row[first % 2::2]) for row in windows)
            size = sum(even.values())
            assert size == 60 and 3**3 < size < F(5, 2)**5
            for hist in (even, other):
                assert F(sum(k*v for k, v in hist.items()), size) == F(203, 60)
            assert uniform_bound(even) == F(104, 101) < F(203, 60)**2/10
            assert variance(other, F(1, 3)) == F(129113, 60516) > F(203, 60)**2/6
            print("Even class", size, "starts, comparison zero at 46576")


def check_trades():
    # Place the same background in two separated tiles whose starting
    # indices are congruent modulo q. The endpoints are kept fixed.
    checks = 0
    for q in (1, 2, 3, 5):
        h, size = 8, 53
        template = [(7*i % 17) < 5 for i in range(size)]
        for lag in range(1, h):
            for shift in range(q):
                v = [0]*shift + template*(q+1)
                i = shift+2*h
                j = i+size*q
                v[i], v[i+lag], v[j], v[j+lag] = 1, 0, 0, 1
                before = position_data(v, h, q, 0)
                v[i], v[i+lag], v[j], v[j+lag] = 0, 0, 1, 1
                after = position_data(v, h, q, 0)
                diff = tuple(a-b for a, b in zip(after, before))
                expected = tuple(int(t-s == lag and (a+s-i) % q == 0)
                                 for a in range(q) for s in range(h) for t in range(s, h))
                assert diff == expected
                checks += 1
    print("Unit pair corrections", checks)


def check_count_law():
    for p in (41, 97, 191):
        for beta in (F(1, 4), F(2, 7), F(1, 3)):
            v = p*beta
            w = v+1-beta
            a = int(w)
            theta = w-a
            mass = {a: v*(1-theta)/a, a+1: v*theta/(a+1)}
            mass[0] = 1-sum(mass.values())
            assert min(mass.values()) >= 0
            assert mass[0] == 1-v/w-v*theta*(1-theta)/(a*(a+1)*w)
            assert sum(k*u for k, u in mass.items()) == v
            assert sum(k*(k-1)*u for k, u in mass.items()) == p*(p-1)*beta**2
    print("Exchangeable tile laws", 9)


def positive_definite(matrix):
    # Sylvester's criterion via exact symmetric elimination.
    while matrix:
        pivot = matrix[0][0]
        if pivot <= 0:
            return False
        matrix = [[value-row[0]*col/pivot for value, col in zip(row[1:], matrix[0][1:])]
                  for row in matrix[1:]]
    return True


def check_projection():
    n, h = 216, 64
    lo = n*n//2
    primes = [p for p in range(n+1, 2*n)
              if all(p % d for d in range(2, isqrt(p)+1))]
    bits = [int(any(z % p == 0 for p in primes)) for z in range(lo+1, n*n+1)]
    counts = [sum(bits[x:x+h]) for x in range(len(bits)-h+1)]
    mu = F(sum(counts), len(counts))
    var = sum((x-mu)**2 for x in counts) / len(counts)
    # A rational basis for the span of the constant and frequencies with
    # prime denominators 2, 3, 5 and 7. These are illustrative cutoffs.
    basis = [(1, 0)] + [(q, a) for q in (2, 3, 5, 7) for a in range(q-1)]
    modulus = prod((2, 3, 5, 7))
    freq = Counter()
    energy = Counter()
    for j, y in enumerate(counts):
        r = (lo+j) % modulus
        freq[r] += 1
        energy[r] += (y-mu)**2
    for sign in (-1, 1):
        matrix = [[sum(var*freq[r]/5 + sign*(energy[r]-var*freq[r])
                       for r in freq if r % q == a and r % b == c)
                   for b, c in basis] for q, a in basis]
        assert positive_definite(matrix)
    print("Projection dimension", len(basis), "starts", len(counts),
          "relative second moment deviation below 1/5")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable all assertions.")
    check_cases()
    check_trades()
    check_count_law()
    check_projection()
