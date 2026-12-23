"""Finite certificates for proofs/conditioned.md. Standard library only."""
from fractions import Fraction as F
from functools import reduce
from itertools import combinations, product
from math import comb, lcm
from operator import or_


def check(ok):
    if not ok:
        raise ValueError("invalid conditioned-window certificate")


A = frozenset(range(5))


def candidates(points):
    """All rational five-term progressions through at least two of these points."""
    for x, y in combinations(sorted(points), 2):
        for i, j in combinations(range(5), 2):
            yield frozenset(x + (k-i)*F(y-x, j-i) for k in range(5))


def residue(x):
    return x.numerator * pow(x.denominator, -1, 11) % 11


def geometry():
    for g in [None, *range(11)]:
        # The designated blue is hypothetical if it is not an interval point.
        blue = {5: 5, 6: 6, 7: F(3, 2), 8: F(5, 2), 9: -2, 10: -1}.get(g)
        check(blue is None or residue(blue) == g)
        fs = lambda t: frozenset(x for x in t if residue(x) != g)
        possible = set()
        for t in candidates(A):
            if t == A or blue in t:
                continue
            free = fs(t)-A
            check(len(free) >= 1)
            if len(free) == 1:
                possible.update(free)
        check(len(possible) <= 3)
        for size in range(len(possible)+1):
            for subset in combinations(possible, size):
                forced = set(subset)
                red_pairs = set()
                for t in candidates(A):
                    if not t & forced and len(fs(t)-A) == 2:
                        red_pairs.update(fs(t)-A)
                for t in candidates(forced):
                    if t & A:
                        continue
                    free = fs(t)-forced
                    check(len(free) >= 2)
                    if len(free) == 2:
                        check(free-red_pairs)
        print("Residue", g, "possible forced blues", sorted(map(str, possible)))


def systems(sizes, edges=(), count=0):
    """Generate ordered families up to renaming by first appearance."""
    if not sizes:
        yield edges
        return
    k = sizes[0]
    for r in range(min(k, count)+1):
        fresh = ((1 << (k-r))-1) << count
        for old in combinations(range(count), r):
            edge = fresh + sum(1 << i for i in old)
            yield from systems(sizes[1:], edges+(edge,), count+k-r)


def bits(mask):
    return [1 << i for i in range(mask.bit_length()) if mask & (1 << i)]


def can_block(edges, pairs, h, a, c, flip):
    """Can the other family cover all minimal transversals by containment?"""
    choices = {reduce(or_, selection, 0) for selection in product(*map(bits, edges))}
    minimal = sorted((t for t in choices if not any(t != u and u & t == u
                                                   for u in choices)),
                     key=int.bit_count)
    pair_union = reduce(or_, edges[:pairs], 0)

    def visit(todo, h, a, c, used):
        if not todo:
            return True
        for size, left in ((2, h), (3, a), (5, c)):
            if not left:
                continue
            for part in combinations(bits(todo[0]), size):
                v = sum(part)
                new = used
                if size == 2:
                    new |= v
                    if flip:
                        if any(e & new == e for e in edges[:pairs]):
                            continue
                    elif v & pair_union == v:
                        continue
                rest = [t for t in todo if t & v != v]
                if visit(rest, h-(size == 2), a-(size == 3), c-(size == 5), new):
                    return True
        return False

    return visit(minimal, h, a, c, 0)


def product_test(z, k, h, a, c, min_blue):
    for i in range(4, 17):
        p = F(i, 20)
        red = (1-p**2)**z * (1-p**3)**k * (1-p**5)**c
        blue = (1-(1-p)**2)**h * (1-(1-p)**min_blue)**a * (1-(1-p)**5)**c
        if red + blue > 1:
            return True
    return False


def clauses():
    count = cases = 0
    for r in range(3):  # r=2 includes all larger numbers of forces
        for z, k, h, a, c in product(range(10-r), repeat=5):
            if z+k+h+a+c > 9-r or (h and r < 2):
                continue
            if product_test(z, k, h, a, c, 3 if r else 4):
                continue
            check(r > 0)
            cases += 1
            flip = 2*z+3*k > 2*h+3*a
            if flip:
                z, k, h, a = h, a, z, k
            for edges in systems([2]*z + [3]*k + [5]*c):
                check(not can_block(edges, z, h, a, c, flip))
                count += 1
    print("Exceptional count vectors and systems", cases, count)
    check((cases, count) == (61, 35263))


P = F(2, 21)
LABEL = frozenset([0, 2, 5, 8, 10])


def label(a, t):
    return frozenset((a+i*t) % 11 for i in range(5))


def window(start):
    return {(a, t) for t in range(1, 45) if t % 11
            for a in range(start, start+185-4*t) if label(a, t) == LABEL}


def moments():
    check(sum(label(a, j) == LABEL for a in range(11) for j in range(1, 11)) == 2)
    for m in range(178, 186):
        counts = {}
        for j in range(1, 45):
            if j % 11:
                for a in range(m-4*j):
                    key = label(a, j)
                    counts[key] = counts.get(key, 0)+1
        check(len(counts) == 55 and min(counts.values()) >= 64)
    for size in range(12):
        check(1-size*P+comb(size, 2)*P**2 >= 0 and P-10*P**2 >= 0)
    for s in (1, 2):
        check((608*comb(6, s)+comb(64, s))/(609*F(comb(64, s))) == P**s)
    u, v = window(1), window(12)
    check((len(u), len(v), len(u & v)) == (64, 64, 56))
    print("Window counts, pairwise probabilities and shared tests passed")


def cost():
    js = [i for i in range(1, 45) if i % 11]
    period = lcm(*js)
    primes = [p for p in js if p >= 2 and all(p % i for i in range(2, p))]
    divisors = [1]
    for p in primes:
        for d in divisors:
            if period % (d*p) == 0:
                divisors.append(d*p)
    total = mass = 0
    for d in divisors:
        j = max(i for i in js if d % i == 0)
        m = period//d
        weight = m
        for p in primes:
            if m % p == 0:
                weight -= weight//p
        total += weight*j*(355-4*j)
        mass += weight
    check(mass == period)
    ceiling = P*total/(55*period*2*177*178)
    check(ceiling == F(89891996707529, 798809066890689855))
    check(ceiling < F(112533, 10**9))
    print("Ceiling", ceiling)


if __name__ == "__main__":
    geometry()
    clauses()
    moments()
    cost()
