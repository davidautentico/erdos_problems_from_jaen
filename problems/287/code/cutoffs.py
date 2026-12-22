"""Variable cutoff tests for Erdős #287. Run with Python 3.10+ and assertions."""

from collections import Counter
from itertools import permutations, product
from math import isqrt, lcm, prod

from rows import build, edges, power, primes
from sparse_repair import log_floor


def sums(weights, modulus):
    """Bit mask of reachable residues."""
    mask = (1 << modulus) - 1
    bits = 1
    for v in weights:
        v %= modulus
        bits |= ((bits << v) | (bits >> (modulus - v))) & mask
    return bits


def zero_free(weights, modulus):
    bits = 1
    mask = (1 << modulus) - 1
    for v in weights:
        v %= modulus
        if bits >> (-v % modulus) & 1:
            return False
        bits |= ((bits << v) | (bits >> (modulus - v))) & mask
    return True


def subsets(values):
    results = [(0, ())]
    for n, v in values.items():
        results += [(s+v, a+(n,)) for s, a in results]
    return results


def cascade():
    M, m = 9715, 3239
    P = (607, 883, 331, 467)
    D = lcm(*range(1, M+1))
    rows = build(m, M, isqrt(M), P)
    links = edges(rows)
    assert links == [(3641, 3642), (6070, 6071), (9712, 9713)]
    choices, candidates = {}, {}
    large = [p for p in primes(M//min(P)) if p > log_floor(M)]
    for p in P:
        sites = rows[p].weights
        assert m not in sites and M not in sites
        choices[p] = [frozenset(a) for s, a in subsets(sites) if s % p == 0]
        candidates[p] = {n for n in sites if any(n//p % r == 0 for r in large)}
    assert [len(choices[p]) for p in P] == [4, 1, 3162, 36]
    assert [tuple(sorted(n//607 for n in a)) for a in choices[607]] == [
        (), (6, 7, 8, 10, 13), (7, 8, 11, 14, 16), (7, 9, 11, 13, 14, 15, 16)]
    assert candidates[883] == {9713}

    # Count the possible assignments by their inclusion bits on clause ends.
    contact = {n for pair in links for n in pair}
    tables = {p: Counter(a & contact for a in choices[p]) for p in P}
    counts = {}
    for order in permutations(P):
        for i in range(1, len(P)+1):
            tested = frozenset(order[:i])
            sites = set().union(*(rows[p].weights for p in tested))
            total = 0
            for records in product(*(tables[p].items() for p in tested)):
                holes = (sites & contact) - frozenset().union(*(a for a, _ in records))
                if not any(x in holes and y in holes for x, y in links):
                    total += prod(v for _, v in records)
            assert total == counts.setdefault(tested, total) > 0
    assert len(counts) == 15
    assert counts[frozenset(P)] == 37944
    assert (tables[331][frozenset({3641})], tables[467][frozenset({6071})]) == (1581, 12)
    assert {6637, 3319} <= set(primes(M))
    print("All 24 orders. Four-row count", counts[frozenset(P)])
    print("Unconditional leaf counts by contact pattern", [tables[p] for p in P[1:]])

    # Independently recompute the carry for transfers from 607 to each leaf.
    baseline = sum(D//n for n in range(m, M+1))
    profiles = []
    for a in choices[607]:
        holes = rows[607].weights.keys() - a
        delta = baseline - sum(D//n for n in holes) - D
        assert delta % 607 == 0
        scores = []
        for p in P[1:]:
            clear = {n for n in rows[p].weights if {n-1, n+1}.isdisjoint(holes)}
            scores.append(len(clear & candidates[p]))
            carry = delta//607 * pow(D//(607*p), -1, p) % p
            ways = sum(v % p == carry for v, _ in
                       subsets({n: pow(n//p, -1, p) for n in clear}))
            assert ways == sum(rows[p].weights.keys() - b <= clear for b in choices[p])
        profiles.append(tuple(scores))
    assert profiles == [(0, 7, 3), (0, 8, 4), (1, 7, 3), (1, 7, 3)]
    print("Clear counts at 883, 331, 467", profiles)


def levels(M, m, base):
    for p in primes(M):
        q = power(p, M)
        while base % q:
            yield q, p, tuple(n for n in range((m+q-1)//q*q, M+1, q) if n//q % p)
            q //= p


def small():
    """Compare direct gap paths, carries and a pruned tree at every small span."""
    checks = Counter()
    for M in range(5, 16):
        D = lcm(*range(1, M+1))
        base = lcm(*range(1, isqrt(M)+1))
        unit = D//base
        for m in range(2, M):
            full = sum(D//n for n in range(m, M+1))
            possible = set()
            for omitted in product(range(2), repeat=M-m-1):
                if any(a and b for a, b in zip(omitted, omitted[1:])):
                    continue
                total = full - sum(D//n for n, bit in enumerate(omitted, m+1) if bit)
                possible.add(total % unit)
            todo = tuple(levels(M, m, base))

            def solve(E, delta, holes, remaining):
                index = D//E
                assert delta % index == 0
                free = {q: {n for n in sites if m < n < M and
                            {n-1, n+1}.isdisjoint(holes)} for q, p, sites in remaining}
                union = set().union(*free.values())
                deficient = []
                for item in remaining:
                    q, p, sites = item
                    reserve = [n for n in free[q] if {n-1, n+1}.isdisjoint(union)]
                    if sums((pow(n//q, -1, p) for n in reserve), p) != (1 << p)-1:
                        deficient.append(item)
                if not deficient:
                    checks['early'] += bool(remaining)
                    return True
                q0, p, _ = min(deficient)
                # Take the next higher power first if the chosen level is buried.
                item = max(t for t in remaining if t[1] == p)
                q = item[0]
                assert E % q == 0 and E % (q*p)
                checks['higher'] += q != q0
                carry = delta//index * pow(E//q, -1, p) % p
                modulus = q//power(p, isqrt(M))
                extensions = []
                for value, deleted in subsets({n: pow(n//q, -1, modulus) for n in free[q]}):
                    new = delta - sum(D//n for n in deleted)
                    assert (value % p == carry) == (new % (index*p) == 0)
                    checks['digits'] += 1
                    if value % p != carry:
                        continue
                    if not zero_free((pow(n//q, -1, modulus) for n in deleted), modulus):
                        checks['pruned'] += 1
                        continue
                    extensions.append((new, deleted))
                return any(solve(E//p, new, holes.union(deleted),
                                 tuple(t for t in remaining if t != item))
                           for new, deleted in extensions)

            targets = possible | {0, 1, unit-1} | {(s+1) % unit for s in possible}
            for t in targets:
                assert solve(D, full-t, set(), todo) == (t in possible)
                checks['tests'] += 1
                checks['positive'] += t in possible
    assert all(checks[k] for k in ('early', 'higher', 'digits', 'pruned'))
    print(dict(checks))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    cascade()
    small()
