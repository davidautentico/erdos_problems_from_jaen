"""Measure unchanged stage runs and compare possible new rank inputs."""
from block_transfer import extract,primes,heights,HERE,read,propagate
from joint_test import grid
from itertools import groupby

band=[p for p in primes if p>=59]
regular=[h for h in grid() if h in heights]


def estimates(upper):
    W={p:[0]*8192 for p in primes}
    for p,h,v,_ in read(upper):
        if p in W:W[p][h]=v
    for p in primes:
        for h in heights:W[p][h]=max(W[p][h],W[p][h-1])
    return W


def points(W,C):
    B={(p,h):v for p,h,v in read(HERE/'lost_inputs.tsv')}
    for h in regular:
        assert all(B[p,h]<=C[p,h]<=W[p][h] for p in band)
        for same,g in groupby(band,key=lambda p:C[p,h]==B[p,h]):
            if same:
                seq=list(g)
                yield h,seq[0],seq[-1],len(seq),sum(W[p][h]-C[p,h] for p in seq)


def cap(W,C,out,mode):
    U={p:[0]*8192 for p in primes}
    for p,h,*_ in read(HERE/'lost.tsv'):U[p][h]=W[p][h]
    if mode=='runs':
        for h,a,b,n,d in points(W,C):
            for p in band:
                if a<=p<=b:U[p][h]=W[p][h]
    elif mode=='all':
        for p in band:U[p]=W[p].copy()
    else:raise ValueError(mode)
    propagate(C,U,out,False)


def tighten(W,source):
    from joint_test import layers
    from collections import Counter
    E=layers(8191)
    edges=[]
    tables=list(read(source))
    for p in primes:
        edges.extend(E[p])
        if p<41:continue
        edges.sort(key=lambda t:t[2])
        degree=Counter(x for t in edges for x in t)
        row=W[p]
        for q,h,n,*vertices in tables:
            if q!=p:continue
            S=set(vertices)
            assert h in heights and len(S)==n and 0<min(S)<=max(S)<=h
            used=set()
            for a,b,c in edges:
                if c>h:break
                if a in used or b in used or c in used:continue
                if c>1782:row[c-1]=min(row[c-1],len(used))
                x=max(S.intersection((a,b,c)),key=lambda v:(degree[v],-v))
                used.add(x)
            row[h]=min(row[h],len(used))
        for h in range(8190,1781,-1):row[h]=min(row[h],row[h+1])
    return W


def actual(C,out):
    from p127 import transport,records
    F=list(records('runs_weights.tsv'))
    assert len({(p,h) for p,h,r,rows in F})==len(F)
    locations={(p,h) for h,a,b,n,d in read(HERE/'runs.tsv') for p in band if a<=p<=b}
    for p,h,r,rows in F:
        assert (p,h) in locations and r>C[p,h]
    print('strict certificates',len(F),sum(r-C[p,h] for p,h,r,rows in F))
    U=transport(True,1782,F)
    propagate(C,U,out,False)
    print('strict run increases',sum(U[p][h]>C[p,h] for p,h in locations))
