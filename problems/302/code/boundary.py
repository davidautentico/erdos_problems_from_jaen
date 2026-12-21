"""Exact separator and two-terminal elimination checks. Python 3.9+."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt

from check import log_interval, maximum, triples


def exponents():
    q, d = Q('0.515'), Q('1.081')
    b = 1 - q*q - Q('0.0005')
    a = b + 2*(1-q)
    c = a + 2*d*log_interval(q)[0]
    assert 0 < b < 1 and c > 0 and b+c > Q('1.00387')
    assert d*log_interval(d)[0]-d+1 > Q('0.00319')
    assert Q('0.00319')*Q(249,250) > Q(1,320)


def components(vertices, edges):
    adj = {v: set() for v in vertices}
    for e in edges:
        for x, y in combinations(e, 2):
            if x in adj and y in adj:
                adj[x].add(y)
                adj[y].add(x)
    unseen = set(adj)
    while unseen:
        stack = [unseen.pop()]
        part = set(stack)
        while stack:
            x = stack.pop()
            new = adj[x] & unseen
            part.update(new)
            stack.extend(new)
            unseen.difference_update(new)
        yield part


def separator(vertices, edges, k):
    edges = tuple(edges)
    if k < 2:
        raise ValueError("k must be at least 2")
    m = k.bit_length()-1
    r = max(i for i in range(1, m+1) if i**250 <= m**249)
    s = set()
    for e in edges:
        a, b, c = e
        if c//gcd(b, c) > 2**r:
            for x, y in combinations(e, 2):
                if x not in s and y not in s:
                    s.update((x, y))
    # Remove redundant tail-cover vertices, then split only oversized blocks.
    tail = [e for e in edges if e[2]//gcd(e[1], e[2]) > 2**r]
    for x in sorted(s):
        if all(len((s-{x}).intersection(e)) >= 2 for e in tail):
            s.remove(x)
    pending = list(components(vertices-s, edges))
    while pending:
        block = pending.pop()
        if len(block) <= k:
            continue
        adj = {v: set() for v in block}
        for e in edges:
            for x,y in combinations(e, 2):
                if x in block and y in block:
                    adj[x].add(y)
                    adj[y].add(x)
        cut = max(block, key=lambda x: (len(adj[x]), -x))
        s.add(cut)
        pending.extend(components(block-{cut}, edges))
    return s


def assignments(names):
    for bits in product((0, 1), repeat=len(names)):
        yield dict(zip(names, bits))


def evaluate(factors, values):
    return sum(table[tuple(values[x] for x in scope)]
               for scope, table in factors)


def internal(vertices, edges, pins=None):
    """Minimum cover cost excluding pinned bits. Eliminate small scopes first."""
    pins = pins or {}
    free = set(vertices)-set(pins)
    penalty = len(vertices)+1
    factors = []
    for edge in edges:
        if any(pins.get(x) for x in edge):
            continue
        scope = tuple(x for x in edge if x in free)
        table = {a: 0 if any(a) else penalty
                 for a in product((0, 1), repeat=len(scope))}
        factors.append((scope, table))
    while free:
        for x in sorted(free):
            relevant = [(s, t) for s, t in factors if x in s]
            neighbors = set().union(*(s for s, t in relevant)) - {x}
            if len(neighbors) <= 2:
                break
        else:
            break
        new = {}
        scope = tuple(sorted(neighbors))
        for values in assignments(scope):
            new[tuple(values[y] for y in scope)] = min(
                z + evaluate(relevant, {**values, x: z}) for z in (0, 1))
        factors = [(s,t) for s,t in factors if x not in s]
        factors.append((scope, new))
        free.remove(x)
    return min(sum(v.values()) + evaluate(factors, v) for v in assignments(free))


def solve(vertices, edges, k):
    edges = tuple(edges)
    vertices = set(vertices)
    s = separator(vertices, edges, k)
    blocks = list(components(vertices-s, edges))
    owner = {x: i for i, block in enumerate(blocks) for x in block}
    assert all(len(block) <= k for block in blocks)
    grouped = [[] for _ in blocks]
    fixed = []
    for e in edges:
        ids = {owner[x] for x in e if x not in s}
        assert len(ids) <= 1
        if ids:
            grouped[ids.pop()].append(e)
        else:
            fixed.append(e)
    best = len(vertices)
    for pins in assignments(s):
        if any(not any(pins[x] for x in e) for e in fixed):
            continue
        cost = sum(pins.values())
        for part, local in zip(blocks, grouped):
            cost += internal(part, local, pins)
        best = min(best, cost)
    return len(vertices)-best


def check_paths():
    for m in range(1, 41):
        path = [(2*i, 2*i+1, 2*i+2) for i in range(m)]
        for a,b in product((0, 1), repeat=2):
            expected = max(0, (m-a-b+1)//2)
            assert internal(set(range(2*m+1)), path, {0:a, 2*m:b}) == expected


if __name__ == '__main__':
    exponents()
    check_paths()
    assert solve(set(range(1,7)), triples(6,2), 4) == 5
    assert separator(set(range(1,7)), triples(6,2), 2)
    for n in range(2, 49):
        vertices = set(range(1, n+1))
        edges = list(triples(n, isqrt(n)))
        exact = maximum(vertices, edges)
        assert solve(vertices, edges, 12) == exact
        if n <= 24:
            assert solve(vertices, edges, 4) == exact
        if n % 6 == 0:
            print(n, exact, len(separator(vertices, edges, 12)))
    # Force a nonempty tail regardless of the scale chosen in the examples.
    for n in (18, 24, 30):
        vs = set(range(1, n+1))
        es = list(triples(n, isqrt(n)))
        assert solve(vs, es, 6) == maximum(vs, es)
    print("All checks passed.")
