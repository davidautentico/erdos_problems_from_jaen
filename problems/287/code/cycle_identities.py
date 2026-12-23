"""Finite checks for the reciprocal cycle identities in Erdős #287."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt

from forbidden import arithmetic, check, earlier, read_cases
from rows import Row, edges, feasible


def square_example():
    m, M, p = 10700, 32100, 1511
    groups = [
        [(15829, 15828), (14509, 14510), (17412, 17413), (15830, 15829), (30219, 30220)],
        [(29977, 29976), (31225, 31226), (28824, 28825), (29978, 29977), (24175, 24176)],
    ]
    signed = [17268, 25902, -31658, 25328, 12490, -13739, -22482,
              -18132, 21154, -18863, -12010, -14412, -21618, -22819,
              25221, -19785, 22423, 14505, -16439, 18373, 23208,
              27076, -28043, -31911, -13836, -16142, -17295, -26519]
    pins = [(abs(x), abs(x)+(1 if x > 0 else -1)) for x in signed]
    return m, M, p, groups, pins


def certificate():
    m, M, p, groups, pins = square_example()
    check(m, M, p, groups, pins)
    owner = arithmetic(m, M)
    clauses = sum(groups, pins)
    chosen = {owner[x] for e in clauses for x in e}
    assert len(clauses) == 38 and len(chosen) == 37
    assert min(map(min, clauses)) == 12009 and max(map(max, clauses)) == 31911
    assert 10*M+27 < 27*12009
    rows = {q: Row(q, {x: pow(x//q, -1, q) for x, v in owner.items() if v == q})
            for q in chosen}
    assert not feasible(rows, set(), clauses, drop=False)
    for i in range(len(clauses)):
        assert feasible(rows, set(), clauses[:i]+clauses[i+1:], drop=False)
    assert set(edges(rows)) - {tuple(sorted(e)) for e in clauses} == {
        (14988, 14989), (31656, 31657)}
    assert feasible(rows, set(), drop=False, branch=False) is None


def signed_divisors(n):
    for d in range(1, isqrt(abs(n))+1):
        if n % d == 0:
            yield from {d, -d, n//d, -n//d}


def verify_cycle(cycle, owner):
    """Check all choices of the last vertex algebraically."""
    d = len(cycle)
    slopes, s = [], Fraction(1)
    for i, (x, y) in enumerate(cycle):
        assert abs(x-y) == 1 and owner[y] == owner[cycle[(i+1) % d][0]]
        a, b = x//owner[x], y//owner[y]
        slopes.append(a*s)
        s *= Fraction(a, b)
    if s != 1:
        return "nonidentity"
    signs = [y-x for x, y in cycle]
    assert sum(e/u for e, u in zip(signs, slopes)) == 0
    for i in range(d):
        # Remove the vertex with edges entering at i-1 and leaving at i.
        path = (cycle[i+1:]+cycle[:i])[:-1]
        A, B, C = 1, 1, 0
        for x, y in path:
            a, b = x//owner[x], y//owner[y]
            A, B, C = a*A, b*B, a*C+(y-x)*B
        u, v = cycle[i][1], cycle[i-1][0]
        a, c = u//owner[u], v//owner[v]
        e, f = -signs[i], signs[i-1]
        assert B*owner[v] == A*owner[u]+C and C
        target = -A*B*e*f
        assert (C*a-A*e)*(C*c+B*f) == target
        assert any(z+A*e == C*a and target//z-B*f == C*c
                   for z in signed_divisors(target))
    repeats = [i for i in range(d) if cycle[i-1][1] == cycle[i][0]]
    if d == 3:
        i = signs.index(-sum(signs))
        x, y = sorted(cycle[i])
        j = next(j for j in range(3) if j not in {i, (i+1) % 3})
        p = owner[cycle[j][0]]
        a, c = 0, 0
        for e in (cycle[i-1], cycle[(i+1) % 3]):
            site = next(z for z in e if owner[z] == p)
            if site-1 in e:
                a = site//p
            else:
                c = site//p
        g = gcd(a, c)
        A, D = a//g, c//g
        assert a*c and x*(A+D) == D*(a*p-1) and y*(A+D) == A*(c*p+1)
        assert bool(repeats) == (a == c)
    if d == 4:
        assert sum(signs) == 0
        assert all(slopes[i] != slopes[(i+2) % 4] for i in range(4))
        assert len(repeats) <= 1
        if repeats:
            i = repeats[0]
            x = cycle[i][0]
            orient = cycle[i][1]-x
            low, high = (cycle[(i+1) % 4], cycle[(i+2) % 4])
            if orient == 1:
                low, high = high[::-1], low[::-1]
            ratio = Fraction(low[0], x-1)
            h, k = ratio.numerator, ratio.denominator-ratio.numerator
            assert k and (h-k)*high[1] == h*(x+1)
            assert low[1] == low[0]+1 and high[0] == high[1]-1
    return f"{d}-cycles, repeats={len(repeats)}"


def census(M, H):
    # The interval starts at 0.37 M, using only integer comparisons.
    assert M > 4*H**4 and M >= 200
    lo = (37*M+99)//100
    flags = bytearray([1])*(M+1)
    for p in range(2, isqrt(M)+1):
        if flags[p]:
            flags[p*p::p] = bytes((M-p*p)//p+1)
    owner = {}
    for p in range((M+H-1)//H, M+1):
        if flags[p]:
            for x in range(((lo+p-1)//p)*p, M+1, p):
                owner[x] = p
    adj = defaultdict(dict)
    for x, p in owner.items():
        q = owner.get(x+1)
        if q:
            assert q not in adj[p]
            adj[p][q] = (x, x+1)
            adj[q][p] = (x+1, x)
    counts = Counter()
    through = defaultdict(list)
    marked, witnesses = set(), set()
    for v in adj:
        for a, b in combinations((q for q in adj[v] if q > v), 2):
            paths = [[v, a, b]] if b in adj[a] else []
            paths += [[v, a, u, b] for u in adj[a].keys() & adj[b].keys() if u > v]
            for path in paths:
                cycle = [adj[x][y] for x, y in zip(path, path[1:]+path[:1])]
                counts[verify_cycle(cycle, owner)] += 1
                # All minimum-degree-two connected rank-two witnesses
                # through five vertices are unions of two cycles of length <=4.
                vertices = frozenset(path)
                links = frozenset(min(e) for e in cycle)
                for vertex in vertices:
                    for seen, old in through[vertex]:
                        size = len(vertices | seen)
                        union = links | old
                        if size <= 5 and len(union) == size+1:
                            witnesses.add(union)
                            marked.update(union)
                    through[vertex].append((vertices, links))
    assert not counts["nonidentity"]
    print(M, H, sum(map(len, adj.values()))//2, "edges", dict(sorted(counts.items())))
    print("  rank two on at most five vertices:", len(witnesses), "witnesses,", len(marked), "marked edges")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the certificate checks.")
    certificate()
    counts = Counter()
    for m, M, p, groups, pins in (earlier(), *read_cases(), square_example()):
        owner = arithmetic(m, M)
        for group in groups:
            j = next(i+1 for i, e in enumerate(group) if owner[e[1]] == owner[group[0][0]])
            counts[verify_cycle(group[:j], owner)] += 1
    print("Certificate cycles", dict(counts))
    census(1000000, 20)
    census(4000000, 30)
