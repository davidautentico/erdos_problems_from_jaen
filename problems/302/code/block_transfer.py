"""Combine integer witnesses on both sides of the old interval boundaries."""
from array import array
from pathlib import Path
from collections import Counter
from joint_test import grid,layers,PS
from p127 import transport,records,read,primes,HERE
from p89 import moves
from removal_small import minimum

heights=range(1782,8192)


def extract(binary):
    g=grid()
    a=array('i')
    with open(binary,'rb') as f:a.fromfile(f,len(g)*len(primes))
    return {(p,h):a[i*len(g)+g[h]] for i,p in enumerate(primes)
            for h in sorted({h for h in heights if h in g} |
                             ({h//p for h in heights} if i>=2 else set()))}


def compute(upper,finite,out,binary=None):
    old={(p,h):v for p,h,v in read(HERE/'block_inputs.tsv')}
    if binary:assert old==extract(binary)
    extra=list(records('block.tsv'))
    assert len(extra)==75
    W=transport(True,1782,extra)
    E=layers(90)
    t=[minimum(tuple(e for group in E.values() for e in group if e[2]<=m))
       for m in range(91)]
    for i,p in enumerate(primes[1:],1):
        for h in heights:
            scaled=t[h//p] if h<p*p else 0
            W[p][h]=max(W[p][h],W[p][h-1],W[primes[i-1]][h]+scaled)
    jumps={h:v for p,h,v,_ in read(upper) if p==5003}
    widths=[]
    with open(finite,'w') as f:
        for h in heights:
            if h in jumps:cap=jumps[h]
            low=W[127][h]+sum(t[h//p] for p in PS if p>127)
            assert cap>=low
            widths.append((cap-low,h))
            print(h,h-cap,h-low,file=f)
    print('max width',max(widths))
    return propagate(old,W,out)


from functools import lru_cache


@lru_cache(None)
def block_moves():
    return moves(primes,heights,'p127_covers.tsv')


def propagate(old,W,out,diagnostics=True,joint=None):
    for (p,h),v in old.items():
        if h in heights:W[p][h]=max(v,W[p][h])
    spans,prices=block_moves()
    for r in range(100):
        previous={p:row.copy() for p,row in W.items()}
        for i,p in enumerate(primes[1:],1):
            for h in heights:
                W[p][h]=max(W[p][h],W[p][h-1])
                if i>=2:
                    W[p][h]=max(W[p][h],W[primes[i-1]][h]+old[p,h//p])
        for i in range(len(primes)-1,0,-1):
            p=primes[i]
            for h,u,c in sorted(spans[p],reverse=True):
                W[p][u]=max(W[p][u],W[p][h]-c)
            if p>=37:
                q=primes[i-1]
                for h in heights:W[q][h]=max(W[q][h],W[p][h]-prices[p,h])
            if joint and p in joint:
                for q,v in joint[p].items():
                    for h in heights:W[q][h]=max(W[q][h],W[p][h]-v[h])
        if previous==W:break
    else:raise AssertionError('no convergence')
    if diagnostics:diagnose(old,W,Path(out).with_suffix('.diagnostic'))
    count=Counter()
    with Path(out).open('w') as f:
        for p in primes[1:]:
            prev=0
            for h in heights:
                if (p,h) in old:
                    prev=max(prev,old[p,h])
                    if W[p][h]>old[p,h]:count[h//256]+=1
                if W[p][h]>prev:
                    print(p,h,W[p][h],0,file=f)
                    prev=W[p][h]
    print(r,'rounds, regular increases',sum(count.values()),sorted(count.items()))


def diagnose(old,W,path):
    with open(path,'w') as f:
        for j in range(6,32):
            hits=units=0
            last=0
            for h in range(max(1782,j*256),(j+1)*256):
                if (127,h) not in old:continue
                delta=[W[p][h]-old[p,h] for p in primes]
                hits+=sum(d>0 for d in delta)
                units+=sum(delta)
                last=max([last]+[p for p,d in zip(primes,delta) if d>0])
            print(j,hits,units,last,file=f)
