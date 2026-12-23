"""Exact finite checks for the two residue notes. Python 3.10+, assertions on."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, isqrt, prod

from hidden_pairs import bits, subsets
from tree import leaves


def paths(n, k, aps, rows):
    """Independently regenerate the query path with the answer probability at each node."""
    power = factorial(k-1)

    def visit(free, labels, members, path):
        forced = {e for e in labels if e.bit_count() == 1}
        free &= ~sum(forced)
        labels = [e for e in labels if e & ~free == 0]
        counts = Counter((b, e.bit_count()) for e in labels for b in bits(e))
        score, bit, _ = max(((count**(power//(j-1)), b, j)
                             for (b, j), count in counts.items()), default=(0, 0, 0))
        if score <= 2**power:
            yield members, path
            return
        for word in (0, bit):
            branch = [x for x in members if x & bit == word]
            if branch:
                rest = [e & ~bit for e in labels if word or not e & bit]
                weight = Fraction(len(branch), len(members))
                yield from visit(free ^ bit, rest, branch, path + [(bit, weight)])

    yield from visit((1 << n)-1, aps, rows, [])


def repair(rows, parts, constraints, totals):
    """All markings and all joint choices from the original single-part fibers."""
    minimal = {c for c in constraints if not any(e != c and not e & ~c for e in constraints)}
    fibers = defaultdict(list)
    for x in rows:
        for v in parts:
            fibers[v, x & ~v].append(x & v)
    for mask in range(1 << len(parts)):
        marked = [v for i, v in enumerate(parts) if mask >> i & 1]
        clear = 0
        for c in minimal:
            if sum(bool(c & v) for v in marked) >= 2:
                clear |= c & -c
        for x in rows:
            for words in product(*(fibers[v, x & ~v] for v in marked)):
                y = (x & ~sum(marked)) | sum(words)
                assert y & ~clear in rows
                totals["resamplings"] += 1
                totals["invalid_before"] += y not in rows


def step_sites(base, v, bad):
    labels = defaultdict(int)
    for y in bits(v & ~base):
        witnesses = bad[base | y]
        if not witnesses:
            continue
        common = base
        for e, d in witnesses:
            common &= e
        if common:
            for e, d in witnesses:
                labels[d] |= y
    return labels


def test(n, k, totals):
    full = (1 << n)-1
    aps = [(sum(1 << (i+j*d) for j in range(k)), d)
           for d in range(1, n) for i in range(n-(k-1)*d)]
    bad = [[(e, d) for e, d in aps if not e & ~x] for x in range(full+1)]
    rows = {x for x in range(full+1) if not bad[x]}
    strong = {x: sum(y for y in bits(full) if x | y in rows) for x in rows}
    weak = {x: sum(y for y in bits(full) if len(bad[x | y]) <= comb(k, 2)) for x in rows}
    sites = {x: step_sites(x, full, bad) for x in rows}
    steps = sorted({d for e, d in aps})
    regions = {}
    for e, d in aps:
        r = 0
        for other, _ in aps:
            if (other & e).bit_count() >= 2:
                r |= other
        regions[e] = r
    for x in rows:
        pairs = Counter()
        available = Counter(d for e, d in aps if not e & ~strong[x])
        for b, c in combinations(bits(full), 2):
            rest = x & ~(b | c)
            if rest | b in rows and rest | c in rows:
                pairs.update({d for e, d in bad[rest | b | c]})
        for e, d in aps:
            if not e & ~strong[x]:
                y = e & -e
                z = (x & ~regions[e]) | (e ^ y)
                assert z in rows and sites[z][d] & y and bad[z | y] == [(e, d)]
                totals["forward"] += 1
        for d in steps:
            size = sites[x][d].bit_count()
            assert size <= pairs[d] <= (k-1)*size + available[d]
            totals["pair_bounds"] += 1
            for y in bits(sites[x][d]):
                common = x
                for e, _ in bad[x | y]:
                    common &= e
                witness = next(e for e, step in bad[x | y] if step == d)
                for b in bits(common):
                    assert not witness & ~strong[x ^ b]
                    totals["reverse"] += 1
    cells = []
    for pins, s, constraints in leaves(n, k, 2, tuple(e for e, d in aps)):
        cell = {x for x in rows if x & ~s == pins}
        cells.append((cell, constraints))
    paths_by_cell = {frozenset(c): p for c, p in paths(n, k, [e for e, d in aps], rows)}
    assert set(paths_by_cell) == {frozenset(c) for c, _ in cells}
    totals["leaves"] += len(cells)
    primes = [q for q in range(max(k, isqrt(n))+1, n+1)
              if all(q % j for j in range(2, isqrt(q)+1))]
    # These primes need not form a dyadic range. Only q*q' > n is used below.
    extras, false, loss, hits, mass2 = (Counter() for _ in range(5))
    for q in primes:
        parts = [sum(1 << i for i in range(j, n, q)) for j in range(q)]
        totals["moduli"] += 1
        for cell, constraints in cells:
            if q <= 5 and n <= 9:
                repair(cell, parts, constraints, totals)
        raw = Counter({x: 1 for x in rows})
        pinned = Counter(raw)
        for v in parts:
            fibers = Counter(x & ~v for x in rows)
            pathmass = Counter()
            for cell, _ in cells:
                path = paths_by_cell[frozenset(cell)]
                weight = prod(p for b, p in path if b & v)
                within = Counter(x & ~v for x in cell)
                for u in within:
                    pathmass[u] += weight
                for x in cell:
                    pinned[x] *= within[x & ~v]
            for u, count in fibers.items():
                assert pathmass[u] <= 1
                totals["paths"] += 1
                totals["strict"] += pathmass[u] < 1
                a = strong[u] & v
                completions = [z for z in subsets(a) if z in rows]
                assert len(completions) == count
                restored = step_sites(u, v, bad)
                for d in steps:
                    b = restored[d]
                    numerator = sum(z in rows for z in subsets(a | b))
                    assert count <= numerator <= count << b.bit_count()
                    totals["ratios"] += 1
                    totals["capped"] += numerator > 2*count
                    for z in completions:
                        x = u | z
                        extra = (a & ~strong[x]).bit_count()
                        if d == steps[0]:
                            extras[x] += extra
                            raw[x] *= count
                        false[x, d] += (b & ~sites[x][d]).bit_count()
                        good = sites[x][d] & v if d % q else 0
                        for e, step in aps:
                            if step % q == 0 and not e & ~weak[x]:
                                good &= ~e
                        assert not good & ~b
                        g = good.bit_count()
                        assert numerator << extra >= count << g
                        assert min(numerator, 2*count) << extra >= count << bool(g)
                        loss[x, d] += ((sites[x][d] & v) ^ good).bit_count()
                        hits[x, d] += g
                        mass2[x, d] += g*g
        for cell, _ in cells:
            for x in cell:
                totals["negative_raw"] += raw[x] > len(rows)
                totals["negative_leaf"] += pinned[x] > len(cell)
    for x in rows:
        assert extras[x] <= n
        degree = max(sum(bool(b & e) and not e & ~weak[x] for e, _ in aps) for b in bits(full))
        for d in steps:
            size = sites[x][d].bit_count()
            assert false[x, d] <= k*n
            assert loss[x, d] <= (1+degree)*size
            assert hits[x, d]+loss[x, d] == len(primes)*size
            assert mass2[x, d] <= len(primes)*size + size*size
    totals["rows"] += len(rows)
    totals["cases"] += 1


if __name__ == "__main__":
    totals = Counter()
    for k in (3, 4, 5):
        for n in range(k+2, 13):
            test(n, k, totals)
    for key in sorted(totals):
        print(key, totals[key])
