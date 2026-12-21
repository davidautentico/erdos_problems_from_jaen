"""Exact checks for simultaneous.md. No assumed examples of cycles."""
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm, prod

def trial_factors(n):
    d=2
    while d*d<=n:
        while n%d==0:
            yield d
            n//=d
        d+=1
    if n>1:
        yield n

def certify_prime(n):
    # Full Lucas primality criterion with a possibly different base per prime.
    for q in set(trial_factors(n-1)):
        assert any(pow(x,n-1,n)==1 and gcd(pow(x,(n-1)//q,n)-1,n)==1
                   for x in range(2,200))

small=[p for p in range(2,120) if list(trial_factors(p))==[p]]
assert sum(Fraction(1,p) for p in small[:30])<2
P=small[:15]+[59]
k=len(P)
A=prod(P)
DA=sum(A//p for p in P)
B=99965003648631465521
certify_prime(B)
DB=1
assert B<=k*A and k==16 and gcd(A,B)==1
E=DA*DB-A*B
assert E!=0
C={p:(p*DA-A)//(p*p) for p in P}
passed=[]
for p,c in C.items():
    assert c==sum(A//(p*q) for q in P if q!=p)
    assert gcd(E,c)==gcd(DB-p*B,c)
    if (DB-p*B)%c==0:
        passed.append(p)
assert 11 in passed
print('Non-solution, passing primes:',passed)
for p,q in combinations(P,2):
    assert (q-p)%gcd(C[p],C[q])==0
    if q!=P[-1]:
        assert lcm(C[p],C[q])>k*k*A
for triple in combinations(P[:-3],3):
    assert lcm(*(C[p] for p in triple))>k**3*A*A

# Test the polynomial on formal integer data, not actual derivatives of B.
for p in P[:-2]:
    c=C[p]
    residues=set()
    for t in range(-k,k+1):
        b=DA-t*A
        db=A-t*b
        y=((db-p*b)*pow(DA,-1,c))%c
        assert y==t*(p*p+p*t-1)%c
        assert (y==0)==(t==0)
        residues.add(y)
    assert len(residues)==2*k+1
print('Pair, triple and residue checks passed.')
