"""Close stage-127 weighted jumps against prior rank samples and interval covers."""
from array import array
from pathlib import Path
from p127 import primes,HEIGHTS,HERE,read
from joint_test import grid
from p89 import moves


def extract(binary):
    g=grid()
    a=array('i')
    with Path(binary).open('rb') as f:
        a.fromfile(f,len(g)*len(primes))
    return {(p,h):a[i*len(g)+g[h]] for i,p in enumerate(primes)
            for h in sorted({h for h in HEIGHTS if h in g} |
                             ({h//p for h in HEIGHTS} if i>=2 else set()))}


def close(weighted,out,binary=None):
    old={(p,h):v for p,h,v in read(HERE/'p127_inputs.tsv')}
    if binary:assert old==extract(binary)
    W={(p,h):old.get((p,h),0) for p in primes for h in HEIGHTS}
    for p,h,v,_ in read(weighted):
        W[p,h]=max(W[p,h],v)
    spans,prices=moves(primes,HEIGHTS,'p127_covers.tsv')
    for r in range(100):
        previous=W.copy()
        for i,p in enumerate(primes):
            if not i:continue
            for h in HEIGHTS:
                if h>4096:W[p,h]=max(W[p,h],W[p,h-1])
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
    count=0
    with Path(out).open('w') as f:
        for p in primes[1:]:
            prev=0
            for h in HEIGHTS:
                if (p,h) in old:
                    prev=max(prev,old[p,h])
                    count+=int(W[p,h]>old[p,h])
                if W[p,h]>prev:
                    print(p,h,W[p,h],0,file=f)
                    prev=W[p,h]
    print(r,'rounds with changes,',count,'regular increases')
