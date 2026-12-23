"""Finite integer checks of pair partitions and marked factorial moments.

Run with Python 3.10+ and assertions on. Each mask of size h has weight
2**(n-h) before division by 3**n, corresponding to hiding rate 1/3.
"""
from collections import Counter
from itertools import combinations
from math import comb, factorial, gcd, prod

from hidden_pairs import bits, restrict, subsets


def markings(violations):
    """Cover the original progression labels by disjoint pairs, with no stray marks."""
    if not violations:
        yield ()
        return
    for i, j in combinations(bits(violations[0][0]), 2):
        pair = i | j
        if any(p & pair not in (0, pair) for p, d in violations):
            continue
        left = [(p, d) for p, d in violations if not p & pair]
        used = [(p, d) for p, d in violations if p & pair]
        for rest in markings(left):
            if all(not p & b for p, d in used for b, _ in rest):
                yield ((pair, frozenset(d for p, d in used)),) + rest


def restore(full, free, violations, v):
    """Numerators F L_j. Step zero denotes the aggregate rule."""
    counts = Counter()
    for u in subsets(full ^ v):
        if u not in free:
            continue
        allowed = 0
        restore_steps = {}
        for y in bits(v):
            ws = violations[u | y]
            if not ws:
                allowed |= y
                continue
            common = u
            for w, _ in ws:
                common &= w
            if common:
                restore_steps[y] = {d for _, d in ws}
        for z in subsets(allowed | sum(restore_steps)):
            if z not in free:
                continue
            new = z & ~allowed
            order = new.bit_count()
            counts[0, order] += 1
            if new:
                labels = set.intersection(*(restore_steps[y] for y in bits(new)))
                for d in labels:
                    counts[d, order] += 1
    assert counts[0, 0] == len(free)
    return counts


def check(n, k):
    full = (1 << n) - 1
    aps = [(sum(1 << (i+j*d) for j in range(k)), d)
           for d in range(1, n) for i in range(n-(k-1)*d)]
    violations = [[(p, d) for p, d in aps if not p & ~z] for z in range(full+1)]
    free = {z for z in range(full+1) if not violations[z]}
    F = len(free)
    K = comb(k, 2)
    order = n // 2
    W = Counter()
    T = Counter()
    profiles = multiple = 0
    for z, vs in enumerate(violations):
        if not vs:
            continue
        if len({d for p, d in vs}) == 1 and sum(p for p, d in vs) == union(vs):
            T[vs[0][1], len(vs)] += 1
        mass = 0
        for marked in markings(vs):
            profiles += 1
            mass += K**(order-len(marked))
            multiple += any(len(ds) > 1 for pair, ds in marked)
            for d in frozenset.intersection(*(ds for pair, ds in marked)):
                W[d, len(marked)] += 1
        assert mass <= K**order
    assert all(W[d, j] >= K**j * m for (d, j), m in T.items())

    cuts, restored, costs = {}, {}, {}
    for q in range(2, n+1):
        if gcd(q, factorial(k-1)) != 1:
            continue
        parts = [sum(1 << i for i in range(r, n, q)) for r in range(q)]
        cuts[q] = parts
        costs[q] = prod(sum(z in free for z in subsets(v)) for v in parts)
        for v in parts:
            if v not in restored:
                restored[v] = restore(full, free, violations, v)
        assert sum(w*K**(order-j) for (d, j), w in W.items() if d % q) <= (
            (k-1)*(costs[q]-F)*K**order)

    # Count by visible pattern and mask. Every free completion has the same pairs.
    total = hits = 0
    step_moments, cut_moments, local, tails = (Counter() for _ in range(4))
    for mask in range(full+1):
        base = 2**(n-mask.bit_count())
        for y in subsets(full ^ mask):
            if y not in free:
                continue
            _, labels, components, js = restrict(mask, y, aps)
            rows = [y | z for z in subsets(mask) if y | z in free]
            mass = base*len(rows)
            total += mass
            pairs = {b: {d for c, d in labels if c == b}
                     for b in components if b.bit_count() == 2}
            if not pairs:
                continue
            # Every completion supplies a pre-mask pair with the claimed tags.
            for x in rows:
                for pair, ds in pairs.items():
                    assert all((x & ~pair) | i in free for i in bits(pair))
                    assert all(p & pair == pair for p, d in violations[x | pair])
                    assert ds <= {d for p, d in violations[x | pair]}
            hits += mass * (max(js.values()) >= 2)
            for d, j in js.items():
                add_moments(step_moments, d, j, mass)
            for q, parts in cuts.items():
                crossing = sum(sum(bool(v & b) for v in parts) == 2 for b in pairs)
                add_moments(cut_moments, q, crossing, mass)
                peak = max((j for d, j in js.items() if d % q), default=0)
                assert peak <= crossing
                assert sum(j for d, j in js.items() if d % q) <= (k-1)*crossing
                for t in range(1, peak+1):
                    tails[q, t] += mass
            for v in restored:
                on_side = [b for b in pairs if (b & v).bit_count() == 1]
                if not on_side:
                    continue
                add_moments(local, (v, 0), len(on_side), mass)
                for d, j in Counter(d for b in on_side for d in pairs[b]).items():
                    add_moments(local, (v, d), j, mass)
    assert total == F*3**n
    for (d, j), value in step_moments.items():
        assert value*3**j <= 3**n*W[d, j]
    for ((v, d), j), value in local.items():
        assert value*3**j <= 3**n*(k-1)**j*restored[v][d, j]
    for q, parts in cuts.items():
        weighted = sum(cut_moments[q, j]*3**j*K**(order-j) for j in range(1, order+1))
        assert weighted <= (costs[q]-F)*3**n*K**order
        for t in range(1, order+1):
            f, r = divmod(2*t, q)
            for j in range(1, f+bool(r)+1):
                den = (q-r)*comb(f, j) + r*comb(f+1, j)
                assert tails[q, t]*den*3**j <= (
                    3**n*(k-1)**j*sum(restored[v][0, j] for v in parts))
    return F, profiles, multiple, len(cuts), hits, total


def union(vs):
    result = 0
    for p, _ in vs:
        result |= p
    return result


def add_moments(counts, key, count, mass):
    for j in range(1, count+1):
        counts[key, j] += mass*comb(count, j)


def check_tie():
    """Two steps attain the same maximum on the same pair components."""
    aps = [(sum(1 << (i+j*d) for j in range(3)), d)
           for i in range(14) for d in range(1, 7) if i+2*d < 14]
    visible = sum(1 << (i-1) for i in (2, 5, 11, 14))
    hidden = sum(1 << (i-1) for i in (1, 3, 10, 12))
    _, labels, components, js = restrict(hidden, visible, aps)
    assert js == {1: 2, 2: 2} and len(components) == 2
    assert all({d for c, d in labels if c == b} == {1, 2} for b in components)


if __name__ == "__main__":
    check_tie()
    print("k n F markings multistep_markings moduli repeated_mass total_mass")
    for k in (3, 4, 5):
        for n in range(k, 11):
            print(k, n, *check(n, k), flush=True)
