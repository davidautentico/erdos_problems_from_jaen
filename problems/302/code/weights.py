"""Enumerate primitive connected patterns and compute rational weights."""
from collections import defaultdict
from fractions import Fraction as Q
from math import gcd, lcm
from check import maximum


def primitive(r):
    for v in range(2, r+1):
        for u in range(1, v):
            if gcd(u, v) == 1:
                yield (u*v, u*(u+v), v*(u+v))


def extensions(pattern, edges):
    for x in pattern:
        for edge in edges:
            for b in edge:
                yield frozenset(Q(x)*y/b for y in edge)


def patterns(edges, k):
    start = frozenset([Q(1)])
    stack = [start]
    seen = {start}
    while stack:
        current = stack.pop()
        scale = lcm(*(x.denominator for x in current))
        yield frozenset(int(x*scale) for x in current)
        if len(current) == k:
            continue
        for edge in extensions(current, edges):
            nxt = current | edge
            if len(nxt) <= k and min(nxt) == 1 and nxt not in seen:
                stack.append(nxt)
                seen.add(nxt)


def weight(c, edges):
    # For equal divisibility tests only the least threshold matters.
    m = max(c)
    thresholds = {}
    for edge in extensions(c, edges):
        if not edge <= c:
            h = lcm(*(x.denominator for x in edge))
            t = max(m, max(edge))
            thresholds[h] = min(t, thresholds.get(h, t))
    states = {(1, m): 1}
    for h, t in sorted(thresholds.items()):
        updated = defaultdict(int, states)
        for (a, b), coef in states.items():
            updated[lcm(a, h), max(b, t)] -= coef
        states = {key: v for key, v in updated.items() if v}
    return sum((Q(coef)/(a*b) for (a,b), coef in states.items()), Q(0))


def totals(r, k):
    edges = list(primitive(r))
    old = set(primitive(r-1))
    mass = loss = Q(0)
    for c in patterns(edges, k):
        w = weight(c, edges)
        assert w >= 0
        if not w:
            continue
        before, after = [], []
        for e in edges:
            for x in c:
                if x % e[0] == 0:
                    f = tuple(x//e[0]*b for b in e)
                    if c.issuperset(f):
                        after.append(f)
                        if e in old:
                            before.append(f)
        mass += len(c)*w
        loss += w*(maximum(c, before)-maximum(c, after))
    assert 0 <= loss <= mass <= 1
    return mass, loss


if __name__ == '__main__':
    assert totals(2, 1) == (Q(23,36), 0)
    print("R K mass loss")
    for r, k in [(2, 3), (2, 8), (3, 5), (4, 5), (5, 3)]:
        print(r, k, *totals(r, k))
