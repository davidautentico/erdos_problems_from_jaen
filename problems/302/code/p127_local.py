"""Finite two-sided bound independent of all imported profiles."""
from collections import Counter
from itertools import combinations
from p127_upper import HERE
from joint_test import PS,layers
from removal_small import minimum as rank


def check():
    E=layers(8191)
    A={t for p in PS if p<=127 for t in E[p]}
    h,n,*cover=map(int,(HERE/'p127_covers.tsv').read_text().splitlines()[-1].split())
    assert h==8191 and n==len(set(cover))==1078
    assert all(set(cover).intersection(t) for t in A)
    total=0
    count=Counter()
    loads=Counter()
    for line in (HERE/'p127_local.tsv').read_text().splitlines():
        w,*D=map(int,line.split())
        assert w>0 and D==sorted(set(D))
        local=[set(t) for t in combinations(D,3) if t in A]
        assert local
        cost=1 if len(D)==3 else 2
        if cost==2:
            assert not set.intersection(*local)
        total+=w*cost
        count[cost]+=1
        for v in D:
            loads[v]+=w
    cap=max(loads.values())
    lower=(total+cap-1)//cap
    print('local sets',dict(count),'weight',total,'capacity',cap,'lower',lower)
    small=layers(62)
    extra=0
    frequencies=Counter()
    for p in PS:
        if p>127:
            triples=tuple(t for ts in small.values() for t in ts if t[2]<=h//p)
            assert set(E[p])=={tuple(p*x for x in t) for t in triples}
            if triples:
                frequencies[rank(triples)]+=1
                extra+=rank(triples)
    assert extra==382 and (total,cap,lower)==(10065633678,10000000,1007)
    print(extra,frequencies)
    print('finite interval',h-extra-n,h-extra-lower)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    check()
