"""Exact checks for the two prescribed-step notes. Standard Python 3.9+."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from tree import bits, edges


def subsets(mask):
    original = mask
    while mask:
        yield mask
        mask = (mask - 1) & original
    yield 0


def step(edge, k):
    return (edge.bit_length() - (edge & -edge).bit_length()) // (k-1)


def check(k, n):
    assert 3 <= k <= n
    aps = edges(n, k)
    steps = range(1, (n-1)//(k-1)+1)
    K = comb(k, 2)
    c = 1 if k == 3 else 2**(k-1)-2
    contained = [tuple(e for e in aps if e & x == e) for x in range(1 << n)]
    free = [x for x, es in enumerate(contained) if not es]
    F = len(free)
    exact, rebuilt, V, R, M, S = (Counter() for _ in range(6))
    for es in contained:
        if es and len({step(e, k) for e in es}) == 1 and sum(es) == union(es):
            exact[step(es[0], k), len(es)] += 1
    exteriors = Counter()
    for e in aps:
        for x in free:
            if all(not contained[(x & ~e) | t] for t in subsets(e) if t != e):
                exteriors[step(e, k)] += 1
    loads = Counter()
    allsites = (1 << n)-1
    for x in free:
        runs = defaultdict(dict)
        for a in bits(allsites ^ x):
            es = contained[x | a]
            for e in es:
                if e & -e != a:
                    continue
                d = step(e, k)
                if len(es) == 1:
                    runs[d][a] = e
                elif len(es) <= K+1:
                    R[d] += 1
        for d, run in runs.items():
            vertices = sum(run)
            V[d] += len(run)
            assert sum(run.values()) == union(run.values())
            conflicts = []
            best = 0
            for z in reversed(list(subsets(vertices))):
                extra = [e for e in contained[x | z] if e not in run.values()]
                if not extra:
                    if z:
                        rebuilt[d, len(contained[x | z])] += 1
                    best = max(best, len(contained[x | z]))
                    continue
                if any(z & b == b for b in conflicts):
                    continue
                conflicts.append(z)
                M[d] += 1
                q = min(extra)
                assert q & z == z and z != q
                for a in bits(z):
                    remove = sum(low(run[b] & ~q) for b in bits(z ^ a))
                    y = (x & ~remove) | (z ^ a)
                    assert not contained[y]
                    other = [e for e in contained[y | a] if e != run[a]]
                    assert 1 <= len(other) <= K and min(other) == q
                    if k == 3:
                        assert low(q) | (1 << (q.bit_length()-1)) == z
                    loads[d, y, a] += 1
            S[d] += best
    assert exact == rebuilt
    assert max(loads.values(), default=0) <= c
    assert sum(V.values()) + sum(R.values()) <= F*(K+1)*n
    for d in steps:
        assert (2**k-1)*V[d] == exteriors[d]
        assert V[d] == exact[d, 1] and 2*M[d] <= c*R[d]
        budget = V[d]+c*R[d]
        assert V[d]**2 <= S[d]*budget
        assert V[d]**2 <= F*(2*exact[d, 2]+budget)
        for j in range(1, n//k+1):
            assert exact[d, j] >= F*comb(S[d]//F, j)
    print(k, n, F, sum(V.values()), sum(exact[d, 2] for d in steps),
          sum(M.values()), max(loads.values(), default=0))


def low(x):
    return x & -x


def union(masks):
    result = 0
    for mask in masks:
        result |= mask
    return result


def density(n, k, h):
    # Check the density-lemma transfer on all h-sets and all larger sets.
    # A finite analogue counts nonempty deviations, without asymptotic constants.
    aps = edges(n, k)
    pair = {a | b: union(e for e in aps if e & (a | b) == (a | b)) & ~(a | b)
            for a, b in combinations(bits((1 << n)-1), 2)}
    samples = {}
    for u in combinations(bits((1 << n)-1), h):
        pairs = [a | b for a, b in combinations(u, 2)]
        choices = [tuple(pair[e] for e in t)
                   for t in combinations(pairs, (3*len(pairs)+3)//4)]
        family = next((w for w in choices if sum(w) == union(w)), None)
        samples[sum(u)] = family
    usable = [w for w in samples.values() if w is not None]
    assert usable
    bad, fair, total = 0, 0, 0
    for x in range(1 << n):
        event = any(all(w & x for w in family) for family in usable)
        fair += event
        if any(e & x == e for e in aps):
            continue
        total += 1
        bad += event
        if not event:
            for size in range(h, n+1):
                for sites in combinations(bits((1 << n)-1), size):
                    s = sum(sites)
                    count = sum(u & s == u and w is not None for u, w in samples.items())
                    good = sum(e & s == e and not w & x for e, w in pair.items())
                    assert good*comb(size-2, h-2) >= count
    assert bad*(1 << n) <= fair*total
    print('density', k, n, h, len(usable), len(samples), bad, total, fair, 1 << n)


if __name__ == '__main__':
    print('k n F G disjoint_pairs conflicts max_inverse_load')
    for args in [(3, 12), (3, 16), (4, 14), (4, 16), (5, 15)]:
        check(*args)
    density(10, 3, 3)
    density(10, 4, 3)
