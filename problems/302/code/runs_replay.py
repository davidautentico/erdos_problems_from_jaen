"""Reproduce the unchanged runs, the local comparison and five integrations."""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import joint_prices as jp
from carry import PS,weights,G,X,UNIT,HERE
from shared_replay import merge
from block_upper import build
from runs import estimates,points,tighten,cap,actual,extract,read
from runs_local import check
from runs_fraction import restrict

labels=('runs','all','tight','fraction','actual')


def checks(w,full=False):
    check()
    C={(p,h):v for p,h,v in read(HERE/'runs_inputs.tsv')}
    if full:assert C==extract(w/'samplelost')
    else:build(w/'restricted')
    W=estimates(w/'restricted')
    assert list(points(W,C))==list(read(HERE/'runs.tsv'))
    for mode in ('runs','all'):cap(W,C,w/('rr'+mode),mode)
    tighten(W,HERE/'runs_covers.tsv')
    cap(W,C,w/'rrtight','all')
    restrict(W,C,w/'rrfraction')
    actual(C,w/'actualruns')


def extend(w,run,forward,*,three=False):
    checks(w,True)
    for label in labels:
        merge([w/'lostmerged',w/('actualruns' if label=='actual' else 'rr'+label)],w/'runmerged')
        run('integralrun',[forward,w/'trace',HERE/'carry.tsv',w/'runmerged',w/'samplerun','3'])
        assert jp.records(w/'integralrun')==jp.records(HERE/f'runs_{label}.tsv')
    if three:
        from three_replay import extend as replay_three
        replay_three(w,run,forward,stages=three=='stages')


def compare():
    old=jp.records(HERE/'lost_wide.tsv')
    assert [p for p,_,_ in old]==list(PS)
    for name in labels:
        rows=jp.records(HERE/f'runs_{name}.tsv')
        assert [(p,b) for p,b,_ in rows]==[(p,b) for p,b,_ in old]
        assert all(z>=0 for p,b,z in rows)
        mass=sum(weights[p]*z/G for p,_,z in rows)
        value=1-jp.EXTERIOR-mass
        floor=(value-Q(len(PS)*X,G))*UNIT//1
        print(name,'floor',floor,'ceiling',-(-value*UNIT//1))
    combined=[(p,base,c,v) for (p,_,c),(_,_,v),(_,base,_) in
              zip(old,rows,jp.records(HERE/'propagated.tsv'))]
    jp.integrate(combined,('reference','lost','actual'))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    if sys.argv[1:]==['--table']:
        with TemporaryDirectory() as tmp:checks(Path(tmp))
    else:
        assert len(sys.argv)==20
        jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                  shared=sys.argv[7],removal='runs')
    compare()
