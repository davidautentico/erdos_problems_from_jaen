"""Exact finite checks of defect.md. The asymptotic base is not generated."""
from fractions import Fraction
from math import gcd, prod, isqrt

def factors(n):
    result = []
    for r in range(2, isqrt(n)+1):
        if r*r > n:
            break
        while n%r == 0:
            result.append(r)
            n //= r
    return result + ([n] if n>1 else [])

def D(n):
    return sum(n//p for p in factors(n))

# Exact sign of the log bracket by exponentiating its multiple by 8.
assert 3**8 > Fraction(8,3)**10 / Fraction(9,4)**5
assert 4-Fraction(150,49) > Fraction(4,5)

# The finite test uses small bases with the required coprimality and parity.
# They test the progression and derivative identities, not closeness to 1.
for a,b in [(15,7),(21,11),(35,11),(33,65),(65,77)]:
    c = D(a)
    assert c%2==0 and gcd(2*a*c,b)==1
    residue = -a*D(b)*pow(c*D(b)-a*b,-1,b*b) % (b*b)
    seen=set()
    for p in range(residue,500000,b*b):
        if p<=a or factors(p)!=[p]:
            continue
        A,B = a*p,a+c*p
        assert D(A)==B and B%b==0 and gcd(A,B)==1
        u=B//b
        assert gcd(u,2*a*b*c)==1
        fs=factors(u)
        if len(fs)>3 or len(set(fs))!=len(fs):
            continue
        assert (D(B)-A)%b==0
        assert u%Fraction(A-D(B),B).denominator==0
        assert Fraction(D(B),A)==(Fraction(c,a)+Fraction(1,p))*(Fraction(D(b),b)+Fraction(D(u),u))
        seen.add(len(fs))
        if len(seen)==3:
            break
    assert seen
    print(a,b,'prime factor counts observed:',sorted(seen))
