"""Verify one_triple.cpp by direct enumeration and by count.cpp data."""
from pathlib import Path
import sys

def direct(n):
    edges = [((1<<i)|(1<<(i+d))|(1<<(i+2*d)),d)
             for d in range(1,(n+1)//2) for i in range(n-2*d)]
    zero = one = 0
    dist = [0]*((n-1)//2)
    for mask in range(1<<n):
        steps = [d for edge,d in edges if edge & mask == edge]
        if not steps:
            zero += 1
        elif len(steps)==1:
            one += 1
            if (mask&1) and (mask>>(n-1)):
                dist[steps[0]-1]+=1
    return [n,zero,one,*dist]

def verify(rows):
    known = {}
    for line in Path(__file__).with_name('counts3.txt').read_text().splitlines():
        k,n,*counts = map(int,line.split())
        assert k==3
        known[n] = sum(counts)
    prev = delta = 0
    for i,row in enumerate(rows,1):
        n,f,g,*h = row
        assert n==i and len(h)==(n-1)//2
        if n<=16:
            assert row==direct(n),(row,direct(n))
        if n in known:
            assert f==known[n],(n,f,known[n])
        assert sum(h)==g-prev-delta,(n,h,g,prev,delta)
        assert 3*g<=n*f
        delta,prev = g-prev,g
    assert rows
    print('n F exactly_one exactly_one/F')
    for n,f,g,*_ in rows:
        if n%10==0 or n==len(rows):
            print(n,f,g,round(g/f,6))

if __name__=='__main__':
    verify([list(map(int,l.split())) for l in sys.stdin])
