"""Finite checks for the packing argument. Run with Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod


def check_margin():
    u, eta = Q(1, 100000), Q(1, 10000000)
    cs = 2 / Q("0.5399") + Q("0.0003")
    r = (26 * (1 + u) / (3100 * (1 - u) * (1 - eta))
         + (cs + u) * (1 + u) * (1 + eta) / ((1 - u)**2 * (1 - eta)**2))
    margin = (26 / r - 7) / 19
    assert margin > Q(1, 10000)
    print(f"R = {float(r):.12f}, probability > 0.0001")
    # Rotate any putative independent eight-set to contain group zero.
    choices = list(range(1, 7)) + list(range(20, 26))
    for rest in combinations(choices, 7):
        assert any(7 <= b - a <= 19 for a, b in combinations(rest, 2))


def check_model():
    # Two forms n+1 and 2n+1 with W=2. Toy local phases
    # are represented by arbitrary signs, testing the local product rule.
    primes = (3, 5, 7, 11)
    period = prod(primes)
    signs = {p: (1, -1) if p % 4 == 1 else (-1, -1) for p in primes}
    model = prod(1 + Q(sum((1 - s)**4 for s in signs[p]) - 2, p)
                 for p in primes)
    total = 0
    for n in range(0, 2 * period, 2):
        value = prod(1 - sum(s for i, s in enumerate(signs[p], 1)
                             if (i * n + 1) % p == 0) for p in primes)
        total += value**4
    assert Q(total, period) == model
    print("Toy fourth moment over a CRT period =", model)


def packing(m):
    # For p > m/3, at most p and 2p occur. Their joint numerator 3
    # cannot cancel modulo p > 3. Use a rational upper bound on 1/e.
    labels = {}
    for p in range(max(4, m // 3 + 1), m + 1):
        if all(p % j for j in range(2, isqrt(p) + 1)):
            for a in range(p, m + 1, p):
                assert a not in labels
                labels[a] = p
    used, edges = set(), []
    for z in range((3 * m + 7) // 8 + 1, m):
        if z in labels and z + 1 in labels:
            pair = {labels[z], labels[z + 1]}
            if not used.intersection(pair):
                used.update(pair)
                edges.append(z)
    assert len(used) == 2 * len(edges)
    return edges, used


def check_sets():
    tested = 0
    for m in range(6, 21):
        edges, primes = packing(m)
        common = lcm(*range(2, m + 1))
        for bits in product((False, True), repeat=m - 2):
            a = [i for i, chosen in enumerate(bits, 2) if chosen] + [m]
            numerator = sum(common // i for i in a)
            b = common // gcd(numerator, common)
            gaps = [y - x for x, y in zip(a, a[1:])]
            if numerator == common:
                assert max(gaps) >= 3
            if 8 * (a[0] - 1) <= 3 * m:
                capacity = sum((g - 1) // 2 for g in gaps)
                assert capacity + sum(b % p == 0 for p in primes) >= len(edges)
                tested += 1
    print("Finite tradeoff checks =", tested)
    for m in (100, 1000, 10000, 100000):
        print(f"M = {m}, greedily packed pairs = {len(packing(m)[0])}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_margin()
    check_model()
    check_sets()
