"""Verify explicit covers of the new p-edges on the first crossing band."""
from pathlib import Path
from joint_test import PS
import sys


def check(file,destination):
    triples=[]
    for a in range(1,720):
        for d in range(1,a):
            if a*a%d==0 and a+a*a//d<=719:
                triples.append((a,a+d,a+a*a//d))
    prices={}
    for line in Path(file).read_text().splitlines():
        p,m,c,*v=map(int,line.split())
        assert p in PS and 5<=p<=719 and p//2<m<p
        assert (p,m) not in prices and sorted(set(v))==v and len(v)==c
        assert 1<=min(v)<=max(v)<=m
        cover=set(v)
        assert all(y in cover or p-y in cover for y in range(p//2+1,m+1))
        assert all(z>m or x in cover or y in cover or z in cover for x,y,z in triples)
        prices[p,m]=c
    with Path(destination).open('w') as f:
        for p,m in sorted(prices):
            print(p,m,prices[p,m],file=f)
    print('verified',len(prices),'covers at',len({p for p,m in prices}),'primes')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check(*sys.argv[1:])
