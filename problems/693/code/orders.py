"""Exact aggregate moment comparisons for the strict divisor interval."""
from collections import Counter
from fractions import Fraction
from math import comb, log


def histograms(n, H):
    """Compare starts n..n^2 and windows wholly inside [n^2/2,n^2]."""
    end = n*n + H
    hits = bytearray(end+1)
    for d in range(n+1, 2*n):
        hits[d::d] = b'\x01'*(end//d)
    if n <= 40:
        for i in range(1, end+1):
            assert hits[i] == any(i % d == 0 for d in range(n+1, 2*n))
    full = [0]*(H+1)
    upper = [0]*(H+1)
    r = sum(hits[n+1:n+H+1])
    for x in range(n, n*n+1):
        full[r] += 1
        if x+1 >= (n*n+1)//2 and x+H <= n*n:
            upper[r] += 1
        r += hits[x+H+1]-hits[x+1] if x < n*n else 0
    assert sum(full) == n*n-n+1
    assert sum(upper) == max(0, n*n-(n*n+1)//2-H+2)
    if n <= 40:
        brute = Counter(sum(hits[x+1:x+1+H]) for x in range(n, n*n+1))
        assert full == [brute[i] for i in range(H+1)]
    return full, upper


def moments(hist):
    return [sum(c*comb(r, j) for r, c in enumerate(hist) if r >= j)
            for j in range(len(hist))]


def perturb(weights, stride, u):
    """Coefficients of the product times its reciprocal through order u."""
    poly = [1]
    inv = [1]+[0]*u
    for i, count in enumerate(weights, 1):
        for _ in range(count):
            poly.extend([0]*i)
            for j in range(len(poly)-1, i-1, -1):
                poly[j] -= poly[j-i]
            for j in range(i, u+1):
                inv[j] += inv[j-i]
    q = [0]*((len(poly)+u-1)*stride+1)
    for i, c in enumerate(poly):
        for j, v in enumerate(inv):
            q[(i+j)*stride] += c*v
    assert q[0] == 1 and not any(q[1:(u+1)*stride])
    return q


def witness(hist):
    """Search a finite family. No optimality claim."""
    H = len(hist)-1
    best = None
    for m in range(1, min(32, H)+1):
        for t in range(1, m+1):
            weights = [(2*m*(t+1-i)+t*(t+1)-1)//(t*(t+1))
                       for i in range(1, t+1)]
            deg = sum(i*w for i, w in enumerate(weights, 1))
            if deg > H or (best and sum(weights)-1 < best[0]):
                continue
            for stride in range(1, H//deg+1):
                # Search short prefixes for speed. The theorem needs no search.
                for u in range(min(H//stride-deg, 8)+1):
                    q = perturb(weights, stride, u)
                    capacity = min(h//(-v) for h, v in zip(hist, q) if v < 0)
                    if capacity:
                        cand = (sum(weights)-1, capacity, weights, stride, u, q)
                        if not best or cand[:2] > best[:2]:
                            best = cand
    if not best:
        return None
    j, copies, weights, stride, u, q = best
    q += [0]*(H+1-len(q))
    other = [h+copies*v for h, v in zip(hist, q)]
    observed, alternate = moments(hist), moments(other)
    assert min(other) >= 0 and other[0] == hist[0]+copies
    assert observed[:j+1] == alternate[:j+1] and observed[j+1] != alternate[j+1]
    assert sum((-1)**i*v for i, v in enumerate(alternate)) == other[0]
    return j, copies, weights, stride, u


def ratios(hist, j):
    M = sum(hist)
    H = len(hist)-1
    A = moments(hist)
    rho = Fraction(A[1], M*H)
    E = [A[i]-M*comb(H, i)*rho**i for i in (j, j+1)]
    # Ratios at p=1. These can be negative for model-subtracted moments.
    assert (j+1)*A[j+1]*M >= (A[1]-j*M)*A[j]
    return tuple(round(float(Fraction(y, x)), 4) if x else None
                 for x, y in ((A[j], A[j+1]), E))


def check_products():
    for m in range(2, 20):
        for t in range(1, m+1):
            w = [(2*m*(t+1-i)+t*(t+1)-1)//(t*(t+1)) for i in range(1, t+1)]
            q = perturb(w, 2, 4)
            assert m <= sum(w) < m+t
            for j in range(sum(w)+1):
                assert bool(sum(v*comb(i, j) for i, v in enumerate(q))) == (j == sum(w))
    # Check the signed identity at a rational p to avoid cancellation error.
    p = Fraction(5, 8)
    for n in range(4, 41):
        for hist in histograms(n, min(n, 12)):
            assert sum(v*(-p)**j for j, v in enumerate(moments(hist))) == sum(
                c*(1-p)**r for r, c in enumerate(hist))


def check_recovery():
    """Verify the discrete norm and endpoint by explicit differences."""
    checks = 0
    for b in range(2, 34):
        for d in range(1, b):
            def choose(x):
                return comb(x, d) if x >= 0 else (-1)**d * comb(d-1-x, d)
            values = [choose(r-1)*choose(r-1-b) for r in range(b+d+1)]
            for _ in range(d):
                values = [y-x for x, y in zip(values, values[1:])]
            assert abs(values[0]) == comb(b+d, d)
            assert sum(v*v for v in values[1:]) == comb(2*d, d)*comb(b+d, 2*d+1)
            checks += 1
    print("Discrete polynomial checks", checks)


def tilted(hist, base):
    """Mean and variance under weights base**r, with rational base."""
    z, first, second = (sum(c*r**j*base**r for r, c in enumerate(hist))
                        for j in range(3))
    return z, first/z, second/z-(first/z)**2


def check_tilt():
    # A finite analogue of the selected-count construction, independent of n.
    q = perturb([5, 3], 2, 6)
    hist = [0 if i < 14 else 10**8 for i in range(len(q))]
    hist[14] = 10**16
    other = [x+y for x, y in zip(hist, q)]
    assert min(other) >= 0 and other[0] == 1
    assert moments(hist)[:8] == moments(other)[:8]
    base = Fraction(1, 14)
    z, _, var = tilted(hist, base)
    new_z, _, new_var = tilted(other, base)
    assert z < 1 <= new_z and var < Fraction(1, 1000) and new_var > 10
    print("Tilt at 1/14, original and perturbed variance", float(var), float(new_var))


def halves(n, H):
    """Count both halves of each upper-range window and tilt jointly."""
    first = (n*n+1)//2
    hits = bytearray(n*n+1)
    for d in range(n+1, 2*n):
        hits[d::d] = b'\x01'*(n*n//d)
    cut = H//2
    left = sum(hits[first:first+cut])
    right = sum(hits[first+cut:first+H])
    counts = Counter()
    for i in range(first, n*n-H+2):
        counts[left, right] += 1
        if i+H <= n*n:
            left += hits[i+cut]-hits[i]
            right += hits[i+H]-hits[i+cut]
    hist = histograms(n, H)[1]
    direct = [0]*(H+1)
    for (a, b), c in counts.items():
        direct[a+b] += c
    assert direct == hist
    M = sum(hist)
    mean = sum(r*c for r, c in enumerate(hist))/M
    print("halves n H", n, H)
    print("tilt endpoint and threshold", 2*log(M)/mean, mean**2/(2*log(M)))
    # Coefficients of twice Z^2, twice Z^2 Var and twice Z^2 Cov.
    den, var_num, cov_num = ([0]*(2*H+1) for _ in range(3))
    for (a, b), c in counts.items():
        for (u, v), d in counts.items():
            r = a+b+u+v
            den[r] += 2*c*d
            var_num[r] += c*d*(a+b-u-v)**2
            cov_num[r] += c*d*(a-u)*(b-v)
    bound = max(Fraction(v, z) for v, z in zip(var_num, den) if z)
    print("coefficient variance bound", bound, float(bound))
    print("positive covariance coefficients", [r for r, v in enumerate(cov_num) if v > 0])
    if (n, H) == (811, 64):
        assert bound == Fraction(222591935, 18793326) < 12
        assert max(cov_num) <= 0 and min(cov_num) < 0
        assert M < 2**19 and sum(r*c for r, c in enumerate(hist)) > 22*M
    print("base left_var right_var covariance total_var")
    for base in (Fraction(1), Fraction(3, 4), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)):
        mass = {(a, b): c*base**(a+b) for (a, b), c in counts.items()}
        Z = sum(mass.values())
        def avg(i, j):
            return sum(c*a**i*b**j for (a, b), c in mass.items())/Z
        x, y = avg(1, 0), avg(0, 1)
        v, w = avg(2, 0)-x*x, avg(0, 2)-y*y
        cov = avg(1, 1)-x*y
        if (n, H) == (811, 32):
            if base == 1:
                assert cov < 0
            if base == Fraction(1, 4):
                assert cov > 0
        total = v+w+2*cov
        assert (Z, x+y, total) == tilted(hist, base)
        for coeff, value in ((den, 1), (var_num, total), (cov_num, cov)):
            assert sum(v*base**r for r, v in enumerate(coeff)) == 2*Z*Z*value
        print(base, *(round(float(value), 5) for value in (v, w, cov, total)))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_products()
    check_recovery()
    check_tilt()
    print("n H sample empty j raw_ratio error_ratio | matched_through added_zeros weights stride prefix")
    for n, H in ((256, 32), (512, 48), (811, 64), (1024, 96), (2048, 128)):
        j = int(log(n))
        for name, hist in zip(('full', 'upper'), histograms(n, H)):
            result = witness(hist)
            print(n, H, name, hist[0], j, *ratios(hist, j), '|', *(result or ('none',)))
    halves(811, 32)
    halves(811, 64)
