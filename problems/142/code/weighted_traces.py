"""Finite integer checks of both trace weight constructions, Python 3.10+."""
from collections import Counter
from math import comb

from run_conflicts import step, subsets
from tree import bits, edges


def check(n, k):
    full, q = (1 << n) - 1, k - 1
    aps = edges(n, k)
    peak = [max(Counter(step(e, k) for e in aps if e & v == e).values(),
                default=0) for v in range(full + 1)]
    free = [x for x in range(full + 1) if not peak[x]]
    r = max(map(int.bit_count, free))
    opened = {x: sum(i for i in bits(full) if not peak[x | i]) for x in free}
    # Enumerate every admissible decoder input and compute the largest addition
    # for each X,A. Scale the prefix weights by q^n.
    largest = {}
    code = Counter()
    pairs = 0
    for x in free:
        for a in subsets(x):
            u = x ^ a
            longest = 0
            for z in subsets(full ^ opened[x]):
                v = u | z
                if peak[v]:
                    continue
                pairs += 1
                code[a, v] += q**(n-z.bit_count())
                longest = max(longest, z.bit_count())
                # A successful branch keeps A intact and erases just Z.
                current = v | a
                while peak[current]:
                    e = next(e for e in aps if e & current == e)
                    assert e & a and e & z and (e & ~a).bit_count() <= q
                    current ^= (e & z) & -(e & z)
                assert current == x
            largest[x, a] = longest
    assert max(code.values()) <= q**n

    tests = occupied = exchanges = 0
    for t in range(max(peak) + 1):
        supports = [s for s in range(full + 1) if peak[s] <= t]
        # Maximize retained size, breaking ties in favor of deleting ones
        # to exercise the decoder even when an easier choice exists.
        selected = {}
        for x, o in opened.items():
            support = max((s for s in subsets(o) if peak[s] <= t),
                          key=lambda s: (s.bit_count(), -(s & x).bit_count()))
            rem = o ^ support
            a = x & rem
            ell = largest[x, a]
            selected[x] = (support, rem, a, ell)
            occupied += bool(a)
            exchanges += bool(ell)
        row = {x: 1 << (n - rem.bit_count()) for x, (_, rem, _, _) in selected.items()}
        for s in supports:
            fibers = Counter()
            for w in free:
                fibers[w & s] += row[w]
            assert min(fibers.values()) >= 1 << n
            tests += len(fibers)
        for h in range(1+max(rem.bit_count() for _, rem, _, _ in selected.values())):
            ns = sum(x.bit_count() <= h for x in free)
            bs = sum(comb(r, j) for j in range(min(r, h)+1))
            cost = 0
            load = Counter()
            for x, (s, rem, a, ell) in selected.items():
                if rem.bit_count() > h:
                    continue
                cost += (q+1)**ell * q**(n-ell)
                u = x ^ a
                for w in free:
                    if w & s == u:
                        z = w & ~opened[x]
                        assert w & ~rem == u | z and z.bit_count() <= ell
                        load[w] += q**(n-ell)
            assert cost <= ns * len(free) * q**n
            assert max(load.values()) <= ns * bs * q**n
    return (len(free), pairs, len(code), tests, occupied, exchanges)


if __name__ == '__main__':
    print("k n F decoder_inputs groups tests occupied_removals nonzero_L")
    for k in (3, 4, 5):
        for n in range(k, 11):
            print(k, n, *check(n, k))
