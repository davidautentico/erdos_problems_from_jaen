"""Exhaustive local compatibility tests. No solution of #307 is assumed."""
from itertools import combinations
from math import prod

def square_unit(a, p):
    return pow(a, (p-1)//2, p) == 1

primes = [n for n in range(2, 48) if all(n%d for d in range(2,n))]
tests = singles = 0
for size in range(2,7):
    for factors in combinations(primes, size):
        m = prod(factors)
        if m%2:
            continue
        tests += 1
        possible = []
        for p in factors:
            n = m//p
            old = 2 if n%2 else 5
            if (p*old+n)%8 != 5:
                continue
            if all(square_unit(p,r) for r in factors if r not in (2,p)):
                possible.append(p)
        assert len(possible)<=1
        singles += len(possible)
print('even supports, unique local candidates:', tests, singles)

# Check the algebra without requiring simultaneous square tests.
checks = 0
for a,b,c,d,p in [(a,b,c,d,p) for a,b,c,d in combinations(primes,4)
                  for p in primes if p not in (a,b,c,d)]:
    A,B = sorted((a*b,c*d),reverse=True)
    C,F = sorted((a*c*p,b*d),reverse=True)
    assert (B*C-A*F)*(A*C-B*F) == A*B*(C*C+F*F)-C*F*(A*A+B*B)
    checks += 1
print('determinant identities:', checks)
