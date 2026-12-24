"""Reproduce the two conditional transfers and three upper comparisons."""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import joint_prices as jp
from carry import PS,weights,G,X,UNIT,HERE
from shared_replay import merge
from block_upper import build
from three import verify,audit,finite,read,extract,propagate,primes,heights
from three_transfer import combine
from three_limit import comparisons


def checks(w,full=False):
    verify()
    C={(p,h):v for p,h,v in read(HERE/'three_inputs.tsv')}
    if full:assert C==extract(w/'samplerun')
    else:build(w/'restricted')
    comparisons(w/'restricted',C,w)
    envelopes=[]
    for name in ('threecap','threenarrow','threeband'):
        D={(p,h):v for p,h,v,_ in read(w/name)}
        for p in primes:
            for h in heights:
                D[p,h]=max(D.get((p,h),0),D.get((p,h-1),0),C.get((p,h),0))
        envelopes.append(D)
    for rank in (772,774):
        path=HERE/f'three_{rank}.tsv'
        assert audit(path)==rank
        W=combine(path)
        assert W[127][5922]>=rank
        dest=w/f'three{rank}'
        propagate(C,W,dest,False)
        assert all(v<=D[p,h] for D in envelopes for p,h,v,_ in read(dest))
    finite()


def extend(w,run,forward,*,stages=False):
    checks(w,True)
    for name in ['band','cap','narrow','772','774']:
        merge([w/'runmerged',w/('three'+name)],w/'threemerged')
        run('integralthree',[forward,w/'trace',HERE/'carry.tsv',w/'threemerged',w/'samplethree','3'])
        assert jp.records(w/'integralthree')==jp.records(HERE/f'three_result_{name}.tsv')
    if stages:
        from stages_replay import extend as replay_stages
        replay_stages(w,run,forward)


def compare():
    old=jp.records(HERE/'runs_actual.tsv')
    assert [p for p,_,_ in old]==list(PS)
    for name in ['band','cap','narrow','772','774']:
        rows=jp.records(HERE/f'three_result_{name}.tsv')
        assert [(p,b) for p,b,_ in rows]==[(p,b) for p,b,_ in old]
        assert all(z>=0 for p,b,z in rows)
        mass=sum(weights[p]*z/G for p,_,z in rows)
        value=1-jp.EXTERIOR-mass
        print(name,'floor',(value-Q(len(PS)*X,G))*UNIT//1,'ceiling',-(-value*UNIT//1))
        if name in ('772','774'):
            combined=[(p,base,c,v) for (p,_,c),(_,_,v),(_,base,_) in
                      zip(old,rows,jp.records(HERE/'propagated.tsv'))]
            jp.integrate(combined,('reference','runs',name))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    if sys.argv[1:]==['--table']:
        with TemporaryDirectory() as tmp:checks(Path(tmp))
    else:
        assert len(sys.argv)==20
        jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                  shared=sys.argv[7],removal='three')
    compare()
