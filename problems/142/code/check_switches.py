"""Check switch histograms supplied on stdin. The brute force uses all (X,B)."""
from itertools import combinations
from math import log2
from pathlib import Path
import sys


def pop(m):
    return bin(m).count('1')


def direct(n, a, r, aps):
    full, cube = [0]*(r+1), [0]*(r+1)
    for x in range(1<<n):
        if any(e & x == e for e in aps):
            continue
        best = 0
        outside = ((1<<n)-1)^x
        b = outside
        while b:
            if pop(b)>best:
                new = [e for e in aps if e & (x|b) == e]
                if all(pop(e & b)==1 for e in new):
                    found = {}
                    for e in new:
                        v = e & b
                        found[v] = found.get(v,x) & e
                    if len(found)==pop(b) and all(found.values()):
                        best=pop(b)
            b = (b-1) & outside
        full[best]+=1
        if not x & ~a:
            cube[best]+=1
    return full,cube


def check(line, previous, rows):
    n,a,*pairs = map(int,line.split())
    assert n==previous+1
    full,cube = pairs[::2],pairs[1::2]
    k,m,*sizes = map(int,rows[n-1].split())
    r = len(sizes)-1
    aps = [(1<<i)|(1<<j)|(1<<h) for i,j,h in combinations(range(n),3)
           if i+h==2*j]
    assert (k,m)==(3,n) and 0<=a<1<<n and pop(a)==r
    assert all(e & a != e for e in aps)
    assert len(full)==len(cube)==r+1 and all(0<=v<=u for u,v in zip(full,cube))
    assert sum(full)==sum(sizes) and sum(cube)==1<<r
    if n<=14:
        assert (full,cube)==direct(n,a,r,aps)
    mean = lambda hist: sum(j*c for j,c in enumerate(hist))/sum(hist)
    gap = log2(sum(full))-r
    # Maximize the entropy lower bound over the thinning probability.
    t = mean(cube)/r
    assert r*log2((2**t+2**(-t))/2)<=gap+1e-10
    print(n,r,full[0],cube[0],*(round(v,6) for v in
          (mean(full)/r,mean(cube)/r,gap/r)))
    return n


if __name__=='__main__':
    rows=Path(__file__).with_name('counts3.txt').read_text().splitlines()
    print('n r zero_all zero_cube mean_all/r mean_cube/r gap/r')
    previous=0
    for line in sys.stdin:
        previous=check(line,previous,rows)
    assert previous
