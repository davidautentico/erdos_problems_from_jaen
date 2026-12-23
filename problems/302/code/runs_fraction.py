"""Upper bounds for every rounded one-hit and two-hit packing."""
from collections import defaultdict
from runs import HERE,read,heights,primes,propagate
from joint_test import layers

UNIT=10**6


def constraints(E):
    edges=sorted(t for p in primes for t in E[p])
    sets=list(map(set,edges))
    near=defaultdict(set)
    for i,t in enumerate(edges):
        for x in t:near[x].add(i)
    adj=[set.union(*(near[x] for x in t)) for t in edges]
    tri=set()
    for i,t in enumerate(sets):
        for j in adj[i]:
            if j<=i:continue
            for k in adj[i]&adj[j]:
                if k>j and not t&sets[j]&sets[k]:
                    tri.add(tuple(sorted(t|sets[j]|sets[k])))
    return edges,sorted(tri,key=lambda t:t[-1])


def restrict(W,C,out,low=29):
    E=layers(8191)
    edges,tri=constraints(E)
    edges.sort(key=lambda t:t[-1])
    data=iter(read(HERE/'runs_vectors.tsv'))
    ends=[]
    for h,n in data:
        F=[0]*8192
        for _ in range(n):
            x,w=next(data)
            assert 0<x<=h<=8191 and 0<w and F[x]==0
            F[x]=w
        for a,b,c in edges:
            if c>h:break
            assert F[a]+F[b]+F[c]>=UNIT
        for t in tri:
            if t[-1]>h:break
            assert sum(F[v] for v in t)>=2*UNIT
        ends.append((h,F))
    assert sorted(h for h,F in ends)==list(range(1791,8192,64))
    U={p:[0]*8192 for p in primes}
    birth=[8192]*8192
    for p in primes:
        for t in E[p]:
            for x in t:birth[x]=min(birth[x],t[-1])
        if p<low:continue
        row=W[p].copy()
        for h,F in ends:
            jumps=[0]*(h+1)
            for x in range(1,h+1):
                if birth[x]<=h:jumps[birth[x]]+=F[x]
            mass=sum(jumps[:1782])
            for i in range(1782,h+1):
                mass+=jumps[i]
                row[i]=min(row[i],(mass+UNIT-1)//UNIT)
        U[p]=row
    propagate(C,U,out,False)
