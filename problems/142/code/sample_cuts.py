"""Exact checks of the adaptive decoder and likelihood factors, Python 3.10+."""
from collections import Counter
from fractions import Fraction

from hidden_pairs import bits, subsets


def check(n, k):
    full = (1 << n) - 1
    aps = [sum(1 << (i+j*d) for j in range(k))
           for d in range(1, n) for i in range(n-(k-1)*d)]
    rows = [x for x in range(full+1) if not any(x & p == p for p in aps)]
    children = {}
    paths = {}

    def visit(ones, zeros, possible, path):
        edge = next((p for p in aps if not p & zeros), 0)
        if not edge:
            for x in possible:
                paths[x] = path
            return
        count, bit = min((sum(bool(x & i) for x in possible), i)
                         for i in bits(edge & ~ones))
        children[ones, zeros] = bit
        assert count * (2**k-1) <= len(possible) * (2**(k-1)-1)
        visit(ones, zeros | bit, [x for x in possible if not x & bit], path + (bit,))
        if count:
            visit(ones | bit, zeros, [x for x in possible if x & bit], path + (bit,))

    visit(0, 0, rows, ())
    assert len(paths) == len(rows)
    records = set()
    for x, path in paths.items():
        available = sum(i for i in path if not x & i and x | i in paths)
        for insert in subsets(available):
            if any((p & insert).bit_count() >= 2 and
                   all(x | i in paths for i in bits(p)) for p in aps):
                continue
            y = x | insert
            assert y in paths
            raw = [i for i in path if i & y]
            ranks = tuple(j for j, i in enumerate(raw) if i & insert)
            key = y, (sum(path) & x).bit_count(), ranks
            assert key not in records
            records.add(key)
            ones = zeros = removed = r = 0
            while (ones, zeros) in children:
                bit = children[ones, zeros]
                keep = False
                if y & bit:
                    keep = r not in ranks
                    if not keep:
                        removed |= bit
                    r += 1
                if keep:
                    ones |= bit
                else:
                    zeros |= bit
            assert y ^ removed == x and removed == insert

    # counts[known][x & known] is the number of completions of the named bits.
    counts = [Counter(x & known for x in rows) for known in range(full+1)]
    cases = 0
    for u in range(full+1):
        v = full ^ u
        mass = Counter()
        for x, path in paths.items():
            ratio = [Fraction(1), Fraction(1)]
            charge = [Fraction(1), Fraction(1)]
            known = 0
            for i in path + tuple(bits(full ^ sum(path))):
                side = int(bool(i & v))
                other = v if side == 0 else u
                extra = known | other
                after = known | i
                plain = Fraction(counts[after][x & after], counts[known][x & known])
                star = Fraction(counts[extra | i][x & (extra | i)], counts[extra][x & extra])
                ratio[side] *= plain / star
                if i in path and not x & i and star == 1:
                    charge[side] /= plain
                known = after
            assert ratio[0]*ratio[1] == Fraction(counts[u][x & u]*counts[v][x & v], len(rows))
            mass[x & v] += ratio[0]*charge[0]
            cases += 1
        assert all(mass[y] <= count for y, count in counts[v].items())
    return len(rows), len(records), cases


if __name__ == "__main__":
    print("k n F decoder_records sample_cut_pairs")
    for k in (3, 4, 5):
        for n in range(k, 9):
            print(k, n, *check(n, k))
