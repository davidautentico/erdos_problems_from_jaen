"""Exact bounds for the D=64 core in small-maximum-obstruction.md."""
from fractions import Fraction as Q
from math import factorial


def power(x):
    return Q(2)**x


D = 64
s = D**3
M = factorial(D)
m = s*M
B = 2**30
threshold = 2**250
assert (16*D)**(D+2*(4*s-1).bit_length()+2) == 2**1060
assert 2**313 < m < 2**314 and B < M
# The width inequalities and type counts are checked using only integers.
assert Q(8, 7)**6 > 2 and 7**5 > 2**14 and 2*17**2 < 28**2
assert 100**1000 < 2**81 * 99**990 and 3**1000 <= 2**(18*s)
assert 2*s+1 < Q(14*s, 5)-2 and Q(14*s, 5)-2 > Q(3*s, 2) + 3
e = power(-1310)
assert 6*s*power(-2621) <= e and s >= 262100
# Here 2^p_i > 7^s/4. The exponent bounds use (17/28)^s and 2^2.18s/7^s.
assert power(2-23*s//100) + power(3-62*s//100) <= e
assert (1+e) <= e*power(2*s)
# Mixed strings, using 2^(B/M) < 2 for the weighted sum.
ratio = 8*(1+3*M)**3*e
assert ratio < power(-412) and M*e < Q(1, 2)
nonempty = (1+2*M*e)*(1+3*ratio/(1-ratio))
assert nonempty < 1+power(-400)
assert B >= 400
z = 1-Q(4*B, m)
assert 0 < z < 1
# Bernoulli gives z^threshold >= 1-threshold*(1-z).
weighted = nonempty + power(-400)
lower = 1-threshold*(1-z)
assert lower > 0 and weighted / lower < 1+power(-27)
# Union bound for the U+V sample to block all sites in T.
assert Q(3, 4)**3 < Q(1, 2)
assert 3*m*power(-(s//3)) < power(-400)
print("D=64 core in [2^1060], B=2^30")
print("2^Delta Pr(Phi=0) > 1-2^-400")
print("2^Delta Pr(M_1 < 2^250) < 1+2^-27")
