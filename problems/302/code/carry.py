"""Reproduce the 719 transfer, the obstruction and the propagated ceiling."""
from bisect import bisect_right
from pathlib import Path
from fractions import Fraction as Q
import sys
import subprocess
from tempfile import TemporaryDirectory
import joint_prices as jp
import joint_test as jt

HERE=Path(__file__).parent
ROWS=HERE/'carry.tsv'
PS=jt.PS
LATE=[p for p in PS if p>719]
G=10**24
X=63000000
UNIT=10**15
rho=Q(1)
weights={}
for p in PS:
    weights[p]=rho
    rho*=Q(p-1,p)


def ceil(x):
    return -(-x//1)


def direct(late,path,expected):
    rows=subprocess.check_output([late,path]).splitlines()
    assert len(rows)==len(LATE)
    a=b=0
    for p,line in zip(LATE,rows):
        q,n,s=map(int,line.split())
        assert q==p
        a+=weights[p]*s/G
        b+=weights[p]*(s+n)/G
    print(path.name,'direct',a*UNIT//1)
    assert a*UNIT//1==b*UNIT//1==expected


def verify_full(w,gen,check):
    with (w/'all').open('wb') as out:
        subprocess.run([gen,w/'exact','--carry'],stdout=out,check=True)
    assert (w/'all').read_bytes()==ROWS.read_bytes()
    with ROWS.open('rb') as f:
        assert subprocess.check_output([check,w/'exact'],stdin=f)==ROWS.read_bytes()


def obstruction(path):
    old=jp.records(HERE/'bands.tsv')
    assert ROWS.read_bytes().startswith((HERE/'bands.tsv').read_bytes())
    grid=sorted(set(jt.grid())|{row[2] for row in old})
    samples=jp.records(path)
    assert [h for h,v in samples]==grid and len(grid)==89820
    ends=sorted(row[3] for row in old)
    # Charge rows lost by the right endpoint and all possible
    # growth of the prefix rank over a gap in the sampled heights.
    def excess(start,early=False):
        largest=mass=0
        if early:
            gaps=jp.records(HERE/'gaps719.tsv')
            assert gaps[-1][0]==start
            for t,value in gaps:
                assert value>=largest and 0<t<=start
                mass+=ceil(Q(G*(value-largest),t))
                largest=value
        for (h,v),(k,w) in zip(samples,samples[1:]):
            assert h<k and v<=w
            if k<=start or h+1==k:
                continue
            t=max(start,h+1)
            if t>=k:
                continue
            loss=bisect_right(ends,k)-bisect_right(ends,t)
            bound=w-v+loss
            if bound>largest:
                mass+=ceil(Q(G*(bound-largest),t))
                largest=bound
        h=grid[-1]
        if h<X:
            count=len(ends)-bisect_right(ends,h+1)
            if count>largest:
                mass+=ceil(Q(G*(count-largest),h+1))
        return weights[727]*mass/G
    t=last=0
    rows=jp.records(HERE/'chain.tsv')
    assert [p for p,_,_ in rows]==LATE
    for p,peak,m in rows:
        t+=weights[p]*(m-last)/G
        last=m
    assert ceil(t*UNIT)==570944758877
    print('sampled bound',ceil(t*UNIT))
    assert min(row[2] for row in jp.records(ROWS) if row[1]>719)==271943
    assert ceil((t+excess(271943))*UNIT)==610131226568
    err=excess(271943,True)
    base=sum(weights[p]*v/G for p,_,_,v in jp.records(HERE/'crossings.tsv'))
    floor=(1-jp.EXTERIOR-base-t-err-Q(670*X,G))*UNIT//1
    print('all heights bound',ceil((t+err)*UNIT),'method floor',floor)
    assert floor>827495987423160


def compare(rows):
    previous=jp.records(HERE/'crossings.tsv')
    assert len(rows)==len(previous)==len(PS)
    combined=[]
    for (p,a,c),(q,b,_,v),prime in zip(rows,previous,PS):
        assert p==q==prime and a==b
        if p<=719:
            assert c==v
        combined.append((p,a,v,c))
    jp.integrate(combined,('reference','through719','through5003'))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check,late,chain,*args=sys.argv[1:]
    with TemporaryDirectory() as tmp:
        iso=Path(tmp)/'isolated'
        with ROWS.open('rb') as f,iso.open('wb') as out:
            subprocess.run([check],stdin=f,stdout=out,check=True)
        example=[(p,x,y,z) for a,p,l,r,x,y,z in jp.records(iso)
                 if a>683 and p<=727 and l<=1031219<r]
        assert example==[(709,930086,477157,979838),(719,957566,491077,1008038),
                         (727,905210,476185,1004714),(727,979838,502357,1030886)]
        assert jt.rank(tuple(t[1:] for t in example))==3
        direct(late,iso,227811264574)
        direct(late,ROWS,227813432947)
    with ROWS.open('rb') as f:
        assert subprocess.check_output([chain],stdin=f)==(HERE/'chain.tsv').read_bytes()
    obstruction(HERE/'prefix719.tsv')
    rows=jp.records(HERE/'propagated.tsv')
    if args:
        assert len(args)==13
        assert rows==jp.replay(*args[1:],carry=(args[0],check))
    compare(rows)
