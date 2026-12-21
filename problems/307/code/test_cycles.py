"""Finite consistency tests only. Run with python3 test_cycles.py."""
from math import gcd, isqrt

N = 200_000
D = [0]*(N+1)
spf = [0]*(N+1)
primes = []
for r in range(2, N+1):
    if not spf[r]:
        primes.append(r)
        for j in range(r, N+1, r):
            if not spf[j]:
                spf[j] = r
    p = spf[r]
    D[r] = r//p + p*D[r//p]

def square(n):
    return n >= 0 and isqrt(n)**2 == n

cores = set()
for r in primes:
    if 2*r >= N.bit_length():
        break
    if r**(2*r) <= N:
        cores.add(r**(2*r))
assert cores == {n for n in range(1,N+1) if square(n) and D[n] == 2*n}
family = {a*p for a in cores for p in primes if a*p <= N}
minus = {n for n in range(1,N+1) if square(D[n]-2*n)}
assert family <= minus
print('cores, family size, minus outside family, plus:', sorted(cores), len(family),
      len(minus-family), sum(square(D[n]+2*n) for n in range(1,N+1)))

# Test each local equation separately, without assuming a cycle exists.
checks = 0
for q in primes[:15]:
    for d in range(1,151):
        if gcd(d,q)>1:
            continue
        c = D[d]-q*d
        roots = [n for n in range(q*q) if (d+n*c)%(q*q)==0]
        expected = [] if c%q==0 else [(-d*pow(c,-1,q*q))%(q*q)]
        assert roots == expected
        checks += len(roots)
        for n in roots:
            if d*n <= N and spf[n]==n:
                assert (D[d*n]-q*d*n)%(q*q)==0
    for b in range(1,N//q+1):
        if b%q:
            assert (D[b*q]-b)%q==0
print('nonempty local classes:', checks)
