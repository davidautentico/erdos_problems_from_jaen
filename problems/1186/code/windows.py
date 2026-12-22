"""Finite tests for windows.md. Run with Python 3.12 without -O."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import exp, fsum, lcm, log, log1p

if not __debug__:
    raise RuntimeError("Enable assertions")

# Abstract log_J(prime) values in units of 1/120. Equal masses can stand
# for distinct primes. Only exact ties in total mass compete in this model.
SCALE = 120
MASSES = (17, 22, 27, 31, 33, 37, 41, 46, 52, 58, 64, 68, 74, 83, 98)
UNIT = lcm(8, *range(1, 9))


def weight(host):
    if not host:
        return UNIT
    r = SCALE // host[0]
    if len(host) == 1:
        return UNIT // (r + 1)
    if r > 3:
        return 0
    sums = 1
    for x in host:
        if sums & (sums << x):
            return 0
        sums |= sums << x
    return UNIT // (2**r)


def stress():
    # Build all submultisets with multiplicities for labelled choices.
    # Skip a host after any irreversible violation of subset separation.
    counts = Counter()
    best = {}
    for size in range(1, 8):
        for factors in combinations_with_replacement(MASSES, size):
            states = {(): 1}
            for p in factors:
                after = states.copy()
                for old, copies in states.items():
                    new = old + (p,)
                    if weight(new):
                        after[new] = after.get(new, 0) + copies
                states = after
            total = sum(factors)
            loads, choices = Counter(), Counter()
            for host, copies in states.items():
                target = sum(host)
                if total - target <= SCALE:
                    loads[target] += copies * weight(host)
                    choices[target] += copies
            counts["multisets"] += 1
            counts["constraints"] += len(loads)
            for target, load in loads.items():
                assert load <= UNIT, (factors, target, load)
                if choices[target] > 1:
                    counts["overlaps"] += 1
                    if load > best.get(choices[target], 0):
                        best[choices[target]] = load
    print(dict(counts))
    print("Maximum load by number of hosts",
          {i: str(Fraction(v, UNIT)) for i, v in sorted(best.items())})
    assert best[8] == UNIT


def coefficient():
    # Tail after B is at most sum 1/(i(i+1)) = 1/(B+1).
    # Floating-point diagnostics only.
    b = 100000
    c = 15/8 - log(1.5)/4 - log(4/3)/8
    c += fsum(log1p(1/i)/(i+1) for i in range(2, b+1))
    print("C and C exp(-gamma), truncated and with tail allowance")
    for x in (c, c + 1/(b+1)):
        print(f"{x:.9f} {x*exp(-0.5772156649015329):.9f}")


if __name__ == "__main__":
    stress()
    coefficient()
