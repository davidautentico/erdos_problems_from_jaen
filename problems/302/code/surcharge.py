"""Exact block frontiers for extending a cover of the new triples."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from nesting import graphs, solver
from joint_test import layers


def minima(edges):
    """Enumerate all minima by binary branching with a packing bound."""
    target = solver(edges)(0)

    def visit(graph, chosen):
        if not graph:
            assert len(chosen) == target
            yield chosen
            return
        used = set()
        count = 0
        degree = Counter()
        for edge in graph:
            if used.isdisjoint(edge):
                count += 1
                if len(chosen) + count > target:
                    return
                used.update(edge)
            degree.update(edge)
        v = max(degree, key=degree.get)
        yield from visit(tuple(e for e in graph if v not in e), chosen | {v})
        if (v,) not in graph:
            residual = tuple(tuple(x for x in e if x != v) if v in e else e
                             for e in graph)
            yield from visit(residual, chosen)

    return list(visit(edges, frozenset()))


def extension(a, s):
    return len(s) + solver(tuple(t for t in a if s.isdisjoint(t)))(0)


def restricted(b, w):
    edges = tuple(tuple(x for x in t if x in w) for t in b)
    assert all(edges)
    return solver(edges)(0)


def frontier(a, c):
    b = tuple(e for e in c if e not in a)
    first, full = minima(b), minima(c)
    n, m = len(first[0]), len(full[0])
    d = min(extension(a, s) for s in first) - m
    k = min(restricted(b, w) for w in full) - n
    assert (d == 0) == (k == 0)
    return n, m, d, k, len(first), len(full)


# For each row with two units to save, a new cover one above
# minimum whose best extension is one above the combined minimum.
MID = {
    135: (6,8,20,24,30,60,90,120),
    144: (6,8,20,24,30,60,90,120),
    150: (6,8,20,24,30,60,90,120),
    160: (6,20,30,40,48,60,72,90),
    192: (6,20,30,36,40,60,72,80,90),
    200: (6,20,30,36,40,60,90,120,144),
    300: (6,16,20,30,40,54,60,90,96,120,180),
    320: (6,16,20,30,40,54,60,64,90,96,120,180),
}


def run():
    old, full = list(graphs(383, (2,3,5)))[1:]
    heights = sorted({t[2] for t in full}) + [384]
    mass = Counter()
    seen = set()
    rows = []
    for lo, hi in zip(heights, heights[1:]):
        a = tuple(t for t in old if t[2] <= lo)
        c = tuple(t for t in full if t[2] <= lo)
        n, m, d, k, nb, nc = frontier(a, c)
        rows.append((lo, hi, n, m, d, k, nb, nc))
        if lo < 54:
            assert d == k == 0
            continue
        assert d in (1,2) and d <= k <= 4
        if d == 2:
            s = set(MID[lo])
            assert len(s) == n + 1 and all(s.intersection(t) for t in c if t not in a)
            assert extension(a, s) == m + 1
            seen.add(lo)
        for price in ([k] if d == 1 else [1,k-1]):
            mass[price] += Q(4,15)*(Q(1,lo)-Q(1,hi))
    assert seen == set(MID)
    assert rows == [tuple(map(int, row.split())) for row in
                    Path(__file__).with_suffix('.tsv').read_text().splitlines()]
    print('mass', sorted(mass.items()))
    print('extension loss', sum(mass.values()))
    print('surcharge', sum(p*x for p,x in mass.items()))
    assert mass == {1: Q(661,162000), 2: Q(97,243000),
                    3: Q(29,194400), 4: Q(1,6075)}
    stages()


def stages():
    for h, p in ((162,5), (175,7)):
        edges = layers(h)
        a = tuple(t for q in edges if q < p for t in edges[q])
        c = a + tuple(edges[p])
        row = frontier(a,c)
        print('stage',p,h,solver(a)(0),row)
        if p == 5:
            assert row == (8,13,1,3,9,5)
            x = {6,12,16,36,54,72,96}
            y = (x - {36}) | {20,30,40,48,90,108,150}
        else:
            assert row == (10,19,2,2,97,183)
            x = {6,12,18,20,30,40,48,54,72,90,96,108,150}
            y = (x - {96}) | {14,24,28,56,60,63,70}
            mid = {6,12,14,24,30,56,70,84,126,140,144}
            assert all(mid.intersection(t) for t in edges[p])
            assert len(mid) == 11 and extension(a,mid) == 20
        assert len(x) == solver(a)(0) and all(x.intersection(t) for t in a)
        assert len(y) == row[1] and all(y.intersection(t) for t in c)
        assert restricted(edges[p],y) == row[0] + row[3]
        print('incidences', [(v,sum(v in t and x.isdisjoint(t) for t in edges[p]))
                             for v in sorted(y-x)])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()
