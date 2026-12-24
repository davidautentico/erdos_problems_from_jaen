"""Integer certificates with up to three required hits and a vertex split."""
from collections import Counter
from itertools import combinations
from functools import lru_cache
from runs import HERE,read,primes,heights,extract,propagate
from joint_test import layers

E=layers(8191)
stage={t:p for p in primes for t in E[p]}
H=5922
roots=(720,980,2352)


def need(edges,k):
    if k==0:return True
    if not edges:return False
    return all(need([t for t in edges if v not in t],k-1) for v in edges[0])


@lru_cache(None)
def induced(D):
    assert D==tuple(sorted(set(D))) and 1<=D[0]<=D[-1]<=H
    return sorted((t for t in combinations(D,3) if t in stage),key=lambda t:t[2])


def blocks(v):
    data=iter(read(HERE/f'three_{v}.tsv'))
    if v=='base':
        yield 0,list(data)
        return
    assert next(data)==(v,)
    for bit in (0,1):
        n,=next(data)
        yield bit,[next(data) for _ in range(n)]
    assert next(data,None) is None


def verify():
    for v in ('base',*roots):
        bounds=[]
        for bit,rows in blocks(v):
            loads=Counter()
            score=0
            counts=Counter()
            for w,k,*D in rows:
                assert w>0 and 1<=k<=3 and need(induced(tuple(D)),k)
                counts[k]+=1
                score+=w*k
                for x in D:loads[x]+=w
            score-=bit*loads.pop(v,0)
            cap=max(loads.values())
            rank=bit+(score+cap-1)//cap
            print(v,bit,dict(counts),score,cap,rank)
            bounds.append(rank)
        assert min(bounds)==(769 if v=='base' else 770)


def tree(data,fix):
    v,n=next(data)
    if v:
        assert n==0 and 1<=v<=H and v not in fix
        for bit in (0,1):
            yield from tree(data,{**fix,v:bit})
    else:
        assert n>0
        yield fix,[next(data) for _ in range(n)]


def leaves(path):
    data=iter(read(path))
    yield from tree(data,{})
    assert next(data,None) is None


def audit(path):
    ranks=[]
    counts=Counter()
    for fix,rows in leaves(path):
        loads=Counter()
        score=0
        for w,k,*D in rows:
            assert w>0 and 1<=k<=3 and need(induced(tuple(D)),k)
            counts[k]+=1
            score+=w*k
            for x in D:loads[x]+=w
        for x,bit in fix.items():score-=bit*loads.pop(x,0)
        cap=max(loads.values())
        r=sum(fix.values())+(score+cap-1)//cap
        ranks.append(r)
    print('leaves',len(ranks),'rows',dict(counts),'ranks',Counter(ranks))
    return min(ranks)


def finite():
    from removal_small import minimum
    from joint_test import PS
    (h,n,*S),=read(HERE/'three_cover.tsv')
    assert h==H and n==len(set(S))==len(S)==814 and min(S)>0 and max(S)<=H
    assert all(set(S).intersection(t) for t in stage if t[-1]<=H)
    small=layers(45)
    extra=sum(minimum(tuple(t for group in small.values() for t in group if t[2]<=H//p))
              for p in PS if p>127)
    assert extra==240
    print(H-n-extra,H-774-extra)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    verify()
    for rank in (772,774):
        assert audit(HERE/f'three_{rank}.tsv')==rank
    finite()
