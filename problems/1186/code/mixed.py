"""Exact isolation check for labels 01234 and 02468, see proofs/mixed.md."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, lcm

from conditioned import check, systems, can_block, product_test, residue

# Affine forms on (u,v). A point on a line will instead have two coefficients.
R = tuple((i, 0, 0) for i in range(5)) + tuple((0, 1, i) for i in range(5))
ZERO = (0, 0, 0)


def through(x, y, i, j, k):
    return tuple(F((j-k)*a+(k-i)*b, j-i) for a, b in zip(x, y))


def equation(x, y):
    row = [a-b for a, b in zip(x, y)]
    scale = lcm(*(x.denominator for x in row))
    ints = [int(x*scale) for x in row]
    if not any(ints):
        return ZERO
    divisor = gcd(*ints)
    if next(x for x in ints if x) < 0:
        divisor = -divisor
    return tuple(x//divisor for x in ints)


def possible(line):
    a, b, c = line
    return (b or c) and (a+2*c) % 11 == 0


def intersect(l, m, points):
    a, b, c = l
    d, e, f = m
    det = b*f-c*e
    if not det:
        return
    u, v = F(c*d-a*f, det), F(a*e-b*d, det)
    if v and u.denominator % 11 and v.denominator % 11:
        if residue(u) == 0 and residue(v) == 2:
            points.add((u, v))


def domains():
    plane, lines, points = set(), {}, set()
    for x, y, z, w in permutations(R, 4):
        for i, j, k, h in combinations(range(5), 4):
            l = equation(through(x, y, i, j, k), z)
            m = equation(through(x, y, i, j, h), w)
            new = through(x, y, i, j, 10-i-j-k-h)
            if new in R:
                continue
            if l == ZERO:
                l, m = m, l
            if l == ZERO:
                plane.add(new)
            elif m == l or m == ZERO:
                if possible(l):
                    lines.setdefault(l, set()).add(new)
            else:
                intersect(l, m, points)

    def incidences(blue, domain):
        # Record every specialization putting three candidate blues on a test.
        for x, y, z in permutations(blue, 3):
            for i, j, k in combinations(range(5), 3):
                l = equation(through(x, y, i, j, k), z)
                if possible(l):
                    if domain is None:
                        lines.setdefault(l, set())
                    else:
                        intersect(l, domain, points)
    incidences(plane, None)
    for l, extra in lines.items():
        incidences(plane | extra, l)
    for l, m in combinations(lines, 2):
        intersect(l, m, points)
    return plane, lines, points


def tests(fixed):
    # All tests through at least three fixed forms, allowing both orientations.
    seen = set()
    for x, y in combinations(sorted(fixed), 2):
        for i, j in combinations(range(5), 2):
            t = frozenset(through(x, y, i, j, k) for k in range(5))
            if len(t & fixed) >= 3:
                seen.add(t)
    return seen


def on_line(l, form):
    a, b, c = l
    x, y, z = form
    if b:
        return (x-F(y*a, b), z-F(y*c, b))
    return (x-F(z*a, c), y)


def blue_pairs(red, blue):
    pairs = {}
    for t in tests(blue):
        if not t & red:
            check(len(t-blue) == 2)
            pairs.setdefault(t & blue, set()).add(t-blue)
    return pairs


def geometry():
    labels = {frozenset((a+i*d) % 11 for i in range(5))
              for a in range(11) for d in range(1, 11)}
    first, second = frozenset(range(5)), frozenset(range(0, 9, 2))
    check({s for s in labels if s <= first | second} == {first, second})
    plane, lines, points = domains()
    check(len(plane) == 4 and not tests(plane))
    for l, extra in lines.items():
        red = {on_line(l, f) for f in R}
        blue = {on_line(l, f) for f in plane | extra} - red
        for pairs in blue_pairs(red, blue).values():
            check(frozenset.intersection(*pairs))
    for u, v in points:
        red = {(x+y*u+z*v,) for x, y, z in R}
        targets = tests(red)
        check(sum(t <= red for t in targets) == 2)
        blue = set().union(*(t-red for t in targets if len(t-red) == 1))
        for tri, pairs in blue_pairs(red, blue).items():
            forbidden = {t-red for t in targets if len(t-red) == 2 and not t & tri}
            check(any(not any(e <= set(choice) for e in forbidden)
                      for choice in product(*pairs)))
    print('Plane forces, lines, special points', len(plane), len(lines), len(points))


def clauses():
    residual = []
    for r in range(5):
        for z, k, h, a, c in product(range(10-r), repeat=5):
            if z+k+h+a+c > 9-r or (h and r < 3):
                continue
            if product_test(z, k, h, a, c, max(3, 5-r)):
                continue
            if r == 3 and z+h == 6:
                residual.append((z, h))
                continue
            if 2*z+3*k > 2*h+3*a:
                z, k, h, a = h, a, z, k
            for edges in systems([2]*z+[3]*k+[5]*c):
                # Empty pair union disables any geometric restriction.
                check(not can_block(edges, 0, h, a, c, False))
    check(residual == [(2, 4), (3, 3), (4, 2)])
    print('Cases requiring the geometric check', residual)


def thresholds():
    for m in (178, 185):
        pairs = []
        for u in range(1, 11):
            for v in range(11):
                allowed = {frozenset((v+u*j*i) % 11 for i in range(5)) for j in (1, 2)}
                pairs.append(sum(frozenset((a+i*d) % 11 for i in range(5)) in allowed
                                 for d in range(1, 45) if d % 11
                                 for a in range(m-4*d)))
        check(min(pairs) == (128 if m == 178 else 132))
        p = F(6, min(pairs)-1)
        for size in (min(pairs), 128):
            h = 5 if size == 128 and m == 185 else 6
            q = F(h, size-1)
            t = (size*q-h)/(size-h)
            check(0 < t < 1 and q <= p)
            check((t+(1-t)*F(h, size), t+(1-t)*F(h*(h-1), size*(size-1))) == (q, q*q))
        for size in range(12):
            check(1-size*p+size*(size-1)*p*p/2 >= 0 and p >= (size-1)*p*p)
        cost = F(89891996707529, 798809066890689855)*2*p/F(2, 21)
        print(m, min(pairs), p, 'cost', cost)


if __name__ == '__main__':
    thresholds()
    clauses()
    geometry()
