"""Verify the progression list and the rooted product count on small examples."""
from itertools import combinations
from math import log2
from tree import edges


def maximum(k,m):
    aps=edges(m,k)
    for size in range(m,0,-1):
        for sites in combinations(range(m),size):
            mask=sum(1<<i for i in sites)
            if all(e & mask!=e for e in aps):
                return sites


def check(k,m,active):
    b=2*k-1
    length=4*k*b*m
    anchors=[length+b*i for i in maximum(k,m)]
    s=len(anchors)
    assert 1<=active<=s
    expected=[tuple(i*x for i in range(k)) for x in anchors]
    expected.extend(tuple(x+i for i in range(k)) for x in anchors[:active])
    sites=sorted(set().union(*expected))
    assert len(sites)==1+(k-1)*(s+active)
    assert min(sites)==0 and max(sites)<k*length
    actual=[]
    ground=set(sites)
    for x,y in combinations(sites,2):
        row=tuple(x+i*(y-x) for i in range(k))
        if ground.issuperset(row):
            actual.append(row)
    assert sorted(expected)==sorted(actual)
    assert len(set().union(*(set(row) for row in expected[:s])))==1+s*(k-1)

    def partition(t):
        # At an active index, subtract choices taking the full list and
        # any proper subset of the k-1 nonanchor sites of the block.
        root_free=((1+t)**k-t**k)*(1+t)**(k-2)
        root_present=root_free-t**(k-1)*((1+t)**(k-1)-t**(k-1))
        idle=(1+t)**(k-1)
        return root_free**active*idle**(s-active)+t*root_present**active*(idle-t**(k-1))**(s-active)

    f,z=map(partition,(1,3))
    rank=(k-1)*s+(k-2)*active+int(s==active)
    if len(sites)<=19:
        forbidden=[sum(1<<sites.index(v) for v in row) for row in actual]
        hist=[0]*(len(sites)+1)
        for mask in range(1<<len(sites)):
            if all(mask & e!=e for e in forbidden):
                hist[bin(mask).count('1')]+=1
        assert max(i for i,c in enumerate(hist) if c)==rank
        assert (f,z)==(sum(hist),sum(c*3**i for i,c in enumerate(hist)))
    return s,len(sites),rank,round(log2(f*f/z),6)


if __name__=='__main__':
    print('k M active s sites rank loss')
    for k,m in ((3,4),(3,12),(4,4),(4,10),(5,5),(5,12),(6,12)):
        s=len(maximum(k,m))
        for active in sorted({1,s-1,s}):
            print(k,m,active,*check(k,m,active))
