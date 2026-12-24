"""Reproduce the losses, local certificates and integrated comparisons."""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import joint_prices as jp
from carry import PS,weights,G,X,UNIT,HERE
from shared_replay import merge
from block_upper import build
from lost import example,report,read,extract,optimistic,repaired,families


def checks(w,full=False):
    example()
    B={(p,h):v for p,h,v in read(HERE/'lost_inputs.tsv')}
    if full:
        assert B==extract(w/'samplesblock')
        assert report(w/'blockprofile',w/'samplesblock')==list(read(HERE/'lost.tsv'))
    else:
        build(w/'restricted')
    F=list(families())
    assert len(F)==143 and all(a==b==0 for p,h,r,a,b,rows in F)
    optimistic(w/'restricted',B,w/'cap')
    for label in ('direct','wide'):
        repaired(B,w/label,label=='wide')


def extend(w,run,forward,*,runs=False):
    checks(w,True)
    for label in ('cap','direct','wide'):
        merge([w/'testblock',w/label],w/'lostmerged')
        run('integrallost',[forward,w/'trace',HERE/'carry.tsv',w/'lostmerged',w/'samplelost','3'])
        assert jp.records(w/'integrallost')==jp.records(HERE/f'lost_{label}.tsv')
    if runs:
        from runs_replay import extend as replay_runs
        replay_runs(w,run,forward,three=runs if runs in ('three','stages') else False)


def compare():
    old=jp.records(HERE/'block_gain.tsv')
    assert [p for p,_,_ in old]==list(PS)
    for name in ['cap','direct','wide']:
        rows=jp.records(HERE/f'lost_{name}.tsv')
        assert [(p,b) for p,b,_ in rows]==[(p,b) for p,b,_ in old]
        assert all(z>=0 for p,b,z in rows)
        mass=sum(weights[p]*z/G for p,_,z in rows)
        value=1-jp.EXTERIOR-mass
        floor=(value-Q(len(PS)*X,G))*UNIT//1
        print(name,'floor',floor,'ceiling',-(-value*UNIT//1))
        if name=='cap':
            assert floor>827495987423160
            continue
        combined=[(p,base,c,v) for (p,_,c),(_,_,v),(_,base,_) in
                  zip(old,rows,jp.records(HERE/'propagated.tsv'))]
        jp.integrate(combined,('reference','blocks',name))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    if sys.argv[1:]==['--table']:
        with TemporaryDirectory() as tmp:checks(Path(tmp))
    else:
        assert len(sys.argv)==20
        jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                  shared=sys.argv[7],removal='lost')
    compare()
