"""Exact finite checks for proofs/pair.md. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, prod

P = 11
A, Q, B = F(1, 10), F(9, 100), F(3, 100)
X = 1 / (55 / A + 1 / B)


def check(condition):
    if not condition:
        raise ValueError("failed moment certificate")


def label(a, d):
    return frozenset((a + i*d) % P for i in range(5))


def geometry():
    labels = [label(a, d) for a in range(P) for d in range(1, 6)]
    check(len(set(labels)) == 55)
    near = [(a, d) for a in range(P) for d in range(1, 6)
            if len(label(a, d) & label(0, 1)) >= 4]
    check(near == [(0, 1), (1, 1), (10, 1)])
    for m in range(178, 186):
        counts = Counter(label(a, j) for j in range(1, 45) if j % P
                         for a in range(m-4*j))
        check(set(counts) == set(labels) and set(counts.values()) <= {64, 68, 72})
        lengths = [len(range(i, m, P)) for i in range(P)]
        check(set(lengths) <= {16, 17})
        print(m, sorted(Counter(counts.values()).items()))
    for length, total, pairs in [(16, 24, 1), (17, 28, 2)]:
        counts = Counter(label(a, j) for j in range(1, 5)
                         for a in range(length-4*j))
        check(sum(counts.values()) == total and max(counts.values()) == 2)
        check(list(counts.values()).count(2) == pairs)
        check(F(71, 100) <= B*(total-Q*pairs) <= 1)


def isolation():
    # c unforced, z red constraints, h/a/b blue constraints with 3/2/1 fixed.
    for s in (2, 3):
        exceptions = []
        for r, z, h, a, b, c in product(range(12-s), repeat=6):
            if r+z+h+a+b+c > 11-s:
                continue
            if (h and min(r, s) < 3) or (a and r < 2) or (b and r < 1):
                continue
            lower = (F(3, 4)**z + F(3, 4)**h*F(7, 8)**a*F(15, 16)**b)*F(31, 32)**c
            if lower <= 1:
                exceptions.append((r, z, h, a, b, c))
        expected = ([(2, 4, 0, 3, 0, 0)] if s == 2 else
                    [(3, 2, 3, 0, 0, 0), (3, 3, 2, 0, 0, 0)])
        check(exceptions == expected)
        print(s, "targets, exceptions", exceptions)


def falling(n, k):
    return prod(n-i for i in range(k))


def law(support, p, q):
    """Lagrange interpolation, then direct verification of all moments."""
    n = support[-1]
    f = [F(1)] + [falling(n, k)*p*q**(k-1) for k in range(1, 4)]
    _, m, v, t = f
    weights = []
    for z in support:
        i, j, k = sorted(set(support)-{z})
        value = t+3*v+m - (i+j+k)*(v+m) + (i*j+i*k+j*k)*m - i*j*k
        weights.append(value / ((z-i)*(z-j)*(z-k)))
    check(min(support) >= 6 and min(weights) >= 0)
    for k in range(4):
        check(sum(w*falling(z, k) for z, w in zip(support, weights)) == f[k])
    print(support, *(str(w) for w in weights))
    return weights


def fourth_order():
    # Four step-one tests starting at 1, 12, 23 and 34.
    for m, j, expected in [(178, 8, F(6031, 2177500000)),
                           (185, 7, F(81117, 28577500000))]:
        n = sum(label(a, d) == label(0, 1)
                for d in range(1, 45) if d % P for a in range(m-4*d))
        support = (6, j, j+1, n)
        weights = law(support, A, Q)
        moment = sum(w*falling(z, 4) for w, z in zip(weights, support))
        check(X/A * moment/falling(n, 4) == expected)
        print(m, "fourth moment", expected)


def ceiling():
    period = lcm(*range(1, 45))
    primes = [p for p in range(2, 45) if all(p % i for i in range(2, p))]
    divisors = [1]
    for p in primes:
        # Iteration includes appended entries, generating all allowed powers.
        for g in divisors:
            if period % (p*g) == 0:
                divisors.append(p*g)
    weights = Counter()
    for g in divisors:
        m = period//g
        phi = m
        for p in primes:
            if m % p == 0:
                phi -= phi//p
        weights[next(j for j in range(44, 0, -1) if g % j == 0)] += phi
    check(sum(weights.values()) == period and len(set(divisors)) == len(divisors))
    area = sum(w*(F(j, 178)-F(2*j*j, 178**2)+F(j*(178-4*j), 354*178**2))
               for j, w in weights.items())
    bound = X*area/period
    check(bound == F(36955462090627177, 315850941391261276000))
    check(bound < F(117003, 10**9))
    print(len(divisors), "divisors, ceiling", bound)


if __name__ == "__main__":
    geometry()
    isolation()
    law((6, 9, 10, 64), A, Q)
    fourth_order()
    law((6, 8, 9, 11), F(71, 100), F(71, 100))
    check(X == F(3, 1750) and 11*X < 1 and 10*Q < 1 and B < Q)
    check(34*B > 1)
    ceiling()
