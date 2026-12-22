"""Exact minimum covers for primitive prime cutoffs on smooth blocks."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd
from joint_test import layers, rank


def graphs(h, primes):
    edges = layers(h)
    triples = sorted(t for p in primes for t in edges[p])
    for i in range(len(primes)):
        yield tuple(t for t in triples if all(
            all((x // gcd(*t)) % q for x in t) for q in primes[i+1:]))


def choices(edges):
    if not edges:
        yield frozenset()
        return
    for v in edges[0]:
        child = tuple(t for t in edges if v not in t)
        if rank(child) + 1 == rank(edges):
            for s in choices(child):
                yield s | {v}


@lru_cache(300000)
def extrema(edges):
    if not edges:
        return 0, 0, 0
    degree = Counter(v for t in edges for v in t)
    pivot = min(edges, key=lambda t: sum(degree[v] > 1 for v in t))
    best = len(edges) + 1
    for v in pivot:
        n, every, some = extrema(tuple(t for t in edges if v not in t))
        if n + 1 < best:
            best, forced, possible = n + 1, every | (1 << v), some | (1 << v)
        elif n + 1 == best:
            forced &= every | (1 << v)
            possible |= some | (1 << v)
    return best, forced, possible


def solver(edges):
    """Return a cost function for edges left after choosing v (zero for no choice)."""
    inc = {}
    for i, t in enumerate(edges):
        for v in t:
            inc[v] = inc.get(v, 0) | (1 << i)

    @lru_cache(None)
    def solve(mask):
        if not mask:
            return 0
        bestkey = (4, 0)
        remaining = mask
        while remaining:
            bit = remaining & -remaining
            remaining -= bit
            t = edges[bit.bit_length()-1]
            opts = [v for v in t if inc[v] & mask != bit]
            if not opts:
                return 1 + solve(mask - bit)
            if len(opts) == 1:
                return 1 + solve(mask & ~inc[opts[0]])
            key = len(opts), -sum((inc[v] & mask).bit_count() for v in opts)
            if key < bestkey:
                bestkey, use = key, opts
        return 1 + min(solve(mask & ~inc[v]) for v in use)

    return lambda v: solve(((1 << len(edges)) - 1) & ~inc.get(v, 0))


def stages():
    for h, p, v, count, m, cost in ((162,5,36,2,7,8), (175,7,96,5,13,10)):
        edges = layers(h)
        a = tuple(t for q in edges if q < p for t in edges[q])
        b = a + tuple(edges[p])
        opt = set(choices(a))
        assert len(opt) == count and rank(a) == m and all(v in c for c in opt)
        price = solver(b)
        assert price(0) == price(v) == m + 6
        assert solver(tuple(edges[p]))(0) == cost
        assert all(solver(tuple(t for t in b if c.isdisjoint(t)))(0) == 7 for c in opt)
        print('stage', p, 'height', h, 'standalone, fixed, net', cost, 7, 6)


def check():
    base = list(graphs(112, (2, 3, 5, 7, 11)))[2:]
    assert base == list(graphs(119, (2, 3, 5, 7, 11)))[2:]
    A, B, C = families = [set(choices(g)) for g in base]
    assert list(map(len,base)) == [46,60,65]
    assert [rank(g) for g in base] == [13, 14, 15]
    assert list(map(len, families)) == [333, 207, 18]
    assert [sum(a <= b for a in X for b in Y)
            for X, Y in ((A, B), (B, C), (A, C))] == [63, 18, 0]
    a = frozenset((6,9,12,16,18,20,28,30,32,33,36,40,42))
    assert a in A and (a - {9}) | {8,10,84} in C
    assert all(not a.isdisjoint({9,24}) for a in A)
    assert all(c.isdisjoint({9,24}) for c in C)
    new = tuple(t for t in base[2] if t not in base[0])
    assert rank(new) == 8
    costs = Counter(rank(tuple(t for t in new if a.isdisjoint(t))) for a in A)
    assert costs == {3:124, 4:152, 5:53, 6:4}
    print('5 to 11', Q(16,77)*(Q(1,112)-Q(1,120)), costs)
    total = 0
    for lo, hi in ((135,144),(144,150),(150,160),(160,162),(162,180)):
        pair = list(graphs(lo, (2,3,5)))[1:]
        assert pair == list(graphs(hi-1, (2,3,5)))[1:]
        old, new = map(extrema, pair)
        lost = [v for v in range(1, hi) if (old[1] & ~new[2]) >> v & 1]
        print(lo, hi, old[0], new[0], lost)
        assert lost == ([60] if lo < 162 else [36,60])
        if lo == 162:
            witness = {6,12,16,30,32,36,50,54,60,72}
            assert len(witness) == old[0] and all(witness.intersection(t) for t in pair[0])
            witness.update({10,15,20,48})
            assert len(witness) == new[0]+1 and all(witness.intersection(t) for t in pair[1])
            forbid = tuple(tuple(x for x in t if x not in lost) for t in pair[0])
            assert extrema(forbid)[0] == old[0] + 2
            residual = tuple(t for t in pair[1] if set(lost).isdisjoint(t))
            assert 2 + extrema(residual)[0] == new[0] + 1
        total += len(lost)*(Q(1,lo)-Q(1,hi))
    print('3 to 5', Q(4,15)*total)
    for lo, hi in ((324,360),(360,375),(375,384)):
        pair = list(graphs(lo, (2,3,5)))[1:]
        assert pair == list(graphs(hi-1, (2,3,5)))[1:]
        a,b = pair
        m,n = 15 + (lo >= 360), 18 + (lo >= 360)
        price = solver(b)
        assert solver(a)(0) == m and price(0) == n
        for v in (12,32,144):
            assert solver(tuple(tuple(x for x in t if x != v) for t in a))(0) > m
            assert price(v) == n
        total += 3*(Q(1,lo)-Q(1,hi))
    print('3 to 5 with triple excess', Q(4,15)*total)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    stages()
    check()
