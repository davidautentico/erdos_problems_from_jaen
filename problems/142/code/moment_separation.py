"""Exact bounds for the D=64, h=1 core in moment-separation.md. Python 3.9+."""
from fractions import Fraction as Q
from math import factorial


def power(x):
    return Q(2)**x


D = 64
s = D**3
M = factorial(D)
m = s*M
b = (4*s-1).bit_length()
assert (16*D)**(D+2*b+2) == power(1060)
R = Q(D*m, 7)
assert 1 < R < power(320) and M > 320 and Q(8, 7)**6 > 2
# The full type, other type, and penalty for a full-to-empty change.
delta = power(-1310)
assert s >= 262100 and 6*s*power(-2621) <= delta
assert 100**1000 < 2**81 * 99**990 and 3**1000 <= 2**(18*s)
assert 2*17**2 < 28**2 and 7**5 > 2**14
assert power(1-23*s//100)+power(2-62*s//100) <= delta
assert 1+delta <= delta*power(1400) and 2*s >= 1400
x = 4*(1+3*M)**3*delta
assert x < power(-413) and M*delta < Q(1, 2)
nonempty = (1+2*M*delta)*(1+3*x/(1-x))
assert nonempty < 1+power(-400)
upper = 1+1/R+power(-400)
assert 2*(upper-1) < power(-312)
# One triple meeting both layers is repaired by deleting one of the core sites.
size = 3*m+(1+4*s)*3*m
assert size < power(340)
assert m >= 400
mixed = 2*power(-400)
one = Q(m, 7)/R + size*mixed
two = Q(m*(m-1), 2*49)/(2*R*upper)
assert one < Q(1, 63) and two > power(303)
print('D=64 h=1 core in [2^1060], deficit < 2^-312 bits')
print('all F1/F < 1/63, disjoint T(1,2)/F > 2^303')
