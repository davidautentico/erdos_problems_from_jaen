"""Enumerate the two reconstruction maps in disjoint-steps.md. Python 3.9+."""
from collections import Counter
from fractions import Fraction
from math import comb
from run_conflicts import bits, edges, low, subsets, union


def check(n, k):
    aps = edges(n, k)
    allsites = (1 << n)-1
    contained = [tuple(e for e in aps if e & x == e) for x in range(1 << n)]
    free = [x for x in range(1 << n) if not contained[x]]
    loads, edits, counts = Counter(), Counter(), Counter()
    K = comb(k, 2)
    for x in free:
        witness = {}
        for v in bits(allsites ^ x):
            es = contained[x | v]
            shared = x
            for e in es:
                shared &= e
            if es and shared:
                witness[v] = es
        # Find a largest admissible family.
        best = 0
        for b in subsets(sum(witness)):
            if bin(b).count('1') <= bin(best).count('1'):
                continue
            if all(low(e & b) == e & b for e in contained[x | b]):
                best = b
        selected = {}
        taken = 0
        for v in bits(best):
            for e in witness[v]:
                if not taken & e:
                    selected[v] = e
                    taken |= e
                    break
        r = taken & x
        left = best & ~taken
        counts['unselected'] += bool(left)
        for z in subsets(left):
            y = (x & ~r) | z
            assert not contained[y]
            current = y | r
            while contained[current]:
                a = contained[current][0] & z
                assert a and low(a) == a
                current ^= a
            assert current == x
            loads[r, y] += Fraction(1, k**bin(z).count('1'))
        deletions = {v: union(low(q & ~e) for q in witness[v] if q != e)
                     for v, e in selected.items()}
        retained = 0
        for mark in subsets(sum(selected)):
            covered = union(selected[v] for v in bits(mark))
            keep = sum(v for v in bits(mark) if not deletions[v] & covered)
            if bin(keep).count('1') > bin(retained).count('1'):
                retained = keep
        size = bin(retained).count('1')
        assert size*2**K >= len(selected)
        counts['multiple'] += size >= 2
        for z in subsets(retained):
            remove = union(deletions[v] for v in bits(z))
            y = (x | z) & ~remove
            assert set(contained[y]) == {selected[v] for v in bits(z)}
            candidates = union(q for p in contained[y] for q in aps
                               if bin(p & q).count('1') >= 2)
            assert not remove & ~candidates
            j = len(contained[y])
            assert bin(candidates).count('1') <= k*K*K*j
            edits[y] += 1
            counts['deletions'] += bool(remove)
    assert max(loads.values()) <= 1
    assert all(v <= (k*2**(k*K*K))**len(contained[y]) for y, v in edits.items())
    print(n, k, len(free), counts['unselected'], counts['multiple'],
          counts['deletions'], max(edits.values()))


if __name__ == '__main__':
    print('n k F inputs_with_leftover inputs_with_multiple edited_sublists max_load')
    check(12, 3)
    check(14, 3)
    check(12, 4)
