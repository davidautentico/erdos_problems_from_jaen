"""Exact finite checks of uniform.md, including non-cycle solutions of the stronger form."""
from math import gcd, prod
from collections import defaultdict

limit = 100000
factors = [[] for _ in range(limit+1)]
for r in range(2,limit+1):
    if not factors[r]:
        for n in range(r,limit+1,r):
            factors[n].append(r)

def D(n):
    return sum(n//r for r in factors[n])  # squarefree n only

def divisors(n):
    ds=[1]
    for r in factors[n]:
        ds += [d*r for d in ds]
    return ds

groups=defaultdict(list)
def check(a,b,c,u):
    M=c*b
    G=a*b-c*D(b)
    assert M*D(u)==G*u-a*a and gcd(a,M)==1
    assert gcd(G*u,M)==1 and (b*u-a)%c==0
    p=(b*u-a)//c
    assert p>=0 and D(b*u)==a*p
    J=max(1,len(factors[u]))
    E=1
    for r in factors[u]:
        if r>2*M*J*E:
            break
        E*=r
    assert u//E<2*a*a
    ds=sorted(divisors(E))
    assert all(y<=2*M*J*x for x,y in zip(ds,ds[1:]))
    for d in divisors(u):
        assert (M*D(d)*(u//d)+a*a)%d==0
    groups[a,b,c].append(u)

check(1,1,1,1)
for B in range(2,limit+1):
    if prod(factors[B])!=B:
        continue
    for a in range(1,min(B,51)):
        if D(B)%a:
            continue
        p=D(B)//a
        if (B-a)%p:
            continue
        c=(B-a)//p
        for b in divisors(B):
            if gcd(a,b*c)==1:
                check(a,b,c,B//b)
assert groups[1,1,1]==[1,2,6,42,1806,47058]
for (a,b,c),us in groups.items():
    for i,x in enumerate(us):
        J=1
        for j in range(i,len(us)):
            y=us[j]
            J=max(J,len(factors[y]))
            if i<j:
                assert (y-x)%(c*b*gcd(x,y)**2)==0
            assert (j-i+1)**2<=27**2*max(1,y-x)*J
print('a=b=c=1:',groups[1,1,1])
print('All exact checks passed.')
