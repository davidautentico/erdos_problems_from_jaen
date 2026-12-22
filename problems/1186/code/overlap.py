"""Exact verifier for proofs/overlap.md. Python 3.10+, standard library only."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path

DATA = Path(__file__).with_name("five")
SIZE = 1 << 20
RHO = Fraction(584524269799505221916006978539831,
               183798996979894735230395123500872467)


def check(condition):
    if not condition:
        raise ValueError("certificate failed")


def edge_values(t, bound, pairs, terms, mass, penalty=1):
    # Bit 20 is fixed to zero. A Walsh monomial is indexed by the
    # subset of its remaining bits, with 0 representing the constant.
    values = [0] * SIZE

    def add(indices, coefficient):
        mask = sum(1 << j for j in indices)
        values[mask % SIZE] += coefficient

    add([], -16 * bound)
    for h, weight in enumerate(pairs, 1):
        add([0, h], 16 * weight)
    r = 2 - t
    for *inner, h, weight in terms:
        for offsets in (inner, [h - i for i in inner]):
            add([0, r*h] + [r*i for i in offsets], 16 * (1 - 2*t) * weight)
    # 16 times the monochromatic indicator is the sum of all even characters.
    for d in range(1, 6):
        for k in (0, 2, 4):
            for subset in combinations(range(0, 5*d, d), k):
                add(subset, -penalty * mass)
    for bit in range(20):
        stride = 1 << bit
        for start in range(0, SIZE, 2 * stride):
            for i in range(start, start + stride):
                u, v = values[i], values[i + stride]
                values[i], values[i + stride] = u + v, u - v
    return values


def potential(edges):
    # Relax only edges leaving states whose values could have increased.
    half = SIZE // 2
    y = [0] * half
    active = range(half)
    for iteration in range(1000):
        changed = set()
        for u in active:
            for w in (2*u, 2*u + 1):
                v = min(w, SIZE - 1 - w)
                candidate = y[u] + edges[w]
                if candidate > y[v]:
                    y[v] = candidate
                    changed.add(v)
        if not changed:
            break
        active = changed
    # Check every inequality from scratch, independent of convergence.
    for w, cost in enumerate(edges):
        check(y[min(w, SIZE - 1 - w)] - y[w >> 1] >= cost)
    return iteration, max(y)


def verify_scores(name="scores.txt", target=RHO, extra=(), penalty=1):
    bounds, p, q, *terms = [
        list(map(int, row.split()))
        for row in (DATA / name).read_text().splitlines()
    ]
    check(len(bounds) == 2 and len(p) == len(q) == 20)
    for *offsets, weight in terms:
        check(len(offsets) in (3, 5, 7, 9))
        check(offsets == sorted(set(offsets)) and 0 < offsets[0] and offsets[-1] <= 10)
        if len(offsets) > 3 and extra is not None:
            check(tuple([0] + offsets) in extra)
    merged = p + [0]*20
    for h, weight in enumerate(q, 1):
        merged[2*h-1] += weight
    mass = sum(merged)
    check(min(merged) >= 0 and mass > 0 and -sum(bounds) == mass * target)
    for t, pairs in enumerate((p, q)):
        costs = edge_values(t, bounds[t], pairs, terms, mass, penalty)
        steps, peak = potential(costs)
        print(f"level {t}: {SIZE} edges, {steps} updating passes, peak {peak}", flush=True)
        del costs


def laws(name):
    result = [[], []]
    for line in (DATA / name).read_text().splitlines():
        *level, weight, word = line.split()
        t = int(level[0]) if level else 0
        check(t in (0, 1) and int(weight) > 0 and set(word) == set("01"))
        signs = [1 - 2*int(bit) for bit in word]
        n = len(signs)
        for x in range(n):
            for d in range(1, 6):
                check(any(signs[(x+j*d) % n] != signs[x] for j in range(1, 5)))
        result[t].append((int(weight), signs))
    return result


def moment(law, offsets):
    # Every position and both directions get the listed integer weight.
    total = numerator = 0
    for weight, signs in law:
        n = len(signs)
        total += 2*n*weight
        for direction in (1, -1):
            for x in range(n):
                product = 1
                for h in offsets:
                    product *= signs[(x + direction*h) % n]
                numerator += weight * product
    return Fraction(numerator, total)


def verify_mixtures():
    fair, unused = laws("pairs.txt")
    check(len(fair) == 21 and not unused)
    check(all(moment(fair, (0, h)) == 0 for h in range(1, 21)))
    first, second = laws("optimal.txt")
    check(len(first) + len(second) == 99)
    for k in (2, 4):
        for rest in combinations(range(1, 11), k-1):
            offsets = (0,) + rest
            check(moment(first, [2*h for h in offsets]) == moment(second, offsets))
    floor = min(moment(law, (0, h)) for law in (first, second) for h in range(1, 21))
    check(floor == -RHO and 314*RHO < 1 < 315*RHO)
    print(f"pair witness: {len(fair)} periods, optimum: {len(first)} + {len(second)} periods")
    print(f"minimum pair correlation at optimum: {floor}")


if __name__ == "__main__":
    verify_mixtures()
    verify_scores()
