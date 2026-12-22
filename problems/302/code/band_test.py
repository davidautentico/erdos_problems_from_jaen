"""Small independent pair sweep to test band.cpp, including progression rows."""
from collections import defaultdict
from itertools import combinations
import subprocess
import sys
from paths import primes, UNIT


def check(binary,P=43,L=101,B=3200,step=4):
    ps=set(primes(B))
    high=sorted(p for p in ps if p>L)
    types=sorted([(k,1) for k in range(1,8)]+
                 [(k,a) for k in (1,2) for a in ps if 4*(1<<k)<a<=P])
    lookup={}
    for k,a in types:
        for r in ps:
            h=a<<k
            if r>P and h*r<2*B:
                assert h*r not in lookup
                lookup[h*r]=(k,a,r)
    expected=defaultdict(lambda:[0]*36)
    def candidate(t):
        return t>L and t in ps
    rows=0
    for p,q in combinations(high,2):
        if q>=3*p:
            continue
        d=int(p+q not in lookup)
        s=q-p if d else p+q
        if s not in lookup:
            continue
        k,a,r=lookup[s]
        h=a<<k
        if d and (5*p>=3*q or 2*q>=5*p or candidate(s-p) or
                  (h==2 and r>L and (candidate(2*p-r) or candidate(2*q-r)))):
            continue
        width=UNIT//max(p*q,s*p,s*q)-((UNIT+3*s*p-1)//(3*s*p))
        if width<=0 or (h>32 and p>L+18*step):
            continue
        rows+=1
        ordered=sorted(x for x in (p,q,r) if x>L)
        for j,x in enumerate(ordered[:2]):
            pos=(x-L-1)//step
            if pos<18:
                expected[k,a,d,int(r>L)][18*j+pos]+=width
    args=[binary,*map(str,(P,L,B,step))]
    payload=''.join(f'{k} {a}\n' for k,a in types)
    raw=subprocess.check_output(args,input=payload,text=True)
    data=[list(map(int,l.split())) for l in raw.splitlines()]
    assert [r[:4] for r in data]==[[k,a,d,j] for k,a in types for d in (0,1) for j in (0,1)]
    for line in data:
        assert line[4:]==expected[tuple(line[:4])]
    print('Widths match for',rows,'rows and',len(data)*36,'cells.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check(sys.argv[1])
