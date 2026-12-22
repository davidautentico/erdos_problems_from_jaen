"""Check the decomposition of exclusive cover costs within the overlap tail."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
from tree import edges,bits


def pop(x):
    return bin(x).count('1')


def direct(n,h):
    aps=edges(n,3)
    free={x for x in range(1<<n) if all(x & e != e for e in aps)}
    counts=Counter()
    for x,y in product(free,repeat=2):
        if pop(x&y)<h:
            continue
        p=x & ~y
        forced=sum((y|v) not in free for v in bits(p))
        best=pop(p)
        d=p
        while True:
            if ((x|y)^d) in free:
                best=min(best,pop(d))
            if not d:
                break
            d=(d-1)&p
        counts[forced,best-forced]+=1
    return counts


def check(line,previous,rows,joints):
    n,h,*data=map(int,line.split())
    assert 1<=n<=len(joints) and (not previous or n==previous+1) and len(data)%3==0
    k,m,*sizes=map(int,rows[n-1].split())
    f=sum(sizes)
    assert (k,m)==(3,n) and 2**(4*(h-1))<f<=2**(4*h)
    z,r,*p=map(int,joints[n-1].split())
    assert z==n and r==len(sizes)-1
    exact=dict(zip(((i,j) for i in range(r+1) for j in range(r-i+1)),p))
    counts=Counter()
    for i in range(0,len(data),3):
        a,b,c=data[i:i+3]
        assert a>=0 and b>=0 and a+b<=r-h and c>0 and (a,b) not in counts
        counts[a,b]=c
    total=sum(counts.values())
    assert total==sum(c for (i,j),c in exact.items() if i>=h)
    assert counts[0,0]==sum(c for (i,j),c in exact.items() if i>=h and j==0)
    if n<=12:
        assert counts==direct(n,h)
    forced=sum(a*c for (a,b),c in counts.items())
    extra=sum(b*c for (a,b),c in counts.items())
    assert forced+extra>=sum(c*j for (i,j),c in exact.items() if i>=h)
    print(n,h,total,round(forced/total,6),round(extra/total,6),
          round(sum(c for (a,b),c in counts.items() if b)/total,6))
    return n


if __name__=='__main__':
    rows=Path(__file__).with_name('counts3.txt').read_text().splitlines()
    joints=Path(__file__).with_name('overlap.txt').read_text().splitlines()
    print('n threshold pairs forced_mean extra_mean probability_extra')
    previous=0
    for line in sys.stdin:
        previous=check(line,previous,rows,joints)
    assert previous
