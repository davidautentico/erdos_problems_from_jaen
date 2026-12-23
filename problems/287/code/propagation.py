"""Long-path certificate and exact counts for Erdős #287. Run with Python 3.10+."""

from collections import Counter, defaultdict
from itertools import combinations
from math import lcm, prod
from pathlib import Path

from forbidden import arithmetic, supports
from rows import Row, edges, feasible, primes


def read_case():
    lines = Path(__file__).with_suffix(".txt").read_text().splitlines()
    m, M, k = map(int, lines[0].split())
    path = [tuple(map(int, line.split())) for line in lines[1:k+1]]
    pins = [(abs(x), abs(x)+(1 if x > 0 else -1))
            for line in lines[k+1:] for x in map(int, line.split())]
    return m, M, path, pins


def distances(q, row, fixed, contacts):
    """Enumerate both sides of an incompatible pair by exact cleared sums."""
    a, b = contacts
    D = lcm(*(x//q for x in row.weights))
    assert D % q
    free = sorted(row.weights.keys()-fixed-contacts)

    def half(seq):
        values = [(0, 0)]
        for x in seq:
            values += [(s+D//(x//q), mask | 1 << (x//q)) for s, mask in values]
        return values

    n = len(free)//2
    left = half(free[:n])
    right = defaultdict(list)
    for s, mask in half(free[n:]):
        right[s % q].append((s, mask))

    def choices(x):
        base = sum(D//(y//q) for y in fixed | {x})
        return [(s+t+base, mask | other | 1 << (x//q))
                for s, mask in left for t, other in right[(-base-s) % q]]

    A, B = choices(a), choices(b)
    assert A and B
    return (min((x ^ y).bit_count() for _, x in A for _, y in B),
            {s for s, _ in A}.isdisjoint(s for s, _ in B), len(A)*len(B))


def triangle(x):
    assert x % 2
    return [(x-1, x), (x, x+1), ((x-1)//2, (x+1)//2)]


def certificate():
    m, M, path, pins = read_case()
    F = arithmetic(m, M)
    chain = [F[a] for a, _ in path]
    assert len(set(chain)) == len(path)
    assert all(F[a] == F[b] and a != b for a, b in path)
    start, end = path[0][0], path[-1][1]
    left, right = triangle(start), triangle(end)
    links = [(b, c) for (a, b), (c, d) in zip(path, path[1:])]
    core = left + links + right
    clauses = core + pins
    assert all(abs(a-b) == 1 for a, b in clauses)
    assert len({min(e) for e in clauses}) == len(clauses)
    lo, hi = min(map(min, clauses)), max(map(max, clauses))
    assert 10*M+27 < 27*lo
    active = {F[x] for e in core for x in e}
    aux = {F[y] for x, y in pins}
    assert len(active) == len(path)+4 and not active & aux
    assert all(F[x] in active and not supports(m, M, F[y], frozenset([y])) for x, y in pins)
    rows = {q: Row(q, {x: pow(x//q, -1, q) for x in range((m+q-1)//q*q, M+1, q)})
            for q in active | aux}
    req = {x for x, y in pins}
    assert len(req) == len(pins)
    hist = Counter()
    witnesses = 0
    values = {}
    for q in sorted(active):
        r = rows[q]
        fixed = req & r.weights.keys()
        pair = {x for e in core for x in e if F[x] == q}
        assert len(pair) == 2 and not pair & fixed
        assert all(r.allows(fixed | {t}) for t in pair)
        assert not r.allows(fixed | pair)
        assert all(r.allows((fixed-{t}) | pair) for t in fixed)
        d, separate, count = distances(q, r, fixed, pair)
        values[q] = d, separate
        assert d >= 6 and separate
        if q in chain:
            hist[d] += 1
            witnesses += count
    assert feasible(rows, set(), clauses, drop=False, branch=False) is None
    assert len(path) == 55 and (lo, hi) == (58746, 157814)
    assert (len(core), len(pins), len(aux), len(edges(rows))-len(clauses)) == (60, 259, 255, 65)
    assert hist == {6: 23, 7: 17, 8: 7, 9: 4, 10: 3, 12: 1} and witnesses == 430
    assert sum(hist.values()) == len(path)
    print(m, M, "span", lo, hi, "core + auxiliary rows", len(active), len(aux))
    print("Core + pin clauses", len(core), len(pins), "unused", len(edges(rows))-len(clauses))
    print("Path distances", dict(sorted(hist.items())), "witness pairs", witnesses)
    print("Outer rows", [(q, *values[q]) for q in sorted(active-set(chain))])
    nonempty = [(x, y) for x, y in pins if any(
        rows[F[y]].allows({z}) for z in rows[F[y]].weights)]
    assert nonempty == [(126937, 126938)] and F[126938] == 9067 and F[126937] not in chain
    print("Pins from wholly empty rows", len(pins)-len(nonempty))


def factors(terms):
    """Test the relative gcd factorization for a signed identity."""
    js = list(map(abs, terms))
    parts = defaultdict(lambda: 1)
    for p in primes(max(js)):
        power = p
        while power <= max(js):
            indices = tuple(i for i, j in enumerate(js) if j % power == 0)
            if indices:
                assert len(indices) >= 2
                parts[indices] *= p
            power *= p
    D = lcm(*js)
    assert prod(parts.values()) == D
    for i, j in enumerate(js):
        assert prod(x for S, x in parts.items() if i in S) == j
    if len(js) != 5:
        return
    pairs = list(combinations(range(5), 2))
    for S, T in combinations(pairs, 2):
        x, y = parts[S], parts[T]
        coeff = [0]*4
        for i, j in enumerate(terms):
            index = int(i not in S)+2*int(i not in T)
            weight = D//j
            scale = (x if index & 1 else 1)*(y if index & 2 else 1)
            assert weight % scale == 0
            coeff[index] += weight//scale
        E, B, C, A = coeff
        assert A and (A*x+C)*(A*y+B) == B*C-A*E != 0


def identities(H):
    """All signed relations of length <=5 up to global reversal."""
    D = lcm(*range(1, H+1))
    js = range(1, H+1)
    small = defaultdict(list)
    for n in (1, 2):
        for t in combinations(js, n):
            small[sum(D//j for j in t)].append(t)
    stats, contacts = Counter(), set()
    for n in (2, 3, 4):
        for t in combinations(js, n):
            for s in small.get(sum(D//j for j in t), ()):
                if len(s)+n > 5 or (len(s) == n and s >= t) or set(s) & set(t):
                    continue
                stats[n+len(s)] += 1
                factors(s+tuple(-j for j in t))
                contacts.update(combinations(sorted(s+t), 2))
    print("Height", H, "identities", dict(sorted(stats.items())), "unordered pairs", len(contacts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the certificate checks.")
    certificate()
    identities(60)
