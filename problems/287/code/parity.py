"""Finite parity cuts, mixed deletions and extremal modular tests for #287."""

from functools import lru_cache
from itertools import product
from math import isqrt, lcm

from repairs import solutions
from rows import build, edges, feasible, primes


def parity_trial(M, high, lower, expected, mixed_count):
    """Only the named prime rows are constrained. Other sites are included."""
    m = (M + 2) // 3
    lo, hi = 35 * M // 100 + 1, (48 * M - 1) // 100
    selected = (high, *lower)
    assert min(selected)**2 > M
    rows = build(m, M, isqrt(M), selected)
    assert rows.keys() == set(selected)
    sites = {n for q in lower for n in rows[q].weights}
    band = {n for n in sites if lo <= n <= hi}
    fixed = {m, M} | {n for n in sites - band if n % 2}
    links = edges(rows)

    @lru_cache(None)
    def row_choices(p, required):
        return list(solutions(p, rows[p], required))

    def test(allowed, buffer=None):
        keep = fixed | (band - allowed)
        if buffer is not None:
            keep.add(buffer)
        choices = [row_choices(p, frozenset(keep & rows[p].weights.keys()))
                   for p in selected]
        valid = []
        for bits in product(*choices):
            included = set().union(*bits)
            if not all(x in included or y in included for x, y in links):
                continue
            # Verify endpoints, gaps and every selected prime using the
            # full interval, including sites outside the chosen rows.
            holes = {n for row in rows.values() for n in row.weights} - included
            assert not (holes & keep) and not any(n + 1 in holes for n in holes)
            for p in selected:
                D = lcm(*range(1, M // p + 1))
                assert sum(D // j for j in range((m + p - 1) // p, M // p + 1)
                           if j * p not in holes) % p == 0
            valid.append(holes)
        assert feasible(rows, keep) == bool(valid)
        return valid

    assert not test({n for n in band if n % 2 == 0})
    # For a buffer c in [lo,hi], c itself must stay included. The set
    # of allowed sites changes only on entering or passing a band site.
    cuts = band | {n for n in rows[high].weights if lo <= n <= hi}
    starts = sorted({lo, hi + 1} | cuts | {n + 1 for n in cuts})
    for left in (0, 1):
        intervals = []
        for c, stop in zip(starts, starts[1:]):
            allowed = {n for n in band if n != c and n % 2 == (left ^ (n > c))}
            if test(allowed, c):
                if intervals and intervals[-1][1] == c - 1:
                    intervals[-1] = (intervals[-1][0], stop - 1)
                else:
                    intervals.append((c, stop - 1))
        assert intervals == expected[left]
        print(M, "left parity", left, "successful buffers", intervals,
              "count", sum(b - a + 1 for a, b in intervals), "of", hi - lo + 1)

    mixed = test(band)
    assert len(mixed) == mixed_count
    print(M, "mixed choices", len(mixed), "first omissions by cofactor",
          {p: sorted(n // p for n in mixed[0] if n % p == 0) for p in selected})


def largest_missing(p, J):
    """Branch on each cofactor. Once coverage is full it cannot be lost."""
    assert p > J and p in set(primes(p))
    mask = (1 << p) - 1
    inv = [pow(j, -1, p) for j in range(1, J + 1)]
    best = ()

    def search(i, bits, chosen):
        nonlocal best
        if len(chosen) + J - i <= len(best):
            return
        if len(chosen) > len(best):
            best = chosen
        if i == J:
            return
        w = inv[i]
        extended = bits | (((bits << w) | (bits >> (p - w))) & mask)
        if extended != mask:
            search(i + 1, extended, chosen + (i + 1,))
        search(i + 1, bits, chosen)

    search(0, 1, ())
    sums = {0}
    for j in best:
        sums |= {(s + pow(j, -1, p)) % p for s in sums}
    assert len(sums) < p
    return len(best)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to verify the experiments")
    parity_trial(339128, 14431, (7937, 9277), ([(148433, 150802)], []), 58)
    parity_trial(16974, 1997, (599,), ([], []), 1)
    for prime, expected in [(101, [10, 11, 11]), (257, [11, 12, 13]),
                            (1009, [13, 15, 16]), (10007, [16, 18, 20])]:
        result = [largest_missing(prime, height) for height in (16, 20, 24)]
        assert result == expected
        print("largest incomplete sizes at", prime, result)
