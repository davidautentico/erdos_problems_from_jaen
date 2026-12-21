from math import prod
from bisect import bisect_right

primes = [n for n in range(2, 3000) if all(n%d for d in range(2,n))]
base, extra = primes[:61], primes[61:]
N = prod(base)
print(N, sum(1/p for p in base))
def products(pool, k, allowed, start=0, x=1):
    if not k:
        yield x
        return
    for i in range(start,len(pool)-k+1):
        if not allowed(x*prod(pool[i:i+k])):
            break
        yield from products(pool,k-1,allowed,i+1,x*pool[i])
total=1
for k in range(1,62):
    lo, hi = prod(extra[:k]), prod(base[-k:])
    if lo>10*hi: break
    additions=sorted(products(extra,k,lambda x:x<=10*hi))
    count=sum(bisect_right(additions,10*x) for x in products(base[::-1],k,lambda x:10*x>=lo))
    print(k,len(additions),count,flush=True)
    total+=count
print(total)
from fractions import Fraction
assert sum(Fraction(1,p) for p in base)<Fraction(201,100)
assert 1000*N>111*(25*10**58)**2
assert 2*N*extra[0]>62*(25*10**58)**2
