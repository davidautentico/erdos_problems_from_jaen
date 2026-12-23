"""Integrate the projected surplus certificates and replay the reverse pass."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import pair_check
import pair_block
ROUNDS=12
import joint_prices as jp
import carry
from carry import PS,weights,UNIT,ceil,G,X,HERE

def estimates(rows):
    assert [row[0] for row in rows]==PS
    result=[]
    for label,offset in [('all',1),('terminal',6)]:
        mass=last=0
        count=total=peak=0
        for line in rows:
            p=line[0]
            n,h,d,s,m=line[offset:offset+5]
            assert m>=last and 0<=n<=69214 and 0<=d<=s<=n*d
            assert bool(n)==bool(h)==bool(d)
            mass+=weights[p]*(m-last)/G
            last=m
            count+=n
            peak=max(peak,d)
            total+=s
            if p==709 or p==5003:
                print(label,'through',p,'count',count,'peak',peak,'sum',total,
                      'upper gain',ceil(mass*UNIT))
                result.append((count,peak,total,ceil(mass*UNIT)))
    return result


def compare(rows):
    previous=jp.records(HERE/'propagated.tsv')
    assert len(rows)==len(previous)==len(PS)
    combined=[]
    for (p,a,c),(q,b,v),prime in zip(rows,previous,PS):
        assert p==q==prime and a==v
        combined.append((p,b,v,c))
    jp.integrate(combined,('reference','propagated','projected'))


def run_pass(w,run,args,command,tools):
    decode,envelope,forward,audit=tools
    run('prior',args+[w/'extended',carry.ROWS,w/'trace','trace'])
    prior=jp.records(w/'prior')
    assert prior==jp.records(HERE/'propagated.tsv')
    run('decoded',[decode,w/'trace',w/'ranks'])
    assert jp.records(w/'decoded')==[(p,c) for p,b,c in prior]
    ctrl=[w/'delay',w/'trim',w/'plain']
    rot=[w/'again',w/'rotated',w/'immediate']
    cmd=command[:1]+[w/'ranks']+command[2:]+ctrl+rot[1:]+[w/'local','project']
    run('slacks',[audit,*cmd[1:-1]])
    assert jp.records(w/'slacks')==jp.records(HERE/'slack.tsv')
    run('old_pass',cmd)
    assert not (w/'old_pass').stat().st_size
    pair_check.check(HERE/'pair_price.tsv',w/'pairs')
    cmd[-1]=w/'pairs'
    run('projected',cmd)
    assert jp.records(w/'projected')==jp.records(HERE/'projected.tsv')
    run('bounds',[envelope,w/'ranks',w/'projected'])
    assert jp.records(w/'bounds')==jp.records(HERE/'surplus.tsv')
    run('rounds',cmd+[str(ROUNDS)])
    assert jp.records(w/'rounds')==jp.records(HERE/'cycles.tsv')
    run('forward',[forward,w/'trace',carry.ROWS,w/'projected',w/'new','3'])
    run('fixed',[audit,w/'new',*cmd[2:]])
    assert jp.records(w/'fixed')==jp.records(HERE/'fixed.tsv')
    run('second',[cmd[0],w/'new',*cmd[2:]])
    assert not (w/'second').stat().st_size
    run('terminal',[forward,w/'trace',carry.ROWS,w/'projected',w/'term','4'])
    assert jp.records(w/'terminal')==jp.records(HERE/'terminal.tsv')
    return jp.records(w/'forward')


def cycles(rows):
    assert len(rows)==ROUNDS*(len(PS)-1)
    prefix=jp.records(HERE/'propagated.tsv')
    base=sum(weights[p]*m/G for p,_,m in prefix)
    error=Q(len(PS)*X,G)
    totals=[]
    it=iter(rows)
    for r in range(1,ROUNDS+1):
        mass=last=0
        for p in PS[1:]:
            a,q,peak,m=next(it)
            assert a==r and p==q and m>=last and peak>=0
            mass+=weights[p]*(m-last)/G
            last=m
        floor=(1-jp.EXTERIOR-base-error-mass)*UNIT//1
        print('round',r,'gain cap',ceil(mass*UNIT),'method floor',floor)
        totals.append((ceil(mass*UNIT),floor))
    return totals


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    pair_block.check()
    with TemporaryDirectory() as tmp:
        pair_check.check(HERE/'pair_price.tsv',Path(tmp)/'costs')
    arcs=jp.records(HERE/'slack.tsv')
    assert len(arcs)==1314 and sum(x[2] for x in arcs)==12026405
    assert sum(x[3] for x in arcs)==6995186
    assert all(0<=x[3]<=x[2]<=69214 and x[7]>=0 for x in arcs)
    fixed=jp.records(HERE/'fixed.tsv')
    assert [row[:2] for row in fixed]==[row[:2] for row in arcs]
    assert sum(x[2] for x in fixed)==12027130 and sum(x[3] for x in fixed)==6995911
    assert all(0<=x[3]<=x[2]<=69214 and x[7]>=0 for x in fixed)
    assert (709,262312,28579,28579) in jp.records(HERE/'projected.tsv')
    assert (61,2898,349,348) in jp.records(HERE/'projected.tsv')
    estimates(jp.records(HERE/'surplus.tsv'))
    cycles(jp.records(HERE/'cycles.tsv'))
    out=jp.records(HERE/'return.tsv')
    if sys.argv[1:]!=['--table']:
        assert len(sys.argv)==19
        assert out==jp.replay(*sys.argv[7:],carry=sys.argv[1:3],reverse=sys.argv[3:7])
    print('terminal source only')
    compare(jp.records(HERE/'terminal.tsv'))
    print('all sources')
    compare(out)
