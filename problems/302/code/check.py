"""Exact bounds on exponents and finite sanity checks. Python 3.9+."""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
from math import gcd


def log_interval(x):
    """Bound log(x) via the atanh series and a geometric tail."""
    t = (x - 1) / (x + 1)
    assert abs(t) < 1
    s = 2 * sum(t**i / i for i in range(1, 41, 2))
    error = 2 * abs(t)**41 / (41 * (1 - t*t))
    return s - error, s + error


def exponents():
    q, d = F(655, 1000), F(112, 100)
    a = 3 * (1 - q*q) - F(1, 2000)
    b = 1 - q**3 - F(1, 2000)
    c = a + 3*d*log_interval(q)[0]
    rare = d*log_interval(d)[0] - d + 1
    assert 0 < b < F('0.72') and c > 0
    assert b+c > F('1.0092') and rare > F('0.00692')
    assert F('0.99')*F('0.0069') > F(1, 150)
    print("B+C, rare exponent (rounded)", float(b+c), float(rare))


def triples(n, cutoff):
    for v in range(2, cutoff+1):
        for u in range(1, v):
            if gcd(u, v) == 1:
                for d in range(1, n//(v*(u+v))+1):
                    yield (d*u*v, d*u*(u+v), d*v*(u+v))


def maximum(vertices, edges):
    @lru_cache(None)
    def cover(active):
        if not active:
            return 0
        return 1 + min(cover(tuple(e for e in active if x not in e))
                       for x in active[0])
    return len(vertices) - cover(tuple(edges))


def check(n):
    vertices = range(1, n+1)
    direct = [(a,b,c) for a,b,c in combinations(vertices, 3) if a*(b+c) == b*c]
    assert sorted(triples(n, n)) == direct
    for r in (2, 4, 8):
        edges = [e for e in direct if e[2]//gcd(e[1], e[2]) <= r]
        assert sorted(triples(n, r)) == edges
        rough, smooth = [], []
        for x in vertices:
            t = x
            for i in range(2, 2*r+1):
                while t % i == 0:
                    t //= i
            if t == x:
                rough.append(x)
            if t == 1:
                smooth.append(x)
        prev = total = 0
        for i, s in enumerate(smooth):
            now = maximum(smooth[:i+1], [e for e in edges if e[2] <= s and e[2] in smooth])
            assert now - prev in (0, 1)
            total += (now - prev)*sum(t*s <= n for t in rough)
            prev = now
        assert total == maximum(vertices, edges)
    optimum = maximum(vertices, direct)
    # Test the inclusion-exclusion encoding at tractable sizes.
    if n <= 24:
        base = 2**(n+1)
        z = 0
        for size in range(len(direct)+1):
            for family in combinations(direct, size):
                covered = len(set().union(*family))
                z += (-1)**size * base**covered * (1+base)**(n-covered)
        assert base**optimum <= z < base**(optimum+1)
    return optimum


if __name__ == '__main__':
    exponents()
    for n in range(1, 49):
        value = check(n)
        if n % 6 == 0:
            print(n, value)
