"""Finite models for dilations.md. All decisions use integers."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations
from math import isqrt

from rows import primes


def high_finder(M, F):
    """Return the prime labelling the high row containing n, or zero."""
    assert M > F * F
    table = list(primes(isqrt(M)))
    small = [p for p in table if p <= F]
    # Even after stripping every small prime, these powers can occur.
    proper = {}
    for p in table:
        power = p * p
        while power <= M:
            if power * F > M:
                proper[power] = p
            power *= p

    @lru_cache(None)
    def high(n):
        r = n
        for p in small:
            part = 1
            while r % p == 0:
                r //= p
                part *= p
            if part * F > M:
                return p
        # The remaining prime factors exceed F. If a part exceeds M/F,
        # no second remaining factor is possible.
        if r * F <= M:
            return 0
        if r in proper:
            return proper[r]
        if pow(2, r - 1, r) != 1:
            return 0  # r is odd, and this only rejects composites
        for p in table:
            if p * p > r:
                break
            if r % p == 0:
                return 0
        return r

    return high


def check_finder():
    for M, F in ((570, 5), (2048, 24), (65536, 120)):
        high = high_finder(M, F)
        expected = {}
        for p in primes(M):
            q = p
            while q * F <= M:
                q *= p
            for n in range(q, M + 1, q):
                assert n not in expected
                expected[n] = p
        assert all(high(n) == expected.get(n, 0) for n in range(1, M + 1))


def packets(W):
    """Toy intervals and packets of two prime columns."""
    for lo, hi in [(300, 360), (360, 432), (432, 518), (518, 621),
                   (621, 745), (745, 894), (894, 1072)]:
        classes = defaultdict(list)
        for s in primes(hi - 1):
            if s >= lo:
                classes[s % W].append(s)
        for group in classes.values():
            for a, b in zip(group[::2], group[1::2]):
                yield lo, a, b


def residues(p, js):
    bits = 1
    mask = (1 << p) - 1
    for j in js:
        w = pow(j, -1, p)
        bits |= ((bits << w) | (bits >> (p - w))) & mask
    reachable = {0}
    for j in js:
        reachable |= {(r + pow(j, -1, p)) % p for r in reachable}
    assert bits == sum(1 << r for r in reachable)
    return len(reachable)


def model(p, f, J, F=120):
    q = p**f
    M = q * J
    assert q > 2 * F and J >= F
    high = high_finder(M, F)
    protectors = (5, 7, 11)
    parity = 2 if p != 2 else 1
    usage = Counter()
    pairs = {}
    hits = {}
    totals = Counter(cover_before=0, cover_after=0, with_width=0)
    for u, v in permutations(protectors, 2):
        W = u * v
        for d in (3, 13, 19, 23):
            for S, a, b in packets(W):
                # R < x < 1.05R, R = 0.38 J / (parity d S).
                D = 50 * parity * d * S
                lo = 19 * J // D + 1
                hi = (21 * 19 * J - 1) // (20 * D)
                coeff = q * parity * d * a
                first = next(x for x in range(lo, lo + 2 * W)
                             if x % 2 and coeff * x % u == 1 and coeff * x % v == v - 1)
                xs = range(first, hi + 1, 2 * W)
                totals["rectangles"] += 1
                chunks = [[], [], [], []]
                raw = []
                for i, x in enumerate(xs):
                    if any(x % r == 0 for r in (p, a, b)):
                        continue
                    js = [parity * d * x * s for s in (a, b)]
                    neighbours = [(q * j - 1, u) for j in js] + [(q * j + 1, v) for j in js]
                    assert all(n % r == 0 for n, r in neighbours)
                    if any(n % (r*r) == 0 or any(n % l == 0 for l in protectors if l != r)
                           for n, r in neighbours):
                        continue
                    blocked = False
                    for j in js:
                        assert 35 * J < 100 * j < 48 * J and q * j % 2 == 0
                        assert pairs.setdefault(j, (u, v)) == (u, v)
                        usage[j] += 1
                        for sign in (-1, 1):
                            r = high(q * j + sign)
                            if r:
                                assert hits.setdefault(r, (j, sign)) == (j, sign)
                                blocked = True
                    quarter = 4 * i // len(xs)
                    if quarter == 0:
                        raw.extend(js)
                    if not blocked:
                        chunks[quarter].extend(js)
                if residues(p, raw) == p:
                    totals["cover_before"] += 1
                if residues(p, chunks[0]) == p:
                    totals["cover_after"] += 1
                    if sum(map(len, chunks[1:])) >= 2 * len(chunks[0]):
                        totals["with_width"] += 1
    totals.update(uses=usage.total(), distinct=len(usage), max_reuse=max(usage.values()),
                  high_rows=len(hits))
    print(f"q={q} J={J}", dict(sorted(totals.items())))
    assert hits and max(usage.values()) > 1
    return totals["with_width"]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to verify the experiments")
    check_finder()
    for exponent, base in ((2, 17), (1, 257)):
        for scale in (270_000_000, 2_700_000_000):
            count = model(base, exponent, scale)
            assert (count > 0) == (scale == 2_700_000_000)
