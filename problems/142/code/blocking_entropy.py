"""Finite tests of blocking-entropy.md. Python 3.9+. No external packages."""
from collections import Counter
from math import log2, prod
from pathlib import Path

from tree import bits, edges
from grid_threshold import labels


def systems(n, k):
    """Enumerate free masks and all insertion witnesses of each blocked site."""
    incident = [[] for _ in range(n)]
    for e in edges(n, k):
        for bit in bits(e):
            incident[bit.bit_length()-1].append(e ^ bit)
    free = [0]
    for i, rows in enumerate(incident):
        free += [x | 1 << i for x in free if not any(x & row == row for row in rows)]
    failures = []
    for x in free:
        for i, rows in enumerate(incident):
            if x >> i & 1:
                continue
            witnesses = tuple(row for row in rows if x & row == row)
            if witnesses:
                failures.append((x, i, witnesses))
    return free, failures


def partitions(n):
    # All unordered binary splits through 9, then two orientations of strips.
    full = (1 << n)-1
    if n <= 9:
        for v in range(1, 1 << (n-1)):
            yield (v, full ^ v)
    for m in range(1, n+1):
        for q in range(1, n//m+1):
            for reverse in (False, True):
                parts = [0]*((n+m-1)//m)
                for i, j in enumerate(labels(n, m, q, reverse)):
                    parts[j] |= 1 << i
                yield tuple(sorted(parts))


def reveal(n, order, free, failures):
    """Attach the exact prefix probability ratio c/c0 to every failure."""
    prefix = 0
    before = {}
    weights = []
    counts = Counter()
    for i in order:
        bit = 1 << i
        before[i] = prefix
        prefixes = Counter(x & prefix for x in free)
        zeros = Counter(x & prefix for x in free if not x & bit)
        for mask, c in prefixes.items():
            c0 = zeros[mask]
            assert c0*2 >= c
            counts[c, c0] += 2*c0-c
        prefix |= bit
        weights.append({})  # keyed by the previous bits
        for mask, c in prefixes.items():
            weights[-1][mask] = (c, zeros[mask])
    lookup = dict(zip(order, weights))
    rows = [(i, w, lookup[i][x & before[i]]) for x, i, w in failures]
    assert Counter(pair for _, _, pair in rows) == +counts
    return rows


def cut_bound(free, parts):
    """Return 2^(F times the total correlation) as numerator and denominator."""
    f = len(free)
    den = prod(c**c for part in parts for c in Counter(x & part for x in free).values())
    num = f**(f*(len(parts)-1))
    assert den <= num
    return num, den


def check(n, k):
    free, failures = systems(n, k)
    f = len(free)
    if k == 3:
        line = Path(__file__).with_name('counts3.txt').read_text().splitlines()[n-1]
        assert list(map(int, line.split())) == [3, n] + [
            sum(bin(x).count('1') == j for x in free)
            for j in range(1+max(bin(x).count('1') for x in free))]
    orders = [list(range(n)), list(range(0, n, 2)) + list(range(1, n, 2))]
    rows = [reveal(n, order, free, failures) for order in orders]
    # The mean bit deficit B in (1). Verify W <= B also without logarithms.
    mass = sum(bin(x).count('1') for x in free)
    ws = []
    for row in rows:
        mult = Counter(pair for _, _, pair in row)
        assert prod(a**c for (a, b), c in mult.items()) * 2**(2*mass) <= (
            f**f * prod(b**c for (a, b), c in mult.items()))
        ws.append(sum(c*log2(a/b) for (a, b), c in mult.items())/f)
    checks = 0
    for parts in set(partitions(n)):
        group = {bit.bit_length()-1: part for part in parts for bit in bits(part)}
        assert len(group) == n and sum(parts) == (1 << n)-1
        num, den = cut_bound(free, parts)
        # For two parts the coloring is unnecessary: use the stronger factor 1.
        factor = 1 if len(parts) == 2 else 2**(k-1)
        for row in rows:
            hist = Counter(pair for i, witnesses, pair in row
                           if any(w & group[i] == 0 for w in witnesses))
            assert (prod(a**c for (a, b), c in hist.items()) * den**factor <=
                    prod(b**c for (a, b), c in hist.items()) * num**factor)
            checks += 1
    return checks, (k, n, f, round(log2(f)-2*mass/f, 6), *(round(w, 6) for w in ws))


if __name__ == '__main__':
    tests = 0
    print('k n F B W_natural W_parity')
    for k in (3, 4):
        for n in range(k, 14):
            count, output = check(n, k)
            tests += count
            print(*output)
    print('Exact partition/order checks', tests)
