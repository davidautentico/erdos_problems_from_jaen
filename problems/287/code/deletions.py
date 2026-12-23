"""All-order deletion tests for Erdős #287. Run with Python 3.10+."""

from collections import Counter
from itertools import combinations
from math import factorial

from offsets import arithmetic, check_pair, classify, interval, missing, read_case, row, shift
from rows import primes


def lattice(free, depth):
    """Nodes and edges in order of increasing deletion depth."""
    nodes, edges = [()], []
    for size in range(1, depth + 1):
        for child in combinations(sorted(free), size):
            nodes.append(child)
            for j in child:
                parent = tuple(i for i in child if i != j)
                edges.append((parent, child, j))
    return nodes, edges


def force(bits, d, p):
    return bits | shift(bits, -d, p)


def project(bits, d, p):
    return bits & shift(bits, d, p)


def propagate(seed, edges, w, p):
    # Every incoming edge must give the same mask, covering all deletion orders.
    result, paths = {(): seed}, Counter({(): 1})
    for parent, child, j in edges:
        mask = force(result[parent], w[j], p)
        previous = result.setdefault(child, mask)
        assert previous == mask
        paths[child] += paths[parent]
    assert all(n == factorial(len(A)) for A, n in paths.items())
    return result


def close(direct, edges, w, p):
    """Least solution containing the forced masks by alternating monotone sweeps."""
    H = direct.copy()
    rounds = 0
    while True:
        changed = False
        for parent, child, j in reversed(edges):
            new = H[parent] | project(H[child], w[j], p)
            if new != H[parent]:
                H[parent] = new
                changed = True
        if not changed:
            break
        for parent, child, j in edges:
            H[child] |= force(H[parent], w[j], p)
        rounds += 1
    assert all(H[A] == project(H[B], w[j], p) for A, B, j in edges)
    return H, rounds


def cases():
    m, M, path, _ = read_case()
    owner = arithmetic(m, M)
    classes = {interval(m, M, owner[x]) for x, _ in path}
    pool = {q for q in owner.values() if interval(m, M, q) in classes}
    assert (len(classes), len(pool)) == (22, 357)
    selected = 0
    for p in sorted(pool):
        r = row(m, M, p)
        P, C = classify(m, M, p, owner)
        F = r.weights.keys() - P - C
        holes = missing(r, F)
        pairs = list(combinations(sorted(C), 2))
        separated = {(a, b) for a, b in pairs if check_pair(r, P, C, a, b, holes)[-1]}
        if separated:
            selected += 1
            yield r, P, C, F, pairs, separated
    assert selected == 47


def split_site(r, sites):
    """Distinguish two translates of all signed choices on the other sites."""
    for pivot in sorted(sites):
        bits = 1 | (1 << r.weights[pivot])
        for j in sorted(sites - {pivot}):
            bits |= shift(bits, r.weights[j], r.modulus) | shift(bits, -r.weights[j], r.modulus)
        if bits.bit_count() == 2 * 3**(len(sites) - 1):
            return pivot
    return None


def countermodel():
    """Two incompatible answers satisfying the same depth-three tests."""
    p = 1409
    assert p in primes(p)
    r = row(2, 18*p, p)
    w, pair = r.weights, {13, 17}
    nodes, edges = lattice(w.keys(), 3)
    U = sum(w.values()) % p
    t = -sum(w[j] for j in pair) % p
    H = {}
    sizes = Counter()
    full = (1 << p) - 1
    for A in nodes:
        rest = w.keys() - set(A)
        assert r.residues(rest) == full
        mask = 0
        if pair <= set(A):
            mask = (1 << t) | (1 << U)
            for j in set(A) - pair:
                mask = force(mask, w[j], p)
        H[A] = mask
        sizes[mask.bit_count()] += 1
        V = sum(w[i] for i in rest) % p
        if mask:
            for x in range(p):
                assert (mask >> x) & 1 == (mask >> ((V - x) % p)) & 1
            for k in range(4):
                for T in combinations(rest, k):
                    assert not (mask >> (sum(w[i] for i in T) % p)) & 1
        for k in range(len(A) + 1):
            for T in combinations(A, k):
                y = -sum(w[i] for i in T) % p
                assert bool(mask >> y & 1) == (pair <= set(T))
    assert all(H[A] == project(H[B], w[j], p) for A, B, j in edges)
    print("depth-three example", U, t, len(nodes), len(edges), sizes)
    assert sizes == {0: 971, 2: 1, 4: 16}


def replay():
    aggregate = [[0] * 6 for _ in range(4)]
    survived = [[0, 0] for _ in range(4)]
    histogram = Counter()
    total = conflicts = positive = certificate = nonseparated = 0
    bounds = Counter()
    reduced = Counter()
    for r, P, C, F, pairs, separated in cases():
        p, w = r.modulus, r.weights
        U, V = sum(w.values()) % p, sum(w[j] for j in F) % p
        nodes, edges = lattice(F, 3)
        if not F:
            depth = 0
        elif split_site(r, F) is not None:
            depth = 1
        elif any(split_site(r, F - {j}) is not None for j in F):
            depth = 2
        else:
            depth = 3  # Neither of the first two certificates was found.
        if depth == 2:
            assert p == 4073 and split_site(r, F - {14}) == 34
        bounds[depth] += 1
        real = {A: missing(r, F - set(A)) for A in nodes}
        assert all(real[A] == project(real[B], w[j], p) for A, B, j in edges)
        for a, b in pairs:
            total += 1
            genuine = (a, b) in separated
            joint = r.allows(P | {a, b})
            if not (genuine or joint):
                nonseparated += int(bool(r.allows(P | {a}) and r.allows(P | {b})))
                continue
            assert not (genuine and joint)
            O = C - {a, b}
            # Omission target U with all choices of optional contact omissions.
            target = 1 << U
            mirror = 1 << ((V - U) % p)
            for j in O:
                target = force(target, w[j], p)
                mirror |= shift(mirror, w[j], p)
            direct = propagate(target | mirror, edges, w, p)
            singles = [shift(target, -w[j], p) for j in (a, b)]

            def passes(H):
                return (all(not (bits & 1) and bits.bit_count() <= real[A].bit_count()
                            for A, bits in H.items())
                        and all(mask & ~H[()] for mask in singles))

            if genuine:
                conflicts += 1
                raw = propagate(target, edges, w, p)
                H, rounds = close(direct, edges, w, p)
                histogram[rounds] += 1
                assert passes(H)
                for A in nodes:
                    assert not (H[A] & ~real[A])
                    values = (1, raw[A].bit_count(), direct[A].bit_count(),
                              H[A].bit_count(), real[A].bit_count(), H[A] != direct[A])
                    for i, value in enumerate(values):
                        aggregate[len(A)][i] += value
            else:
                positive += 1
                for d in range(4):
                    initial = {A: direct[A] for A in nodes if len(A) <= d}
                    subedges = [e for e in edges if len(e[1]) <= d]
                    H, rounds = close(initial, subedges, w, p)
                    survived[d][0] += passes(initial)
                    survived[d][1] += passes(H)
                    if d in (1, 2) and passes(H):
                        reduced[d, depth] += 1
                    if (p, a, b, d) == (3719, 32, 38, 1):
                        assert sorted(F) == [25, 26, 29, 34]
                        assert passes(initial) and rounds == 6
                        assert [z.bit_count() for z in initial.values()] == [
                            988, 1716, 1692, 1790, 1702]
                        assert all(z.bit_count() == p for z in H.values())
                        assert [(z & ~initial[()]).bit_count() for z in singles] == [434, 293]
                        assert [T for T in combinations(sorted(F), 2)
                                if target >> ((w[T[0]] + w[T[1]]) % p) & 1] == [
                                    (25, 34), (29, 34)]
                        certificate += 1

    print("pairs, separated conflicts, joint successes", total, conflicts, positive)
    print("depth, nodes, forward, reflected, closed, actual, enlarged")
    for d, counts in enumerate(aggregate):
        print(d, *counts)
    print("productive sweeps", dict(sorted(histogram.items())))
    print("false conflicts surviving before/after closure", survived)
    assert (total, conflicts, positive, certificate) == (2061, 313, 1281, 1)
    assert aggregate == [
        [313, 126415, 234864, 470533, 1352187, 289],
        [975, 619715, 1087920, 1830381, 4205892, 957],
        [1305, 1198762, 1966439, 2816783, 5633926, 1267],
        [917, 1056997, 1645399, 2177231, 3938752, 790],
    ]
    assert survived == [[799, 799], [213, 73], [8, 4], [0, 0]]
    assert max(histogram) == 11
    assert nonseparated == 5
    assert bounds == {0: 1, 1: 45, 2: 1}
    assert reduced == {(1, 1): 64, (1, 2): 9, (2, 1): 1, (2, 2): 3}
    print("depth bounds", bounds, "survivors by bound", reduced)


if __name__ == "__main__":
    countermodel()
    replay()
