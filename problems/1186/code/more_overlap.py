"""Exact checks for the two stronger matching requirements in overlap.md."""
from fractions import Fraction
from itertools import combinations

from overlap import RHO, check, laws, moment, verify_scores

SIX = (0, 1, 2, 3, 5, 6)
SIGMA = Fraction(4210123172302733154548358086153027,
                 1322705319496516810905327338439498961)
TAU = Fraction(410380065902569059821, 104540537874049514538939)


def distribution(law, stride):
    # A bin for every 11-bit word, including its globally flipped copy.
    bins = [0] * 2048
    for weight, signs in law:
        for x in range(len(signs)):
            for step in (stride, -stride):
                word = sum(1 << i for i in range(11)
                           if signs[(x + step*i) % len(signs)] == -1)
                bins[word] += weight
                bins[2047-word] += weight
    total = sum(bins)
    return [Fraction(count, total) for count in bins]


def worst(laws_by_level):
    return min(moment(law, (0, h)) for law in laws_by_level for h in range(1, 21))


def verify_six():
    first, second = laws("six.txt")
    check(len(first) == 52 and len(second) == 48)
    for k in (2, 4, 6):
        for rest in combinations(range(1, 11), k-1):
            offsets = (0,) + rest
            if k == 6 and offsets not in (SIX, tuple(6-i for i in reversed(SIX))):
                continue
            check(moment(first, [2*i for i in offsets]) == moment(second, offsets))
    check(worst([first, second]) == -SIGMA)
    check(RHO < SIGMA and 314*SIGMA < 1 < 315*SIGMA)
    print("Selected sixth moments, optimum:", -SIGMA, flush=True)
    verify_scores("six-scores.txt", SIGMA, extra=(SIX,))


def verify_full():
    first, second = laws("full.txt")
    check(len(first) == 55 and len(second) == 54)
    check(distribution(first, 2) == distribution(second, 1))
    value = -worst([first, second])
    check(value == TAU and 254*TAU < 1 < 255*TAU)
    check(3*(TAU/(1+TAU))**2/32 < Fraction(144, 10**8))
    print("Full overlap, optimum:", -value, flush=True)
    verify_scores("full-scores.txt", TAU, extra=None, penalty=10)


if __name__ == "__main__":
    verify_full()
    verify_six()
