"""Small exact checks for the all-scale decision tree. Python 3.9+.

A bit encodes membership in the available coordinates. Residual constraints
are a tuple, as distinct labels may give the same mask after inclusion.
"""
from argparse import ArgumentParser
from math import log2, prod
from pathlib import Path


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def edges(n, k):
    return tuple(sum(1 << (i+j*d) for j in range(k))
                 for d in range(1, (n-1)//(k-1)+1)
                 for i in range(n-(k-1)*d))


def leaves(n, k, limit, aps):
    """Yield the pins, free points and remaining constraints of each cell."""
    power = prod(range(1, k))  # multiples of all j-1
    bound = limit**power

    def visit(ones, free, residual):
        if 0 in residual:
            return
        forced = 0
        for edge in residual:
            if edge & (edge-1) == 0:
                forced |= edge
        if forced:
            free &= ~forced
            residual = tuple(e for e in residual if not e & forced)
        degrees = {}
        for edge in residual:
            j = bin(edge).count('1')
            for bit in bits(edge):
                key = (bit, j)
                degrees[key] = degrees.get(key, 0)+1
        score, bit, _ = max(((d**(power//(j-1)), x, j)
                             for (x, j), d in degrees.items()), default=(0, 0, 0))
        if score <= bound:
            yield ones, free, residual
            return
        yield from visit(ones, free ^ bit, tuple(e for e in residual if not e & bit))
        yield from visit(ones | bit, free ^ bit, tuple(e & ~bit for e in residual))

    yield from visit(0, (1 << n)-1, aps)


def avoidance(mask, constraints):
    """Evaluate the inclusion-exclusion sum by merging identical unions."""
    coefficients = {0: 1}
    for edge in set(constraints):
        new = coefficients.copy()
        for union, weight in coefficients.items():
            key = union | edge
            new[key] = new.get(key, 0) - weight
            if new[key] == 0:
                del new[key]
        coefficients = new
    return sum(w << bin(mask & ~s).count('1') for s, w in coefficients.items())


def measure(n, k, limit):
    aps = edges(n,k)
    total = q = count = largest = 0
    covered = set()
    for pins, free, residual in leaves(n, k, limit, aps):
        count += 1
        largest = max(largest, bin(free).count('1'))
        allowed = avoidance(free, residual)
        total += allowed
        undisturbed = [e for e in aps if e & free == e]
        q = max(q, avoidance(free, undisturbed))
        if n <= 14:
            part = 0
            x = free
            while True:
                a = pins | x
                assert a not in covered
                covered.add(a)
                valid = all(a & e != e for e in aps)
                assert valid == all(x & e != e for e in residual)
                part += valid
                if not x:
                    break
                x = (x-1) & free
            assert part == allowed
    assert q <= total <= count*q
    if n <= 14:
        assert total == sum(all(x & e != e for e in aps) for x in range(1 << n))
    return count, largest, total, q


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('k', type=int)
    parser.add_argument('n', type=int)
    parser.add_argument('limit', type=int)
    args = parser.parse_args()
    if args.k < 3 or args.n < args.k or args.limit < 2:
        parser.error('Require n >= k >= 3 and limit >= 2')
    known = {}
    for line in Path(__file__).with_name('counts3.txt').read_text().splitlines():
        k, n, *counts = map(int, line.split())
        known[k,n] = sum(counts)
    print('k n L cells max_free F Q log2(F/Q)')
    for n in range(args.k, args.n+1):
        cells, size, f, q = measure(n, args.k, args.limit)
        assert f == known.get((args.k,n), f)
        print(args.k, n, args.limit, cells, size, f, q, round(log2(f/q), 6))
