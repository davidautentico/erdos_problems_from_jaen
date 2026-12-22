"""Measure blocking weights for triples in natural order. Python 3.9+."""
from collections import Counter
from math import fsum, log2
from pathlib import Path
from tree import edges, bits


def distribution(n):
    rows = [[] for _ in range(n)]
    for edge in edges(n, 3):
        d = (edge.bit_length()-(edge & -edge).bit_length())//2
        for bit in bits(edge):
            rows[bit.bit_length()-1].append((d, edge ^ bit))

    masks = [0]
    for i, incident in enumerate(rows):
        masks.extend([x | (1 << i) for x in masks
                      if not any(x & e == e for d, e in incident)])
    f = len(masks)
    counts = Path(__file__).with_name('counts3.txt').read_text().splitlines()[n-1]
    assert f == sum(map(int, counts.split()[2:]))
    weight = [0.] * ((n-1)//2+1)
    singles = 0.
    by_prefix = []
    for i, incident in enumerate(rows):
        bit = 1 << i
        prefix = bit-1
        counts = Counter(x & prefix for x in masks)
        zeros = Counter(x & prefix for x in masks if not x & bit)
        cost = {a: log2(c/zeros[a]) for a, c in counts.items()}
        by_prefix.append(fsum((2*zeros[a]-c)*cost[a] for a, c in counts.items()))
        for x in masks:
            if x & bit:
                continue
            w = cost[x & prefix]
            if not w:
                continue
            witnesses = [d for d, e in incident if x & e == e]
            if witnesses:
                # A step can occur in more than one progression through i.
                # Select uniformly among progressions, retaining multiplicity.
                for d in witnesses:
                    weight[d] += w/len(witnesses)
                if len(witnesses) == 1:
                    singles += w
    total = fsum(weight)
    assert total > 0 and abs(total-fsum(by_prefix)) < 1e-9*total
    return f, total/f, singles/total, [v/total for v in weight[1:]]


if __name__ == '__main__':
    print('n F W single_fraction step_entropy log2_max_steps peak_mass')
    for n in (6, 9, 12, 13, 16, 20, 24):
        f, w, single, prob = distribution(n)
        entropy = -fsum(p*log2(p) for p in prob if p > 0)
        print(n, f, *(round(x, 6) for x in
                      (w, single, entropy, log2(len(prob)), max(prob))))
