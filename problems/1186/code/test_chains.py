"""Small independent checks. Run with Python's unittest, with NumPy installed."""
from fractions import Fraction as F
from itertools import combinations
import unittest

from dyadic import energies, minima


def brute(length, s):
    """Enumerate words directly and charge the three unordered color splits."""
    denominator = 10*(s or 1)
    best = None
    for bits in range(1 << (length-1)):  # complements have the same cost
        total = 0
        for step in (1, 2, 4):
            w = 11*max(0, s-4*step) if s else 11
            for i in range(length-3*step):
                ones = sum((bits >> (i+j*step)) & 1 for j in range(4))
                total += (4*denominator-3*w, 0, w)[min(ones, 4-ones)]
        best = min(total, best) if best is not None else total
    return F(best, denominator)


class ChainTests(unittest.TestCase):
    def test_minima(self):
        for s in (None, 7, 16, 29):
            table = minima(s, 14, energies())
            for length in (4, 7, 10, 13, 14):
                self.assertEqual(table[length], brute(length, s))

    def test_masks(self):
        # Exhaust the affine masks on 64 points and quadratic masks on 16.
        for r, m in [(1, 6), (2, 4)]:
            k, n = 3*2**r - 1, 2**m
            inputs = range(n)
            base = [sum((x >> i) % (2**(r+1)) == 2**(r+1)-1
                        for i in range(m-r)) % 2 for x in inputs]
            mons = [mask for mask in inputs if mask.bit_count() <= r]
            rows = [sum(1 << j for j, mask in enumerate(mons) if x & mask == mask)
                    for x in inputs]
            for seed in range(2**len(mons)):
                col = [base[x] ^ ((rows[x] & seed).bit_count() % 2) for x in inputs]
                for v in range(m):
                    step = 2**v
                    for a in range(n-(k-1)*step):
                        self.assertEqual(len(set(col[a:a+k*step:step])), 2)
            # Check no small set of evaluation rows sums to zero over F_2.
            for size in range(2, 2**(r+1), 2):
                for indices in combinations(inputs, size):
                    acc = 0
                    for i in indices:
                        acc ^= rows[i]
                    self.assertNotEqual(acc, 0)


if __name__ == "__main__":
    unittest.main()
