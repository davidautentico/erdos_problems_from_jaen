"""Transport local integer weights across heights and prime stages."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from p127_upper import HEIGHTS,HERE
from joint_test import PS,layers
from p89 import read

primes=PS[:PS.index(127)+1]


def records(name):
    rows=iter(read(HERE/name))
    for p,h,v,n in rows:
        yield p,h,v,[next(rows) for _ in range(n)]


def witnesses(band):
    yield from records('p127.tsv')
    if band:
        yield from records('p127_band.tsv')
    yield 127,8191,1007,list(read(HERE/'p127_local.tsv'))


def transport(band=False,lower=4096,extra=()):
    E=layers(8191)
    stage={t:p for p in primes for t in E[p]}
    out={p:[0]*8192 for p in primes}
    for target,height,rank,rows in (*witnesses(band),*extra):
        loads=Counter()
        groups=[]
        for w,*D in rows:
            assert D==sorted(set(D)) and w>0
            edges=[(stage[t],t) for t in combinations(D,3) if t in stage]
            assert edges
            groups.append((w,sorted(edges,key=lambda pair:pair[1][2])))
            for v in D:loads[v]+=w
        capacity=max(loads.values())
        for p in primes:
            if p<29:continue
            jumps=[0]*8192
            for w,edges in groups:
                common=None
                for q,t in edges:
                    if q>p:continue
                    if common is None:
                        common=set(t)
                        jumps[t[2]]+=w
                    else:
                        common.intersection_update(t)
                        if not common:
                            jumps[t[2]]+=w
                            break
            if p==target:
                assert (sum(jumps[:height+1])+capacity-1)//capacity==rank
            # Reserve every original load. Greedily spend only unused capacity.
            room=[capacity]*8192
            for v,w in loads.items():room[v]-=w
            for q in primes:
                if q>p:break
                for a,b,c in E[q]:
                    w=min(room[a],room[b],room[c])
                    jumps[c]+=w
                    room[a]-=w
                    room[b]-=w
                    room[c]-=w
            total=sum(jumps[:lower])
            best=out[p]
            for h in range(lower,8192):
                total+=jumps[h]
                best[h]=max(best[h],(total+capacity-1)//capacity)
    return out


def write_weights(path):
    with open(path,'w') as f:
        for p,row in transport().items():
            for h in HEIGHTS:
                if row[h] and (h==4096 or row[h]>row[h-1]):
                    print(p,h,row[h],0,file=f)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    import sys
    write_weights(sys.argv[1])
