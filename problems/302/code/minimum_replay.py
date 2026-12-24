"""Numerical replay and all-height comparison for the minimum-cover note."""
from array import array
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import joint_prices as jp
from carry import PS,weights,G,X,UNIT
from minimum_check import HERE,example,verify
from shared_replay import merge
from joint_test import grid


def upper(binary,exact,path):
    table=jp.records(exact)
    assert [h for h,_ in table[:1781]]==list(range(1,1782))
    t=[0]+[h-f for h,f in table[:1781]]
    n=len(grid())
    counts={}
    # Running sum of the disjoint child ranks contributed by larger primes.
    sums=[0]*1782
    with Path(binary).open('rb') as b,Path(path).open('w') as f:
        for i in reversed(range(PS.index(37),len(PS))):
            p=PS[i]
            b.seek(4*n*i)
            old=array('i')
            old.fromfile(b,1781)
            for h in range(1,1782):
                v=t[h]-sums[h]
                assert v>=old[h-1]
                if v>old[h-1]:
                    counts[p]=counts.get(p,0)+1
                    print(p,h,v,0,file=f)
                if p*p>h:
                    sums[h]+=t[h//p]
    assert counts=={37:918,41:832,43:606,47:351}


def extend(w,run,forward,reverse,*,backward=False):
    assert jp.records(w/'final_net')==jp.records(HERE/'removal_return.tsv')
    verify(w/'actual',w/'net_grid')
    upper(w/'net_grid',w/'exact',w/'optimist')
    for label,table in [('actual','minimum_return.tsv'),('optimist','minimum_limit.tsv')]:
        merge([w/'all_net',w/label],w/'combined_net')
        run('weighted',[forward,w/'trace',HERE/'carry.tsv',w/'combined_net',w/'sample_net','3'])
        assert jp.records(w/'weighted')==jp.records(HERE/table)
        if label=='actual':
            run('after_minimum',reverse)
            assert not (w/'after_minimum').stat().st_size
            if backward:
                from backward_replay import extend as replay_backward
                replay_backward(w,run,forward,reverse,wide=backward if backward in ('p89','p127','blocks','lost','runs','three','stages') else False)
    return jp.records(HERE/'minimum_return.tsv')


def compare():
    old=jp.records(HERE/'removal_return.tsv')
    rows=jp.records(HERE/'minimum_return.tsv')
    cap=jp.records(HERE/'minimum_limit.tsv')
    assert len(rows)==len(old)==len(cap)==len(PS)
    combined=[]
    mass=0
    for p,(a,b,c),(q,u,v),(l,t,z),(_,base,_) in zip(PS,old,rows,cap,jp.records(HERE/'propagated.tsv')):
        assert a==q==p==l and u==b==t
        combined.append((p,base,c,v))
        mass+=weights[p]*z/G
    jp.integrate(combined,('reference','removal','minimum'))
    floor=(1-jp.EXTERIOR-mass-Q(len(PS)*X,G))*UNIT//1
    print('method floor',floor)
    assert floor>827495987423160


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    example()
    if sys.argv[1:]==['--table']:
        with TemporaryDirectory() as tmp:
            verify(Path(tmp)/'anchors')
    else:
        assert len(sys.argv)==20
        jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                  shared=sys.argv[7],removal='minimum')
    compare()
