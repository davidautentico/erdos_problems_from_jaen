"""Finite cross-checks for the lower bound and two interacting path levels."""
from fractions import Fraction as Q
from math import gcd, isqrt
from check import maximum, triples
from paths import primes, isolated


def constants():
    x, y = Q('0.407665'), Q('0.865185')
    assert x * Q('1.006')**150 > 1
    assert y**50 * Q('1.37')**23 > 1
    delta = 4-2*x*y-y*y-x*y*y-Q('0.9')-Q('0.92')*Q('0.37')-1
    assert delta > Q('0.0004')
    # 2.718 is a lower bound for e by its Taylor series.
    e = Q(2718,1000)
    assert Q(21,20)**150 < e**7 * Q(3,2)
    assert 48*Q(101,100) < e**4
    assert 2501*300 < e**14
    assert Q(1,840)-e**-10-e**-30-e**-13 > Q(1,1000)
    assert e**8 > 1000
    print("rational excess", delta)


def conflicts(n, z):
    rough = primes(z)
    added = {b for b in range(n//5+1, n//4+1) if b%2 == 0
             and all((b//2)%p for p in rough)}
    old = set(range(1,n//4+1,2)) | set(range(n//2+1,n+1))
    start = old | added
    count = 0
    for a,b,c in triples(n,isqrt(n)):
        if {a,b,c} <= start:
            count += 1
            v, u = c//gcd(b,c), b//gcd(b,c)
            assert b in added and a%2 and v > z
            assert u%2 and v%2
            assert all(((u+v)//2)%p for p in rough)
    return len(added), count


def row(j, p, g):
    return tuple((j+i,x) for i,x in [(0,p),(1,p),(1,p+g)])


def sweep(rows):
    """Cover one fixed (k,t,D,residue) group, in column units D/4.

    Input rows use row(0,p,2) or row(1,p,1). The caller groups them.
    """
    # At column p, minimize over present bits and pass forward the pending ones.
    states = {frozenset():0}
    columns = sorted({x for edge in rows for _,x in edge})
    for p in columns:
        now = [e for e in rows if e[0][1] == p]
        bits = sorted({x for e in now for x in e})
        new = {}
        for pending, cost in states.items():
            for mask in range(1<<len(bits)):
                bought = {x for i,x in enumerate(bits) if mask>>i & 1}
                chosen = pending | bought
                if any(chosen.isdisjoint(e) for e in now):
                    continue
                rest = frozenset(x for x in chosen if x[1]>p)
                value = cost+len(bought-pending)
                new[rest] = min(new.get(rest,value),value)
        states = new
        assert len(states) <= 8
    return states[frozenset()]


def paths():
    p,w,q,r = 160019,160169,160319,160619
    assert all(x%i for x in (p,w,q,r) for i in range(2,isqrt(x)+1))
    assert 2*w == p+q and r == 2*q-p
    n = 5*p*q
    for a,b,c in [(2*p*q,4*p*w,4*q*w),(p*r,2*p*q,2*q*r)]:
        assert a < b < c <= n and a*(b+c)==b*c
        for x in (a,b,c):
            s = x & -x
            assert isolated(s,n//(x//s)+1)
    assert sweep([row(1,p,w-p),row(0,p,q-p)]) == 1
    # Every subfamily on a short abstract strip, including missing rows.
    possible = [row(j,p,2-j) for p in range(4) for j in (0,1)]
    for mask in range(1<<len(possible)):
        edges = [e for i,e in enumerate(possible) if mask>>i & 1]
        vertices = {v for e in edges for v in e}
        assert sweep(edges) == len(vertices)-maximum(vertices,edges)


if __name__ == '__main__':
    constants()
    paths()
    for z in (2,3,7,13,31):
        print("Z, added, conflicts", z, *conflicts(100000,z))
