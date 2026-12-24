"""Finite diagnostics for proofs/orbits.md. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Run without -O")


def prime_orbits(h):
    """Enumerate all subsets, all affine extra visits, all threshold changes."""
    positive = zero = negative = 0
    smallest = F(2)
    example = None
    for r in range(h):
        extras = {sum(1 << ((b+i*v) % h) for i in range(r))
                  for b in range(h) for v in range(1, h)}
        # No sample may appear twice in a remainder.
        assert all(e.bit_count() == r for e in extras)
        summary = Counter()
        for bits in range(1 << h):
            hits = [(bits & e).bit_count() for e in extras]
            sign = 2*bits.bit_count() - h
            summary[sign, 2*min(hits)-r, 2*max(hits)-r,
                    1 if bits % 4 in (0, 3) else -1] += 1
        for m in (1, 2, 3):
            k = m*h+r
            if k <= h:
                continue
            for cut in range(k % 2, k//2 + 1, 2):
                count = coeff = numerator = 0
                for (s, lo, hi, pair), n in summary.items():
                    if max(abs(m*s + lo), abs(m*s + hi)) > cut:
                        count += n
                        coeff += n*pair
                        numerator += n*(s*s - h)
                assert coeff*h*(h-1) == numerator
                if count == 1 << h:
                    continue
                assert count > 0
                positive += coeff > 0
                zero += coeff == 0
                negative += coeff < 0
                ratio = F(coeff, count)
                if ratio < smallest:
                    smallest, example = ratio, (k, cut)
    print("Prime", h, "positive/zero/negative", (positive, zero, negative),
          "min c/a", smallest, "at (k,cut)", example)
    return positive, zero, negative


def plane():
    """F_3^2, k=6, threshold 3, hence each failure means monochromatic."""
    points = range(9)
    lines = [frozenset(3*x + (a*x + b) % 3 for x in range(3))
             for a, b in product(range(3), repeat=2)]
    lines.extend(frozenset(3*x+y for y in range(3)) for x in range(3))
    n = len(lines)
    assert all(sum(set(pair) <= line for line in lines) == 1
               for pair in combinations(points, 2))
    triangles = []
    for i, j, k in combinations(range(n), 3):
        a, b, c = lines[i], lines[j], lines[k]
        if a & b and b & c and a & c and not a & b & c:
            triangles.append((1 << i) | (1 << j) | (1 << k))
    assert len(triangles) == 72

    # Store every coloring witnessing each failure as a bit in a large integer.
    total = 1 << 9
    failures = []
    for line in lines:
        mask = sum(1 << i for i in line)
        failures.append(sum(1 << x for x in range(total) if x & mask in (0, mask)))
    avoid = [(1 << total) - 1]*(1 << n)
    triangle_count = [0]*(1 << n)
    for subset in range(1 << n):
        if subset:
            bit = subset & -subset
            avoid[subset] = avoid[subset ^ bit] & ~failures[bit.bit_length()-1]
        triangle_count[subset] = sum(t & subset == t for t in triangles)
        s = subset.bit_count()
        error = F(avoid[subset].bit_count(), total) - F(3, 4)**s + F(triangle_count[subset], 64)
        assert abs(error) <= F(65*comb(s, 4), 256)
    # Test every pair of disjoint line lists up to exchange of the lists.
    counts = Counter()
    control = None
    for both in range(1, 1 << n):
        a = (both-1) & both
        while a:
            b = both ^ a
            if a < b:
                mixed = triangle_count[both]-triangle_count[a]-triangle_count[b]
                delta = avoid[a].bit_count()*avoid[b].bit_count() - total*avoid[both].bit_count()
                if mixed:
                    counts['positive' if delta > 0 else 'zero' if delta == 0 else 'negative'] += 1
                    if both.bit_count() == 3:
                        assert F(delta, total**2) == F(1, 64)
                    if delta < 0 and (control is None or both.bit_count() < control[0]):
                        control = both.bit_count(), a, b, F(delta, total**2)
                else:
                    counts['no mixed triangle'] += 1
            a = (a-1) & both
    assert sum(counts.values()) == (3**n - 2*2**n + 1)//2
    assert control == (7, 52, 75, F(-3, 8192))
    assert [avoid[x].bit_count() for x in (52, 75, 127)] == [216, 156, 66]
    assert [tuple(i for i in range(7) if t >> i & 1) for t in triangles if t < 128] == [
        (0, 4, 6), (0, 5, 6), (1, 3, 6), (1, 4, 6), (2, 3, 6), (2, 5, 6)]
    print("Plane", len(avoid), "avoidance tests", dict(counts))
    print("Sign reversal control (size, masks, difference)", control)


if __name__ == "__main__":
    for prime in (3, 5, 7, 11, 13):
        prime_orbits(prime)
    plane()
