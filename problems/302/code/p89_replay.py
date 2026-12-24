"""Verify stage-89 witnesses and reconstruct three forward calculations."""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import joint_prices as jp
from carry import PS,weights,G,X,UNIT,HERE
from p89 import close
from p89_upper import envelope
from p89_local import check
from shared_replay import merge
from backward_upper import envelope as middle


def extend(w,run,forward,reverse,*,next_band=False):
    close(w/'actual89',w/'profile2047')
    envelope(w/'upper89')
    middle(w/'middle89',True)
    for label,files in [('return',['actual89']),('limit',['upper89']),
                        ('union',['optimist','middle89','upper89'])]:
        merge([w/'merged2047']+[w/x for x in files],w/'merged89')
        run('integral89',[forward,w/'trace',HERE/'carry.tsv',w/'merged89',w/'profile89','3'])
        assert jp.records(w/'integral89')==jp.records(HERE/f'p89_{label}.tsv')
        if label=='return':
            run('reverse89',[reverse[0],w/'profile89',*reverse[2:]])
            assert not (w/'reverse89').stat().st_size
            if next_band:
                from p127_replay import extend as replay_next
                replay_next(w,run,forward,reverse,blocks=next_band if next_band in ('blocks','lost','runs','three','stages') else False)


def compare():
    old=jp.records(HERE/'backward_return.tsv')
    rows=jp.records(HERE/'p89_return.tsv')
    assert len(rows)==len(old)==len(PS)
    combined=[]
    for p,(a,b,c),(q,u,v),(_,base,_) in zip(PS,old,rows,jp.records(HERE/'propagated.tsv')):
        assert a==q==p and u==b
        combined.append((p,base,c,v))
    jp.integrate(combined,('reference','backward','stage89'))
    for table in ('limit','union'):
        cap=jp.records(HERE/f'p89_{table}.tsv')
        assert [(p,b) for p,b,_ in cap]==[(p,b) for p,b,_ in old]
        mass=sum(weights[p]*z/G for p,_,z in cap)
        floor=(1-jp.EXTERIOR-mass-Q(len(PS)*X,G))*UNIT//1
        print(table,'method floor',floor)
        assert floor>827495987423160


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check()
    if sys.argv[1:]==['--table']:
        with TemporaryDirectory() as tmp:
            close(Path(tmp)/'anchors')
            envelope(Path(tmp)/'upper')
    else:
        assert len(sys.argv)==20
        jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                  shared=sys.argv[7],removal='p89')
    compare()
