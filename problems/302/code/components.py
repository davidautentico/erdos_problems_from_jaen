"""Finite experiments for connected components and the prime progression packing."""
from collections import Counter
from math import gcd, isqrt
from check import triples


def sizes(n, cutoffs):
    parent = [-1]*(n+1)
    def find(i):
        while parent[i] >= 0:
            i = parent[i]
        return i

    def join(x, y):
        x, y = find(x), find(y)
        if x == y:
            return
        if parent[x] > parent[y]:
            x, y = y, x
        parent[x] += parent[y]
        parent[y] = x

    for v in range(2, max(cutoffs)+1):
        for u in range(1, v):
            if gcd(u, v) != 1:
                continue
            for d in range(1, n//(v*(u+v))+1):
                join(d*u*v, d*u*(u+v))
                join(d*u*v, d*v*(u+v))
        if v in cutoffs:
            hist = Counter(-p for p in parent[1:] if p < 0)
            assert sum(k*m for k,m in hist.items()) == n
            print(n, v, hist[1], sum(k*m for k,m in hist.items() if k <= 10), max(hist))


def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x)+1))


def packing(n, r, scales):
    z = 2*max(scales)
    primes = {p for p in range(2, z+1) if prime(p)}
    used = set()
    for x in scales:
        assert x > 2*r
        for u in range(x, 11*x//10+1):
            if u not in primes:
                continue
            for v in range((16*x+9)//10, 17*x//10+1):
                if v not in primes or (u+v)//2 not in primes:
                    continue
                c = v*(u+v)
                for d in range(2*n//(3*c)+1, n//c+1):
                    if any(d % p == 0 for p in primes):
                        continue
                    a,b,t = d*u*v,d*u*(u+v),d*c
                    assert a*(b+t) == b*t and a < b < t <= n
                    assert not used.intersection((a,b,t))
                    used.update((a,b,t))
    assert all(used.isdisjoint(edge) for edge in triples(n, r))
    print("disjoint isolated triples", n, r, len(used)//3)


if __name__ == '__main__':
    for n in (10000, 100000, 1000000):
        sizes(n, (2, 8, 32, isqrt(n)))
    packing(1000000, 7, (43,))
