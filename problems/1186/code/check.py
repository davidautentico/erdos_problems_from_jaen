"""Finite diagnostics for the proof, using exact arithmetic. Run without -O."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

# Small k with a deliberately large prime to make tiny boxes observable.
K, H, D, Q = 7, 2, 2, 2**61 - 1
N, LAM = Q**D, 4
RNG = Random(1186)


def label(z):
    """Refine each coarse half by dyadic shells cut into k^4 pieces."""
    coarse, fraction = divmod(z * K**3, 1)
    right = fraction >= Fraction(1, 2)
    distance = min(fraction, 1 - fraction) / K**3
    scale = distance + Fraction(1, N)
    # Right half uses the opposite endpoint convention in distance.
    units = scale * N
    power = 1 << (int(units).bit_length() - 1)
    if right and units == power and power > 1:
        power //= 2
    slot = units * K**4 / power
    index = -(-slot // 1) - 1 if right else slot // 1
    return coarse, right, power, index


def geometry(a, d):
    terms = [(a + j*d) % N for j in range(K)]
    assert len(set(terms)) == K
    x = [tuple(Fraction(n % b, b) for b in (Q, N)) for n in terms]
    y = [tuple(z * LAM % 1 for z in v) for v in x]
    words = [(tuple(int(z * K**5 * LAM) for z in u),
              tuple(label(z) for z in v)) for u, v in zip(x, y)]
    boxes = [tuple(i[0] for i in b) for _, b in words]
    for i in range(K):
        for j in range(i):
            assert max(abs(u-v)*Q for u, v in zip(y[i], y[j])) >= 1
    centers = {b: tuple(RNG.randrange(Q) for _ in range(D)) for b in sorted(set(boxes))}
    norms = [sum((Q*z-c)**2 for z, c in zip(v, centers[b])) for v, b in zip(y, boxes)]
    if len(set(boxes)) == 1:
        for axis in zip(*y):
            assert all(w - 2*v + u == 0 for u, v, w in zip(axis, axis[1:], axis[2:]))
        second = [w - 2*v + u for u, v, w in zip(norms, norms[1:], norms[2:])]
        assert len(set(second)) == 1 and second[0] > 0
        assert max(Counter(map(int, norms)).values()) <= 2
    gaps = [(i-j, j) for i in range(K) for j in range(i) if words[i] == words[j]]
    if not gaps:
        return "distinct"
    h, j = min(gaps)
    t = []
    for r, b in enumerate((Q, N)):
        u = x[j+h][r] - x[j][r]
        assert y[j+h][r] - y[j][r] == LAM*u
        value = Fraction(h*d, b) - u
        assert value.denominator == 1
        t.append(int(value) % h)
    assert gcd(h, *t) == 1
    s = h // gcd(h, *(LAM*z for z in t))
    if s == 1:
        assert len(set(boxes)) == 1
        return "confined repeat"
    assert s > H
    assert all((i-j) % s == 0 for i in range(K) for j in range(i) if boxes[i] == boxes[j])
    return "rotating repeat"


def check_geometry():
    counts = Counter()
    for h in range(1, K):
        for sign in (-1, 1):
            # Force an approximate return at h. Include exact cut hits.
            d = sign * pow(h, -1, Q) * Q % N
            for a in [0, -d, -3*d, -6*d] + [RNG.randrange(N) for _ in range(40)]:
                counts[geometry(a, d)] += 1
    for _ in range(100):
        counts[geometry(RNG.randrange(N), RNG.randrange(1, N))] += 1
    assert len(counts) == 3
    print("Geometry", dict(counts))


def check_averaging():
    n, m, k = 101, 9, 3
    limit = (m-1)//(k-1)
    inside = [(a, d) for d in range(1, limit+1) for a in range(m-(k-1)*d)]
    hosts = [(a, t) for t in range(1, n) if all(gcd(t, j) == 1 for j in range(1, limit+1))
             for a in range(n-(m-1)*t)]
    mult = Counter((a+t*i, t*j) for a, t in hosts for i, j in inside)
    assert max(mult.values()) <= m-k+1
    minimum = min(sum(len(set(bits[a:a+k*d:d])) == 1 for a, d in inside)
                  for bits in product(range(2), repeat=m))
    assert minimum == 1
    print("A(9;3)", minimum, "hosts", len(hosts), "max multiplicity", max(mult.values()))


if __name__ == "__main__":
    check_geometry()
    check_averaging()
