"""Independent finite diagnostics for the simultaneous hit model."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb

from pair import A, B, Q, X, check, law


def endpoints():
    # Build sets of possible starts explicitly as bitsets from every host.
    for n in (177, 178, 185, 354, 355, 356, 532, 1065, 2025, 22265):
        starts = Counter()
        for m in range(178, 186):
            for d in range(1, (n-1)//(m-1)+1):
                offsets = (1 << (n-(m-1)*d))-1
                for j in range(1, 45):
                    # OR translates of all host starts, one per relative start.
                    bits = 0
                    for a in range(m-4*j):
                        bits |= offsets << (a*d)
                    starts[j*d] |= bits
        for t in range(1, (n-1)//4+1):
            j = max(k for k in range(1, 45) if t % k == 0)
            d = t//j
            expected = n-4*t if n >= 178*d else max(n-177*d, 0)*(178-4*j)
            check(starts[t].bit_count() == expected)
        print(n, "surviving tests", sum(z.bit_count() for z in starts.values()))


def subchains():
    support = (6, 8, 9, 11)
    weights = law(support, F(71, 100), F(71, 100))
    active = Counter()
    for k, w in zip(support, weights):
        for chosen in combinations(range(11), k):
            for s in range(1, 4):
                for part in combinations(chosen, s):
                    active[part] += w / comb(11, k)
    check(len(active) == 231)
    check(all(value == F(71, 100)**len(part) for part, value in active.items()))
    # Compare each group's primary probability to its secondary probability
    # in a host whose step is smaller by a factor of eleven.
    for length in (16, 17):
        tests = [(a, d) for d in range(1, 5) for a in range(length-4*d)]
        for s in range(1, 4):
            for group in combinations(tests, s):
                labels = {tuple(sorted((a+d*i) % 11 for i in range(5)))
                          for a, d in group}
                primary = X/A * A*Q**(s-1) if len(labels) == 1 else F()
                if s == 1:
                    secondary = B
                elif s == 2 and group[1] == (group[0][0]+11, group[0][1]):
                    secondary = B*Q
                else:
                    secondary = F()
                check(primary == X/B * secondary)
    print("Activation and common subchain moments agree")


if __name__ == "__main__":
    endpoints()
    subchains()
