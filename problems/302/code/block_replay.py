"""Reproduce the block comparisons and the conditional rank update."""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import joint_prices as jp
from carry import PS,weights,G,X,UNIT,HERE
from shared_replay import merge
from block_transfer import compute
from block_groups import build
from block_upper import build as restrict


def checks(w,binary=None):
    restrict(w/'restricted')
    compute(w/'restricted',w/'finite',w/'anchors',binary)
    assert (w/'anchors.diagnostic').read_bytes()==(HERE/'block_diagnostic.tsv').read_bytes()
    assert (w/'finite').read_bytes()==(HERE/'block_finite.tsv').read_bytes()


def extend(w,run,forward,*,lost=False):
    checks(w,w/'blockprofile')
    def replay(name):
        run('integralblock',[forward,w/'trace',HERE/'carry.tsv',w/'testblock',w/'samplesblock','3'])
        assert jp.records(w/'integralblock')==jp.records(HERE/f'block_{name}.tsv')
    for j in range(4):
        build(w/'blockbase',w/'merged127',w/'testblock',j)
        replay('drop'+str(j))
    for label,files in [('tight',['optimist','restricted']),('gain',['anchors'])]:
        merge([w/'blockbase']+[w/x for x in files],w/'testblock')
        replay(label)
    if lost:
        from lost_replay import extend as replay_losses
        replay_losses(w,run,forward,runs=lost if lost in ('runs','three','stages') else False)


def compare():
    old=jp.records(HERE/'p127_return.tsv')
    assert len(old)==len(PS)
    for name in ['drop0','drop1','drop2','drop3','tight','gain']:
        rows=jp.records(HERE/f'block_{name}.tsv')
        assert [(p,b) for p,b,_ in rows]==[(p,b) for p,b,_ in old]
        assert [p for p,_,_ in rows]==list(PS)
        assert all(z>=0 for p,b,z in rows)
        mass=sum(weights[p]*z/G for p,_,z in rows)
        value=1-jp.EXTERIOR-mass
        print(name,'floor',(value-Q(len(PS)*X,G))*UNIT//1,'ceiling',-(-value*UNIT//1))
        if name.startswith('drop'):assert value*UNIT<827495987423160
    combined=[(p,base,c,v) for (p,_,c),(_,_,v),(_,base,_) in
              zip(old,rows,jp.records(HERE/'propagated.tsv'))]
    jp.integrate(combined,('reference','stage127','blocks'))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    if sys.argv[1:]==['--table']:
        with TemporaryDirectory() as tmp:checks(Path(tmp))
    else:
        assert len(sys.argv)==20
        jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                  shared=sys.argv[7],removal='blocks')
    compare()
