"""Verify the triple histograms and construct trace cover bounds. Python 3.10+."""
from collections import Counter, defaultdict
from pathlib import Path
from sys import stdin

from tree import bits, edges
from run_conflicts import step, subsets


def cover_bounds(full, free, peak, threshold):
    """For every support, each trace gives a set of candidate rows (a fiber)."""
    tests = [s for s in subsets(full) if peak[s] <= threshold and
             all(peak[s | i] > threshold for i in bits(full ^ s))]
    # Inclusion-maximal supports suffice: extend a trace by setting new sites to 0.
    forced = sum(1 << i for i, x in enumerate(free)
                 if peak[sum(b for b in bits(full) if not peak[x | b])] <= threshold)
    required = 0
    remaining = set()
    for s in tests:
        group = defaultdict(int)
        for i, x in enumerate(free):
            group[x & s] |= 1 << i
        for fiber in group.values():
            if fiber.bit_count() == 1:
                required |= fiber
            if not fiber & forced:
                remaining.add(fiber)
    assert required == forced
    # Lower bound from disjoint fibers, each of which needs a different row.
    taken = forced
    lower = forced.bit_count()
    for fiber in sorted(remaining, key=lambda x: (x.bit_count(), x)):
        if not taken & fiber:
            taken |= fiber
            lower += 1
    # Upper bound by choosing a row of largest incidence until every test is hit.
    uncovered = remaining.copy()
    chosen = forced
    while uncovered:
        scores = Counter(i for fiber in uncovered for i in bits(fiber))
        i = max(scores, key=lambda b: (scores[b], b))
        chosen |= i
        uncovered = {fiber for fiber in uncovered if not fiber & i}
    assert all(fiber & chosen for fiber in remaining)
    assert lower <= chosen.bit_count()
    return lower, chosen.bit_count()


def direct(n, hist):
    full = (1 << n) - 1
    triples = edges(n, 3)
    peak = [max(Counter(step(e, 3) for e in triples if e & x == e).values(),
                default=0) for x in range(full + 1)]
    free = [x for x in range(full + 1) if not peak[x]]
    counts = Counter(peak[sum(i for i in bits(full) if not peak[x | i])] for x in free)
    assert hist == [counts[i] for i in range(len(hist))]
    for t in (0, 1, 2):
        lower, upper = cover_bounds(full, free, peak, t)
        assert lower >= sum(hist[:t+1])
        print(n, t, len(free), sum(hist[:t+1]), lower, upper)


def main():
    known = {}
    for line in Path(__file__).with_name('counts3.txt').read_text().splitlines():
        k, n, *counts = map(int, line.split())
        assert k == 3
        known[n] = sum(counts)
    print("n t F forced lower upper")
    length = 0
    for line in stdin:
        length += 1
        n, total, *hist = map(int, line.split())
        assert length == n and len(hist) == max(1, n-1)
        assert min(hist) >= 0 and sum(hist) == total == known[n]
        if n <= 15:
            direct(n, hist)
    assert length == 50
    print("Totals agree through 50, all bins verified directly through 15.")


if __name__ == '__main__':
    main()
