"""Finite residue patterns and all local three-test restrictions."""
from collections import Counter
from itertools import combinations, product
from math import lcm
from pathlib import Path
import sys

from conditioned import A, candidates, check, residue

ALL = (1 << 55)-1
CODES = list(product(range(1, 6), range(11)))


def points(s, c):
    return frozenset((c+i*s) % 11 for i in range(-2, 3))


INDEX = {points(*x): i for i, x in enumerate(CODES)}


def label(a, d):
    while d % 11 == 0:
        a //= 11
        d //= 11
    return INDEX[frozenset((a+i*d) % 11 for i in range(5))]


def unsigned(x):
    return min(x % 11, -x % 11)


def kind(i, j):
    s, c = CODES[i]
    t, f = CODES[j]
    q = pow(s, -1, 11)
    return unsigned(q*t), unsigned(q*(c-f))


def bits(m):
    while m:
        v = m & -m
        yield v.bit_length()-1
        m -= v


def mask(indices):
    return sum(1 << i for i in set(indices))


def modular():
    patterns = set()
    for x in range(1024):  # residue 10 has fixed color
        red = set(bits(x))
        patterns.add(mask(i for t, i in INDEX.items() if not t & red or t <= red))
    check(len(patterns) == 618)
    return patterns


def implications():
    # Normalize one forcing progression to A. T is the forced progression.
    rules = {}
    for t in set(candidates(A)):
        if t == A or len(t & A) < 3:
            continue
        for x in t-A:
            for a in A:
                for b in candidates({x, a}):
                    if b == t or not t <= A | b:
                        continue
                    scale = lcm(*(v.denominator for v in b | t))
                    check(scale % 11 and len(b & A) > 0)
                    raw = [frozenset(residue(v) for v in p) for p in (A, b, t)]
                    check(len(set(raw)) == 3 and all(w in INDEX for w in raw))
                    for u, v in product(range(1, 11), range(11)):
                        def image(w):
                            return INDEX[frozenset((u*i+v) % 11 for i in w)]
                        i, j, k = map(image, raw)
                        key = min(i, j), max(i, j), k
                        # Shift into [1,n] with the requested affine residues.
                        mult = scale*unsigned(u*pow(scale, -1, 11))
                        n = 11+int(mult*(max(A | b)-min(A | b)))
                        rules[key] = min(rules.get(key, n), n)
    check(len(rules) == 2860)
    return rules


def closed_masks(rules):
    effects = [[0]*55 for _ in CODES]
    for i, j, k in rules:
        effects[i][j] |= 1 << k
        effects[j][i] |= 1 << k

    def close(have, new):
        while new:
            v = new & -new
            i = v.bit_length()-1
            new -= v
            for j in bits(have):
                new |= effects[i][j] & ~have
            have |= v
        return have

    # Extend a closed prefix in increasing order. Reject a branch if
    # closing it introduces any smaller label that was previously omitted.
    def generate(m, start):
        yield m
        for i in range(start, 55):
            v = 1 << i
            if m & v:
                continue
            n = close(m, v)
            if (n ^ m) & (v-1) == 0:
                yield from generate(n, i+1)

    return set(generate(0, 0))


def primary_core():
    region = set(range(11, 42))
    rows = [[] for _ in CODES]
    for d in range(1, 13):
        if d % 11:
            for a in range(1, 52-4*d):
                rows[label(a, d)].append({a+d*j for j in range(5)})
    core = {}
    for t, i in INDEX.items():
        required = {x for x in region if x % 11 in t}
        reached = {min(required)}
        old = 0
        while len(reached) != old:
            old = len(reached)
            for e in rows[i]:
                if reached & e:
                    reached.update(e)
        check(required <= reached)
        core[i] = reached
    # Disjoint active labels with different colors would have to
    # force opposite colors at the same remaining point.
    for a, b in combinations(INDEX, 2):
        if a & b:
            continue
        i, j = INDEX[a], INDEX[b]
        def forced(r):
            return {next(iter(e-r)) for h, row in enumerate(rows) if h not in (i, j)
                    for e in row if len(e-r) == 1}
        check(forced(core[i]) & forced(core[j]))


def second_transition():
    counts = {int(n): int(k) for row in Path(__file__).with_name('label-patterns.txt')
              .read_text().splitlines() for family, n, _, _, k in [row.split()]
              if family == 'all'}
    sizes = {4: 59, 5: 31, 6: 16, 7: 8, 8: 4, 9: 2, 10: 1}
    for r, k in sizes.items():
        # Set residues 0 through r to zero by complement symmetry.
        families = set()
        for x in range(1 << (10-r)):
            red = set(bits(x << (r+1)))
            families.add(mask(i for t, i in INDEX.items() if not t & red or t <= red))
        check(len(families) == k and 0 not in families)
    for n in range(52, 111):
        check(counts[n] == 1+sizes[n//11])
    w = '111100101101010001011010100010110001010101101000010'
    check(len(w) == 51)
    for d in range(1, 13):
        for a in range(1, 52-4*d):
            check((len(set(w[a-1:a+4*d:d])) == 1) == (label(a, d) == 15))


def main():
    check(len(INDEX) == 55)
    check({label(a, d) for d in range(1, 8) for a in range(1, 32-4*d)}
          == set(range(55)))
    check(len({label(a, d) for d in range(1, 8) for a in range(1, 31-4*d)}) < 55)
    primary_core()
    second_transition()
    patterns = modular()
    rules = implications()
    closed = closed_masks(rules)
    check(len(closed) == 2103 and patterns <= closed)
    # Check all induced families, even those requiring recoloring.
    for u in range(1 << 11):
        red = set(bits(u))
        check(mask(i for t, i in INDEX.items() if t <= red) in patterns)
    check(0 in patterns)
    for i, j in combinations(range(55), 2):
        k = kind(i, j)
        m = (1 << i) | (1 << j)
        check((m in patterns) == (k in {(1, 1), (2, 2), (5, 1)}))
        check((m in closed) == (k in {(1, 1), (2, 2), (5, 1), (1, 5), (2, 0), (5, 0)}))
    maximal = {m for m in closed if m != ALL and
               not any(m != w != ALL and m & w == m for w in closed)}
    expected = {mask(i for t, i in INDEX.items() if r not in t) for r in range(11)}
    for s, c in CODES:
        expected.add(mask(INDEX[points(s, c+j*s)] for j in (0, 5, 6)))
    check(maximal == expected and maximal <= patterns)
    print('Rules', len(rules), 'sufficient interval', max(rules.values()))
    for name, group in [('periodic', patterns), ('closed', closed), ('maximal', maximal)]:
        print(name, len(group), sorted(Counter(x.bit_count() for x in group).items()))
    if '--list' in sys.argv:
        for m in sorted(closed):
            print('periodic' if m in patterns else 'local', *(i+1 for i in bits(m)))


if __name__ == '__main__':
    main()
