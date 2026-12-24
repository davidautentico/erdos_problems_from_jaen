"""Reevaluate the conditional weights using residual edges at each stage."""
from three import *
from runs import band
from functools import lru_cache


@lru_cache(None)
def births(D,p,excluded,included):
    edges=[]
    hits=[]
    for t in induced(D):
        if stage[t]>p or any(v in included for v in t):continue
        edges.append(tuple(v for v in t if v not in excluded))
        while len(hits)<3 and need(edges,len(hits)+1):hits.append(t[2])
        if len(hits)==3:break
    return hits


def transport(family,lower=1782):
    out={p:[0]*8192 for p in primes}
    for idx,(fix,rows) in enumerate(family):
        loads=Counter()
        groups=[]
        for w,k,*D in rows:
            groups.append((w,tuple(D),tuple(v for v in D if fix.get(v)==0),
                           tuple(v for v in D if fix.get(v)==1)))
            for v in D:
                if v not in fix:loads[v]+=w
        capacity=max(loads.values())
        for p in primes:
            if p<29:continue
            jumps=[0]*8192
            for w,D,no,yes in groups:
                for h in births(D,p,no,yes):jumps[h]+=w
            room=[capacity]*8192
            for v,w in loads.items():room[v]-=w
            for v in fix:room[v]=0
            for q in primes:
                if q>p:break
                for a,b,c in E[q]:
                    w=min(room[a],room[b],room[c])
                    jumps[c]+=w
                    room[a]-=w
                    room[b]-=w
                    room[c]-=w
            total=sum(jumps[:lower])
            row=out[p]
            offset=sum(fix.values())
            for h in range(lower,8192):
                total+=jumps[h]
                val=offset+(total+capacity-1)//capacity
                if idx==0 or val<row[h]:row[h]=val
    return out


def combine(path):
    allfamilies=[list(leaves(path))]
    if str(path).endswith(('774','774.tsv')):
        allfamilies.append(list(leaves(HERE/'three_772.tsv')))
    for v in ('base',*roots):
        allfamilies.append([({} if v=='base' else {v:bit},rows) for bit,rows in blocks(v)])
    W={p:[0]*8192 for p in primes}
    for family in allfamilies:
        U=transport(family)
        print('at 5922',len(family),U[127][H],flush=True)
        for p in primes:
            W[p]=list(map(max,W[p],U[p]))
    return W
