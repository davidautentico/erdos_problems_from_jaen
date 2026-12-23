"""Exact endpoint tests and separate floating-point spectrum diagnostics.

Run from the repository root with Python 3.9 or later and no dependencies.
The FFT is unnormalized. Its output is divided by the sample size below.
"""

from cmath import exp as cexp
from fractions import Fraction as F
from math import exp, isqrt, log, pi, sqrt


def fft(data):
    if len(data) == 1:
        return data
    left, right = fft(data[::2]), fft(data[1::2])
    products = [cexp(-2j*pi*k/len(data))*z for k, z in enumerate(right)]
    return ([x+y for x, y in zip(left, products)]
            + [x-y for x, y in zip(left, products)])


def hat(row):
    assert len(row) & (len(row)-1) == 0
    return [v/len(row) for v in fft(row)]


def verify(n, h, size):
    lo = n*n-h-size+1
    assert 2*lo >= n*n
    primes = {p for p in range(n+1, 2*n)
              if all(p % d for d in range(2, isqrt(p)+1))}
    marked = bytearray(n*n+1)
    divcounts = [0]*(n*n+1)
    for d in range(n+1, 2*n):
        for z in range(d, n*n+1, d):
            divcounts[z] += 1
            if d in primes:
                assert not marked[z]
                marked[z] = 1
    bits = [int(c > 0) for c in divcounts]
    prime = [0]+list(marked[lo+1:lo+size])
    counts = [sum(bits[x+1:x+1+h]) for x in range(lo, lo+size)]
    edges = [j for j in range(1, size) if prime[j] and not bits[lo+j+h]]
    assert len(edges) == -sum(p*(counts[j]-counts[j-1])
                              for j, p in enumerate(prime))
    assert len(edges) >= sum(prime) - sum(
        p*divcounts[lo+j+h] for j, p in enumerate(prime))

    # Integer powers verify the unnormalized square-root tilt for
    # t = 2 log(base). The normalization is common to the two sides.
    for base in (2, 3):
        weight = [base**(h-count) for count in counts]
        lhs = sum(p*(weight[j]-weight[j-1]) for j, p in enumerate(prime))
        assert F(lhs) == (1-F(1, base))*sum(weight[j] for j in edges)
    assert edges
    print("Exact edges", n, h, size, sum(prime), len(edges))

    # Separate numerical diagnostics. Compute the fraction of total energy
    # outside the largest floor(sqrt(size)) Fourier coefficients.
    avg = sum(counts)/size
    prime_hat = hat(prime)
    for u in (log(n), 2*log(n), 2*log(size)):
        t = u/avg
        raw = [exp(-t*x/2) for x in counts]
        norm = sqrt(sum(x*x for x in raw)/size)
        g = [x/norm for x in raw]
        spectrum = hat(g)
        energy = sorted((abs(z)**2 for z in spectrum), reverse=True)
        assert abs(sum(energy)-1) < 1e-10
        lhs = sum(p.conjugate() * (1-cexp(-2j*pi*k/size))*z
                  for k, (p, z) in enumerate(zip(prime_hat, spectrum)))
        rhs = (1-exp(-t/2))*sum(g[j] for j in edges)/size
        assert abs(lhs-rhs) < 1e-10
        mean = sum(v*v*x for v, x in zip(g, counts))/size
        var = sum(v*v*(x-mean)**2 for v, x in zip(g, counts))/size
        ratio = 2*log(size)*var/avg**2
        print("Scaled tilt, variance ratio, absolute sum, remaining energy",
              *(round(v, 6) for v in (u, ratio, sum(map(abs, spectrum)),
                                     sum(energy[isqrt(size):]))))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable all assertions.")
    for case in [(64, 16, 1024), (216, 32, 16384), (811, 64, 65536)]:
        verify(*case)
