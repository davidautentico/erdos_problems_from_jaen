"""Finite diagnostics for proofs/robust.md. Python 3.10+, standard library and local check.py."""
from decimal import Decimal as Real, localcontext
from fractions import Fraction as F
from math import comb, factorial
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O")


def cutoff():
    # A rational lower bound on exp(24) and an upper bound on sqrt(48).
    l = 48
    exp24 = sum(F(24**i, factorial(i)) for i in range(70))
    assert 7**2 > l
    assert exp24 > 10**5 * 8 * l**2 * 7
    assert 96 * l**3 * 7 * 8 < exp24
    assert F(1, 2) - F(2, l) - F(1, l**2) > F(45, 100)
    assert (182 + F(40, l**2)) / 64 < 4
    assert 40 < 4 * 12
    assert F(200, 99) + 1 / exp24 < F(21, 10)
    assert F(40, 8 * l**5) + 11 / exp24 < 1
    assert 1 + 6 * F(21, 10) < 96 // 6
    print("Scalar comparisons at L = 48 passed")


def tail(weights, denominator, disagreements, threshold):
    """Integer convolution for independent bits, truncated above threshold.

    Each key starts in agreement or disagreement with a fixed target.
    A flip has probability 1/denominator.
    """
    counts = [1] + [0] * threshold
    for m, different in zip(weights, disagreements, strict=True):
        bad = denominator - 1 if different else 1
        counts = [(denominator - bad) * n + (bad * counts[i-m] if i >= m else 0)
                  for i, n in enumerate(counts)]
    return F(sum(counts), denominator**len(weights))


def exceptional():
    # Test the worst orientation and mixed orientations. The rational
    # comparison (1-p/6)^k is slightly stricter than exp(-pk/6).
    cases = 0
    for d, k in product((8, 11, 16, 32), range(1, 129)):
        bound = (1 - F(1, 6*d))**k
        for pairs in range(k//2 + 1):
            weights = [2]*pairs + [1]*(k-2*pairs)
            n = len(weights)
            worst = tail(weights, d, [False]*n, k//(4*d))
            mixed = tail(weights, d, [i % 3 == 2 for i in range(n)], k//(4*d))
            assert mixed <= worst <= bound
            cases += 2
    # If all positions share a single key the exponential estimate fails:
    # 7/8 > 1/2 > exp(-128/48).
    assert tail([128], 8, [False], 4) == F(7, 8)
    print("Exceptional tails", cases, "and a failing multiplicity control")


def ordinary():
    cases = 0
    for d, r in product((8, 11, 16, 32), range(1, 7)):
        k, p = 4*d*r, F(1, d)
        for m in ((45*k+99)//100, k//2, k):
            prob = tail([1]*m, d, [True]*m, r)
            # Direct binomial enumeration, independently of convolution.
            assert prob == sum(comb(m, i)*(1-p)**i*p**(m-i) for i in range(r+1))
            assert prob <= (p+p*p)**m * p**(-2*r)
            cases += 1
    # Replacing independent flips by one shared flip breaks the bound.
    p = F(1, 8)
    assert (p+p*p)**16 * p**-2 < tail([16], 8, [True], 1)
    print("Ordinary tails", cases, "and a failing independence control")


def digits():
    # Enumerate base-6 carries. The composite base also tests steps which
    # share a factor with the base without being divisible by the base.
    base, length, k = 6, 6**3, 5
    count = 0
    for d in range(1, (length-1)//(k-1)+1):
        place = 1
        while d % (base*place) == 0:
            place *= base
        for a in range(length - (k-1)*d):
            step = (d//place) % base
            assert step and all(((a+j*d)//place) % base == (a//place+j*step) % base
                                for j in range(k))
            count += 1
    print("Digit paths", count)



def anchored():
    # Use the dyadic shell variant and small parameters from check.py.
    from check import K, LAM, Q, N, label
    bases = (Q, N)

    def inputs(coords):
        # The lower digits change a coordinate by less than 1/Q.
        return sum(int(Q * z) * Q**i for i, z in enumerate(coords))

    def cell(x):
        return int(x * K**5 * LAM), label(x * LAM % 1)

    def word(a, d):
        return tuple(tuple(cell(F((a + j*d) % b, b)) for b in bases) for j in range(K))

    radius = F(1, 10 * LAM * K**12)
    z = F(1, 97)
    rotations = 0
    a = inputs([z, z])
    for h in (3, 5):
        for j in range(h):
            u = (z + F(j, h)) % 1
            assert radius < u < 1-radius and cell(u-radius) == cell(u+radius)
        # One representative per projective line, with nonzero anchor index.
        seen = set()
        for v in [(1, j) for j in range(h)] + [(0, 1)]:
            d = inputs([F(t, h) for t in v])
            labels = word(a - d, d)
            assert labels[1] == word(a, 0)[0]
            other = set(labels) - {labels[1]}
            assert len(other) == h - 1 and other.isdisjoint(seen)
            seen.update(other)
        words = set()
        for v in product(range(h), repeat=2):
            if not any(v):
                continue
            d = inputs([F(t, h) for t in v])
            labels = word(a, d)
            assert labels[h:] == labels[:-h] and len(set(labels)) == h
            assert len({tuple(y[0] for _, y in pair) for pair in labels}) == h
            words.add(labels)
        assert len(words) == h**2 - 1
        rotations += len(words)

    def bands(m, center, size=3):
        return tuple(int(sum((Q * (F(LAM * (a + j*m*Q), b) % 1) - c)**2
                             for b, c in zip(bases, center))) for j in range(size))

    limit = int(Q*radius/(4*K))
    samples = list(range(1, 101)) + [limit]
    assert limit > 100 and F(K, Q) < radius
    for m in samples:
        assert len(set(word(a, m*Q))) == 1
    for center in [(0, 0), (F(Q, 7), F(Q, 3)), (Q, Q)]:
        paths = [bands(m, center, K) for m in samples]
        for column in list(zip(*paths))[1:]:
            assert max(column.count(b) for b in set(column)) <= 2
        triples = [path[:3] for path in paths]
        assert len(set(triples)) == len(samples) and len({t[0] for t in triples}) == 1
        for m, (u, v, w) in zip(samples, triples):
            assert abs(u - 2*v + w - 2*(LAM*m)**2) < 2
    print("Anchored rotating words", rotations, "and confined steps", len(samples))


def table():
    # Illustrations at real L, not interval certificates or integer k.
    print("L    p_min       b/L         b/(2L)")
    with localcontext() as ctx:
        ctx.prec = 48
        for x in (48, 64, 128, 256, 4096):
            l = Real(x)
            p = 96 * l**3 * l.sqrt() * (-l/2).exp()
            b = (Real("0.5") - 2/l - 1/l**2) * (-(p+p*p).ln()) + p/2*p.ln()
            print(f"{x:<4} {p:.4E} {b/l:.8f}  {b/(2*l):.8f}")


if __name__ == "__main__":
    cutoff()
    exceptional()
    ordinary()
    digits()
    anchored()
    table()
