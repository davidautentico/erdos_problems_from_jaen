"""Small exact checks for the divisor moment and graph obstruction."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod


def levels(a):
    p = 2
    while p*p <= a:
        power = 1
        while a % p == 0:
            power *= p
            a //= p
            yield p, power
        p += 1
    if a > 1:
        yield a, a


def moment(X):
    total = Fraction()
    counted = 0
    for a in range(1, X+1):
        ds = [d for d in range(1, a+1) if a % d == 0]
        pairs = [(u, v) for u, v in combinations(ds, 2) if v <= 2*u]
        total += Fraction(len(pairs)**2, a)
        bins = Counter(d.bit_length() for d in ds)
        assert sum(t*(t-1)//2 for t in bins.values()) <= len(pairs)
        powers = list(levels(a))
        for first, second in product(pairs, repeat=2):
            four = first + second
            variables = [1]*16
            for p, power in powers:
                mask = sum(1 << i for i, d in enumerate(four) if d % power == 0)
                variables[mask] *= p
            assert prod(variables) == a
            assert tuple(prod(v for mask, v in enumerate(variables)
                              if mask & (1 << i)) for i in range(4)) == four
            counted += 1
    return counted, total


def graph(n, H):
    # Check every graph with independence number at most two on n-1 events.
    M = n*n
    ds = list(range(n+1, 2*n))
    events = [{t for t in range(M) if 1 <= (-t) % d <= H} for d in ds]
    mu = sum(Fraction(len(e), M) for e in events)
    if H == n and n >= 6:
        assert mu > 2  # nontrivial right-hand side for the graph inequality
    pairs = list(combinations(range(len(ds)), 2))
    triangles = [sum(1 << pairs.index(edge) for edge in combinations(triple, 2))
                 for triple in combinations(range(len(ds)), 3)]
    joint = [Fraction(len(events[i] & events[j]), M) for i, j in pairs]
    checked = 0
    for mask in range(1 << len(pairs)):
        if all(mask & tri for tri in triangles):
            delta = sum(w for i, w in enumerate(joint) if mask & (1 << i))
            assert 2*delta >= mu*mu/2-mu
            checked += 1
    return checked


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cases, value = moment(512)
    print("Reconstructed tuples", cases)
    print("S2(512), rounded", round(float(value), 6))
    print("Graph and length combinations", sum(graph(n, H) for n in range(4, 8) for H in (1, n)))
