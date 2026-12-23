"""Finite checks for the cofactor, tilted moment, sparse sieve and lift notes.

All assertions use integers or rational numbers. The input sizes illustrate
individual steps and are not proposed thresholds for any asymptotic result.
"""

from collections import Counter
from fractions import Fraction as F
from math import comb, gcd, isqrt, lcm, prod


def primes(q):
    return [p for p in range(2, q + 1)
            if all(p % j for j in range(2, isqrt(p) + 1))]


def witnesses(x, h, pool):
    return [p for p in pool if 1 <= (-x) % p <= h]


def period(h, pool):
    counts = Counter({0: 1})
    for p in pool:
        assert p > h
        new = Counter()
        for j, v in counts.items():
            new[j] += v * (p - h)
            new[j + 1] += v * h
        counts = new
    assert sum(counts.values()) == prod(pool)
    return counts


def tilted(counts, base):
    # Nonintegral powers of Fraction would silently switch to floats.
    assert base == 1 or all(isinstance(j, int) for j in counts)
    raw = [sum(v * (base if base == 1 else base**j) * j**k for j, v in counts.items())
           for k in range(3)]
    mean = raw[1] / raw[0]
    return raw[0] / sum(counts.values()), mean, raw[2] / raw[0] - mean**2


def check_period():
    q, h = 41, 16
    pool = [p for p in primes(q) if 4*p > 3*q]
    model = period(h, pool)
    actual, odds = Counter(), Counter()
    for x in range(prod(pool)):
        found = witnesses(x, h, pool)
        actual[len(found)] += 1
        odds[sum(F(p, p-h) for p in found)] += 1
    assert actual == model
    w = sum(F(h, p-h) for p in pool)
    assert tilted(odds, F(1))[1:] == (w, w)
    for base in (F(1), F(3, 4), F(1, 8)):
        probs = [h * base / (p-h+h*base) for p in pool]
        assert tilted(model, base) == (
            prod((p-h+h*base)/p for p in pool),
            sum(probs), sum(v*(1-v) for v in probs))
    print("Period", prod(pool), sorted(actual.items()))


def cardinal(nodes, i, x):
    return prod(F(x-y, nodes[i]-y) for j, y in enumerate(nodes) if j != i)


def move_to_zero(actual, model, nodes, copies):
    # Interpolate the difference of the block and the period, add zeros,
    # round down, and restore the missing moments on consecutive sites.
    n = sum(actual.values())
    counts = {x: F(n * v, sum(model.values())) for x, v in model.items() if x}
    counts[0] = copies
    residual = {x: actual[x] - v for x, v in counts.items()}
    for i, site in enumerate(nodes):
        counts[site] += sum(v * cardinal(nodes, i, x) for x, v in residual.items())
    assert set(actual) <= set(counts) and min(counts.values()) >= 0
    rounded = {x: int(v) for x, v in counts.items()}
    grid = range(nodes[len(nodes)//2], nodes[len(nodes)//2]+len(nodes))
    for i, site in enumerate(grid):
        extra = sum((v-int(v)) * cardinal(grid, i, x) for x, v in counts.items())
        assert extra.denominator == 1
        rounded[site] += int(extra)
    assert min(rounded.values()) >= 0 and rounded[0] == copies
    for j in range(len(nodes)):
        assert sum((v-actual[x]) * comb(x, j) for x, v in rounded.items()) == 0
    return rounded


def hermite(d, x, variance):
    prev, cur = 0, 1
    for j in range(d):
        prev, cur = cur, x*cur - j*variance*prev
    return cur


def check_block():
    n, q, h = 65536, 240, 118
    pool = [p for p in primes(q) if 4*p > 3*q]
    actual = Counter(len(witnesses(x, h, pool)) for x in range(n*q, n*q+n))
    model = period(h, pool)
    _, mu, var = tilted(model, F(1))
    d = 2
    nodes = [int(mu)+j*2 for j in range(-d, d+1)]
    variants = [move_to_zero(actual, model, nodes, v) for v in (0, 8)]
    for counts in [actual, model] + variants:
        square = sum(v * hermite(d, j-mu, var)**2 for j, v in counts.items())
        assert counts[0] * hermite(d, -mu, var)**2 <= square
    assert tilted(variants[0], F(1)) == tilted(variants[1], F(1))
    print("Matched through degree", 2*d, "zero counts", actual[0], 0, 8)
    for base in (F(1), F(1, 2), F(1, 4)):
        print("Base", base, "variances (block, period, zero-free, added zeros)",
              *(round(float(tilted(c, base)[2]), 6) for c in [actual, model]+variants))


def check_hits():
    # Compare marking multiples with trial division and prime certificates.
    n, h = 64, 8
    block_count = 0
    for q in range(1, 3*n):
        lo, hi = q*n+1, (q+1)*n+h
        positions = {z for d in range(n+1, 2*n)
                     for z in range((-lo) % d + lo, hi, d)}
        assert positions == {z for z in range(lo, hi)
                             if any(z % d == 0 for d in range(n+1, 2*n))}
        pool = [p for p in primes(q) if 4*p > 3*q]
        for x in range(q*n, (q+1)*n):
            if q <= 2*h-3:
                assert any(x+i in positions for i in range(1, h+1))
            else:
                for p in witnesses(x, h, pool):
                    assert x+(-x) % p in positions
                    assert n < (x+(-x) % p)//p < 2*n
        block_count += 1
    print("Checked blocks", block_count)


def check_sieves():
    n, q, h = 1000003, 12000, 2500
    small = [5, 7, 11, 13]
    modulus = prod(small)
    starts = range(q*n, (q+1)*n, modulus)
    bins = {}
    for i in range(1, h+1):
        factors = [p for p in small if (starts[0]+i) % p == 0]
        if len(factors) == 2:
            bins.setdefault(prod(factors), []).append(i)
    b = max(bins, key=lambda a: len(bins[a]))
    positions = bins[b]
    pool = [p for p in primes(q//b) if 7*q < 10*p*b <= 8*q]
    assert pool and set(pool).isdisjoint(small)
    tables = {p: Counter(i % p for i in positions) for p in pool}
    # Compute the large sieve left side two ways, using orthogonality.
    energy = sum(p*sum(v*v for v in tables[p].values()) - len(positions)**2
                 for p in pool)
    assert energy == sum(p*((i-j) % p == 0)-1
                         for p in pool for i in positions for j in positions)
    missing = sum(F(1, p) for p in pool for a in range(p)
                  if 2*p*tables[p][a] < len(positions))
    assert missing * len(positions)**2 <= 4*energy
    total, deficient = 0, []
    for x in starts:
        score = sum(tables[p][-x % p] for p in pool)
        hits = [(i, p) for p in pool for i in positions if (x+i) % p == 0]
        assert score == len(hits)
        for i, p in hits:
            assert (x+i) % (b*p) == 0 and n < (x+i)//(b*p) < 2*n
        total += score
        if not score:
            deficient.append(x)
    assert total and len(deficient) >= 2
    # Pair collisions counted by residue class and by nonzero difference.
    for p in pool:
        counts = Counter(x % p for x in deficient)
        assert all(tables[p][-a % p] == 0 for a in counts)
        assert sum(v*(v-1) for v in counts.values()) == sum(
            i != j and (i-j) % p == 0 for i in deficient for j in deficient)
    for j, x in enumerate(deficient):
        for y in deficient[:j]:
            assert prod(p for p in pool if (x-y) % p == 0) <= x-y < n
    print("Sieve sample", len(starts), len(positions), len(pool), total, len(deficient))


def check_lifts():
    cases = 0
    for n in (10001, 11112, 12345):
        for h in range(3, 50):
            d = h-1
            r = n//(2*d)+1
            r += 1-r % 2
            m = d*r*(r+2)
            a = d*r*(-pow(r, -1, r+2) % (r+2))-1
            assert lcm(d*r, d*(r+2)) == m
            assert all(gcd(a+i, m) < n for i in range(1, h+1))
            for y in (a, a+m):
                assert any((y+i) % f == 0 and n < f < 2*n
                           for i, f in [(1, 2*d*r), (h, 2*d*(r+2))])
            for z in range(1, d):
                u = n//(2*z)+1
                u += 1-u % 2
                assert z*u*(u+2) > m
            cases += 1
    print("Parity examples", cases)


def check_progressions():
    # Independently solve the three simultaneous congruences by scanning
    # a full period in the progression index. Test both shift signs.
    tested = 0
    for step in (1, 2, 6, 8, 15, 25):
        for d, e in ((11, 13), (13, 11), (17, 19), (11*13, 17)):
            for b in (100, 117, 129):
                for i, j in ((1, 4), (5, 2), (3, 5)):
                    c, a = b+i, i-j
                    h = (c-a)*pow(e, -1, step) % step if step > 1 else 0
                    inv = pow(d, -1, step*e)
                    phase = (F(a*inv, step*e) + F(h*inv, step)) % 1
                    ws = [w for w in range(c, c+step*d*e, step)
                          if w % d == 0 and (w-a) % e == 0]
                    assert len(ws) == 1 and F(ws[0], step*d*e) % 1 == phase
                    tested += 1
    print("Progression phases", tested)


def check_erasure():
    # A finite overlap check. This marking is illustrative and deterministic.
    n, h = 301, 7
    valid = set(range(n, n*n+1))
    marked = set(range(n+103, n*n+1, 127))
    hit = {z for d in range(n+1, 2*n)
           for z in range(d, n*n+h+1, d)}
    erased = {x+i for x in marked for i in range(1, h+1)}
    window = {x: sum(x+i in hit for i in range(1, h+1)) for x in valid}
    remaining = hit - erased
    modified = {x: sum(x+i in remaining for i in range(1, h+1)) for x in valid}
    for step in range(1, 10):
        for start in range(n, n+step):
            sample = range(start, n*n+1, step)
            changes = sum(window[x] != modified[x] for x in sample)
            marks = [sum(x+j in marked for x in sample) for j in range(1-h, h)]
            assert changes <= sum(marks)
            assert all(modified[x] == 0 for x in sample if x in marked)
            assert min(marks)*254 >= len(sample) and max(marks)*127 <= 2*len(sample)
    print("Marked starts", len(marked), "changed windows",
          sum(window[x] != modified[x] for x in valid))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all assertions are enabled.")
    check_period()
    check_block()
    check_hits()
    check_sieves()
    check_lifts()
    check_progressions()
    check_erasure()
