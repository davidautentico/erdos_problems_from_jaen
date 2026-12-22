"""Finite checks for the diagonal notes. No large exhaustive upper-bound claim."""
from math import isqrt, lcm
from check import prime


def misses(n, k, points):
    # For step d, an unhit progression is a run of k consecutive unmarked
    # positions in one residue class. Positions and points are one-based.
    for d in range(1, (n-1)//(k-1)+1):
        previous = [0]+[r-d for r in range(1,d)]
        for x in points:
            r = x%d
            if x-previous[r] > k*d:
                return previous[r]+d, d
            previous[r] = x
        for last in previous:
            if n-last >= k*d:
                return last+d, d
    return None


def certificate(k, p):
    s,g = isqrt(k), k-p
    n = (k-1)*p+2
    pts = [1+i*p for i in range(1,k-1)]+[n]
    assert len(set(pts))==k-1 and pts==sorted(pts)
    assert misses(n,k,pts) is None
    assert misses(n+1,k,pts) is not None
    if k>=100 and k>=(6*s+6)*g:
        assert k-(6*s-1)*g+4 > 0
        assert s*(s-1)*(s-2)>2*k
        assert 2*(k-2-s)>k+g-4
        assert k-4*s-3>(3*s+1)*g-4
        assert (k-3)>=6*s and p+4-g>3*s*g
        assert 2*p-3*s*g>k+2*s*g-4
        assert 2**(3*s)>(3*s+1)*9*(s+1)**6
        assert lcm(*range(1,3*s+1))>(3*s*p)**2
    return n+1


if __name__ == '__main__':
    old,exact = [],[]
    first_by_gap = {}
    p=7
    for k in range(9,1003):
        if prime(k):
            p=k
            continue
        s,g=isqrt(k), k-p
        if k>=(3*s+1)*g:
            old.append(k)
        if k>=100 and k>=(6*s+6)*g:
            exact.append(k)
            # Separate the two previously known cases from the remaining range.
            first_by_gap.setdefault(min(g,3), (k,p))
        if k<=40 or k in (100,169,289,361,1002):
            w=certificate(k,p)
            if k in (12,30,100,169,289,361,1002):
                print(k, p, w, 'exact by theorem' if k in exact else 'lower certificate')
    assert old[0]==12 and certificate(12,11)==124
    print('first admissible under original hypothesis',old[0])
    assert first_by_gap=={1:(102,101),2:(159,157),3:(352,349)}
    for group,label in [(1,'g=1 (Maran et al.)'),(2,'g=2 (Huilgolkar)'),
                        (3,'g>=3')]:
        k,p=first_by_gap[group]
        w=certificate(k,p)
        if group==3:
            assert w==122502
        print('first admissible under exact theorem',label,'k',k,'p',p,'W',w)
