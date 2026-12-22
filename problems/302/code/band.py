"""Directed credits for a range of primitive prime cutoffs."""
from bisect import bisect_left,bisect_right
from fractions import Fraction as Q
import subprocess
import sys
from exterior import GRID,UNIT,P,L,B,small,mid,patterns,safe,weights,path_credit
from paths import labels,primes
from overlap import read


def account(height=False):
    eps=primes(L)
    medium=[e for e in eps if e>P]
    prefix=[0]
    for e in medium:
        prefix.append(prefix[-1]+GRID//e)
    ts=[(t,next((p for p in small if t%p==0),P+1),
         not any(t%p==0 for p in mid)) for t in labels()]
    pure={}
    mixed={}
    for k,a in patterns():
        h=a<<k
        all_units=stable_units=0
        for sign in (0,1):
            bound=max(P+1,2*L//((3 if sign else 1)*h)+1)
            mixed[k,a,sign]=sum(GRID//t for t,least,light in ts
                if light and least>=a and 6*h*t-1<=bound and safe(h*t,3))
        for t,least,light in ts:
            if a>least or not safe(h*t,3):
                continue
            need=6*h*t-1
            i=bisect_left(medium,need)
            j=bisect_right(medium,(L+1)//(6*h*t))
            all_units+=(GRID+(prefix[-1]-prefix[i] if light else 0))//t
            if L>=need:
                stable_units+=(GRID+(max(0,prefix[j]-prefix[i]) if light else 0))//t
        assert 0<=stable_units<=all_units
        pure[k,a]=all_units,stable_units
    w,rho=weights()
    integrals=dict(read('integrals.tsv'))
    assert sorted(integrals)==[250000,500000,1000000,2000000,5000000,B]
    path=path_credit(integrals)*Q(pure[1,1][0],GRID)/w[1,1,1]
    ceil_rho=GRID
    for p in primes(250000):
        ceil_rho=(ceil_rho*(p-1)+p-1)//p
    bins=read('exterior.tsv')
    band=read('band.tsv')
    keys=[(k,a,d,j) for k,a in patterns() for d in (0,1) for j in (0,1)]
    assert [r[:4] for r in band]==[r[:4] for r in bins]==keys
    gain=[path]*19
    for (k,a,d,j,_,v),row in zip(bins,band):
        assert len(row)==40 and min(row[4:])>=0
        h=a<<k
        first=second=0
        for i in range(19):
            if i:
                first+=row[3+i]
                second+=row[21+i]
            assert 0<=second<=first
            lost=0 if height and (L+1)**2>(L+5000*i)*(L+5000*i+1)//2 else second
            if (k,a,d)==(1,1,0):
                if j:
                    old,new=pure[k,a]
                    gain[i]-=Q(ceil_rho*((first-lost)*(old-new)+lost*old),GRID**2*UNIT)
                continue
            assert first<=v,(k,a,d,j,i,first,v)
            if j:
                old,new=pure[k,a]
                exposed=v if h>32 and i else first
                credit=(v-exposed)*old+(exposed-lost)*new
            else:
                credit=(v-first)*mixed[k,a,d]
            gain[i]+=rho*Q(credit,GRID*UNIT)
    assert int(gain[0]*10**15)==57562506493
    return gain


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    if len(sys.argv)>1:
        payload=''.join(f'{k} {a}\n' for k,a in patterns())
        raw=subprocess.check_output([sys.argv[1],str(P),str(L),str(B),'5000'],input=payload,text=True)
        assert [tuple(map(int,l.split())) for l in raw.splitlines()]==read('band.tsv')
    values=account()
    assert int(values[9]*10**15)==53322058601
    for i,x in enumerate(values):
        credit=int(x*10**15)
        print(L+5000*i,credit,credit-53207889519)
