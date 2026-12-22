"""Check actual union components and maximal-extension weights. Python 3.9+."""
from itertools import product
from math import log2
from pathlib import Path
import sys
from tree import edges


def pop(x):
    return bin(x).count('1')


def direct(n):
    aps=edges(n,3)
    free=[x for x in range(1<<n) if all(x & e != e for e in aps)]
    largest=[0]*(n+1)
    matching=[0]*(1+n//3)
    for x,y in product(free,repeat=2):
        u=x|y
        parts=[]
        for e in aps:
            if e & u == e:
                new=[]
                for p in parts:
                    if p & e:
                        e |= p
                    else:
                        new.append(p)
                parts=new+[e]
        m=max(map(pop,parts),default=0)
        largest[m]+=1
        if m<=3:
            matching[len(parts)]+=1
    return largest,matching


def check_weights(n):
    aps=edges(n,3)
    available=[all(e & u != e for e in aps) for u in range(1<<n)]
    pairs=[0]*(1<<n)
    maximal=[0]*(1<<n)
    rank=[0]*(1<<n)
    from fractions import Fraction
    total=Fraction()
    for u in range(1<<n):
        x=u
        while True:
            if available[x]:
                rank[u]=max(rank[u],pop(x))
                if all(not available[x | (1<<i)] for i in range(n)
                       if (u^x) & (1<<i)):
                    maximal[u]+=3**pop(x)
                for_y=x
                while True:
                    pairs[u]+=available[for_y | (u^x)]
                    if not for_y:
                        break
                    for_y=(for_y-1)&x
            if not x:
                break
            x=(x-1)&u
        tau=pop(u)-rank[u]
        assert pairs[u]*9**tau<=maximal[u]*5**tau
        score=Fraction(pairs[u],maximal[u])
        x=u
        while True:
            if available[x] and all(not available[x | (1<<i)] for i in range(n)
                                    if (u^x) & (1<<i)):
                total+=3**pop(x)*score
            if not x:
                break
            x=(x-1)&u
    assert total==sum(available)**2


if __name__=='__main__':
    rows=Path(__file__).with_name('counts3.txt').read_text().splitlines()
    print('n loss no_larger_than_3 no_larger_than_6 no_larger_than_12')
    previous=0
    for line in sys.stdin:
        n,*values=map(int,line.split())
        assert n==previous+1
        previous=n
        a,b=values[:n+1],values[n+1:]
        k,m,*hist=map(int,rows[n-1].split())
        assert (k,m)==(3,n) and len(b)==n//3+1
        assert min(values)>=0 and sum(a)==sum(hist)**2 and not sum(a[1:3])
        assert a[0]==b[0]==sum(3**i*c for i,c in enumerate(hist))
        assert sum(a[:4])==sum(b)
        for j,c in enumerate(b):
            assert c % (12**j)==0
        if n<=11:
            assert (a,b)==direct(n)
            check_weights(n)
        print(n,*(round(log2(sum(a)/sum(a[:1+cut])),6) for cut in (0,3,6,12)))
    assert previous
