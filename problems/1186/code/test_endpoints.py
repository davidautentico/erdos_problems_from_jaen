"""Small direct tests of the finite counts and three-chain implementation."""
from math import prod
from random import Random

from hosts import PRIMES, UNIT, bands, check
from triple import DATA, arrays, avoids, scores


def test_starts():
    cases = 0
    for m, k in [(5, 3), (9, 5), (11, 6), (178, 5)]:
        a = m-k+1
        for n in range(1, 8*m+1, 1 if m < 20 else 7):
            for t in range(1, 9):
                selected = [x for x in range(n-(m-1)*t) if (x//t) % a == 0]
                residues = sum(max(0, (len(range(i, n, t))-m+a)//a) for i in range(t))
                triangles = sum(min(t, max(0, n-(r*a+k-2)*t))
                                for r in range(1, n//(a*t)+1))
                check(len(selected) == residues == triangles)
                cases += 1
    print(cases, "single-step endpoint counts")


def test_packing():
    weights = list(bands("packing.txt"))
    for n in (178, 355, 560, 1780, 4818, 9999):
        # Difference arrays count test incidences by start for every test step.
        by_step = {}
        total = 0
        for d in range(1, (n-1)//177+1):
            b = d
            for p in PRIMES:
                while b % p == 0:
                    b //= p
            weight = next((w.get(d//b, 0) for x, y, w in weights if x*b <= n < y*b), 0)
            if not weight:
                continue
            for start in range(n-177*d):
                if (start//d) % 174:
                    continue
                total += weight
                for j in range(1, 45):
                    step = j*d
                    if step not in by_step:
                        by_step[step] = {}
                    events = by_step[step].setdefault((d, start % d), {})
                    events[start] = events.get(start, 0) + weight
                    stop = start + (178-4*j)*d
                    events[stop] = events.get(stop, 0) - weight
        for step, groups in by_step.items():
            loads = [0]*(n-4*step)
            for (d, offset), events in groups.items():
                current = 0
                for x in range(offset, n-4*step, d):
                    current += events.get(x, 0)
                    loads[x] += current
            check(max(loads) <= UNIT)
        print(n, "weighted hosts / n^2", total/(UNIT*n*n))


def direct(name, level, signs, all_endpoints):
    # Evaluate from the printed offsets, without calling the score parser.
    rows = [list(map(int, row.split())) for row in
            (DATA / f"{name}-scores.txt").read_text().splitlines()]
    mass = sum(map(sum, rows[1:4]))
    value = 0
    for x in range(len(signs) if all_endpoints else 1):
        z = signs[x:]
        value -= rows[0][level]
        value += sum(w*z[0]*bit for w, bit in zip(rows[level+1], z[1:]))
        for i, j, *shape, w in rows[4:]:
            if level not in (i, j):
                continue
            stride = (j if i == level else i) + 1  # 1, 2, 3 are pairwise coprime
            h = shape[-1]
            if h*stride >= len(z):
                continue
            term = z[0]*prod(z[stride*u] for u in shape)
            if len(shape) > 1:
                term += z[stride*h]*prod(z[stride*(h-u)] for u in shape)
            value += term*w*(1 if i == level else -1)
        for d in range(1, min(5, (len(z)-1)//4)+1):
            if len(set(z[:4*d+1:d])) == 1:
                value -= 10*mass
    return 16*value


def test_scores():
    rng = Random(1186)
    for name in ("four", "full"):
        bounds, mass, terms = scores(name)
        for i in range(3):
            initial, edges = arrays(terms[i], bounds[i], 10*mass)
            for length, values in ((20, initial), (21, edges)):
                for z in [[1]*length, [(-1)**j for j in range(length)]] + [
                        rng.choices([-1, 1], k=length) for _ in range(100)]:
                    index = sum(1 << k for k in range(length) if z[k] != z[-1])
                    check(values[index] == direct(name, i, z, length == 20))
                    if length == 20:
                        check(avoids(index) == all(
                            len(set(z[x:x+4*d+1:d])) > 1
                            for d in range(1, 5) for x in range(20-4*d)))
            del initial, edges
        print(name, "direct scores passed")


if __name__ == "__main__":
    test_starts()
    test_packing()
    test_scores()
