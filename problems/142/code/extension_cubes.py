"""Finite checks for unique extensions and disjoint available progressions.

Run with Python 3.10+ without -O. No asymptotic constants are estimated.
"""
from collections import Counter, defaultdict
from functools import reduce
from operator import or_

from tree import bits, edges, leaves
from run_conflicts import step, subsets


def union(masks):
    return reduce(or_, masks, 0)


def matching(masks):
    used = 0
    for edge in sorted(set(masks)):
        if not edge & used:
            used |= edge
            yield edge


def grow(x, sites, free):
    for bit in bits(sites):
        if x | bit in free:
            x |= bit
    return x


def collapse(a, z, family, full, aps, free, opened, k):
    """Check all ranks and witnesses even on fibers too small to be selected."""
    c = ones = 0
    original = len(family)
    for rank in range(k - 1, 0, -1):
        possible = (a & ~c) | ones | z
        constraints = [e & ~c & ~z for e in aps if e & possible == e]
        if not constraints:
            break
        assert all(1 <= e.bit_count() <= rank for e in constraints)
        pack = list(matching(constraints))
        h = len(pack)
        assert len(family) * (1 << (rank*h)) <= (
            (1 << (a ^ c).bit_count()) * ((1 << rank) - 1)**h)
        v = union(pack)
        pattern = Counter(y & v for y in family).most_common(1)[0][0]
        c |= v
        ones |= pattern
        family = [y for y in family if y & v == pattern]
        assert len(family) << c.bit_count() >= original
    base = ones | (a & ~c) | z
    assert base in free
    b = grow(base, full ^ base, free)
    assert b & ~(a | z) == 0
    req = 0
    for bit in bits(c & ~b):
        witness = next(e for e in aps if e & (b | bit) == e)
        req |= witness ^ bit
    assert req.bit_count() <= (k - 1)*c.bit_count()
    images = Counter(y | z | req for y in family)
    assert max(images.values()) <= 1 << req.bit_count()
    assert all(opened[x] == b for x in images)
    return len(family) - len(images)


def local_check(n, k, aps, free, opened):
    trials = successes = 0
    for pins, sites, residual in leaves(n, k, 2, aps):
        pack = list(matching(e for e in aps if e & sites == e))
        uncovered = sites ^ union(pack)
        assert uncovered in free
        used = 0
        for e in pack:
            minimal = min((f for f in residual if f & e == f), key=int.bit_count)
            assert minimal.bit_count() >= 2
            u = union(f for f in residual if f & e)
            if u & used:
                continue
            used |= u
            fibers = Counter()
            empty = set()
            for y in subsets(sites):
                x = y | pins
                if x not in free:
                    continue
                outside = x & ~u
                fibers[outside] += 1
                trials += 1
                if not x & u:
                    empty.add(outside)
                    assert e & opened[x] == e
                    successes += 1
            assert fibers.keys() == empty
            assert max(fibers.values()) <= 1 << u.bit_count()
    return trials, successes



def check_traces(k, full, aps, free, opened, phi):
    """Check every fiber, without solving an optimization problem for C_t."""
    maxima = [w for w in free if opened[w] == w]
    for x in free:
        assert (phi[x] == 0) == (sum(w & x == x for w in maxima) == 1)
    count = 0
    for support in subsets(full):
        t = max(Counter(step(e, k) for e in aps if e & support == e).values(),
                default=0)
        fibers = defaultdict(list)
        for w in free:
            fibers[w & support].append(w)
        count += len(fibers)
        for y, fiber in fibers.items():
            w = grow(y, full ^ support, free)
            assert w in fiber
            assert phi[w] <= t + k*(len(fiber).bit_length()-1)
            assert (len(fiber) == 1) == (opened[y] & ~support == 0)
            if opened[y] == support:
                assert fiber == [y] and phi[y] == t
    return count


def check(n, k):
    full = (1 << n) - 1
    aps = edges(n, k)
    free = {x for x in subsets(full) if all(x & e != e for e in aps)}
    opened = {x: union(i for i in bits(full) if x | i in free) for x in free}
    phi = {x: max(Counter(step(e, k) for e in aps if e & o == e).values(),
                  default=0) for x, o in opened.items()}
    unique = sum(not count for count in phi.values())
    assert unique == sum(o in free for o in opened.values())
    r = max(map(int.bit_count, free))
    for s in range(1, r + 2):
        above = (1 << s) - 1
        assert above*sum(t < k*s for t in phi.values()) >= (
            (1 << r)*above - (len(free) - (1 << r)))
    fibers = collisions = 0
    for a in free:
        if a.bit_count() != r:
            continue
        grouped = defaultdict(list)
        for y in subsets(a):
            x = grow(y, full ^ a, free)
            z = x & ~a
            assert x & a == y and opened[x] & ~(a | z) == 0
            assert phi[x] <= k*z.bit_count()
            grouped[z].append(y)
        assert sum(len(g) << z.bit_count() for z, g in grouped.items()) <= len(free)
        fibers += len(grouped)
        for z, g in grouped.items():
            collisions += collapse(a, z, g, full, aps, free, opened, k)
    traces = check_traces(k, full, aps, free, opened, phi) if n <= 10 else 0
    return (len(free), r, unique, fibers, collisions, traces,
            *local_check(n, k, aps, free, opened))


if __name__ == '__main__':
    print("k n F r unique fibers collisions tests_n_le_10 trials empty")
    for k in (3, 4, 5):
        for n in range(k, 16):
            print(k, n, *check(n, k))
