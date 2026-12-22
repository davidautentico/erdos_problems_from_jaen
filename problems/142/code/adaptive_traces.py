"""Verify the adaptive decision rule, coin decoder and cut by integer counts.

Python 3.10+ without -O. A test of finite instances, not of asymptotic rates.
"""
from collections import Counter
from math import prod

from blocking_entropy import cut_bound, partitions, systems
from run_conflicts import step
from tree import bits, edges


def check(n, k, allowance):
    full = (1 << n) - 1
    aps = edges(n, k)
    free, failures = systems(n, k)
    witnesses = {(x, 1 << i): w for x, i, w in failures}
    events = []
    tests = []
    positives = zeros = nodes = 0

    def visit(support, pins, rows):
        nonlocal positives, zeros, nodes
        active = [p for p in aps if p & support == p]
        counts = Counter(step(p, k) for p in active)
        if max(counts.values(), default=0) <= allowance:
            asked = pins | (full ^ support)
            for x in rows:
                assert x & support == x and x & pins == pins
                j = sum((x, i) not in witnesses for i in bits(asked))
                tests.append((support, x, asked, j))
            return
        nodes += 1
        edge = next(p for p in active if counts[step(p, k)] > allowance)
        options = edge & ~pins
        j = options.bit_count()
        assert j
        ones, bit = min((sum(bool(x & i) for x in rows), i) for i in bits(options))
        z = len(rows) - ones
        assert ones*((1 << j)-1) <= len(rows)*((1 << (j-1))-1)
        blocked = 0
        for x in rows:
            if (x, bit) in witnesses:
                events.append((bit, witnesses[x, bit], len(rows), z))
                blocked += 1
        assert z-blocked == ones
        positives += ones
        zeros += z-blocked
        visit(support ^ bit, pins, [x for x in rows if not x & bit])
        if ones:
            visit(support, pins | bit, [x for x in rows if x & bit])

    visit(full, 0, free)
    assert len(tests) == len(free) and positives == zeros
    assert sum(j for _, _, _, j in tests) == 2*positives
    packed = Counter()
    seen = Counter()
    loads = Counter()
    coin = Counter()
    scale = 1 << n
    for s, x, asked, j in tests:
        match = sum(i for i in bits(asked) if (x, i) not in witnesses)
        patterns = [m for m in range(1 << n) if m & match == x & match]
        assert len(patterns) == scale >> j
        packed.update(patterns)
        for w in free:
            if w & s == x:
                for m in patterns:
                    key = (w, m)
                    assert key not in seen
                    seen[key] = 1
                cost = (asked & w).bit_count()
                assert cost <= j and (w & ~asked) | (x & asked) == x
                loads[w] += scale >> j
                coin[w] += scale >> cost
    mass = sum(scale >> j for _, _, _, j in tests)
    assert sum(packed.values()) == mass <= scale*max(packed.values())
    assert max(loads.values()) <= scale and max(coin.values()) <= scale

    # Use the strongest separated witness for each partition. For each cut,
    # raise (4) to clear the factor F*2^(k-1) in its denominator.
    cuts = set(partitions(n))
    for parts in cuts:
        own = {i: part for part in parts for i in bits(part)}
        factors = Counter((c, z) for bit, ws, c, z in events
                          if any(not own[bit] & w for w in ws))
        num, den = cut_bound(free, parts)
        left = prod(c**a for (c, z), a in factors.items())
        right = prod(z**a for (c, z), a in factors.items())
        assert left * den**(1 << (k-1)) <= right * num**(1 << (k-1))
    return len(free), nodes, positives, mass, scale, len(cuts), max(packed.values())


if __name__ == '__main__':
    print("k n t F nodes positive_answers mass_numerator denominator cuts best_packing_for_tree")
    for k in (3, 4):
        for n in range(k, 11):
            for t in (0, 1, 2):
                print(k, n, t, *check(n, k, t))
