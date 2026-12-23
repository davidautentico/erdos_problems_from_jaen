"""Verify joint covers on original denominators, with no search assumptions."""
from pathlib import Path
from collections import Counter
import sys
import joint_test as jt


def small():
    layers=jt.layers(1332)
    a,b=tuple(layers[41]),tuple(layers[43])
    assert max(t[-1] for t in a+b)<=1312
    assert (len(a),len(b))==(24,21)
    assert (jt.rank(a),jt.rank(b),jt.rank(a+b))==(13,11,23)
    print('layers 41 and 43 at heights 1312..1332 cost 13, 11 and 23')


def check(file,destination):
    small()
    triples=[e for group in jt.layers(719).values() for e in group]
    seen=set()
    sizes=Counter()
    with Path(destination).open('w') as f:
        for line in Path(file).read_text().splitlines():
            p,q,h,n,*v=map(int,line.split())
            assert (p,q,h) not in seen
            seen.add((p,q,h))
            assert 5<=p<q<=719 and p in jt.PS and q in jt.PS
            assert q*(q+1)//2<=h<p*p
            primes=jt.PS[jt.PS.index(p):jt.PS.index(q)+1]
            assert len(v)==n and sorted(set(v))==v and 1<=v[0]<=v[-1]<=h
            right=min([p*p-1]+[(h//r+1)*r-1 for r in primes])
            cover=set(v)
            products=Counter()
            for r in primes:
                m=h//r
                assert right//r==m
                child={x//r for x in v if x%r==0}
                for a,b,c in triples:
                    if c<=m:
                        assert a in child or b in child or c in child
                for b in range(r//2+1,m+1):
                    a=r-b
                    products[a*b]+=1
                    assert a*b in cover or a in child or b in child
            assert any(products[x]>=2 for x in v)
            sizes[len(primes)]+=1
            print(p,q,right,n,file=f)
    print(len(seen),'joint covers, block sizes',dict(sorted(sizes.items())))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check(*sys.argv[1:])
