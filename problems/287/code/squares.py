"""Finite check of the 1681/1682 obstruction and a Pell-index experiment."""
from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def span():
    bound = sum((10**6 + n - 1) // n for n in range(1682, 5046) if not prime(n))
    print("Composite reciprocal upper bound in millionths:", bound)
    assert bound == 964618
    assert 1681 == 41**2 and 1682 == 2 * 29**2
    for mask in range(32):
        total = sum(60 // (i + 1) for i in range(5) if mask >> i & 1)
        if mask & 2:
            assert total % 29
    assert sum(60 // i for i in range(2, 7)) == 29 * 3


def check_powers(limit, cap):
    # Enumerate all positive solutions below the cap and recover the index
    # from the least solution by multiplying by u^2 in coefficient form.
    initial = later = 0
    for a in range(1, limit + 1):
        for b in range(1, limit + 1):
            solutions = []
            for x in range(1, isqrt(cap // a) + 1):
                y = isqrt((a * x * x - 1) // b)
                if y and a * x * x - b * y * y == 1:
                    solutions.append((x, y))
            if not solutions:
                continue
            x, y = solutions[0]
            c, d = a * x * x + b * y * y, 2 * x * y
            generated = {}
            seeds = [(x, y, 1)]
            if a == 1:
                seeds.append((c, d, 2))
            for i, j, t in seeds:
                while a * i * i <= cap:
                    generated[i, j] = t
                    i, j = c * i + b * d * j, a * d * i + c * j
                    t += 2
            assert set(generated) == set(solutions)
            for (p, r), t in generated.items():
                if prime(p) and prime(r):
                    if t == 1:
                        initial += 1
                    else:
                        assert a == b + 1 and x == y == 1 and t % 2 and prime(t)
                        later += 1
    print("Prime pairs at index one and higher indices:", initial, later)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    span()
    check_powers(30, 10**8)
