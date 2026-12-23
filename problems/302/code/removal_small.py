"""Exact three-layer example. No imported rank inputs."""
from collections import Counter
from functools import lru_cache
import joint_test as jt


@lru_cache(None)
def minimum(edges):
    if not edges:
        return 0
    degree=Counter(x for e in edges for x in e)
    if max(degree.values())==1:
        return len(edges)
    branch=max(edges,key=lambda e:sum(degree[x] for x in e))
    return 1+min(minimum(tuple(e for e in edges if x not in e)) for x in branch)


def example():
    layers=jt.layers(1680)
    primes=(41,43,47)
    edges={p:layers[p] for p in primes}
    repeated=Counter(x for p in primes for x,y,z in edges[p] if x%p)
    shared=sorted(x for x in repeated if repeated[x]>1)
    assert shared==[330,390,420,442,462]
    def cost(p,chosen):
        residual=tuple(tuple(x for x in e if x%p==0)
                       for e in edges[p] if chosen.isdisjoint(e))
        return minimum(residual)
    assert [cost(p,set()) for p in primes]==[20,18,13]
    totals=[]
    for mask in range(32):
        chosen={x for j,x in enumerate(shared) if mask>>j&1}
        totals.append(len(chosen)+sum(cost(p,chosen) for p in primes))
    assert min(totals)==48
    old={180,288,480}
    assert (180,288,480) in layers[5]
    from itertools import combinations
    assert len(repeated)==44
    assert [(a,b,c) for a,b,c in combinations(sorted(repeated),3)
            if a*(b+c)==b*c]==[(180,288,480)]
    chosen=old|{442,420,390}
    assert [cost(p,chosen) for p in primes]==[16,15,11]
    print('separate 51, joint 48, net at most 47')
    minimum.cache_clear()


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    example()
