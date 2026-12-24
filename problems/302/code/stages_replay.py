"""Audit the local trees, prime comparisons and integrated replay."""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import joint_prices as jp
from carry import PS,weights,G,X,UNIT,HERE
from shared_replay import merge
from block_upper import build
from stages import grant,estimates,tighten,thresholds,read
from stages_transfer import targets,combine,extract,audit
from stages_cost import transfers
from stages_hull import hull
from joint_test import layers
from removal_small import minimum


def finite():
    E=layers(62)
    for h,r in targets.items():
        assert audit(HERE/f'stages_{h}.tsv',h)==r
        extra=sum(minimum(tuple(t for group in E.values() for t in group if t[2]<=h//p))
                  for p in PS if p>127)
        print(h,r,extra,h-r-extra)


def checks(w,full=False):
    finite()
    C={(p,h):v for p,h,v in read(HERE/'stages_inputs.tsv')}
    if full:assert C==extract(w/'samplethree')
    else:build(w/'restricted')
    J=transfers()
    combine(C,w/'stgain',J)
    W=tighten(estimates(w/'restricted'),HERE/'runs_covers.tsv')
    old={(p,h):v for p,h,v in read(HERE/'three_inputs.tsv')}
    for t in thresholds+(0,):grant(W,t,w/f'st{t}')
    if full:assert (w/'st97').read_bytes()==(w/'threenarrow').read_bytes()
    grant(hull(W,old,J),97,w/'sthull')


names=thresholds[:-1]+(0,'hull','gain')


def extend(w,run,forward):
    checks(w,True)
    for name in names:
        baseline='threemerged' if name=='gain' else 'runmerged'
        merge([w/baseline,w/f'st{name}'],w/'stmerge')
        run('integralstage',[forward,w/'trace',HERE/'carry.tsv',w/'stmerge',w/'stgrid','3'])
        assert jp.records(w/'integralstage')==jp.records(HERE/f'stages_result_{name}.tsv')


def compare():
    old=jp.records(HERE/'three_result_774.tsv')
    assert [p for p,_,_ in old]==list(PS)
    for name in thresholds+(0,'hull','gain'):
        table='three_result_narrow.tsv' if name==97 else f'stages_result_{name}.tsv'
        rows=jp.records(HERE/table)
        assert [(p,b) for p,b,_ in rows]==[(p,b) for p,b,_ in old]
        assert all(z>=0 for p,b,z in rows)
        mass=sum(weights[p]*z/G for p,_,z in rows)
        value=1-jp.EXTERIOR-mass
        print(name,'floor',(value-Q(len(PS)*X,G))*UNIT//1,'ceiling',-(-value*UNIT//1))
    combined=[(p,base,c,v) for (p,_,c),(_,_,v),(_,base,_) in
              zip(old,rows,jp.records(HERE/'propagated.tsv'))]
    jp.integrate(combined,('reference','three','stages'))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    if sys.argv[1:]==['--finite']:
        finite()
        sys.exit()
    if sys.argv[1:]==['--table']:
        with TemporaryDirectory() as tmp:checks(Path(tmp))
    else:
        assert len(sys.argv)==20
        jp.replay(*sys.argv[8:],carry=sys.argv[1:3],reverse=sys.argv[3:7],
                  shared=sys.argv[7],removal='stages')
    compare()
