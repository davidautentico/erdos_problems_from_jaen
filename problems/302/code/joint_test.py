"""Exact small examples, independent small-range checks and an envelope."""
from array import array
from fractions import Fraction as Q
from functools import lru_cache
import sys
import struct
from rebuild import PS


def layers(limit):
    largest=[0]*(limit+1)
    for p in range(2,limit+1):
        if not largest[p]:
            for n in range(p,limit+1,p):
                largest[n]=p
    edges={p:[] for p in PS}
    for x in range(1,(limit+1)//2):
        for y in range(x+1,2*x):
            z,rem=divmod(x*y,y-x)
            if rem==0 and z<=limit:
                p=max(largest[x],largest[y],largest[z])
                if p<=5003:
                    edges[p].append((x,y,z))
    return edges


@lru_cache(None)
def rank(edges):
    if not edges:
        return 0
    return 1+min(rank(tuple(t for t in edges if x not in t)) for x in edges[0])


def small():
    edges=layers(39)
    for h in range(30,40):
        a,b,c=(tuple(t for t in edges[p] if t[2]<=h) for p in (3,5,7))
        assert (rank(a),rank(b),rank(c),rank(b+c),rank(a+b+c))==(2,3,1+(h>=35),3,4)
        assert all({5,10,12}.intersection(t) for t in b+c)
        assert all({4,6,10,12}.intersection(t) for t in a+b+c)
    print('local saving density',Q(8,35)*(Q(1,30)+Q(1,35)-Q(2,40)))


def grid():
    g={}
    h=1
    while h<=63000000:
        g[h]=len(g)
        h+=max(1,min(1024,h//1024))
    return g


def check_costs(path):
    # Compare initial costs against exact minima. This cannot witness
    # the greedy choices since those also use future edges.
    from itertools import chain
    edges=layers(60)
    n=len(grid())
    with open(path,'rb') as f:
        count=0
        while raw:=f.read(8):
            l,r=struct.unpack('=ii',raw)
            costs=array('i')
            costs.fromfile(f,n)
            assert all(x<=y for x,y in zip(costs,costs[1:]))
            e=tuple(chain.from_iterable(edges[p] for p in PS[l:r+1]))
            for h in range(1,61):
                assert rank(tuple(t for t in e if t[2]<=h))<=costs[h-1]
            count+=1
    assert count==1314
    print('blocks',count)


def envelope(path):
    idx={p:i for i,p in enumerate(PS)}
    top={}
    count=active=0
    with open(path) as f:
        for line in f:
            p,h,j,s=map(int,line.split())
            count+=1
            if j>s:
                active+=1
                assert p>=173
                top[h]=max(top.get(h,0),j-s)
    rho=Q(1)
    for p in PS[:idx[173]]:
        rho*=Q(p-1,p)
    v=0
    charge=Q(0)
    for h,d in sorted(top.items()):
        if d>v:
            charge+=rho*(d-v)/h
            v=d
    print(count,active,'joint benefit ceiling / 1e15',-((-charge*10**15)//1))
    assert -((-charge*10**15)//1)==16083253077
    assert (count,active,v)==(3475476,1821191,178)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    small()
    if len(sys.argv)>1:
        check_costs(sys.argv[1])
        envelope(sys.argv[2])
