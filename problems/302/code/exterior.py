"""Directed credits for the replacement families, using the earlier path subroutine."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from pathlib import Path
import subprocess
import sys
from paths import UNIT, primes, labels, run

P,L,B = 5003,160000,14000000
GRID = 10**30
small = primes(P)
mid = set(p for p in small if p>257)


def patterns():
    return ([(k,1) for k in range(1,13)] +
            [(k,a) for k in range(1,5) for a in small
             if 4*(1<<k)<a<=257 and (a<<k)*P<2*B])


@lru_cache(None)
def safe(n,ratio):
    # All divisors of n^2 below n. Only the two relevant incidence roles.
    divs = [1]
    m = n
    for p in small:
        if p*p>m:
            break
        if m%p:
            continue
        base = divs.copy()
        power = 1
        while m%p==0:
            m //= p
            for _ in range(2):
                power *= p
                divs.extend(x*power for x in base if x*power<n)
    if m>1:
        divs += [x*d for x in divs for d in (m,m*m) if x*d<n]
    return all(d>=n or (n+n*n//d>=ratio*n and
               (2*d==n or n*n//d-n>=ratio*n)) for d in divs)


@lru_cache(None)
def weights():
    ps = primes(B)
    extra = sum(GRID//p for p in ps if P<p<=L)
    rho = GRID
    for p in ps:
        rho = rho*(p-1)//p
    ts = [(t,next((p for p in small if t%p==0),P+1),
           not any(t%p==0 for p in mid)) for t in labels() if safe(t,4)]
    w = {}
    for k,a in patterns():
        x=y=0
        for t,least,light in ts:
            if a>least or not safe((a*t)<<k,3):
                continue
            if light:
                x+=GRID//t
                y+=(GRID+extra)//t
            else:
                y+=GRID//t
        w[k,a,0]=Q(x,GRID)
        w[k,a,1]=Q(y,GRID)
    return w,Q(rho,GRID)


def report(rows,path_credit):
    w,rho=weights()
    gain=defaultdict(Q)
    gain[1]=path_credit
    for k,a,j,count,width in rows:
        index=min(k,10) if a==1 else 11 if k==1 else 12
        gain[index]+=Q(width,UNIT)*w[k,a,j]*rho
    for i in range(1,13):
        print(i,int(gain[i]*10**15))
    total=sum(gain.values())
    print('total units at 1e-15',int(total*10**15))
    frontier=Q('0.827549195312679')
    target=Q('0.827495987423160')
    print('conditional ceiling',-((total-frontier)*10**15//1))
    print('allowance floored in 1e-15',(total-frontier+target)*10**15//1)
    november=Q('0.830783022366178')-Q('0.000337429064695112')-Q('0.000130422186798795')
    print('November ceiling',-((total-november)*10**15//1))
    assert int(total*10**15)==58721198407
    assert frontier-total+Q(5513308888,10**15)<=target
    return total


def sweep(binary,pset,cutoffs):
    data=''.join(f'{k} {a}\n' for k,a in pset)
    output=subprocess.check_output([binary,*map(str,cutoffs)],input=data,text=True)
    records=[tuple(map(int,line.split())) for line in output.splitlines()]
    assert [r[:4] for r in records]==[(k,a,d,j) for k,a in pset for d in (0,1) for j in (0,1)]
    assert all(n>=0 and width>=0 for k,a,d,j,n,width in records)
    return records


def path_credit(integrals):
    # The joint AP optimum is reused, with one new final tier.
    w,rho=weights()
    upper=0
    mass=Q(0)
    for cut in sorted(integrals,reverse=True):
        lo=hi=GRID
        for p in primes(cut):
            lo=lo*(p-1)//p
            hi=(hi*(p-1)+p-1)//p
        assert lo>=upper
        mass+=Q(integrals[cut],UNIT)*Q(lo-upper,GRID)
        upper=hi
    return mass*w[1,1,1]


def verify(records,integrals):
    assert set(integrals)=={250000,500000,1000000,2000000,5000000,B}
    print('sum and difference row counts',*[sum(n for _,_,d,_,n,_ in records if d==v) for v in (0,1)])
    return report([(k,a,j,n,width) for k,a,d,j,n,width in records],
                  path_credit(integrals))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    folder=Path(__file__).parent
    stored=[tuple(map(int,line.split())) for line in (folder/'exterior.tsv').read_text().splitlines()]
    saved=dict(tuple(map(int,line.split())) for line in (folder/'integrals.tsv').read_text().splitlines())
    assert [r[:4] for r in stored]==[(k,a,d,j) for k,a in patterns() for d in (0,1) for j in (0,1)]
    if sys.argv[1:]==['--tables']:
        verify(stored,saved)
        sys.exit(0)
    binary,paths=sys.argv[1:]
    integrals={}
    for cut in [250000,500000,1000000,2000000,5000000,B]:
        integrals[cut]=run(paths,L,cut)
        print(cut,integrals[cut],flush=True)
    assert saved==integrals
    records=sweep(binary,patterns(),(P,L,B))
    assert stored==records
    verify(records,integrals)
