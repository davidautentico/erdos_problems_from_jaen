"""Small exact checks for available-degrees.md. Python 3.9+, no packages."""
from collections import Counter
from itertools import permutations, product
from math import factorial
from tree import bits, edges
from run_conflicts import low, step, subsets, union


def verify(n, k, depth):
    sites = (1 << n)-1
    aps = edges(n, k)
    contained = [tuple(e for e in aps if e & x == e) for x in range(1 << n)]
    free = [x for x, es in enumerate(contained) if not es]
    avail = {x: sum(a for a in bits(sites) if not contained[x | a]) for x in free}
    exact = Counter()
    for es in contained:
        if es and sum(es) == union(es) and len({step(e, k) for e in es}) == 1:
            exact[step(es[0], k), len(es)] += 1
    reconstructed = Counter()
    lists = lifted = strict = 0
    for x in free:
        base = avail[x]
        for a in bits(base):
            through = [e for e in contained[base] if e & a]
            for h in range(1, min(len(through), depth)+1):
                for qs in permutations(through, h):
                    blocks = union(qs) ^ a
                    if sum(e ^ a for e in qs) != blocks:
                        continue
                    for z in [0, *bits(x & ~(blocks | a))]:
                        u = blocks | z
                        if contained[u]:
                            continue
                        before = (x & ~a) | u
                        new = blocks & ~x
                        assert all(bin(e & new).count('1') >= 2 for e in contained[before])
                        y = before & ~(union(contained[before]) & ~u)
                        assert not contained[y] and z & y == z
                        # Encode each pivot and index among progressions through the pair.
                        current, order = y, []
                        while contained[current | a]:
                            violation = contained[current | a][0]
                            b = low(violation & new)
                            assert b
                            options = [e for e in aps if e & a and e & b]
                            q, = [e for e in qs if e & b]
                            order.append((b, options.index(q)))
                            current &= ~q
                        current, decoded = y, []
                        for b, index in order:
                            assert contained[current | a][0] & b
                            q = [e for e in aps if e & a and e & b][index]
                            decoded.append(q)
                            current &= ~q
                        assert sorted(decoded) == sorted(qs)
                        restored_bits = a | blocks | union(
                            e for e in aps if bin(e & blocks).count('1') >= 2)
                        assert (y & ~restored_bits) | (x & restored_bits) == x
                        lists += 1

        for d in range(1, (n-1)//(k-1)+1):
            runs = {e & -e: e for e in aps if step(e, k) == d
                    and contained[x | low(e)] == (e,)}
            v = sum(runs)
            od = base | v
            neighbors = {a: a | (v & union(e for e in contained[od] if e & a))
                         for a in bits(v)}
            biggest = max((bin(b).count('1') for b in neighbors.values()), default=0)
            count = Counter()
            for chosen in subsets(v):
                if not chosen:
                    continue
                independent = all(neighbors[a] & chosen == a for a in bits(chosen))
                valid = set(contained[x | chosen]) == {runs[a] for a in bits(chosen)}
                assert valid or not independent
                if valid:
                    j = bin(chosen).count('1')
                    count[j] += 1
                    reconstructed[d, j] += 1
                    strict += not independent
            size = len(runs)
            for j in range(1, size+1):
                assert max(0, size-j*biggest)**j <= factorial(j)*count[j] <= size**j
            for a in bits(v):
                z = a << d
                assert z & x
                for pair in product([e for e in contained[od] if e & a], repeat=2):
                    holes = union(pair) & v
                    deleted = union(low(runs[b] & ~(b | z)) for b in bits(holes))
                    y = x & ~deleted
                    assert z & y and union(pair) & ~avail[y] == 0
                    assert y | deleted == x
                    lifted += 1
    assert exact == reconstructed
    print(n, k, len(free), lists, lifted, sum(exact.values()), strict)


if __name__ == '__main__':
    print('n k F lists lifted_pairs disjoint_nonempty valid_but_adjacent')
    for args in [(10, 3, 3), (12, 3, 4), (11, 4, 3), (12, 4, 3), (12, 5, 2)]:
        verify(*args)
