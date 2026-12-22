"""Verify the finite endpoint potentials and sharp three-window optima."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

from overlap import check, moment

DATA = Path(__file__).with_name("endpoints")
SIZE = 1 << 20
PAIRS = ((0, 1), (0, 2), (1, 2))


def strides(i, j):
    common = gcd(i+1, j+1)
    return (j+1)//common, (i+1)//common


def histogram(law, step, count):
    bins = [0]*(1 << count)
    for weight, signs in law:
        for i in range(len(signs)):
            for d in (step, -step):
                word = sum(1 << j for j in range(count) if signs[(i+j*d) % len(signs)] < 0)
                bins[word] += weight
                bins[-1-word] += weight
    total = sum(bins)
    return [F(x, total) for x in bins]


def witnesses(name, target):
    laws = [[], [], []]
    for line in (DATA / f"{name}-words.txt").read_text().splitlines():
        level, weight, text = line.split()
        check(int(level) in range(3) and int(weight) > 0 and set(text) == set("01"))
        signs = [1-2*int(bit) for bit in text]
        for x in range(len(signs)):
            for d in range(1, 6):
                check(any(signs[(x+j*d) % len(signs)] != signs[x] for j in range(1, 5)))
        laws[int(level)].append((int(weight), signs))
    for i, j in PAIRS:
        r, s = strides(i, j)
        count = 20//r + 1
        if name == "full":
            check(histogram(laws[i], r, count) == histogram(laws[j], s, count))
        else:
            for k in (2, 4):
                for rest in combinations(range(1, count), k-1):
                    left = moment(laws[i], [0]+[r*h for h in rest])
                    right = moment(laws[j], [0]+[s*h for h in rest])
                    check(left == right)
    floor = min(moment(law, (0, h)) for law in laws for h in range(1, 21))
    check(floor == -target)
    print(name, "periods", [len(law) for law in laws], "minimum", floor, flush=True)


def scores(name):
    bounds, *rows = [list(map(int, row.split()))
                     for row in (DATA / f"{name}-scores.txt").read_text().splitlines()]
    pairs = rows[:3]
    check(len(bounds) == len(pairs) == 3)
    check(all(len(row) == 20 and min(row) >= 0 for row in pairs))
    mass = sum(map(sum, pairs))
    check(mass > 0 and sum(bounds) < 0)
    terms = [[(1 + (1 << h), x) for h, x in enumerate(row, 1)] for row in pairs]
    for i, j, *offsets, x in rows[3:]:
        check((i, j) in PAIRS and len(offsets) in (1, 3, 5, 7, 9))
        check(name == "full" or len(offsets) <= 3)
        r, s = strides(i, j)
        check(sorted(set(offsets)) == offsets and 0 < offsets[0] and r*offsets[-1] <= 20)
        shapes = [offsets]
        if len(offsets) > 1:
            h = offsets[-1]
            shapes.append([h-k for k in offsets[:-1]] + [h])
        for shape in shapes:
            for level, step, value in ((i, r, x), (j, s, -x)):
                terms[level].append((1+sum(1 << (step*h) for h in shape), value))
    return bounds, mass, terms


def walsh(values):
    stride = 1
    while stride < len(values):
        for start in range(0, len(values), 2*stride):
            for i in range(start, start+stride):
                a, b = values[i], values[i+stride]
                values[i], values[i+stride] = a+b, a-b
        stride *= 2
    return values


def arrays(terms, bound, penalty):
    # The span of a hit is always 4*d, even for its constant Walsh term.
    raw = [(0, 0, -16*bound)]
    raw.extend((mask, mask.bit_length()-1, 16*x) for mask, x in terms)
    for d in range(1, 6):
        for k in (0, 2, 4):
            for subset in combinations(range(0, 5*d, d), k):
                raw.append((sum(1 << h for h in subset), 4*d, -penalty))
    edges = [0]*SIZE
    initial = [0]*(SIZE//2)
    for mask, span, coefficient in raw:
        edges[mask % SIZE] += coefficient
        for offset in range(20-span):
            initial[(mask << offset) % (SIZE//2)] += coefficient
    return walsh(initial), walsh(edges)


def avoids(word):
    for d in range(1, 5):
        diff = word ^ (word >> d)
        covered = diff | (diff >> d) | (diff >> (2*d)) | (diff >> (3*d))
        mask = (1 << (20-4*d))-1
        if covered & mask != mask:
            return False
    return True


def endpoint(terms, bound, penalty):
    initial, edges = arrays(terms, bound, penalty)
    y = initial.copy()
    active = range(SIZE//2)
    for iteration in range(1000):
        changed = set()
        for u in active:
            for w in (2*u, 2*u+1):
                v = min(w, SIZE-1-w)
                candidate = y[u] + edges[w]
                if candidate > y[v]:
                    y[v] = candidate
                    changed.add(v)
        if not changed:
            break
        active = changed
    check(all(a <= b for a, b in zip(initial, y)))
    for w, cost in enumerate(edges):
        check(y[min(w, SIZE-1-w)] >= y[w//2] + cost)
    free = max(val for w, val in enumerate(initial) if avoids(w))
    return free, max(y)


def verify(name, multiplier, threshold, max_loss):
    bounds, mass, terms = scores(name)
    target = F(-sum(bounds), mass)
    check((threshold-2)*target < 1 < threshold*target and threshold % 2 == 1)
    witnesses(name, target)
    low = high = 0
    for i in range(3):
        start, peak = endpoint(terms[i], bounds[i], mass*multiplier)
        low += (i+1)*start
        high += (i+1)*peak
        print(name, i+1, "free start, peak", start, peak, flush=True)
    low, high = F(low, 16*mass), F(high, 16*mass)
    print("Combined loss, floor and maximum", float(low), float(high))
    print("Reweighted ceiling", float(3*target**2/(8*low*(1+target))))
    minimum = F(1283 if name == "four" else 1128, 100)
    check(minimum < low <= high < max_loss)
    check(3*target**2 < 8*minimum*(1+target)*F(157, 10**8))


if __name__ == "__main__":
    verify("four", 10, 167, 18)
    verify("full", 10, 147, 17)
