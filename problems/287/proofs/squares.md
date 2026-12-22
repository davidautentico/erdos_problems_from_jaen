# A limitation of adjacent prime-square exclusions

The [completion theorem](completion.md) leaves independent high-power
conditions coupled by adjacency. Here is a concrete conflict and an
estimate on how often this particular kind of conflict can occur.

## An exact local transition

The neighbours $1681=41^2$ and $1682=2\cdot29^2$ cannot occur in a
set of positive denominators with maximum $M\le5045$ whose reciprocal
sum is both 29-integral and 41-integral.

Indeed, at $41^2$ the available cofactors are among $1,2,3$.
Multiplication by $41^2$ and reduction modulo 41 require a zero
reciprocal subsum of these cofactors. No nonempty choice works,
since clearing 6 gives positive sums at most 11. At $29^2$ the
cofactors lie among $1,2,3,4,5$. Clearing 60 gives residues
$2,1,20,15,12$ modulo 29. A subsum including the second entry would
have to equal 29, and no subset of $2,20,15,12$ sums to 28.
Terms with smaller valuation disappear in each reduction.

Thus for $1682\le M\le5043$ the interval with first denominator
$\lceil M/3\rceil$ cannot pass both tests with gaps at most two.
For #287 itself this works through $M=5045$. If the minimum were at
least 1682 then all denominators would be composite. A prime in this
range has at most three multiples through 5045, so the same reduction
with cofactors up to three excludes it. The [exact check](../code/squares.py)
gives
$$
\sum_{1682\le n\le5045,\ n\ \mathrm{composite}}
\lceil 10^6/n\rceil=964618,
$$
so even all those composites cannot reach one. Hence the span
contains both sites. Other work already covers this finite range.
At $M=5046$, the cofactors from 2 through 6 sum reciprocally to
$29/20$. The [finite construction](../code/complete.py) realizes a
gap-two set starting at 1682 and passing every test through 80.

## Counting the available pairs

Let $X$ be large and $1\le L\le X$ an integer. The number of
quadruples with $1\le a,b\le L$, $p,r$ prime and

$$
a p^2-b r^2=1,\qquad a p^2\le X
$$

is $O(L^2+L\log X/\log\log X)$ with an absolute constant.
In particular, for $L=o(\log\log X)$ only $o(\log X)$ dyadic
intervals up to $X$ can contain such a right endpoint. A fixed
multiplicative enlargement of these intervals changes the count by
only a constant factor. Thus even allowing slowly growing cofactors,
these square pairs alone cannot furnish one obstruction in every
window $[M/e+1,M]$.

### Proof

Fix $a,b$ with a positive solution $a x^2-b y^2=1$ in integers.
Write $u=x\sqrt a+y\sqrt b$, so $u^{-1}=x\sqrt a-y\sqrt b$.
Choose the least such $u>1$ from positive solutions. This exists by
discreteness in bounded intervals. All other such numbers $v$ are
powers of $u$. Indeed multiplication by $u^{-2}=a x^2+b y^2-2xy\sqrt{ab}$
preserves the form, integrality of the coefficients, and norm equation.
Whenever the result is greater than one its two coefficients are
positive, as seen by adding and subtracting the reciprocal. Reduce
until $1\le w<u^2$. If $u<w<u^2$, then $u^2/w$ is another solution
strictly between 1 and $u$, impossible. Its coefficients are integral
because we multiply the conjugate of $w$ by $u^2$, which has the form
$c+d\sqrt{ab}$ for integers $c,d$. Thus $w=1$ or $w=u$.
The case $w=1$ requires $a=1$, since its coefficients would be
$1/\sqrt a$ and zero. These calculations are identities for the two
coefficients, even without any assumption of linear independence.

If $a=1$, even powers cannot give two primes. Squaring a positive
solution gives second coefficient $2xy$ with $x\ge2$. For any odd
exponent $t>1$, binomial expansion shows that the new coefficients
are multiples of $x$ and $y$, respectively, strictly larger than each.
Thus two primes require $x=y=1$, hence $a=b+1$. Also $t$ must be
prime, since a proper odd divisor greater than one would give an
intermediate solution with both coefficients greater than one.

There is at most one least positive solution per coefficient pair, and at
most $L$ pairs with $a=b+1$. Since $u\ge2$ and $u^t\le2\sqrt X$ for
the counted solutions, the prime number theorem or Chebyshev's bound
gives the claimed estimate.

This argument does not count first powers of primes, higher powers
with large residual cofactors, or conflicts involving several rows.

### Refinement for growing multipliers

For $2\le L\le\sqrt{\log X}$ the estimate improves to

$$
O\left(L^2+\frac{L\log X}{\log(2L)\log\log X}\right).
$$

Indeed the exceptional coefficient pairs have $a=b+1\ge2$.
Since $u\ge\sqrt a$, the eligible indices are at most
$2\log(2\sqrt X)/\log a$. The logarithm of this upper bound is
uniformly comparable to $\log\log X$ in the stated range.
Apply Chebyshev's bound and sum $1/\log a$ over $2\le a\le L$,
splitting at $\sqrt L$ to get $O(L/\log(2L))$. In particular the
count remains $o(\log X)$ for $L=o(\log\log X\log\log\log X)$.
For the last implication use the original bound if
$L<\sqrt{\log\log X}$ and the refinement otherwise.
