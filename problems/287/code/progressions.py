"""Finite checks for the progression argument. Python 3.10+, standard library."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

from rows import primes


def savings():
    """Exact exponent and iteration checks, independent of asymptotic constants."""
    for k, b, x in [(2, F(".9"), F(".12")), (4, F(".93"), F(".0606"))]:
        assert 1+(k-1)*x-4*k*b*x > k*x
        assert b*(k+F(1, 3)) > k
        n = 1
        while sum(b**i for i in range(1, n+1))/3 < k:
            n += 1
        print("Moment", 2*k, "base iterations", n)
    x, saving = F(".0606"), F(".2424")
    for xx, k, claim in [(".078", 4, ".2626"), (".1124", 3, ".2886"),
                         (".2249", None, ".326")]:
        y, x = x, F(xx)
        saving += y/3
        if k:
            assert F(".69") <= y/x < 1
            saving = min(saving, k*x, 1+(k-1)*x-4*k*y)
        else:
            assert 2*y < x
        assert saving >= F(claim)
        print("At", xx, "saving", saving, "using lower bound", claim)
        saving = F(claim)
    assert 1-saving-x == F(".4491") < F(".45")
    assert 2*x < F(".45") and F(13, 6)*F(".47") > 1
    k, b, nu = 200, F(".9995"), F(1, 2000)
    assert (4*k*b+1)*nu < 1
    assert 160*(1-b)-F(".15") == -F(".07")
    assert F(".6")+F(".225")-b == -F(".1745")


def centred_moments():
    """Check CRT and both conditional means for an exact finite two-list model."""
    left, right = (3, 5), (7, 11)
    js = range(4, 17)
    modulus = prod(left+right)
    tables = {}
    for s, t in product(left, right):
        # Count on the two independent prime coordinates.
        counts = {(u, v): sum(u*j % s == 1 and v*j % t == t-1 for j in js)
                  for u in range(s) for v in range(t)}
        assert sum(counts.values()) == sum(gcd(j, s*t) == 1 for j in js)
        by_s = [sum(counts[u, v] for v in range(t)) for u in range(s)]
        by_t = [sum(counts[u, v] for u in range(s)) for v in range(t)]
        centred = {(u, v): s*t*n-s*by_s[u]-t*by_t[v]+sum(by_s)
                   for (u, v), n in counts.items()}
        assert all(sum(centred[u, v] for v in range(t)) == 0 for u in range(s))
        assert all(sum(centred[u, v] for u in range(s)) == 0 for v in range(t))
        tables[s, t] = centred
    model = Counter(sum((modulus//(s*t))*g[ds[s], ds[t]]
                        for (s, t), g in tables.items())
                    for residues in product(*(range(p) for p in left+right))
                    for ds in [dict(zip(left+right, residues))])
    # Independent centring by averaging along periods, scaled by the full period.
    values = [0]*modulus
    for s, t in product(left, right):
        raw = [sum((d*j-1) % s == 0 and (d*j+1) % t == 0 for j in js)
               for d in range(s*t)]
        for d in range(modulus):
            values[d] += modulus*raw[d % (s*t)] - (modulus//t)*sum(raw[d % s::s]) \
                - (modulus//s)*sum(raw[d % t::t]) + (modulus//(s*t))*sum(raw)
    assert Counter(values) == model and sum(values) == 0
    for k in (2, 3, 4):
        moment = sum(v**(2*k) for v in values)
        assert moment == sum(c*v**(2*k) for v, c in model.items())
        print("Moment", 2*k, "over period", modulus, F(moment, modulus**(2*k+1)))


def finite_failure():
    """Exhaust an interior target that distinguishes the two tests at M=8."""
    m, M, z = 2, 8, F(119, 120)
    assert 3**20 < M**11 < 4**20
    high, low = lcm(1, 2, 3), lcm(1, 2)
    S = sum(F(1, i) for i in range(m, M+1))
    assert F(1, 100) < F(m, M) < F(37, 100)
    assert S/2+F(1, 100) < z < S-F(1, 100)
    paths = {}
    for bits in product(range(2), repeat=M-m-1):
        a = (m, *(n for n, bit in enumerate(bits, m+1) if bit), M)
        if all(y-x <= 2 for x, y in zip(a, a[1:])):
            paths[a] = sum(F(1, n) for n in a)
    assert paths[2, 3, 5, 6, 8] == F(53, 40)
    assert (high*(paths[2, 3, 5, 6, 8]-z)).denominator == 1
    assert all((low*(s-z)).denominator != 1 for s in paths.values())
    print("M=8,", len(paths), "allowed paths, stronger test fails")


def single_part_product(n, limit, trial):
    result = 1
    for r in trial:
        if r*r > n:
            break
        if n % r == 0:
            n //= r
            if n % r:
                if r < limit:
                    result *= r
            else:
                while n % r == 0:
                    n //= r
    if n < limit:
        result *= n
    return result


def joint_counts():
    """Direct experiment on the proposed exponent 0.76, with exact comparisons."""
    assert single_part_product(2**2*3*5*11, 11, list(primes(20))) == 15
    for h in (64, 128, 256, 512, 1024, 2048, 4096):
        M = h*h
        trial = list(primes(9*h//8))
        records = []
        for p in trial:
            q = p
            while q <= h:
                q *= p
            if 8*q > 9*h:
                continue
            counts = Counter()
            js = [j for j in range(M//(2*q)+1, (3*M-1)//(4*q)+1) if j % p]
            for j in js:
                pair = [single_part_product(q*j+e, h, trial) for e in (-1, 1)]
                hits = tuple(v**25*q**19 > M**19 for v in pair)
                counts[hits] += 1
            records.append((F(counts[True, True], len(js)), q, len(js), counts))
        assert records
        frac, worst, _, _ = min(records)
        total = sum(row[2] for row in records)
        hits = sum((row[3] for row in records), Counter())
        assert sum(hits.values()) == total
        print(h, len(records), total, hits[True, True], worst, frac)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    savings()
    centred_moments()
    finite_failure()
    joint_counts()
