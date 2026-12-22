"""Exact checks for lower-overlap.md. Run from any directory with Python 3.9+."""
from collections import Counter
from functools import lru_cache
from math import comb, lcm
from pathlib import Path

from tree import bits, edges, leaves
from leaf_pairs import compatible_counts, size


@lru_cache(None)
def binomial_count(t, j):
    """Number of pairs on t sites sharing at least j."""
    return sum(comb(t, i) * 3**(t-i) for i in range(max(j, 0), t+1))


def reveal(free, residual, ones=0, steps=0):
    """Partition successful inputs by the path of a first-absence search."""
    if not residual:
        yield size(free), ones, steps
        return
    edge = min(residual, key=lambda e: (size(e), e))
    present = 0
    for bit in bits(edge):
        remaining = {e & ~present for e in residual if not e & bit}
        if 0 not in remaining:
            yield from reveal(free & ~(bit | present), remaining,
                              ones + size(present), steps + 1)
        present |= bit


def leaf_bound(pins, free, residual, d):
    p, s = size(pins), size(free)
    f, _, r = compatible_counts(free, set(residual))
    # Section 3, with residual constraints of size at most three.
    assert f * 8**(s-r) <= (1 << s) * 7**(s-r)
    paths = Counter(reveal(free, set(residual)))
    by_steps = Counter()
    diagonal = 0
    for (t, ones, steps), multiplicity in paths.items():
        assert steps <= s-t <= 3*steps
        by_steps[steps] += multiplicity << t
        diagonal += multiplicity * binomial_count(t, d-p-ones)
    assert sum(by_steps.values()) == f
    explicit = refined = short = 0
    for h in range(s+1):
        short += by_steps[h]
        scale = 8**(h+1)
        bad = (1 << s) * 7**(h+1)
        assert (f-short)*scale <= bad
        t = max(0, s-6*h)
        count = binomial_count(t, d-p)
        # Equation (6), rounded up to integral numbers of ordered pairs.
        num = max(0, f*scale-bad)**2 * count
        den = scale**2 * 4**t
        explicit = max(explicit, (num+den-1)//den)
        # Use the exact number of short inputs, or count pairs sharing a path.
        refined = max(refined, short**2 * count // 4**t, diagonal)
    assert explicit <= refined <= f*f
    return f, explicit, refined


def intervals():
    rows = Path(__file__).with_name('counts3.txt').read_text().splitlines()
    print('n L threshold finite_bound path_bound actual_pairs')
    for n, line in enumerate(Path(__file__).with_name('overlap.txt').read_text().splitlines(), 1):
        m, r, *hist = map(int, line.split())
        k, a, *counts = map(int, rows[n-1].split())
        f = sum(counts)
        assert (m, k, a, len(counts)) == (n, 3, n, r+1)
        assert len(hist) == (r+1)*(r+2)//2 and sum(hist) == f*f
        d = ((f-1).bit_length()+3)//4
        actual = sum(hist[sum(r+1-i for i in range(d)):])
        for limit in (2, 3):
            totals = [leaf_bound(*leaf, d) for leaf in leaves(n, 3, limit, edges(n, 3))]
            total, finite, refined = map(sum, zip(*totals))
            assert total == f and finite <= refined <= actual
            print(n, limit, d, finite, refined, actual)
    assert n == 28


def prescribed_steps():
    # An explicit triple-free seed with six ternary digits, all 0 or 1.
    seed = [1]
    for i in range(6):
        seed += [x + 3**i for x in seed]
    checked = 0
    for k in range(3, 7):
        for qmax in range(1, 10):
            d = lcm(*range(1, qmax+1))
            n = max(2*k*d, 2*max(seed))
            cells = {}
            for x in seed:
                key = (x//d % (2*k-1), x % d < (d+1)//2)
                cells.setdefault(key, []).append(x)
            base = max(cells.values(), key=len)
            blocks = {tuple(x+i*d for i in range(k)) for x in base}
            sites = set().union(*blocks)
            assert len(sites) == k*len(base) and max(sites) <= n
            found = {tuple(x+i*(y-x) for i in range(k)) for x in sites for y in sites
                     if x < y and all(x+i*(y-x) in sites for i in range(2, k))}
            assert found == blocks
            for q in range(1, qmax+1):
                # Full residue grids and their two fragments after a cut.
                for cut in (n, n//3):
                    parts = Counter((x % q, x <= cut) for x in sites)
                    whole = Counter((block[0] % q, block[0] <= cut) for block in blocks
                                    if (block[0] <= cut) == (block[-1] <= cut))
                    for key, count in parts.items():
                        h = count-k*whole[key]
                        assert 0 <= h <= 2*k*d
                        if cut == n:
                            assert h == 0
                    checked += 1
    print('Grid partitions checked', checked)


if __name__ == '__main__':
    intervals()
    prescribed_steps()
