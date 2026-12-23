"""Audit all 199-term extremizers and group their extensions through length 208."""
from collections import Counter
import gzip
from pathlib import Path


def code(a, d):
    while d % 11 == 0:
        a //= 11
        d //= 11
    return 11*(min(d % 11, -d % 11)-1)+1+(a+2*d) % 11


def check(ok):
    if not ok:
        raise ValueError('bad extremizer')


def main():
    with gzip.open(Path(__file__).with_name('label-extremizers.txt.gz'), 'rt') as f:
        words = f.read().splitlines()
    check(len(words) == 15416 and words == sorted(set(words)))
    table = Counter()
    live = []
    for w in words:
        check(len(w) == 199 and w[0] == '0' and set(w) == {'0', '1'})
        red = int(w[::-1], 2)
        blue = ((1 << 199)-1)^red
        found = set()
        for d in range(1, 50):
            for x in (red, blue):
                y = x & (x >> d)
                m = y & (y >> (2*d)) & (x >> (4*d))
                while m:
                    found.add(code((m & -m).bit_length(), d))
                    m &= m-1
        check(found == {42, 43})
        for c in '01':
            extra = {code(200-4*d, d) for d in range(1, 50)
                     if w[199-4*d::d] == c*4}-{42, 43}
            check(extra)
            table[tuple(sorted(extra))] += 1
            if len(extra) == 1:
                live.append((w+c, next(iter(extra))))
    print('Additional labels at 200')
    for labels, count in sorted(table.items()):
        print(labels, count)
    check(Counter(p for _, p in live) == {30: 645, 44: 15416})
    for n in range(201, 209):
        more = []
        for w, p in live:
            for c in '01':
                if all(code(n-4*d, d) in (42, 43, p) or w[n-1-4*d::d] != c*4
                       for d in range(1, (n-1)//4+1)):
                    more.append((w+c, p))
        print(n, sorted(Counter(p for _, p in more).items()))
        check(all(p == 44 for _, p in more))
        if n == 207:
            check(len(more) == 1042)
            print('Example', more[0][0])
        live = more
    check(not live)


if __name__ == '__main__':
    main()
