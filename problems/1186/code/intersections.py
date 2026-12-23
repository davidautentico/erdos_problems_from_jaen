"""Finite tests for proofs/intersections.md. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, perm

if not __debug__:
    raise RuntimeError("Run without -O")


def affine(h):
    # All lines of the affine plane, represented by masks on h^2 sites.
    lines = [sum(1 << (x*h + (a*x+b) % h) for x in range(h))
             for a, b in product(range(h), repeat=2)]
    lines += [sum(1 << (x*h+y) for y in range(h)) for x in range(h)]
    n = 1 << (h*h)
    # The event masks now have one bit per coloring.
    events = [sum(1 << bits for bits in range(n) if bits & s in (0, s))
              for s in lines]
    allbits = (1 << n) - 1
    counts = Counter()
    for i, event in enumerate(events):
        others = lines[:i] + lines[i+1:]
        tests = events[:i] + events[i+1:]
        length = 1 << len(others)
        avoid = [allbits] * length
        ordinary = [True] * length
        lopsided = [True] * length
        for mask in range(1, length):
            one = mask & -mask
            avoid[mask] = avoid[mask ^ one] & ~tests[one.bit_length()-1]
            diff = (avoid[mask] & event).bit_count()*n - avoid[mask].bit_count()*event.bit_count()
            # Avoidance equalities for all subsets characterize joint independence.
            ordinary[mask] = diff == 0
            lopsided[mask] = diff <= 0
            vertices = mask
            while vertices:
                bit = vertices & -vertices
                ordinary[mask] &= ordinary[mask ^ bit]
                lopsided[mask] &= lopsided[mask ^ bit]
                vertices ^= bit
            # Independent computation of connectivity among nonneighbors.
            components = []
            for j, points in enumerate(others):
                if mask >> j & 1:
                    rest = []
                    for comp in components:
                        if comp & points:
                            points |= comp
                        else:
                            rest.append(comp)
                    components = rest + [points]
            assert ordinary[mask] == all((c & lines[i]).bit_count() <= 1 for c in components)
        for tag, good in [('ordinary', ordinary), ('lopsided', lopsided)]:
            degree = len(others) - max(j.bit_count() for j, ok in enumerate(good) if ok)
            assert degree == h*h - h
            counts[tag, degree] += 1
        # Treating all single intersections as independent must fail.
        assert not lopsided[-1]
    print(f"F_{h}^2", len(lines)*length, "neighborhoods", dict(counts))


def cycles():
    # r sets of three points, sharing ring vertices and otherwise disjoint.
    for r in range(3, 8):
        joint = Counter()
        for bits in product(range(2), repeat=2*r):
            events = tuple(bits[i] == bits[(i+1) % r] == bits[r+i] for i in range(r))
            joint[events[0], not any(events[1:])] += 1
        delta = F(joint[True, True], joint[False, True]+joint[True, True]) - F(1, 4)
        assert delta == F((-1)**(r-1), 4 * 3**(r-1))
        print("Cycle", r, "conditional shift", delta)



def split_triangles():
    # Three lines of size three with three distinct junctions.
    words = []
    for bits in product(range(2), repeat=6):
        words.append([sum((bits[i], bits[(i+1) % 3], bits[3+i])) for i in range(3)])
    options = ((0, 3), (0,), (3,))
    count = 0
    for target, split1, split2 in product(options, range(2), range(2)):
        other_events = [(j, event) for j, split in [(1, split1), (2, split2)]
                        for event in (options[1:] if split else options[:1])]
        avoid = [w for w in words if not any(w[j] in event for j, event in other_events)]
        prob = F(sum(w[0] in target for w in words), len(words))
        cond = F(sum(w[0] in target for w in avoid), len(avoid))
        assert cond - prob == F(len(target), 72)
        count += 1
    print("Triangle target and splitting choices", count)


def weighted():
    # Unequal multiplicities can make a prescribed pair unsuitable.
    cases = 0
    zero = 0
    for s in range(3, 10):
        for k in range(s+1, 3*s+1):
            weights = [len(range(i, k, s)) for i in range(s)]
            for threshold in (0, k//4, k//2):
                bad = [x for x in product((-1, 1), repeat=s)
                       if abs(sum(m*v for m, v in zip(weights, x))) > threshold]
                if len(bad) == 1 << s:
                    continue
                coeff = {ij: sum(x[ij[0]]*x[ij[1]] for x in bad)
                         for ij in combinations(range(s), 2)}
                assert max(coeff.values()) > 0
                zero += coeff[0, 1] == 0
                cases += 1
    print("Nonconstant balance tests", cases, "zero coefficient at (0,1)", zero)


def mixed():
    # Exact masses for p=1/d. Enumerate each word separately, gluing at a bit.
    cases = 0
    for k in range(7, 14):
        masks = range(1 << k)
        first = (1 << (k//2))-1
        for d in (9, 17):
            den = d**k
            masses = [(d-1)**(k-x.bit_count()) for x in masks]
            for t in range(k//8+1):
                for target in (0, 1, None):
                    def event(bits):
                        n = bits.bit_count()
                        return ((target != 1 and n <= t) or (target != 0 and k-n <= t))
                    ids = [x for x in masks if event(x ^ first)]
                    total = sum(masses[x] for x in ids)
                    best = max(sum(masses[x] for x in ids if x >> j & 1)
                               for j in range(k))
                    assert best * d > total
                    for combined in (True, False):
                        conditional = []
                        for flip in range(2):
                            numerator = sum(masses[x] for x in masks if x % 2 == flip
                                            and (x.bit_count() <= t or
                                                 combined and k-x.bit_count() <= t))
                            conditional.append(F(numerator*d, den*(1 if flip else d-1)))
                        f0, f1 = conditional
                        marginal = ((d-1)*f0 + f1)/d
                        given = ((total-best)*f0 + best*f1)/total
                        assert given < marginal
                        # Two constant words instead give the other sign.
                        assert ((d-1)*f0*f0 + f1*f1)/d > marginal**2
                        cases += 1
    print("Mixed and constant pairs", cases)



def boundary():
    # A finite line model with squared bands symmetric about the origin.
    # Couple the bands of i and 2i. These edges spoil every step at 0.
    k, r = 11, 1 << 15
    a = r//(4*k)

    def inputs(start, step):
        # The label changes at zero, encoded as a sign tag on the band.
        return [(i >= 0, i*i) for i in range(start, start+k*step, step)]

    def closed(keys):
        out = set(keys)
        for tag, b in keys:
            out.add((tag, 4*b))
            if b % 4 == 0:
                out.add((tag, b//4))
        return out

    def valid(keys):
        return all(not (closed([x]) & set(keys[i+1:])) for i, x in enumerate(keys))

    assert all(not valid(inputs(0, d)) for d in range(1, a+1))
    v, u = a + 37, 17
    start = u - (k//2)*v
    cross = inputs(start, v)
    assert valid(cross)
    sizes = []
    for j in range(k):
        x = start + j*v
        sign = 1 if x >= 0 else -1
        used = closed(cross)
        count = 0
        for d in range(1, a+1):
            keys = inputs(x, sign*d)
            assert -r <= x + (k-1)*sign*d < r
            assert keys[0] == cross[j] and len({tag for tag, _ in keys}) == 1
            if valid(keys) and used.isdisjoint(keys[1:]):
                used.update(closed(keys))
                count += 1
        sizes.append(count)
    assert min(sizes) > 0
    print("Selected constant words per anchor", sizes)



def accumulation():
    # A three-site base with j attached triangles per edge of a path.
    # Each attached triangle adds three initially private signs.
    for j in (1, 2):
        hits = total = 0
        for bits in product(range(2), repeat=3+6*j):
            keep = True
            for i in range(2*j):
                u, v = bits[i//j:i//j+2]
                z, x, y = bits[3+3*i:6+3*i]
                if u == z == x or v == z == y:
                    keep = False
                    break
            if keep:
                total += 1
                hits += bits[0] == bits[1] == bits[2]
        # a = c = 1/4, so the odds per triangle are 4/5.
        assert F(hits, total) == (1/(1+F(4, 5)**j))**2
        print("Tree, triangles per edge", j, "conditional probability", F(hits, total))

    # A mixed 4-site word. At both initial one-bits, forbid a constant
    # 4-site failure using three private bits and the shared flip.
    d = 13
    total = hits = 0
    for bits in product(range(2), repeat=10):
        if any(len({bits[i], *bits[4+3*i:7+3*i]}) == 1 for i in range(2)):
            continue
        mass = (d-1)**(10-sum(bits))
        total += mass
        if bits[:4] == (1, 1, 0, 0):
            hits += mass
    p = F(1, d)
    odds = (1-p)*(1-(1-p)**3)/(p*(1-p**3))
    assert F(hits, total) == ((1-p)/(1+odds))**2 > (p*(1-p))**2
    print("Conditioned exact agreement", F(hits, total))



def fixed_totals():
    cases = 0
    for n in range(6, 25):
        for m in range(1, n//2 + 1):
            for r in range(1, min(n, 9)+1):
                for u in range(r+1):
                    # Count completions of one prescribed pattern directly.
                    prob = F(comb(n-r, m-u) if m >= u else 0, comb(n, m))
                    assert prob == F(perm(m, u)*perm(n-m, r-u), perm(n, r))
                    cases += 1
    print("Fixed-total patterns", cases)

    # Given the two additional triangles on a three-site path, avoid
    # their four side failures and test the base under an exact total.
    masses = Counter()
    for b in product((0, 1), repeat=9):
        if all(not (b[i] == b[3+3*i] == b[4+3*i] or
                    b[i+1] == b[3+3*i] == b[5+3*i]) for i in range(2)):
            masses[sum(b), b[0] == b[1] == b[2]] += 1
    previous = F(1)
    for n in [32, 256, 4096, 65536]:
        weights = [sum(count*perm(n//2, u)*perm(n//2, 9-u)
                       for (u, mono), count in masses.items() if mono == flag)
                   for flag in (False, True)]
        prob = F(weights[1], sum(weights))
        error = abs(prob-F(25, 81))
        assert 0 < error < previous
        previous = error
        print("Balanced population", n, "conditional probability", f"{float(prob):.8f}")


if __name__ == "__main__":
    affine(2)
    affine(3)
    cycles()
    split_triangles()
    weighted()
    mixed()
    boundary()
    accumulation()
    fixed_totals()
