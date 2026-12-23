"""Sharp rounded one-hit and two-hit bounds at every prefix of the 5922 run."""
from collections import Counter,defaultdict
from itertools import combinations
from runs import HERE,read,band
from joint_test import layers
from removal_small import minimum

H=5922
UNIT=10**8


def check():
    E=layers(H)
    small=layers(88)
    C={(p,h):v for p,h,v in read(HERE/'runs_inputs.tsv')}
    data=iter(read(HERE/'runs_local.tsv'))
    split=0
    for target in band[1:]:
        p,r,n,m=next(data)
        assert p==target
        edges={t for q in E if q<=p for t in E[q]}
        loads=Counter()
        total=0
        for _ in range(n):
            w,*D=next(data)
            assert w>0 and D==sorted(set(D)) and 1<=D[0]<=D[-1]<=H
            rows=[set(t) for t in combinations(D,3) if t in edges]
            assert rows
            total+=w*(1+int(not set.intersection(*rows)))
            for x in D:loads[x]+=w
        assert (r-1)*max(loads.values())<total<=r*max(loads.values())
        F=dict(next(data) for _ in range(m))
        assert len(F)==m and min(F.values())>=0 and sum(F.values())<=r*UNIT
        near=defaultdict(set)
        sets=list(map(set,sorted(edges)))
        for i,t in enumerate(sets):
            assert sum(F.get(x,0) for x in t)>=UNIT
            for x in t:near[x].add(i)
        assert F.keys()<=near.keys()
        adj=[set.union(*(near[x] for x in t)) for t in sets]
        for i,t in enumerate(sets):
            for j in adj[i]:
                if j<=i:continue
                for k in adj[i]&adj[j]:
                    if k>j and not t&sets[j]&sets[k]:
                        assert sum(F.get(x,0) for x in t|sets[j]|sets[k])>=2*UNIT
        if p==61:split=r
        else:
            split+=minimum(tuple(t for q in small if q<=p for t in small[q] if t[2]<=H//p))
        print(p,C[p,H],r,split,r-split)
    assert next(data,None) is None


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    check()
