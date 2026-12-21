"""Local Boolean insertion tests for Erdős 302. Python 3.9+, standard library."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, lcm
from check import maximum, triples


def order(n, p):
    assert n > 0
    i = 0
    while n % p == 0:
        n //= p
        i += 1
    return i


def conjunction(values):
    result = True
    for value in values:
        if value is False:
            return False
        if value is None:
            result = None
    return result


def decide(edges, target, depth):
    """True means loss, False means no loss, None means not certified."""
    @lru_cache(None)
    def forced(graph, x, k):
        if not k:
            return None
        if (x,) in graph:
            return False
        base = frozenset(e for e in graph if x not in e)
        links = sorted(tuple(y for y in e if y != x) for e in graph if x in e)
        result = True
        for link in links:
            loss = conjunction(forced(base, y, k-1) for y in link)
            if loss is True:
                return False
            if loss is None:
                result = None
            base = base | {link}
        return result

    return conjunction(forced(frozenset(edges), x, depth) for x in target)


def types(r):
    for v in range(2, r+1):
        for u in range(1, v):
            if gcd(u, v) == 1:
                yield (u*v, u*(u+v), v*(u+v))


def candidates(target, r, depth):
    """Return all possible earlier edges in units of the root dilation."""
    possible = {}
    seen = set()
    front = set(target)
    for _ in range(depth):
        seen.update(front)
        nxt = set()
        for edge in types(r):
            for x, b in product(front, edge):
                q = Q(x)/b
                if edge == target:
                    val = order(q.numerator, 3) - order(q.denominator, 3)
                    if (val, q) >= (0, 1):
                        continue
                scaled = tuple(q*y for y in edge)
                possible[scaled] = (q.denominator, 1/scaled[-1])
                nxt.update(scaled)
            if edge == target:
                break
        front = nxt - seen
        if not front:
            break
    return possible


def coefficient(r, depth):
    total = Q(0)
    for target in types(r):
        possible = candidates(target, r, depth)
        modulus = lcm(*(h for h, z in possible.values()))
        end = Q(1, target[-1])
        cuts = sorted({Q(0), end} | {z for h, z in possible.values() if z < end})
        # Divisibility only depends on the gcd with the modulus.
        residues = Counter(gcd(a, modulus) for a in range(modulus))
        for lo, hi in zip(cuts, cuts[1:]):
            for a, count in residues.items():
                edges = [e for e, (h, z) in possible.items() if a % h == 0 and hi <= z]
                if decide(edges, target, depth) is True:
                    total += (hi-lo)*count/modulus
    return total


def key(edge):
    a, b, c = edge
    g = gcd(b, c)
    d = gcd(a, g)
    return c//g, b//g, order(d, 3), d


def check_instances():
    tests = 0
    for n in range(6, 49):
        old = []
        prev = n
        for edge in sorted(triples(n, n), key=key):
            optimum = maximum(range(1, n+1), old+[edge])
            loss = prev-optimum
            assert loss in (0, 1)
            known = None
            for depth in (1, 2, 3, 4, n):
                answer = decide(old, edge, depth)
                assert known is None or known == answer
                assert answer is None or answer == bool(loss)
                known = answer
            assert known is not None
            tests += 1
            prev = optimum
            old.append(edge)
    print("checked insertions", tests)


def check_chains():
    for i in range(15):
        path = [tuple(x*2**j for x in (2,3,6)) for j in range(i+1)]
        for depth in range(1, 17):
            result = decide(path[:-1], path[-1], depth)
            assert result == (None if i >= depth else i % 2 == 0)


if __name__ == '__main__':
    check_instances()
    check_chains()
    assert coefficient(2, 1) == Q(1, 18)
    for r, k in [(2,1), (2,2), (2,3), (2,4), (3,1), (3,2)]:
        print("R, depth, B", r, k, coefficient(r, k))
