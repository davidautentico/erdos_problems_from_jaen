"""Group conflicts at their middle vertex. Python 3.9+, no dependencies."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, isqrt, factorial
from fractions import Fraction as Q
from paths import primes
from check import triples


def group(n, z):
    ps = primes(z)
    added = {b for b in range(n//5+1, n//4+1)
             if b%2 == 0 and all((b//2)%p for p in ps)}
    start = added | set(range(1,n//4+1,2)) | set(range(n//2+1,n+1))
    by_b = defaultdict(list)
    for a,b,c in triples(n,isqrt(n)):
        if {a,b,c} <= start:
            assert b in added
            v = c//gcd(b,c)
            by_b[b].append((v.bit_length()-1,a,c))
    # Rebuild the same conflicts from pairs of divisors, independently.
    for b in added:
        m = b//2
        small = [i for i in range(1,isqrt(m)+1) if m%i == 0]
        divisors = sorted(set(small) | {m//i for i in small})
        found = []
        for u,w in combinations(divisors,2):
            if w > 3*u or gcd(u,w)!=1:
                continue
            d = m//(u*w)
            v = 2*w-u
            a,c = d*u*v,2*d*w*v
            if a in start and c in start:
                found.append((v.bit_length()-1,a,c))
        assert sorted(found) == sorted(by_b.get(b,[]))
    sizes = [len(edges) for edges in by_b.values()]
    scales = [Counter(j for j,a,c in edges) for edges in by_b.values()]
    same = sum(m*(m-1)//2 for row in scales for m in row.values())
    cross = sum(m*(m-1)//2 for m in sizes)-same
    kept = start-set(by_b)
    assert all(not kept.issuperset(e) for e in triples(n,isqrt(n)))
    return (len(added),sum(sizes),len(by_b),sum(len(s)>1 for s in scales),
            same,cross,len(kept))


def bounds():
    # Bound e by summing to order 12 and a geometric tail.
    partial = sum(Q(1,factorial(i)) for i in range(13))
    lo, hi = Q('2.718'), Q('2.718282')
    assert lo < partial and partial+Q(2,factorial(13)) < hi
    # The first prime cutoff satisfies Z >= exp(exp(30)).
    assert lo**30 > 1000 and 480*300**2*100 < lo**30-2
    # Bridge probability divided by exp(-20), before repeated prime factors.
    bridge = Q(900**810, factorial(810)*810)*Q(15,1015)
    assert bridge > Q('1.1')*hi**880*Q('1.002')
    assert Q(1000,999) < Q('1.002') and 2*hi**20*10 < lo**1000
    # Intermediate scale exponent and summation.
    assert lo**11 > 3**10
    assert (Q(10,9)**810 * Q('1.01'))**2 < lo**171
    assert 20*1000 < lo**1000 and Q(1000,999) < Q('1.01')
    assert 1440*300*101 < lo**18
    assert Q('0.99')-lo**-2 > Q('0.8')
    # Late-weight bounds. Use log(1+t) <= t - t^2/2 + t^3/3.
    x, y = Q('0.440929'), Q('0.841016')
    assert x*Q('1.015')**55 > 1 and y**20*Q('1.37')**11 > 1
    assert 4-2*x*y-y*y-x*y*y-Q('0.825')-Q('1.1')*Q('0.37') > Q('1.006')
    t = Q('0.015')
    assert 55*811*(t-t*t/2+t**3/3)-Q('0.825')*900 < -77
    assert 31*1000 < lo**1000 and 48*Q('1.01') < lo**4 and 300*1001 < lo**13
    assert 4-77+Q('29.7')-Q('4.5')+13+Q('3.601') < -30
    assert lo**5/50-lo**-2-lo**-5 > 1
    print("Rational checks passed.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    bounds()
    print("N Z additions triples middles multi_scale same_pairs cross_pairs retained")
    for n in (10000,100000,1000000):
        for z in (2,7,31):
            print(n,z,*group(n,z))
