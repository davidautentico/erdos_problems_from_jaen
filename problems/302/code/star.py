"""Check eight single-split witnesses independently of the search."""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from joint_test import PS


@lru_cache(None)
def largest(n):
    p, last = 2, 1
    while p*p <= n:
        while n % p == 0:
            last = p
            n //= p
        p += 1
    return max(last,n)


def incident(w, p, h):
    # For the 56 certified vertices it is cheap to try every divisor
    # candidate below w without using the factorization of w.
    found = set()
    for d in range(1,w):
        if w*w % d:
            continue
        a = w*w//d
        for t in ((w,w+d,w+a), tuple(sorted((w-d,w,a-w)))):
            if (t[2] <= h and t[0] < t[1] < t[2] and
                    max(map(largest,t)) <= p):
                found.add(t)
    return found


def triple(edge):
    a,b,c = sorted(edge)
    return 0 < a < b < c and a*(b+c) == b*c


def check():
    rho = Q(1)
    weights = {}
    for p in PS:
        weights[p] = rho
        rho *= Q(p-1,p)
    seen = set()
    credit = births = Q(0)
    rows = Path(__file__).with_suffix('.tsv').read_text().splitlines()
    assert len(rows) == 8
    for row in rows:
        p,l,r,x,y,z,w,*edges = map(int,row.split())
        t,u = tuple(edges[:3]),tuple(edges[3:])
        support = {x,y,z} | set(t) | set(u)
        assert len(support) == 7 and seen.isdisjoint(support)
        seen.update(support)
        assert triple((x,y,z)) and triple(t) and triple(u)
        assert max(support) <= l < r and 5 <= p < 727
        assert x in t and set(t).intersection(u) == {w} and w != x
        assert largest(x) < p and largest(y) == largest(z) == p
        assert max(map(largest,t+u)) < p
        for v in (y,z):
            assert not incident(v//p,p,(r-1)//p)
        assert incident(x,p-1,r-1) == {t}
        for v in set(u)-{w}:
            assert incident(v,p-1,r-1) == {u}
        births += weights[p]/l
        credit += weights[p]*(Q(1,l)-Q(1,r))
    assert -(-births*10**15//1) == 1889742703
    assert 225073786 < credit*10**15 < 225073787
    print(len(rows), 'witnesses, weight floor / 1e15', credit*10**15//1)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check()
