"""Exact row feasibility, propagation certificates and independent small checks."""

from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import isqrt, lcm


def primes(n):
    flags = bytearray([1]) * (n + 1)
    for p in range(2, n + 1):
        if flags[p]:
            yield p
            for i in range(p * p, n + 1, p):
                flags[i] = 0


def power(p, bound):
    v = 1
    while v * p <= bound:
        v *= p
    return v


@dataclass
class Row:
    modulus: int
    weights: dict[int, int]

    def residues(self, free):
        """Bit i indicates whether the free sites can supply i."""
        d = self.modulus
        mask = (1 << d) - 1
        bits = 1
        for n in free:
            w = self.weights[n]
            bits |= ((bits << w) | (bits >> (d - w))) & mask
        return bits

    def allows(self, required):
        target = -sum(self.weights[n] for n in required) % self.modulus
        return (self.residues(self.weights.keys() - required) >> target) & 1


def build(m, M, V, selected=None):
    """Use p^f/n as the modular weight, where p^f is maximal through M."""
    assert 2 <= m < M and 1 <= V <= M and (V + 1)**2 > M
    rows = {}
    for p in primes(M):
        if selected is not None and p not in selected:
            continue
        base, top = power(p, V), power(p, M)
        q, d = p * base, top // base
        weights = {}
        for n in range(((m + q - 1) // q) * q, M + 1, q):
            unit = n
            while unit % p == 0:
                unit //= p
            weights[n] = (top // (n // unit)) * pow(unit, -1, d) % d
        if weights:
            rows[p] = Row(d, weights)
    return rows


def edges(rows):
    sites = {n for row in rows.values() for n in row.weights}
    return [(n, n + 1) for n in sorted(sites) if n + 1 in sites]


def feasible(rows, endpoints, clauses=None, *, drop=True, branch=True):
    """True or False for feasibility, None for undecided propagation alone."""
    if clauses is None:
        clauses = edges(rows)
    owner = {n: p for p, r in rows.items() for n in r.weights}
    if drop:
        boundary = {n for edge in clauses for n in edge} | endpoints
        removable = {p for p, r in rows.items()
                     if r.residues(r.weights.keys() - boundary) == (1 << r.modulus) - 1}
        clauses = [(x, y) for x, y in clauses
                   if owner[x] not in removable and owner[y] not in removable]
        rows = {p: r for p, r in rows.items() if p not in removable}

    def solve(required):
        while True:
            fixed = {p: r.weights.keys() & required for p, r in rows.items()}
            if any(not r.allows(fixed[p]) for p, r in rows.items()):
                return False
            forced = set()
            choice = None
            for x, y in clauses:
                if x in required or y in required:
                    continue
                choice = (x, y)
                for a, b in ((x, y), (y, x)):
                    p = owner[a]
                    if not rows[p].allows(fixed[p] | {a}):
                        forced.add(b)
            if choice is None:
                return True
            if forced:
                required = required | forced
            elif not branch:
                return None
            else:
                return any(solve(required | {a}) for a in choice)

    return solve(endpoints)


def small_check():
    count = 0
    for M in range(3, 21):
        for m in range(2, M):
            denominators = set()

            def walk(n, total):
                if n == M:
                    denominators.add(total.denominator)
                for i in (n + 1, n + 2):
                    if i <= M:
                        walk(i, total + Fraction(1, i))

            walk(m, Fraction(1, m))
            for V in range(isqrt(M), M + 1):
                D = lcm(*range(1, V + 1))
                expected = any(D % b == 0 for b in denominators)
                rows = build(m, M, V)
                for drop in (False, True):
                    assert feasible(rows, {m, M}, drop=drop) == expected
                count += 1
    print(count, "small instances matched exact path enumeration")


def path(chain, M, start):
    rows = build(2, M, isqrt(M), chain)
    assert set(chain) == rows.keys() and min(chain)**2 > M
    clauses = edges(rows)
    contacts = {p: [] for p in chain}
    for x, y in clauses:
        for p in chain:
            contacts[p].extend({x, y} & rows[p].weights.keys())
    assert len(clauses) == len(chain) - 1
    for p, q in zip(chain, chain[1:]):
        assert any(abs(x - y) == 1 for x in contacts[p] for y in contacts[q])
    # Independent exhaustive enumeration of contact patterns at full caps.
    for i, p in enumerate(chain):
        positions = sorted(contacts[p])
        cap = M // p
        assert max(positions) <= start
        L = lcm(*range(1, cap + 1))
        patterns = {tuple(bits[n // p - 1] for n in positions)
                    for bits in product(range(2), repeat=cap)
                    if sum(L // j for j, b in enumerate(bits, 1) if b) % p == 0}
        expected = {(0,)} if i in (0, len(chain) - 1) else {(0, 0), (1, 0), (0, 1)}
        assert patterns == expected
    assert start == max(y for x, y in clauses)
    assert all(27 * (x - 1) >= 10 * M for x, y in clauses)
    assert feasible(rows, set(), branch=False) is False
    # Verify minimality separately at every maximum with the same caps
    # and no endpoint inside a selected row.
    first = max(M // p * p for p in chain) + 1
    assert M == min((M // p + 1) * p - 1 for p in chain)
    for top in range(first, M + 1):
        trial = build(2, top, isqrt(top), chain)
        assert trial == rows
        end = {2, top}
        assert feasible(rows, end, branch=False) is False
        for p in chain:
            assert feasible({q: r for q, r in rows.items() if p != q}, end)
        for omit in clauses:
            assert feasible(rows, end, [e for e in clauses if e != omit])
    print(chain, clauses, "exclude", start, "through", M, "minimal from", first)


def lifting_check():
    m, M, V = 190, 570, 400
    rows = build(m, M, V)
    holes = {n for row in rows.values() for n in row.weights}
    assert not edges(rows) and not holes & {m, M}
    assert feasible(rows, {m, M})
    D = lcm(*range(1, V + 1))
    A = set(range(m, M + 1)) - holes
    total = sum(Fraction(1, n) for n in A)
    choices = {n for n in A if n % 2 == 0 and n not in (m, M)
               and {n - 1, n + 1} <= A}
    assert (D * total).denominator == 1
    assert total > 1 > total - sum(Fraction(1, n) for n in choices)
    print("Relaxation and mass checks pass at", (m, M, V))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to verify the certificates")
    small_check()
    path([89, 71, 61, 367], 609, 427)
    path([1619, 883, 1009, 937, 1499], 13244, 13118)
    lifting_check()
