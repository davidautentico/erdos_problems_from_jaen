"""Finite tests of run-moments.md and typical-runs.md. Python 3.9+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from run_conflicts import bits, edges, low, step, union


def counts(free, masks):
    return {m: Counter(x & m for x in free) for m in masks}


def cuts(n, k):
    full = (1 << n)-1
    aps = edges(n, k)
    free = [x for x in range(full+1) if all(x & e != e for e in aps)]
    counts_at = counts(free, range(full+1))
    forced = 0
    for side in range(full+1):
        other = full ^ side
        by_other = Counter()
        for x in free:
            ratio = Fraction(1)
            weight = Fraction(1)
            for bit in bits(side):
                past = bit-1
                star = past | other
                prefix = counts_at[past][x & past]
                observed = counts_at[past | bit][x & (past | bit)]
                conditional = counts_at[star][x & star]
                actual = counts_at[star | bit][x & (star | bit)]
                ratio *= Fraction(observed*conditional, prefix*actual)
                if counts_at[star | bit][(x & star) | bit] == 0:
                    weight *= Fraction(prefix, observed)
                    forced += 1
            by_other[x & other] += ratio*weight
            # The other side's likelihood product, recomputed from its bits.
            reverse = Fraction(1)
            for bit in bits(other):
                past = bit-1
                star = past | side
                reverse *= Fraction(counts_at[past | bit][x & (past | bit)] *
                                    counts_at[star][x & star],
                                    counts_at[past][x & past] *
                                    counts_at[star | bit][x & (star | bit)])
            assert len(free)*ratio*reverse == counts_at[side][x & side]*counts_at[other][x & other]
        assert by_other == counts_at[other]
    print('cut n k samples_times_cuts forced', n, k, len(free)*(full+1), forced)


def pack(entries, used=0):
    """Deterministic maximum disjoint subcollection of (run, common point)."""
    if not entries:
        return ()
    e, f = entries[0]
    best = pack(entries[1:], used)
    if not e & used:
        chosen = ((e, f),) + pack(entries[1:], used | e)
        if len(chosen) > len(best):
            return chosen
    return best


def check(n, k):
    full = (1 << n)-1
    steps = range(1, (n-1)//(k-1)+1)
    aps = edges(n, k)
    have = [tuple(e for e in aps if x & e == e) for x in range(full+1)]
    free = [x for x, es in enumerate(have) if not es]
    pref = counts(free, [(1 << i)-1 for i in range(n+1)])
    avail = {x: sum(a for a in bits(full) if not have[x | a]) for x in free}
    open_runs = {x: have[avail[x]] for x in free}
    flags, totals, repaired, transitions = {}, Counter(), Counter(), Counter()
    adj = {x: Counter(step(e, k) for e in open_runs[x]) for x in free}
    allowed = [set(steps), {d for d in steps if d % 2 == 0}]
    families = {}
    for x in free:
        marked = 0
        eligible = []
        for b in bits(full):
            past = x & (b-1)
            small = 4*pref[2*b-1][past | b] < pref[b-1][past]
            es = have[x | b]
            if (small and x & b) or (not small and es):
                marked |= b
            if es:
                common = x
                for e in es:
                    common &= e
                if common:
                    eligible.extend((e, low(common)) for e in es)
        flags[x] = marked
        for index, ds in enumerate(allowed):
            families[x, index] = pack([pair for pair in eligible if step(pair[0], k) in ds])
        totals['max_squared'] += max(adj[x].values(), default=0)**2

    for x, es in enumerate(have):
        if not es or len({step(e, k) for e in es}) != 1 or sum(es) != union(es):
            continue
        d = step(es[0], k)
        y = x
        for e in sorted(es, key=low):
            b = low(e)
            past = y & (b-1)
            small = 4*pref[2*b-1][past | b] < pref[b-1][past]
            y ^= 1 << (e.bit_length()-1) if small else b
            totals['last' if small else 'first'] += 1
        starts = sum(low(e) for e in es)
        assert not have[y] and starts & flags[y] == starts
        assert y | union(es) == x
        key = (d, y, starts)
        assert not repaired[key]
        repaired[key] = 1
        totals['multiple'] += len(es) > 1

    for x in free:
        for index, ds in enumerate(allowed):
            family = families[x, index]
            for e, f in family:
                y = x ^ f
                assert len(families[y, index]) >= len(family)-1
                assert e in open_runs[y]
                transitions[y, index] += 1
        for f in bits(x):
            y = x ^ f
            degree = max(sum(bool(e & b) for e in open_runs[y]) for b in bits(full))
            assert bin(avail[y] & ~avail[x]).count('1') <= (k-1)*degree
            assert len(open_runs[y])-len(open_runs[x]) <= (k-1)*degree**2
            assert all(0 <= adj[y][d]-adj[x][d] <= k*(k-1)*degree for d in steps)
        for size in (1, 2):
            for selected in combinations(open_runs[x], size):
                if len({step(e, k) for e in selected}) != 1:
                    continue
                block = union(selected)
                if sum(selected) != block or set(have[block]) != set(selected):
                    continue
                candidates = union(e for e in aps if bin(e & block).count('1') >= 2)
                y = (x & ~candidates) | block
                assert set(have[y]) == set(selected)
                assert ((y & ~candidates) | (x & candidates)) == x
                totals['fill'] += 1
    for (y, index), load in transitions.items():
        assert load <= k*sum(adj[y][d] for d in allowed[index])
    print(n, k, len(free), len(repaired), totals['multiple'], totals['last'],
          totals['fill'], sum(transitions.values()), totals['max_squared'])


if __name__ == '__main__':
    for k in (3, 4):
        cuts(8, k)
    print('n k F repairs multiple last_deletions fills transitions sum_max_squared')
    for args in [(10, 3), (12, 3), (12, 4), (12, 5)]:
        check(*args)
