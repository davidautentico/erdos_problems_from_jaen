"""A finite false conflict with both classes correct through moment p-2."""

from itertools import combinations
from math import cos, tau, isqrt

P = 449
J = tuple(range(11, 49))
B = (16, 48)
W = {j: pow(j, -1, P) for j in J}


def v(A):
    return sum(W[i] for i in A) % P


def lift(f, j, sign):
    return [x+sign*y for x, y in zip(f, f[-W[j]:]+f[:-W[j]])]


def divide(f, j, sign):
    """Solve g(x) + sign*g(x-w) = f(x), with total zero for sign -1."""
    w = W[j]
    g = [0]*P
    for i in range(1, P):
        g[i*w % P] = f[i*w % P] - sign*g[(i-1)*w % P]
    if sign == 1:
        t = f[0]-g[-w]
        assert t % 2 == 0
        for i in range(P):
            g[i*w % P] += (-1)**i*(t//2)
    else:
        t = sum(g)
        assert t % P == 0
        g = [x-t//P for x in g]
    assert lift(g, j, sign) == f
    return g


def expand(root, sign):
    out = {(): root}
    for size in (1, 2):
        for A in combinations(J, size):
            f = out[A] = divide(out[A[:-1]], A[-1], sign)
            if size == 2:
                assert lift(f, A[0], sign) == out[A[1:]]
    return out


def classes(u, z):
    assert all((a-b) % 2 == 0 for a, b in zip(u, z))
    return [[(a+s*b)//2 for a, b in zip(u, z)] for s in (1, -1)]


def candidate(truth):
    """Only proposal generation uses floats. No estimate relies on rounding."""
    V = (v(J)-v(B)) % P
    c = V*pow(2, -1, P) % P
    t = -v(B) % P
    m = len(J)-2
    z = [cos(tau*((-24*(x-c)) % P)/P) for x in range(P)]
    mu = 2**(m-1)/P
    result = []
    for row in truth:
        f = [0]*P
        for x in range(P):
            y = (V-x) % P
            if x >= y or t in (x, y):
                continue
            ratio = z[x]/z[t]
            ref = mu*(1-ratio)**2*(2+ratio)/2
            b = (row[x]-row[t]) % P
            f[x] = f[y] = b+P*round((ref-b)/P)
        f[c] = 2**(m-1)-sum(f)
        result.append(f)
    return [[x+s*y for x, y in zip(*result)] for s in (1, -1)]


def check(builder=candidate):
    assert all(P % i for i in range(2, isqrt(P)+1))
    u, z = [1]+[0]*(P-1), [1]+[0]*(P-1)
    for j in J:
        u, z = lift(u, j, 1), lift(z, j, -1)
    true_u, true_z = expand(u, 1), expand(z, -1)
    actual = classes(true_u[B], true_z[B])
    print("True classes at target", [row[-v(B)] for row in actual])
    u, z = builder(actual)
    for j in B:
        u, z = lift(u, j, 1), lift(z, j, -1)
    U, D = expand(u, 1), expand(z, -1)
    holes, failed = [], []
    minimum = 1 << len(J)
    requests = 0
    for A in U:
        truth = classes(true_u[A], true_z[A])
        assert min(map(min, truth)) > 0
        rows = classes(U[A], D[A])
        R = sorted(set(J)-set(A))
        m, V = len(R), v(R)
        low = [[0]*P for _ in range(2)]
        for size in range(3):
            for S in combinations(R, size):
                x = v(S)
                low[size % 2][x] += 1
                low[(m-size) % 2][(V-x) % P] += 1
        for i, f in enumerate(rows):
            assert sum(f) == 1 << (m-1)
            assert all(y == rows[(m-i) % 2][V-x] for x, y in enumerate(f))
            assert all(x >= y for x, y in zip(f, low[i]))
            # A constant difference mod p gives equality of moments 0,...,p-2.
            assert len({(x-y) % P for x, y in zip(f, truth[i])}) == 1
            minimum = min(minimum, min(x for x in f if x))
            holes.extend((A, x, i) for x, y in enumerate(f) if not y)
        for size in range(len(A)+1):
            for S in combinations(A, size):
                requests += 1
                if U[A][-v(S)] == 0:
                    failed.append((A, S))
    assert sorted(holes) == [(B, x, i) for x in (187, 407) for i in (0, 1)]
    assert failed == [(B, B)]
    print("Nodes, edges, requests", len(U), sum(map(len, U)), requests)
    print("Minimum positive class", minimum, "false conflicts", failed)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
