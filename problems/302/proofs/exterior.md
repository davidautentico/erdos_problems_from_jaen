# Exterior omissions from sums and differences of primes

David Rosa · Erdős 302 · 22 December 2026 · Developed with OpenAI Codex (GPT-6)

A cover meets every reciprocal triple $x<y<z$ with $1/x=1/y+1/z$
in $[1,N]$. Its minimum size is $N-f(N)$. This note gives a
computer-assisted lower bound on the number of omissions **in a specified
region**. The implication for the full upper bound needs an additional
hypothesis about the inherited certificate.

## What can be reconstructed

[Supplement U](https://zenodo.org/records/25133152/files/Erdos302-Supplement.zip),
upper/README.md, reports approximately 6.87136 omissions per million from
rank improvements and 60.07653 per million after twelve proposed exterior
contributions. The difference is approximately 53.20517 per million.
The three rows of upper/outer_prime_bands.tsv belong to the separate
0.830073026093017 calculation. Neither this release nor the
[earlier version](https://zenodo.org/records/25125656) specifies the
twelve individual values or their vertices. Even exact knowledge of the
total would leave the intersections undetermined.

The following twelve groups are a replacement construction. They include
the earlier [prime paths](prime-paths.md). No proposed exterior credit
from the exploratory comparison is used.

## Regions and rows

Let $P=5003$, $L=160000$, $B=14000000$. Strip every prime power
through $P$ from a number to obtain its rough part. Let $A$ be the
vertices incident to any triple whose three rough parts agree, and
$D$ the vertices with at least two prime factors in $(257,L]$, counted
with multiplicity. We construct a set $E_N$ of vertices outside both.

Use primes $L<p<q\le B$ with $q<3p$. Put $h=2^k a$, where

* $1\le k\le12$ and $a=1$, or
* $1\le k\le4$ and $a$ is prime with $4\cdot2^k<a\le257$ and $hP<2B$.

Require $s=hr$ with $r>P$ prime. Take a sum row if $s=p+q$.
Otherwise consider a difference row with $s=q-p$ only when
$5p<3q$ and $2q<5p$. Apply these exclusions to differences.

1. Reject if $p+q$ has any allowed factorization $h'r'$.
2. Reject if $s-p$ is a prime in $(L,B]$.
3. For $h=2$ and $r>L$, reject if $2p-r$ or $2q-r$ is a prime in $(L,B]$.

Write $I(x)$ for the minimum possible maximum of an ordinary reciprocal
triple containing $x$, with value infinity if none exists. Choose $t$
from the odd labels of [the path note, section 2](prime-paths.md#2-new-vertices).
These have $I(t),I(2t)\ge6t$, are $P$-smooth, and have at most one
prime factor above 257. Require $I(ht)\ge3ht$ and, for $a>1$, every
prime of $t$ to be at least $a$. **When $r\le L$ require that $t$ be
257-smooth.** Choose $e=1$ or, only if $r>L$ and
$t$ is 257-smooth, a single prime in $(P,L]$.

Let $d$ have no prime divisor through $B$, subject to the relaxation
for the original progression rows below. Include all three vertices
$$
 ted\,\{pq,ps,qs\},\qquad q\max(p,s)\le N/(ted)<3sp.
$$
For sums, $1/(pq)=1/(ps)+1/(qs)$. For differences,
$1/(ps)=1/(pq)+1/(qs)$. The lower limit is exactly the largest entry
before scaling. A sum with $h=2$ has $p<r<q$ and is called a progression.
For every other row $r<p$, since $s<4p$ for sums with $h\ge4$ and
$s<3p/2$ for differences.

For progressions only, allow the [nested scales](combined.md)
with cutoffs 250000, 500000, 1000000, 2000000, 5000000 and $B$.
For cutoff $F$ use $q\le F$ and $d$ free through $F$, with its least
prime divisor at most the next cutoff if there is one. The least
divisor here means least prime factor, taking infinity for $d=1$.

The smooth labels are $t,ht,ht$. The respective block heights are
less than $3st/q,3ht,3ht$, and $3st/q<6t$ since $s<2q$.
Hence no vertex belongs to $A$. At most one of the factors of $t,e,r$
can contribute a prime in $(257,L]$, so none belongs to $D$.

## Collision audit

At an odd vertex the two least prime factors above $L$ are $p,q$.
The sum has precedence. In each possible $s$ the power of two is
unique and $r$ must be the sole prime factor above $P$. This recovers
the row, then the multiplier by division.

At an even vertex write $x$ for the endpoint $p$ or $q$. If $r\le L$
there is just one prime factor in $(L,B]$, namely $x$, and $r$ is
the only prime in $(P,L]$. Otherwise the two least prime factors above
$L$ give the pair $\{x,r\}$. This works also for progressions with
extra factors in $d$. Recover $k$ from the valuation at two. Put
$$
 R=2^k\min(x,r)/\max(x,r).
$$
For $a>1$ this is $s/(ax)<4/11<2/5$. For $a=1$ and $r<x$ it is
$s/x>2/5$, by the strict ratio restrictions. In a reversed progression
with $x<r$ it is $2x/r>1$ because $q<3p$. Thus $R$ decides whether
$a=1$. Otherwise $a$ is the least odd prime of the smooth label $at$.

Except for progressions the smaller prime is $r$. Once oriented, the
ratios $s/x$ distinguish the possible roles as follows.

| Row | $x=p$ | $x=q$ |
|---|---|---|
| Sum | $(2,4)$ | $(4/3,2)$ |
| Difference | $(2/3,3/2)$ | $(2/5,3/5)$ |

Each role determines the other endpoint. The only overlap of the
intervals is between a difference at $p$ and a sum at $q$, covered by
exclusion 2. A progression with the opposite orientation would need
the prime $2x-r$, covered by exclusion 3. Once the row is determined
the vertex determines $ted$, hence each factor by the prime ranges.
Of the progression scales only one cutoff can apply, determined by
the third prime factor above $L$ with multiplicity. This leaves precisely
the path interactions among progressions accounted for in the earlier
integration. All other rows are vertex-disjoint, including across scales.

## Integration

For each new row round its allowed interval for $ted/N$ inward on the
grid $1/U$, $U=10^{20}$. Its integer width is
$$
\max\left(0,\left\lfloor\frac{U}{q\max(p,s)}\right\rfloor
-\left\lceil\frac{U}{3sp}\right\rceil\right).
$$
For a fixed $k,a$ and choice of $r\le L$ or $r>L$, multiply the sum
of widths by $\rho(B)\sum_{t,e}1/(te)$ and divide by $U$, where
$\rho(F)=\prod_{\ell\le F,\ \ell\ {\rm prime}}(1-1/\ell)$.
Explicitly let $T$ be the labels before the restriction for $r\le L$,
and $T_0$ the 257-smooth ones in $T$. For $r\le L$ the reciprocal
weight is $W_0=\sum_{t\in T_0}1/t$. For $r>L$ it is
$\sum_{t\in T}1/t+W_0\sum_{P<\ell\le L,\ \ell\ {\rm prime}}1/\ell$.
This follows by periodic counting of $d$. The lists are fixed before
$N$ tends to infinity. For progressions use the alternating path integral
and the differences of Euler products from [the earlier proof](combined.md).
Each progression tier pays only its own scales. Products and weights are
rounded outward at precision $10^{-30}$ before exact rational accounting.

The [enumerator](../code/exterior.cpp) indexes admissible values of
$s/2$, checks uniqueness, then visits prime pairs. The [driver](../code/exterior.py)
tests incidence by enumerating divisors of the square as in the path note.
With $q\le B$, $s<2B$, products $3sp$ fit in signed 64 bits. Widths
and sums use signed 128-bit arithmetic. Even $B^2 U$ fits that range.

## Reproduction

From the problem directory with C++17 (including 128-bit integers)
and Python 3.9 or later, the first two Python commands are short checks.
The last regenerates all the integrals and bins.

~~~sh
c++ -O3 -std=c++17 code/exterior.cpp -o /tmp/exterior302
c++ -O3 -std=c++17 code/paths.cpp -o /tmp/path302full
python3 code/exterior_test.py /tmp/exterior302
python3 code/exterior.py --tables
python3 code/exterior.py /tmp/exterior302 /tmp/path302full
~~~

[The small test](../code/exterior_test.py) enumerates from $r$ rather
than the pair $p,q$. With $P=43,L=101,B=3200$ it also checks actual
vertex equality for several multipliers, deliberately including some
that fail the isolation tests. This is a finite diagnostic.
[The bins](../code/exterior.tsv) have columns $k,a$, difference flag,
$r>L$ flag, count and total width. [The path table](../code/integrals.tsv)
gives the cutoff and alternating integral numerator. All widths are in
units of $10^{-20}$. The quick arithmetic check trusts the two tables.

## Support needed for addition

Write $G$ for the credit on $E_N$ and $C_F=0.827549195312679$ for
the [earlier conditional calculation](frontier.md). A sufficient
condition for $\limsup f(N)/N\le C_F-G+\epsilon$ is that every cover
has at least $(1-C_F-\epsilon)N-o(N)$ omissions outside $E_N$.
Indeed its restriction to $E_N$ has at least $GN-o(N)$ omissions.
The two disjoint counts add.

In terms of section 1 of that calculation, let $A_H$ be the incident
vertices in blocks through height 17,800,000. Retain the rank and
arithmetic hypotheses and require the inherited outside count on
$[1,N]\setminus(A_H\cup E_N)$, allowing a loss of $\epsilon N$.
The earlier derivation then gives the sufficient condition above
because $A_H$ and $E_N$ are disjoint. In particular it would suffice
with zero loss if all inherited outside charges were supported in
$(A\cup D)\setminus A_H$. This is a stronger location requirement
than the one used in the earlier calculation. It has not been verified
for the [v0.4 draft](https://github.com/khanukov/erdos302/pull/29).
The stated scalar bound alone does not establish it.

Separately, [the November calculation](combined.md) gives an explicit
comparison under its own imported hypotheses. Keep only the coefficient
$C_*=0.830315171114684093$ on $A\cup D$. This permits subtracting $G$
directly because the new rows avoid that whole region. This comparison
replaces the entire earlier path credit, which is already included here.

## Numerical result

The sweep gives 31,975,195,373 nonprogression sums and 13,589,815,481
differences with positive rounded width, before label multipliers.
Here are the credits rounded down by group in units of $10^{-15}$.
The numbering is local to this construction.

| Group | Parameters | Credit |
|---:|---|---:|
|1|$a=1,k=1$, including paths|26,151,815,912|
|2|$a=1,k=2$|11,243,553,917|
|3|$a=1,k=3$|4,736,052,834|
|4|$a=1,k=4$|2,077,645,732|
|5|$a=1,k=5$|896,645,603|
|6|$a=1,k=6$|368,508,524|
|7|$a=1,k=7$|145,767,080|
|8|$a=1,k=8$|54,860,561|
|9|$a=1,k=9$|19,410,074|
|10|$a=1,10\le k\le12$|7,451,714|
|11|$a>1,k=1$|9,870,919,153|
|12|$a>1,2\le k\le4$|3,148,567,298|

Adding before rounding gives $G\ge0.000058721198407$.
This proves the exterior omission estimate independently of the
inherited ranks. Under the November hypotheses the resulting upper
bound is 0.830256449916278. Under the strengthened frontier hypotheses
with zero loss the upper bound is 0.827490474114272.

For the requested endpoint the exact allowance using the displayed credit is
$$
0.827495987423160-0.827549195312679+0.000058721198407
=0.000005513308888.
$$
Thus the target would follow if the inherited outside count survives
deleting $E_N$ with at most this loss in density. No such estimate
follows from the three band totals in Supplement U. The actual overlap
with the inherited charges remains unresolved.
