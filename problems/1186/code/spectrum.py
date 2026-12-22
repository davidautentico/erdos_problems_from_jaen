"""Integer certificate for the midpoint kernels in chains.md. Needs NumPy."""
import numpy as np

M = 2700
H = M // 2
Q = M * 90000
SHIFT = 284  # in units of 1/100000


def require(ok):
    if not ok:
        raise ArithmeticError("certificate check failed")


def kernel(h, reflected):
    """Q^2 times the left half or reflected right half of K_h/M."""
    require(h in (1, 2, 3))
    x = np.arange(1, M, 2, dtype=np.int64)
    y = 2*M-x if reflected else x
    a = np.minimum(x[:, None], y)
    b = np.maximum(x[:, None], y)
    d = b - a
    count = np.zeros_like(d)
    for i in range(4-h):
        count += (a*h >= i*d) & ((2*M-b)*h >= (3-h-i)*d)
    den = 80*M*M*h*h
    require(Q**2 % den == 0)
    return (Q**2 // den * 11) * count * np.maximum(0, 2*M*h - 4*d)


def check(A, label):
    require(np.array_equal(A, A.T))
    require(np.max(np.abs(A)) < 10**15)
    A[np.diag_indices(H)] += SHIFT * (Q**2 // 100000)
    # Floating point only proposes a triangular factor.
    L = np.linalg.cholesky(A.astype(float) - (Q**2 / 1000000)*np.eye(H))
    require(np.all(np.abs(L) < 30000000))
    B = np.rint(L).astype(np.int64)
    require(np.max(np.abs(B)) <= 30000000)
    # Even the sum of absolute products fits in int64 for each dot product.
    E = A - B @ B.T
    margins = [int(row[i]) - sum(abs(int(v)) for v in row) + abs(int(row[i]))
               for i, row in enumerate(E)]
    print(label, "minimum integer margin", min(margins), flush=True)
    require(min(margins) > 0)


if __name__ == "__main__":
    require(Q**2 % 100000 == 0)
    for sign in (-1, 1):
        def block(h):
            return kernel(h, False) + sign*kernel(h, True)
        b2 = block(2)
        check(b2.copy(), f"K2 sign {sign}")
        check(b2 + block(1) + block(3), f"total sign {sign}")
