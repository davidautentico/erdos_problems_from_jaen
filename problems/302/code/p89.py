"""Difference constraints between rank estimates at integer heights."""
from array import array
from collections import Counter,defaultdict
from pathlib import Path
from minimum_check import verify,HERE
from joint_test import PS,layers,grid
from p89_upper import HEIGHTS
import sys

primes=PS[:PS.index(89)+1]
regular=[h for h in grid() if h in HEIGHTS]


def read(path):
    for line in Path(path).read_text().splitlines():
        yield tuple(map(int,line.split()))


def required():
    keys={(p,h) for p in primes for h in regular}
    keys.update((p,h//p) for p in primes[2:] for h in HEIGHTS)
    rows=iter((HERE/'p89.tsv').read_text().splitlines())
    for line in rows:
        p,h,v,n,z=map(int,line.split())
        for _ in range(n):
            w,k,q,*_=next(rows).split()
            q=int(q)
            if k in ('s','p'):keys.add((q,h))
            if k=='h':keys.add((p,q))
            if k=='d':keys.add((p,h//q))
    return sorted(keys)


def extract(binary,out):
    g=grid()
    a=array('i')
    with Path(binary).open('rb') as f:
        a.fromfile(f,len(g)*len(PS))
    with Path(out).open('w') as f:
        for p,h in required():
            print(p,h,a[PS.index(p)*len(g)+g[h]],file=f)


def cost(edges,initial=None):
    # Cover by high-degree vertices, optionally restricted to an explicit cover.
    left=edges
    count=0
    while left:
        freq=Counter(x for e in left for x in e if initial is None or x in initial)
        x=max(freq,key=lambda v:(freq[v],-v))
        left=[e for e in left if x not in e]
        count+=1
    return count


def moves(primes=primes,heights=HEIGHTS,table="p89_covers.tsv"):
    E=layers(heights.stop-1)
    covers=[(h,set(row)) for h,n,*row in read(HERE/table)]
    births=set()
    spans=defaultdict(list)
    prices={}
    for i,p in enumerate(primes):
        births.update(t[2] for t in E[p])
        if not i:continue
        for h in heights:
            if h>heights.start:spans[p].append((h,h-1,int(h in births)))
        if p<29:continue
        # Horizontal shortcuts across each block with one fixed right endpoint.
        for end,S in covers[1:]:
            delta=[t for q in primes[:i+1] for t in E[q] if end-32<t[2]<=end]
            for start in sorted({t[2]-1 for t in delta if t[2]>heights.start}):
                edges=[t for t in delta if start<t[2]]
                price=min(cost(edges),cost(edges,S))
                if price<len({t[2] for t in edges}):
                    spans[p].append((end,start,price))
        # Vertical moves using just the newly added prime layer.
        if p>=37:
            layer=sorted(E[p],key=lambda t:t[-1])
            current=0
            for h in heights:
                if h==heights.start or (current<len(layer) and layer[current][2]<=h):
                    while current<len(layer) and layer[current][2]<=h:
                        current+=1
                    S=next(S for end,S in covers if h<=end)
                    value=min(cost(layer[:current]),cost(layer[:current],S))
                prices[p,h]=value
    return spans,prices


def close(path,binary=None):
    verify(path,binary,backward=True,wide=True)
    assert len(list(read(path)))==94
    old={(p,h):v for p,h,v in read(HERE/'p89_inputs.tsv')}
    assert sorted(old)==required()
    if binary:
        g=grid()
        a=array('i')
        with Path(binary).open('rb') as f:
            a.fromfile(f,len(g)*len(PS))
        assert all(a[PS.index(p)*len(g)+g[h]]==v for (p,h),v in old.items())
    W={(p,h):old.get((p,h),0) for p in primes for h in HEIGHTS}
    for p,h,v,_ in read(path):W[p,h]=v
    spans,prices=moves()
    for r in range(100):
        previous=W.copy()
        for i,p in enumerate(primes):
            if not i:continue
            for h in HEIGHTS:
                if h>2048:W[p,h]=max(W[p,h],W[p,h-1])
                if i>=2:
                    W[p,h]=max(W[p,h],W[primes[i-1],h]+old[p,h//p])
        for i in range(len(primes)-1,0,-1):
            p=primes[i]
            for h,t,c in sorted(spans[p],reverse=True):
                W[p,t]=max(W[p,t],W[p,h]-c)
            if p>=37:
                q=primes[i-1]
                for h in HEIGHTS:W[q,h]=max(W[q,h],W[p,h]-prices[p,h])
        if previous==W:break
    else:raise AssertionError('no convergence')
    print('rounds with changes',r)
    with Path(path).open('w') as f:
        seen=Counter()
        for p in primes[1:]:
            prev=0
            for h in HEIGHTS:
                if (p,h) in old:
                    prev=max(prev,old[p,h])
                    if W[p,h]>old[p,h]:seen[p]+=1
                if W[p,h]>prev:
                    print(p,h,W[p,h],0,file=f)
                    prev=W[p,h]
    assert sum(seen.values())==2556 and len(list(read(path)))==1205
    print('regular increases',sum(seen.values()),sorted(seen.items()))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    close(*sys.argv[1:])
