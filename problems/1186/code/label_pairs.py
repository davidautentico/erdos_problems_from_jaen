"""Audit the words, classify all pairs, and check the averaging constants."""
import csv
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

ROOT = Path(__file__).parent
LABELS = range(1, 56)
PAIRS = list(combinations(LABELS, 2))
PARAM = {11*(s-1)+c+1: (s, c) for s in range(1, 6) for c in range(11)}
MASK = {frozenset((c+i*s) % 11 for i in range(-2, 3)): k
        for k, (s, c) in PARAM.items()}


def check(test):
    if not test:
        raise ValueError('failed verification')


def tests(n):
    for d in range(1, (n-1)//4+1):
        for a in range(1, n-4*d+1):
            points = [a+i*d for i in range(5)]
            power = 1
            while d % (11*power) == 0:
                power *= 11
            key = MASK[frozenset((x//power) % 11 for x in points)]
            yield sum(1 << (x-1) for x in points), key, d


def read_words(path):
    counts, examples = {}, {}
    pool = list(tests(199))
    with path.open() as f:
        check(next(f).split() == 'prefixes 726956067533 first 6375745 second 36940485002'.split())
        for line in f:
            a, b, n, k, word = line.split()
            i, j, n, k = map(int, (a, b, n, k))
            check(0 <= i < j <= 55 and 178 <= n <= 199 and k > 0)
            check(len(word) == n and word[0] == '0' and set(word) == {'0', '1'})
            color = int(word[::-1], 2)
            hits = [(z, d) for m, z, d in pool if m.bit_length() <= n
                    and (m & color == 0 or m & color == m)]
            check({z for z, d in hits} == {i, j}-{0})
            check((i, j, n) not in counts)
            counts[i, j, n] = k
            examples[i, j, n] = all(d % 11 for z, d in hits)
    check(len(counts) == 687 and examples[34, 38, 179])
    return counts


def shifted(i, offset):
    s, c = PARAM[i]
    return 11*(s-1)+1+(c-offset) % 11


def types(i, j):
    s, c = PARAM[i]
    t, f = PARAM[j]
    def norm(x):
        v = x*pow(s, -1, 11) % 11
        return min(v, 11-v)
    kind = norm(t), norm(f-c)
    periodic = kind in {(1, 1), (2, 2), (5, 1)}
    return periodic, periodic or kind in {(1, 5), (2, 0), (5, 0)}


def table(counts):
    def exact(i, j, n):
        return counts.get((i, j, n), 0)

    def allowed(i, j, n):
        return exact(i, j, n)+exact(0, i, n)+exact(0, j, n)

    rows = [('i', 'j', 's', 'c', 't', 'f', 'periodic', 'three_test',
             'both_count_178', 'allowed_count_178', 'last_allowed',
             'first_both_from_178', 'last_both_from_178')]
    for i, j in PAIRS:
        sizes = range(178, 200)
        present = [n for n in sizes if allowed(i, j, n)]
        both = [n for n in sizes if exact(i, j, n)]
        check(present == list(range(178, 178+len(present))))
        check(not both or both == list(range(min(both), max(both)+1)))
        for n in range(179, 200):
            check(allowed(i, j, n) <= 2*allowed(i, j, n-1))
            check(exact(0, i, n) <= 2*exact(0, i, n-1))
            check(exact(0, j, n) <= 2*exact(0, j, n-1))
        rows.append((i, j, *PARAM[i], *PARAM[j], *map(int, types(i, j)),
                     exact(i, j, 178), allowed(i, j, 178), max(present, default=177),
                     min(both, default=''), max(both, default='')))
    if '--csv' in sys.argv:
        csv.writer(sys.stdout, lineterminator='\n').writerows(rows)
        return
    with (ROOT/'label-pair-ranges.csv').open() as f:
        check(list(csv.reader(f)) == [list(map(str, r)) for r in rows])
    print('n singles exact allowed exact_closed allowed_closed words')
    for n in range(178, 200):
        singles = {i for i in LABELS if exact(0, i, n)}
        both = [p for p in PAIRS if exact(*p, n)]
        possible = [p for p in PAIRS if allowed(*p, n)]
        def closed(group):
            return sum(types(*p)[1] for p in group)
        print(n, len(singles), len(both), len(possible), closed(both), closed(possible),
              sum(v for (_, _, k), v in counts.items() if k == n))
        if n == 178:
            check(singles == {38, 42, 44, 46, 47})
            check([j for j in LABELS if j != 28 and allowed(*sorted((28, j)), n)]
                  == [38, 42, 44, 46, 47])
            check([p for p in both if 28 in p] == [(28, 42), (28, 44)])
        if 180 <= n <= 187:
            check(singles == {42} and all(42 in p for p in possible))
        if n == 188:
            check(possible == [(29, 42), (37, 42), (42, 43)])
        if n >= 189:
            check(possible == [(42, 43)])
    for n in (179, 180):
        candidates = [p for p in PAIRS if all(
            allowed(*sorted(shifted(i, h) for i in p), n-h) for h in range(n-177))]
        print('No secondary hits, suffix candidates', n, candidates)
        check(len(candidates) == (14 if n == 179 else 0))
    orientations(allowed)


def orientations(allowed):
    # For each of the 1,760 parameter tuples count good (d,b) modulo 121.
    seen, amounts = set(), []
    for h in (3, 4, 5):
        for u in range(1, 6):
            def slope(x):
                return min(x % 11, -x % 11)
            inv = pow(u, -1, 11)
            for f in range(11):
                good = [(d, b) for d in range(u, 121, 11) for b in range(121)
                        if all((b+(i+22*h)*d)//11 % 11 != f
                               for i in range(1, 179-44*h))]
                for c in range(11):
                    if h == 5 and c == f:
                        continue
                    target = (11*(slope(5*u)-1)+1+c, 11*(slope(h*u)-1)+1+f)
                    seen.add(tuple(sorted(target)))
                    amounts.append(sum(not allowed(*sorted((
                        45+(c-b)*inv % 11, 11*(h-1)+1+(f-b)*inv % 11)), 178)
                                       for d, b in good))
    check(seen == set(PAIRS) and len(amounts) == 1760 and min(amounts) == 30)
    print('Good residues per tuple, minimum', min(amounts))
    k = 1000
    mass = sum(Fraction(1, 177+242*i)-Fraction(1, 298+242*i) for i in range(k))
    mass += Fraction(1, 2*(177+242*k))
    coefficient = mass * sum(Fraction(1, 121**r) for r in range(4))/121**2
    check(coefficient > Fraction(251609, 10**12))
    print('Off-pair coefficient', float(coefficient))


if __name__ == '__main__':
    check(len(MASK) == 55)
    source = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else None
    table(read_words(Path(source) if source else ROOT/'label-pairs.txt'))
