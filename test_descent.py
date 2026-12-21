"""Exact local checks, independent of the existence of full cycles."""
from math import gcd, prod
from itertools import combinations

def derivative(n):
    return sum(n//r for r in primes if n%r==0)

primes = [2,3,5,7,11,13,17,19,23,29]
a = prod(primes[1:])
assert (a,derivative(a),2*a-derivative(a)) == (3234846615,3343015913,3126677317)
assert 0 < 2*a-derivative(a) < a

# Compare the residue formula with the local equations before elimination.
units = blocked = 0
for factors in combinations(primes[:7],2):
    d = prod(factors)
    for a_factors in combinations(primes,2):
        a = prod(a_factors)
        if gcd(a,d)>1:
            continue
        c = derivative(a)
        D = derivative(d)
        roots = [n for n in range(d*d)
                 if (a+c*n)%d==0 and (D*((a+c*n)//d)-a*n)%d==0]
        coeff = c*D-d*a
        if gcd(coeff,d)>1:
            blocked += 1
            assert not roots
        else:
            units += 1
            assert roots == [-a*D*pow(coeff,-1,d*d)%(d*d)]
assert units and blocked
print('Composite divisors: unique class, no class', units, blocked)

# Verify the recurrence and the divisor identity with a residual term
# for arbitrary disjoint sets, including those not satisfying G(B)=a².
for a,b,q,r in [(6,35,11,13),(15,14,17,19),(77,6,5,13)]:
    c = derivative(a)
    def G(x):
        return a*x-c*derivative(x)
    assert G(b*q) == q*G(b)-c*b
    assert G(b*q)*G(b*r) == G(b)*G(b*q*r)+(c*b)**2
