"""Check the joint distribution of overlap and cover number for triples."""
from collections import Counter
from itertools import product
from math import exp, log2
from pathlib import Path
import sys
from tree import edges


def pop(x):
    return bin(x).count('1')


def direct(n):
    aps=edges(n,3)
    free=[x for x in range(1<<n) if all(x & e != e for e in aps)]
    cover={}
    for u in range(1<<n):
        # Directly try deleting every subset of u until all edges are hit.
        bad=[e for e in aps if e & u == e]
        t=u
        best=pop(u)
        while True:
            if all(e & t for e in bad):
                best=min(best,pop(t))
            if not t:
                break
            t=(t-1)&u
        cover[u]=best
    return Counter((pop(x & y),cover[x|y]) for x,y in product(free,repeat=2))


def check(line,previous,rows):
    n,r,*entries=map(int,line.split())
    assert n==previous+1
    k,m,*hist=map(int,rows[n-1].split())
    assert (k,m,len(hist))==(3,n,r+1)
    f=sum(hist)
    h=log2(f)
    keys=[(d,t) for d in range(r+1) for t in range(r-d+1)]
    assert len(entries)==len(keys) and min(entries)>=0 and sum(entries)==f*f
    counts=dict(zip(keys,entries))
    if n<=11:
        assert direct(n)==Counter({key:x for key,x in counts.items() if x})
    z=sum(3**j*x for j,x in enumerate(hist))
    assert sum(counts[d,0] for d in range(r+1))==z
    # In a compatible union of size j exactly d sites appear twice.
    from math import comb
    for d in range(r+1):
        assert counts[d,0]==sum(hist[j]*comb(j,d)*2**(j-d) for j in range(d,r+1))
    a=-log2(3/4)
    b=(1-(1-3/7)/log2(7/4))/4
    for theta in (0.01,0.1,0.5,1,2,4,8):
        lhs=sum(c*exp(theta*(d+a*t/2+b*(h-r))) for (d,t),c in counts.items())
        assert lhs<=f*f*((3+exp(theta))/4)**h*(1+1e-10)
    threshold=next(i for i in range(r+2) if 2**(4*i)>=f)
    tail=sum(c for (d,t),c in counts.items() if d>=threshold)
    covered=sum(c*t for (d,t),c in counts.items() if d>=threshold)
    print(n,r,threshold,*(round(x,6) for x in (log2(f*f/tail),log2(f*f/z),
                   covered/tail,sum(c*t for (d,t),c in counts.items())/(f*f))))
    return n


if __name__=='__main__':
    rows=Path(__file__).with_name('counts3.txt').read_text().splitlines()
    print('n r ceil(H/4) overlap_loss union_loss mean_T_given_tail mean_T')
    previous=0
    for line in sys.stdin:
        previous=check(line,previous,rows)
    assert previous
