"""Section 6 of available-degrees.md. Exact counts and inverse test, Python 3.9+."""
from collections import Counter
from itertools import combinations
from tree import bits, edges
from run_conflicts import step, low, union


def check(n, k):
    aps = edges(n, k)
    steps = range(1, (n-1)//(k-1)+1)
    runs = {d: [e for e in aps if step(e, k) == d] for d in steps}
    have = [tuple(e for e in aps if e & x == e) for x in range(1 << n)]
    free = [x for x, es in enumerate(have) if not es]
    avail = {x: sum(b for b in bits((1 << n)-1) if not have[x | b]) for x in free}
    exact = Counter()
    for es in have:
        if len(es) == 2 and es[0] & es[1] == 0:
            d = step(es[0], k)
            if step(es[1], k) == d:
                exact[d] += 1
    total, moment, inverse, discarded = (Counter() for _ in range(4))
    both = 0
    for x in free:
        for d in steps:
            light = {e: max(len(have[x | b]) for b in bits(e)) for e in runs[d]}
            for t in range(4):
                moment[d, t] += sum(cost <= t for cost in light.values())**2
            for p, q in combinations(runs[d], 2):
                block = p | q
                if p & q or set(have[block]) != {p, q}:
                    discarded[d] += 1
                    continue
                if not x & block and set(have[x | block]) == {p, q}:
                    total[d] += 1
                t = max(light[p], light[q])
                if t > 3:
                    continue
                first = 0
                second = {b: [] for b in bits(block)}
                for e in have[x | block]:
                    if e in (p, q):
                        continue
                    a = e & block
                    b = low(e & ~block)
                    assert a and b
                    if a == low(a):
                        second[a].append((e, b))
                    else:
                        first |= b
                deleted = union(b for entries in second.values() for _, b in entries)
                w = x & ~(block | first | deleted)
                assert set(have[w | block]) == {p, q} and not w & block
                candidates = union(e for e in aps if bin(e & block).count('1') >= 2)
                assert not first & ~candidates
                restored = w | first | (x & block)
                for a, entries in second.items():
                    assert len(entries) <= t
                    options = [e for e in have[avail[w]] if e & a]
                    for e, b in entries:
                        assert e in options and e & b
                        restored |= b
                assert restored == x
                both += bool(first and deleted)
                inverse[t] += 1
    assert total == exact
    for d in steps:
        assert 2*exact[d] <= moment[d, 0]
        assert all(moment[d, t] <= moment[d, t+1] for t in range(3))
    print(n, k, len(free), sum(exact.values()), [inverse[t] for t in range(4)],
          both, [max(moment[d, t] for d in steps) for t in range(4)])


if __name__ == '__main__':
    print('n k F sum_T2 inversions_by_threshold both_groups max_sum_M_squared')
    for args in [(10, 3), (12, 3), (13, 4), (13, 5)]:
        check(*args)
