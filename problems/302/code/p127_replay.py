"""Verify stage-127 witnesses and reconstruct three forward calculations."""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import joint_prices as jp
from carry import PS,weights,G,X,UNIT,HERE
from p127_transfer import close
from p127 import write_weights
from p127_band import finite
from p127_upper import envelope
from p127_local import check
from shared_replay import merge



def checks(w,binary=None):
    write_weights(w/'weights127')
    close(w/'weights127',w/'actual127',binary)
    envelope(w/'upper127')
    finite(w/'upper127',w/'finite127')
    assert jp.records(w/'finite127')==jp.records(HERE/'p127_finite.tsv')


def extend(w,run,forward,reverse,*,blocks=False):
    checks(w,w/'profile89')
    for label,files in [('return',['actual127']),('limit',['upper127']),
                        ('union',['optimist','middle89','upper89','upper127'])]:
        merge([w/'merged89']+[w/x for x in files],w/'merged127')
        run('integral127',[forward,w/'trace',HERE/'carry.tsv',w/'merged127',w/'profile127','3'])
        assert jp.records(w/'integral127')==jp.records(HERE/f'p127_{label}.tsv')
        if label=='return':
            run('reverse127',[reverse[0],w/'profile127',*reverse[2:]])
            assert not (w/'reverse127').stat().st_size
            if blocks:
                (w/'merged127').rename(w/'blockbase')
                (w/'profile127').rename(w/'blockprofile')
        if blocks and label=='union':
            from block_replay import extend as replay_blocks
            replay_blocks(w,run,forward,lost=blocks if blocks in ('lost','runs','three','stages') else False)


def compare():
    old=jp.records(HERE/'p89_return.tsv')
    rows=jp.records(HERE/'p127_return.tsv')
    assert len(rows)==len(old)==len(PS)
    combined=[]
    for p,(a,b,c),(q,u,v),(_,base,_) in zip(PS,old,rows,jp.records(HERE/'propagated.tsv')):
        assert a==q==p and u==b
        combined.append((p,base,c,v))
    jp.integrate(combined,('reference','stage89','stage127'))
    for table in ('limit','union'):
        cap=jp.records(HERE/f'p127_{table}.tsv')
        assert [(p,b) for p,b,_ in cap]==[(p,b) for p,b,_ in old]
        mass=sum(weights[p]*z/G for p,_,z in cap)
        floor=(1-jp.EXTERIOR-mass-Q(len(PS)*X,G))*UNIT//1
        print(table,'method floor',floor)
        assert (floor>827495987423160)==(table=='limit')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check()
    if sys.argv[1:]==['--table']:
        with TemporaryDirectory() as tmp:
            checks(Path(tmp))
    else:
        assert len(sys.argv)==20
        jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                  shared=sys.argv[7],removal='p127')
    compare()
