"""Reproduce the two optimistic runs and the forward replay over weighted anchors."""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import joint_prices as jp
from carry import PS,weights,G,X,UNIT
from backward import HERE,close
from backward_upper import envelope
from shared_replay import merge


def extend(w,run,forward,reverse,*,wide=False):
    # minimum_replay calls this before replacing its actual profile by the comparison.
    close(w/'points2047',w/'sample_net')
    for label,table in [('points2047','return'),('later2047','later'),('all2047','limit')]:
        if table!='return':
            envelope(w/label,table=='limit')
        merge([w/'combined_net',w/label],w/'merged2047')
        run('integral2047',[forward,w/'trace',HERE/'carry.tsv',w/'merged2047',w/'profile2047','3'])
        assert jp.records(w/'integral2047')==jp.records(HERE/f'backward_{table}.tsv')
        if table=='return':
            run('reverse2047',[reverse[0],w/'profile2047',*reverse[2:]])
            assert not (w/'reverse2047').stat().st_size
            if wide:
                from p89_replay import extend as replay_wide
                replay_wide(w,run,forward,reverse,next_band=wide if wide in ('p127','blocks','lost','runs','three','stages') else False)


def compare():
    old=jp.records(HERE/'minimum_return.tsv')
    rows=jp.records(HERE/'backward_return.tsv')
    assert len(rows)==len(old)==len(PS)
    combined=[]
    for p,(a,b,c),(q,u,v),(_,base,_) in zip(PS,old,rows,jp.records(HERE/'propagated.tsv')):
        assert a==q==p and u==b
        combined.append((p,base,c,v))
    jp.integrate(combined,('reference','minimum','backward'))
    for table in ('later','limit'):
        cap=jp.records(HERE/f'backward_{table}.tsv')
        assert [(p,b) for p,b,_ in cap]==[(p,b) for p,b,_ in old]
        mass=sum(weights[p]*z/G for p,_,z in cap)
        floor=(1-jp.EXTERIOR-mass-Q(len(PS)*X,G))*UNIT//1
        print(table,'method floor',floor)
        assert floor>827495987423160


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    if sys.argv[1:]==['--table']:
        with TemporaryDirectory() as tmp:
            close(Path(tmp)/'anchors')
            envelope(Path(tmp)/'upper',True)
    else:
        assert len(sys.argv)==20
        jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                  shared=sys.argv[7],removal='backward')
    compare()
