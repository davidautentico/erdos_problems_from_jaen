"""Exact signed denominator sums and finite checks of the local sieve factors."""
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm, prod


def mobius(N):
    mu = [1]*(N+1)
    prime = [True]*(N+1)
    for p in range(2, N+1):
        if prime[p]:
            for i in range(p, N+1, p):
                mu[i] *= -1
                prime[i] = False
            for i in range(p*p, N+1, p*p):
                mu[i] = 0
    return mu


def split(n):
    """Use f(t)=1 for t<=1. All signed values use one denominator."""
    den = lcm(*range(n+1, 2*n))
    mu = mobius(n)
    coeff = [0]*(n+1)
    for d in range(1, n+1):
        for r in range(1, n//d+1):
            q = d*r
            coeff[d] += d*mu[r]*sum(den//m for m in range((n//q+1)*q, 2*n, q))
    return den, coeff


def direct(n, z):
    """Compute each rational Ramanujan sum by the squarefree quotient formula."""
    mu = mobius(2*n)
    phi = [sum(gcd(i, q) == 1 for i in range(1, q+1)) for q in range(2*n)]
    parts = [Fraction(), Fraction()]
    for m in range(n+1, 2*n):
        for q in range(1, m+1):
            if m % q == 0:
                v = q//gcd(q, z)
                parts[q > n] += Fraction(mu[v]*phi[q], m*phi[v])
    return parts


def window(n, H):
    den, coeff = split(n)
    first, last = (n*n+1)//2, n*n
    length = last-first+1
    # A range add for every multiple contributes to all starts containing it.
    diff = [0]*(length+1)
    hits = [0]*(length+1)
    for d in range(1, 2*n):
        target, count = (diff, coeff[d]) if d <= n else (hits, 1)
        for k in range(-first % d, length, d):
            target[max(0, k-H+1)] += count
            target[k+1] -= count
    low = total = empty = 0
    smallest = largest = None
    for i in range(length-H+1):
        low += diff[i]
        total += hits[i]
        if n <= 24:
            sums = [direct(n, first+i+j) for j in range(H)]
            assert [sum(col) for col in zip(*sums)] == [Fraction(low, den), total-Fraction(low, den)]
        if total == 0:
            empty += 1
            if smallest is None or low < smallest[0]:
                smallest = (low, first+i)
            if largest is None or low > largest[0]:
                largest = (low, first+i)
    if not empty:
        return (n, H, 0)
    return (n, H, empty, smallest[1], f"{smallest[0]/den:.6f}",
            largest[1], f"{largest[0]/den:.6f}")


def local_check():
    # Test the 2-coordinate residue average, CRT factorization and Bonferroni.
    primes = (2, 3, 5, 7)
    t = Fraction(7, 10)
    means = {p: (2*p-1+(1-t)*(p-1))/(p*p) for p in primes}
    factors = []
    for k in range(len(primes)+1):
        for subset in combinations(primes, k):
            e = prod(subset)
            value = 0
            for u in range(e):
                for v in range(e):
                    values = [1 if (u*v)%p == 0 else
                              1-t if (11*u*v+13)%p == 0 else 0 for p in subset]
                    value += prod(values)
                    even = 1-sum(values)+sum(a*b for a, b in combinations(values, 2))
                    assert even >= prod(1-a for a in values)
            assert Fraction(value, e*e) == prod(means[p] for p in subset)
            factors.append(e)
    print("CRT and truncation checks", len(factors))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local_check()
    for n in range(4, 25):
        for H in (1, 2, 3):
            window(n, H)
    print("n H empty_starts min_at minimum max_at maximum")
    for n in (64, 128, 256, 512, 811):
        for H in (1, 4, 8, 16):
            print(*window(n, H))
