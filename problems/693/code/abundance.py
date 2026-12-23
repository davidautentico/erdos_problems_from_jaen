"""Finite tests for the long-gap argument. Python 3.9+, assertions enabled."""
from fractions import Fraction
from itertools import combinations, product
from math import lcm, prod


def dist(x, q):
    return min(x % q, -x % q)


def primes(n):
    return [p for p in range(2, n+1) if all(p % j for j in range(2, p))]


def moduli(a):
    if a < 16:
        return [lcm(*range(1, a+1))]
    y = a // (a.bit_length()-1)
    root = 1
    rest = []
    for p in primes(a):
        if p <= y:
            power = p
            while power*p <= a:
                power *= p
            root *= power
        else:
            rest.extend(p*v for v in moduli(a//p))
    return [root] + rest


def gap(a, x, n):
    """Compute nearest hits by cofactor enumeration, including both endpoints."""
    assert all(16*dist(x, q) <= a for q in range(1, a+1))
    first, last = x+a//16+1, x+3*a//16
    hits = set()
    for q in range(1, (x+a)//(n+1)+1):
        for d in range(max(n+1, (x-a+q-1)//q), min(2*n-1, (x+a)//q)+1):
            hits.add(q*d)
    assert not any(first <= h <= last for h in hits)
    left = max(h for h in hits if h < first)
    right = min(h for h in hits if h > last)
    assert n <= left < right <= n*n and right-left >= a//8
    return left, right


def first_good(a):
    # Enumerate allowed residues one prime power at a time. Every modulus
    # dividing the current period already has its final residue.
    threshold = 200*a*a
    best = lcm(*range(1, a+1))
    assert best >= threshold

    def extend(x, period, remaining):
        nonlocal best
        if not remaining:
            if x >= threshold:
                best = min(best, x)
            return
        p = remaining[0]
        v = p
        while v*p <= a:
            v *= p
        new = period*v
        qs = [q for q in range(1, a+1) if new%q == 0 and period%q != 0]
        for residue in {e%v for e in range(-a//16, a//16+1)}:
            z = x + period*((residue-x)*pow(period, -1, v)%v)
            if z < best and all(16*dist(z, q) <= a for q in qs):
                extend(z, new, remaining[1:])

    extend(0, 1, primes(a))
    return best


def scales(a, js, K, sparse=False):
    # Check every pair difference and the split bound in section 2.
    N = {j: Fraction(5, 4)**j for j in js}
    assert K*100 <= a*min(N.values())
    weights = [int(3*a*N[j]/4) for j in js]
    words = []
    for bits in product(range(2), repeat=len(js)):
        base = sum(e*w for e, w in zip(bits, weights))
        # Sample one offset per bit string to force a common residue.
        offsets = [(-base) % K] if sparse else range(K)
        words.extend((bits, base+t) for t in offsets)
    mods = moduli(a)
    def label(z):
        return tuple((z % v)*((16*v+a-1)//a)//v for v in mods)
    bins = {}
    for bits, x in words:
        bins.setdefault(label(x), []).append((bits, x))
    for (bits, x), (other, y) in combinations(words, 2):
        assert x != y
        if bits != other:
            j = max(j for j, u, v in zip(js, bits, other) if u != v)
            assert 7*a*N[j] <= 10*abs(x-y) <= 8*a*N[j]
    checked = varying_pairs = 0
    for group in bins.values():
        for (b, x), (c, y) in combinations(group, 2):
            assert all(16*dist(x-y, q) <= a for q in range(1, a+1))
            checked += 1
            varying_pairs += int(b != c)
        varying = [i for i in range(len(js)) if len({b[i] for b, _ in group}) > 1]
        if varying:
            i = max(varying)
            diffs = {abs(x-y) for (b, x), (c, y) in combinations(group, 2)
                     if b[i] != c[i]}
            assert len(group) <= 2*len(diffs)
        else:
            assert len(group) <= K
    if sparse:
        assert varying_pairs > 0
    return len(words), checked, varying_pairs


def packing():
    # Illustrate the lifting step with a hand-chosen cutoff and r = 5.
    a, T = 70000, 7
    L = lcm(*range(1, T+1))
    ps = [10007, 10009, 10037]
    assert all(a//p in (6, 7) and all(p%j for j in range(2, 101)) for p in ps)
    # Here every t_p is 6. Use child modulus 5, and two residues 0,2.
    assert all(a//p == 6 for p in ps)
    P = prod(ps)
    words = []
    for choices in product((0, 2), repeat=3):
        z = sum(((2*p*y+L)//(2*L))*(P//p)*pow(P//p, -1, p)
                for p, y in zip(ps, choices)) % P
        words.append(z*L)
    for x, y in combinations(words, 2):
        assert any(a//2 < 5*p <= a and 16*dist(x-y, 5*p) > a for p in ps)
    return len(words)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for a in range(1, 257):
        mods = moduli(a)
        assert all(any(v % q == 0 for v in mods) for q in range(1, a+1))
    print("CRT packing size", packing())
    print("Words, same-label pairs, varying-bit collisions")
    print("Full", scales(32, [32, 48, 64, 80], 8))
    print("Sparse", scales(32, [192, 208, 224, 240], lcm(*moduli(32)), True))
    a = 32
    x = first_good(a)
    j = 0
    while Fraction(5, 4)**j < 100*a:
        j += 1
    # Use multiples of a common period to place good points inside one shell.
    period = lcm(*range(1, a+1))
    while a*Fraction(5, 4)**j < 100*period:
        j += 1
    N = Fraction(5, 4)**j
    start = int((7*a*N/10-x)//period)+1
    points = [x+(start+i)*period for i in range(9)]
    assert 7*a*N <= 10*points[0] <= 10*points[-1] <= 8*a*N
    for n in (int(N)+1, int(9*N/8), int(5*N/4)):
        assert N <= n < 5*N/4
        pairs = {gap(a, z, n) for z in points}
        assert len(pairs) == len(points)
        print(n, len(pairs), sorted(r-l for l, r in pairs))
    print("First good x from", 200*a*a, "is", x)
