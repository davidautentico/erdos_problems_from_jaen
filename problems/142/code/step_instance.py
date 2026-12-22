"""Integer bounds for Section 6 of step-obstruction.md. Python 3.9+."""
from fractions import Fraction as Q
from math import factorial


def pow2(exponent):
    return Q(2)**exponent


d = 64
s = d**3
m = factorial(d)
b = (4*s-1).bit_length()
assert (16*d)**(d+2*b+2) == 2**1060 and m < 2**296
assert Q(8, 7)**6 > 2 and s >= 6 and m > 6
# Raise h_2(1/100) < 81/1000 to the equivalent integer inequality.
assert 100**1000 < 2**81 * 99**990
assert 3**1000 <= 2**(18*s)
delta = pow2(-1310)
assert s >= 2621*100 and 6*s*pow2(-2621) <= delta
assert 2*17**2 < 28**2 and 7**5 > 2**14
# Round the two exponents up, using (17/28)^s < 2^(-s/2)
# and 7^s > 2^(2.8s).
assert pow2(1-23*s//100) + pow2(2-62*s//100) <= delta
assert 1+delta <= delta*pow2(1400)
assert 2*s >= 1400
x = 4*(1+3*m)**3*delta
assert x < pow2(-413) and m*delta < Q(1, 2)
assert (1+2*m*delta)*(1+3*x/(1-x)) < 1+pow2(-400)
upper = 1+Q(1, 64)+pow2(-400)
assert upper**1000 < 2**23
assert s*m > 7*128*upper*2**304
print('D=64: core in [2^1060], deficit < 23/1000 bits, G1/F > 2^304')
