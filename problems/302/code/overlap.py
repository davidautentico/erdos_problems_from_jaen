"""Directed lower bound for exterior omissions off all L-smooth internal triples."""
from bisect import bisect_left
from fractions import Fraction as Q
from pathlib import Path
from exterior import P,L,GRID,UNIT,small,mid,patterns,safe,weights,path_credit
from paths import labels,primes

HERE=Path(__file__).parent


def read(name):
    return [tuple(map(int,line.split())) for line in (HERE/name).read_text().splitlines()]


def support_bound():
    bins=read('exterior.tsv')
    assert [row[:4] for row in bins]==[(k,a,d,j) for k,a in patterns()
                                     for d in (0,1) for j in (0,1)]
    entries=read('integrals.tsv')
    assert [cut for cut,_ in entries]==[250000,500000,1000000,2000000,5000000,14000000]
    assert all(v>0 for _,v in entries)
    paths=dict(entries)
    w,rho=weights()
    full=path_credit(paths)
    medium=[p for p in primes(L) if p>P]
    prefix=[0]
    for p in medium:
        prefix.append(prefix[-1]+GRID//p)
    ts=[(t,next((p for p in small if t%p==0),P+1),
         not any(t%p==0 for p in mid)) for t in labels() if safe(t,4)]
    kept={}
    for k,a in patterns():
        h=a<<k
        for sign in (0,1):
            # For sums s>2L. For differences 3s>2L.
            floor_r=max(P+1,2*L//((3 if sign else 1)*h)+1)
            mixed=pure=0
            for t,least,light in ts:
                if a>least or not safe(h*t,3):
                    continue
                need=6*h*t-1
                if light and floor_r>=need:
                    mixed+=GRID//t
                i=bisect_left(medium,need)
                extra=prefix[-1]-prefix[i] if light else 0
                pure+=(GRID+extra)//t
            for j,val in enumerate((mixed,pure)):
                kept[k,a,sign,j]=Q(val,GRID)
                assert 0<=Q(val,GRID)<=w[k,a,j]
    path=full*kept[1,1,0,1]/w[1,1,1]
    result=[path,Q(0),Q(0)]
    for k,a,sign,j,count,width in bins:
        assert count>=0 and width>=0
        if (k,a,sign)==(1,1,0):
            assert not count and not width
        mass=rho*Q(width,UNIT)
        result[j+1]+=mass*kept[k,a,sign,j]
        full+=mass*w[k,a,j]
    assert int(full*10**15)==58721198407
    gain=sum(result)
    print('path, mixed, pure floors at 1e-15',*[int(x*10**15) for x in result])
    print('total floor, discarded allowance ceiling',int(gain*10**15),
          -((gain-full)*10**15//1))
    frontier=Q('0.827549195312679')
    target=Q('0.827495987423160')
    print('conditional ceiling, spare units',-((gain-frontier)*10**15//1),
          (target-frontier+gain)*10**15//1)
    assert frontier-gain<=target
    return gain


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    support_bound()
