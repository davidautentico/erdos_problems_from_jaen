"""Reproduce the conditional net prices and the optimistic comparison."""
from collections import Counter
from tempfile import TemporaryDirectory
from pathlib import Path
import sys
import joint_prices as jp
import shared_check
from shared_replay import merge
from removal import HERE,verify
from removal_small import example
from reproject import estimates,weights,PS,X,G,UNIT,Q


def discounts(w):
    table=HERE/'removal.tsv'
    rows=verify(table,w/'discounts')
    assert len(rows)==len(jp.records(table))==10322
    assert len(jp.records(w/'discounts'))==14711
    counts=Counter(r[0] for r in jp.records(table))
    with (w/'lower').open('w') as f:
        for i,(p,q,h,n) in enumerate(jp.records(w/'offers'),1):
            value=n-max(4,counts[i])
            assert value>0
            print(p,q,h,value,file=f)


def extend(w,run,command,envelope,forward):
    discounts(w)
    run('ideal_net',command+[w/'lower'])
    run('cap_net',[envelope,w/'shared',w/'ideal_net'])
    assert jp.records(w/'cap_net')==jp.records(HERE/'removal_limit.tsv')
    run('net',command+[w/'offers',w/'discounts'])
    assert jp.records(w/'net')==jp.records(HERE/'removal_anchors.tsv')
    merge([w/'merged',w/'net'],w/'all_net')
    run('final_net',[forward,w/'trace',HERE/'carry.tsv',w/'all_net',w/'net_grid','3'])
    return jp.records(w/'final_net')


def compare(path):
    old=jp.records(HERE/'shared_return.tsv')
    rows=jp.records(path)
    assert len(rows)==len(old)==len(PS)
    combined=[]
    for p,(a,b,c),(q,u,v),(_,base,_) in zip(PS,old,rows,jp.records(HERE/'propagated.tsv')):
        assert a==q==p and u==b
        combined.append((p,base,c,v))
    jp.integrate(combined,('reference','shared','removal'))
    cap=estimates(jp.records(HERE/'removal_limit.tsv'))[1]
    assert cap==(9389,25,52403,508811829928)
    mass=sum(weights[p]*v/G for p,_,v in old)
    floor=(1-jp.EXTERIOR-mass-Q(len(PS)*X,G))*UNIT//1-cap[-1]
    print('one-pass method floor',floor)
    assert floor>827495987423160


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    example()
    out=HERE/'removal_return.tsv'
    if sys.argv[1:]==['--table']:
        with TemporaryDirectory() as tmp:
            w=Path(tmp)
            shared_check.check(HERE/'shared.tsv',w/'offers')
            discounts(w)
    else:
        assert len(sys.argv)==20
        assert jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                         shared=sys.argv[7],removal=True)==jp.records(out)
    compare(out)
