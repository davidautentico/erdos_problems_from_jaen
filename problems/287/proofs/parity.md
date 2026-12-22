# Coordinating odd and even deletions in Erdős #287

David Rosa · Partial result

## 1. An exact residual test

Write $L=\log M$, $u=\log L$ and $D(t)=\operatorname{lcm}(1,\ldots,\lfloor t\rfloor)$.
Fix $a>1$, $C>0$ and take $M$ sufficiently large in terms of these
constants. Put
$$
m=\lceil M/3\rceil,\quad I=[m,M]\cap\mathbb Z,\quad
F=L^a,\quad V=M/F,\quad U=M/F^{12}.
$$
Call the nondivisors of $D(V)$ in $I$ high sites. Fix their inclusion
bits arbitrarily, respecting both endpoints and never omitting
consecutive integers. All other sites are provisionally present.
Write $\sigma(A)=\sum_{n\in A}1/n$.

For a prime power $q=p^f\in(U,V]$, let $J=M/q$. Count the integers
$j$ satisfying all four conditions
$$
m<qj<M,\qquad p\nmid j,\qquad P^+(j)>L,\qquad
qj-1, qj+1\text{ are not prescribed omissions}. \tag{1}
$$
Here $P^+$ is the largest prime factor, with $P^+(1)=1$.
Both odd and even sites $qj$ are allowed. Call $q$ deficient if the
count is less than $2J/\sqrt u$.

**Theorem.** Suppose there are at most $L^C$ deficient powers.
One can specify a divisor $E$ of $D(V)$ from the high bits alone,
with
$$
D(M/L^{C+12a+2})\mid E,\qquad
\#\{n\in I:n\mid D(V),\ n\nmid E\}\le 4 L^{C+12a}.
$$
Then the following are equivalent.

1. There is a set with the given bits, endpoints $m,M$, gaps at
   most two and reciprocal sum one.
2. On the additional nondivisors of $E$ one can choose bits preserving
   the endpoints and avoiding adjacent omissions such that, including
   every divisor of $E$ in $I$ to form $A_0$, one has
   $E\sigma(A_0)\in\mathbb Z$.

In fact for every assignment in 2 satisfying the combinatorial
conditions, even without the modular test, the attainable sums include
$$
(\sigma(A_0)+E^{-1}\mathbb Z)\cap[0.99,1.01]. \tag{2}
$$
With no deficiencies take $E=D(V)$, so there is no further search.
The extra search in general is finite and can be exponential in
the number of additional sites. The bound concerns those sites,
not the number of original high bits.

Necessity follows because adding back any missing divisors of $E$
does not affect integrality after scaling by $E$. We prove (2) below.
The theorem also applies to the all-included high assignment without
assuming any modular cancellation. It does not assert that a high
assignment passing the tests exists.

**Obstruction for a fixed assignment.** If the high tests pass but
there is no completion, at some level almost every interior multiple
with $p\nmid j$ and $P^+(j)>L$ is next to a prescribed omission.
The total exceptions are at most $2J/\sqrt u$. For odd $q$ this
applies simultaneously to both parities, including the sites outside
the earlier correction band. For powers of two all multiples are
even. Section 2 explains the smooth-number exclusion.

For clarity, without the neighbour condition there are
$\gg_a J$ eligible sites at every original level. Choose
$\epsilon>0$ with $1+2\epsilon<a$, and take prime divisors
$r\ne p$ in $[L^{1+\epsilon},L^{1+2\epsilon}]$. In
$(J/2,3J/4)$ there are $\gg J/r$ multiples of each such $r$
coprime to $p$, by elementary counting. Sum by Mertens and use
the bounded number of such divisors of $j\le L^{12a}$. For odd
$q$ the same argument works separately in each parity. In
particular the all-included assignment has no deficiencies.

## 2. A sharp density threshold for modular reciprocal sums

Here $L^a\le J\le L^b$ for any fixed $b\ge a>1$, $p\le M$ is
prime and $1\le h<p$. Fix $\eta>0$ small enough that
$a(1-2\eta)>1$ and $\eta<\min(1/10,1/(2b))$. For $p\nmid j$ write $a_j$
for the centred residue of $h/j$ modulo $p$.

**Lemma.** Uniformly in $p,h$ there are only
$$
O_{a,b,\eta}(J\log u/u) \tag{3}
$$
integers $1\le j\le J$ with $p\nmid j$, $P^+(j)>L$ and
$|a_j|\le p/(4J^\eta)$.

This strengthens the energy step in the [repair argument](repairs.md).
As in [Chen, Lemma 7.1](https://hexagonmath.org/pdf/2611.01291v1)
we compare integer lifts of small residues. We count the exceptional
positions in the entire interval, without fixing a rectangle first.

**Proof.** Write $v=\log J\asymp_{a,b}u$. We may insist on a prime
factor greater than $R=L v^8$. Otherwise some prime in $(L,R]$
divides $j$, costing $O(J\log u/u)$ by the prime reciprocal estimate
(or by dyadic summation with the prime number theorem).
We may also insist that $j$ has a prime divisor $s$ in
$[v^{16},J^\eta]$. Here is a sieve justification for this second
discard. Use the [arithmetic large sieve, Theorem 0.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
in $[1,J]$ with bound $Z=J^{1/3}$ and the excluded class zero at
each of these primes. The untruncated denominator is
$\prod_s(1+1/(s-1))\gg_\eta v/\log v$. Under its normalized weights
the expected log of the squarefree product is
$\sum_s(\log s)/s\le(\eta+o(1))v$, so at least half the weight
lies below $Z$. The cost is $O_\eta(J\log v/v)$.

Split the $s$ range into $O(v)$ dyadic pieces $[S,2S)$, truncating
at the ends. For a fixed piece write $j=xs$, $x\le J/S$.
Since $s\le J^\eta\le L^{1/2}<R$, $x$ has a prime factor
greater than $R$.

For fixed $x$, all the counted columns have
$s a_{xs}=b_x$ for the same integer $b_x$, since these integers
are congruent modulo $p$ and have magnitude at most $p/4$. Thus
$$
x b_x=h+k_xp,\qquad |k_x|\le 2J .
$$
Each counted column prime divides $h+k_xp$. For distinct values
of $k_x$, the corresponding sets of possible column primes intersect
in at most $O(v)$ elements, since each common prime divides the
nonzero difference of the two values and is different from $p$.

Put $w=v^{-3}$. Those $x$ having fewer than $wS$ counted columns
contribute $O(wJ)$ pairs in the piece. Among the others there are
$O(1/w)$ distinct values of $k_x$. Indeed take one representative
per value. If there were $\lceil4/w\rceil$ representatives, their
sets of column primes would have union of size at least
$4S-O(v/w^2)>2S$ by pairwise subtraction, since $S\gg v^{16}$.
This is impossible.

For each of those values the nonzero integer $h+kp$ has log size
$O(L)$. It has $O(L)$ prime divisors, and every corresponding $x$
is divisible by one of them exceeding $R$. Hence there are at most
$O(LJ/(SR))$ such $x$ per value. Even counting $2S$ columns each,
this costs $O(JL/(wR))$ in the piece. Summing both costs over
$O(v)$ pieces gives $O(J/v^2)$, proving (3).

**Consequence.** For any fixed $c>0$, any set of at least
$cJ/\sqrt u$ integers $j\le J$ coprime to $p$ with $P^+(j)>L$
gives all residues by subset sums of $1/j$ modulo $p$. In fact
at every nonzero frequency the energy
$\sum_j (a_j/p)^2$ is $\gg_c J^{1-2\eta}/\sqrt u\gg L^{1+c'}$
for some $c'>0$. Independent fair subset bits therefore have total
nonconstant Fourier magnitude at most $M\exp(-\Omega(L^{1+c'}))$
by the cosine bound. Fourier inversion gives relative error $o(1)$
from the uniform law at every residue.

**Sharpness for unrestricted sets.** For prime $p\to\infty$ take
$M=p$, $J=(\log p)^a$. Among subsets of $[1,J]$ whose reciprocal
subset sums miss a residue modulo $p$, the largest size is
$$
(\rho(a)+o(1))J, \tag{4}
$$
where $\rho$ is the Dickman function. The upper bound follows from
(3), its consequence and [Dickman's theorem](https://math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Smooth_Numbers-Computational_Number_Theory_and_Beyond-Granville.pdf).
For the lower bound take all divisors of $D(L/2)$ through $J$.
Their number is $(\rho(a)+o(1))J$. Indeed the count of $L/2$-smooth
integers has that asymptotic by continuity and squeezing between
fixed exponents. The loss from higher prime powers above $L/2$ is
$o(J)$ by convergence of the sum of their reciprocals. Multiplying
all sums by $D(L/2)$ puts them in the integer interval
$[0,D(L/2)(1+\log J)]$, of length $p^{1/2+o(1)}<p-1$ by the prime
number theorem. The multiplier is a unit. This establishes (4)
and also shows that residue-missing sets within $o(J)$ of the extremum
differ from
the $L$-smooth integers by $o(J)$ sites. This sharpness concerns
arbitrary sets of cofactors, without the adjacency conditions.

## 3. Enlarging the list of prescribed levels

Take $B=C+12a+2$, $K=L^B$, $W=M/K^{12}$. Work with all prime
powers $q$ in $(W,V]$, so that $F\le J_q=M/q<K^{12}$. Call (1)
with the original high bits the initial list at $q$. We first
check that every level in $(W,U]$ has an initial list of size
$\gg_{a,C} J_q$, so we can use the deficiency rule unchanged
throughout $(W,V]$.

Write $J=J_q\ge F^{12}$. For distinct primes $r,s,t$ other than
$p$ in $[F^{1.1},F^{1.2}]$, count $j$ in $(J/2,3J/4)$ such that
$$
r\mid j,\qquad s\mid qj-1,\qquad t\mid qj+1,\qquad p\nmid j.
$$
Insist that the two neighbour divisibilities are exact to exponent
one. Such $j$ qualify because $r>L$ and a neighbour with an exact
prime divisor greater than $F$ of this size cannot have a
prime-power part above $V$. A different such part would leave
cofactor greater than $F$, and the designated prime itself is
below $V$.

For each triple there are $\gg J/(rst)$ choices by CRT. Excluding
multiples of $p$ loses at most half up to rounding, and excluding
the square divisibilities costs $O(J/(rs^2t)+J/(rst^2)+1)$.
Thus the total count with multiplicity is $\gg J$ by Mertens.
Its second moment over $j$ is $O(J)$. Indeed for two triples the
congruences are either inconsistent or give one class modulo the
product of the distinct primes involved, of size at most $F^{7.2}$.
The count is at most a constant times $J$ divided by that product.
Group by the finitely many coincidence patterns and sum using
$\sum_{F^{1.1}\le r\le F^{1.2}}1/r=O(1)$ over primes. Cauchy–Schwarz
proves the asserted distinct count.

### A sparse graph on any polylogarithmic set of levels

A site in $I$ has at most one maximal prime-power part above $W$.
A site $qj$ of (1) has exactly that part $q$. On any set of powers
in $(W,V]$ draw a directed edge $q\to Q$ for each site of the
initial list at $q$ adjacent to a site with maximal part $Q$.
Write the edge as
$$
qj+\epsilon=Qh,\qquad \epsilon=\pm1.
$$
Each ordered pair supports at most one such edge since $q>2K^{12}$
and $h\le K^{12}$, by eliminating $Q$ from two putative hits.
For any fixed $D_0>0$ and all sets $S$ of at most $L^{D_0}$ levels,
the number of internal directed edges satisfies
$$
e(S)\le \frac1{4\sqrt u}\sum_{q\in S}J_q. \tag{5}
$$

To see this, suppose the opposite and repeatedly remove a vertex
of total degree at most $J_q/(4\sqrt u)$. A nonempty subgraph
remains. Make two copies of its vertices, tails and heads, and
transfer edges from tails to heads. The edge count is greater than
the sum of the weights $J_q/(8\sqrt u)$ on the copies. Peeling
again at these weights leaves a nonempty bipartite graph with
degree greater than $J_q/(8\sqrt u)$ at every remaining copy.

We adapt the [walk argument](repairs.md#4-why-a-conflict-graph-must-be-large).
Start at one tail and walk $n$ pairs of steps, forward and back,
where $n>D_0+1$ is a fixed integer. Each forward step has slope
$j/h$, each reverse step $h/j$. At a forward step remember one
prime divisor greater than $L$ of $j$, using a fixed rule. Insist
that the remembered primes are distinct and never occur in any
slope denominator.

Here are the costs of these restrictions. At a tail avoid $j$
divisible by any earlier remembered prime or by any prime above
$L$ dividing an earlier denominator. There are $O_{B,n}(1)$ such
primes, as every coefficient is at most $L^{12B}$. Also avoid $h$
divisible by an earlier remembered prime $r$, which requires
$qj\equiv\pm1\pmod r$. The new remembered prime cannot divide
$h$ since $(j,h)=1$. At a head exclude return edges with $j$
divisible by any remembered $r$, using $Qh\equiv\pm1\pmod r$.
At either copy with label $d$ the cost is $O_{B,n}(J_d/L+1)$
since each cofactor on that side occurs on at most two edges.
This last fact uses uniqueness of the maximal part at the opposite
site. The cost is negligible compared with the degree.

Choose uniformly among remaining edges at each step. The product
of slopes differs from the ratio of last to first label by relative
error $O_n(1/M)$, since each step compares consecutive sites in
$I$. All slope products have numerators and denominators at most
$L^{24Bn}$. Distinct ones have relative separation at least
$L^{-48Bn}$, so the two endpoints determine the product.
Each remembered prime divides its reduced numerator. For any
fixed possible endpoint there are only $O_{B,n}(1)$ such prime
divisors above $L$. At every forward step, conditional on the
history, the probability of choosing one of them is
$O_{B,n}(\sqrt u/L)$ by counting multiples among $j\le J_q$.
The probability of that endpoint is at most
$(O_{B,n}(\sqrt u/L))^n$. Summing over at most $L^{D_0}$ endpoints
gives $o(1)$, a contradiction. This proves (5).

### The closure rule

Mark the deficient levels. Whenever marking a power, also mark all
higher powers of its prime up to $V$. Then repeat the following
operation until it no longer applies. If an unmarked $q$ has fewer
than $J_q/\sqrt u$ sites on its initial list after excluding all
sites adjacent to any site whose **maximal** prime-power part
is marked, mark $q$ and its higher powers. In particular a site
with a higher part above $V$ keeps its original high bit.
For definiteness take the smallest eligible $q$ at each step.

For a marked set $S$ write $T(S)=\sum_{q\in S}J_q$. Initially
$T(S)\le 2L^{C+12a}$ by the geometric series for each prime.
At a later operation the new $q$ has at least $J_q/\sqrt u$
edges to the previous marked set. The total new weight, including
higher powers, is at most $2J_q$. All charged edges are distinct.
Thus after any number of operations to which (5) applies,
$$
T(S)\le 2L^{C+12a}+2\sqrt u\,e(S)
\le 2L^{C+12a}+T(S)/2.
$$
Use $D_0=B$ in (5). The bound $T(S)\le4L^{C+12a}$ remains valid
throughout. Indeed the first step crossing that bound would still
have fewer than $L^B$ vertices, as a step adds at most $O(L)$
powers. In particular every marked $q$ exceeds $M/K$.

Set $E=D(V)/\prod_{p^f\in S}p$. Upward closure means the new
nondivisors are precisely the sites whose maximal prime-power part
is marked. Their count is at most $T(S)$, and $D(M/K)\mid E$.
If there were no deficiencies then the set stays empty. At every
unmarked level at least $J_q/\sqrt u$ qualifying sites remain,
with both neighbours clear even if every marked site is treated
as forbidden.

## 4. Simultaneous selection without adjacent deletions

Fix any allowed assignment on the nondivisors of $E$. Use
[the grid construction](mandatory.md) with $K=L^B$ to prepare
the levels through $W=M/K^{12}$. Its deletions are even. We
need to preserve room for new odd deletions. The following
modifications specify which neighbours must be protected.

**Starting sites.** In Section 1 of that proof take
$N=\lceil K^{40}\rceil$, $T=K^9$. Avoid every neighbour with a
prime-power part above $W$, even if it is currently present.
For prime parts the cofactor bound becomes $K^{12}$. This only
changes fixed powers of $L$ in the sieve with fixed list size,
as in [the earlier lifting proof](rows.md#4-a-sufficient-condition-for-exact-lifting).
For proper powers at most $O(K^{12}\sqrt M)$ multiples occur.
Each forbids at most two dilations per starting candidate, so
even over $N$ possible candidates their cost is $o(M/N)$.
This protects both the residue and extra width lists.

**Later low levels.** For $T<d\le W$ use the rectangles from
Sections 2–4 of the grid construction, with the exact exponent-one
protection on both sides from the lifting proof. Thus neither
neighbour has a prime-power part above $M/K$, which protects
against all prescribed holes. At each visited power the rectangle
has $\asymp K^6$ rows, each with at most 100 sites. They are
distinct even sites dividing $D(W)$. We may discard up to one
percent of the surviving rows in each quarter before the Fourier
argument. Indeed at least $0.99(2/3-o(1))$ of the original
progression in the first quarter would remain. If 90 percent of
these were quiet, more than half the original progression there
would be quiet, exceeding the quarter proportion required in the
factorial bound. The last three quarters would still supply more
than twice as many sites as the first. Thus both the energy and
width bounds survive.

**Both parities at the unmarked levels.** Independently flag each
remaining qualifying site of each unmarked level in $(W,V]$ with
probability $10^{-6}$. Keep a flagged site only if neither adjacent
site is flagged. Sites on different levels are distinct, and on
any given level their distances exceed two. Consequently the
retention indicators on that level are independent, with individual
probabilities at least $10^{-6}(1-10^{-6})^2$. Except with
probability $\exp(-\Omega(J_q/\sqrt u))$, the retained count
is at least $10^{-7}J_q/\sqrt u$ by Chernoff's inequality.

Discard a row of a low rectangle if any of its sites has a flagged
neighbour. The loss probability for an individual row is at most
$200\cdot10^{-6}$. In one quarter two row events can depend on
one another only through a common neighbouring site. Each row
shares such a site with at most 200 other rows by distinctness.
Colour this dependency graph greedily with 201 colours. Within
a colour the loss indicators are independent. If the total loss
in a quarter of size $n$ exceeds $0.01n$, at least one colour
exceeds its expected loss by $0.009n/201$ or more. Hoeffding's
inequality bounds the probability by $201\exp(-\Omega(n))$.

Both failure estimates sum to $o(1)$ over all levels, since
$K^6\gg L^2$ and $J_q/\sqrt u\ge L^a/\sqrt u\gg L^{1+c}$
for some $c>0$. Fix a successful outcome. The retained sites
are pairwise nonadjacent, have no prescribed hole as a neighbour,
and do not adjoin any low correction that will be used.

**Attaining a target.** Fix $z$ in (2). Initially
$E(\sigma(A_0)-z)$ is integral. Visit unmarked levels $q=p^f$
above $W$ in decreasing order. With current modulus $E'$ and sum
$\sigma$, make $E'(\sigma-z)$ zero modulo $p$ by deleting a
subset of the retained sites $qj$ of this level. In fact $q$ is
the current $p$-part of $E'$, $p\nmid j$, and $j<K^{12}<W$.
Thus $qj\mid E'$ and $E'/(qj)$ is a fixed unit times $1/j$
modulo $p$. Section 2 gives the needed coverage with $b=12B$.
Replace $E'$ by $E'/p$. The sets are disjoint, and the neighbour
protections persist regardless of the deletion choices.

This leaves $\sigma-z$ on the grid with denominator $D(W)$.
All original and subsequent holes so far have a prime-power
part above $W$. Their number is $o(M)$ by the prime reciprocal
estimate and the convergent sum of reciprocals of proper powers.
Thus $\sigma=\log 3+o(1)$. The protected low construction gives
an interval of deletion weights on the $D(W)$ grid with both
ends $o(1)$ and width $\gg K^{13.5}/(M\log K)$. As in
[the final enlargement](mandatory.md#4-joining-the-levels), add
all unused even interior divisors of $D(W)$ below $M/2$, skipping
neighbours of **all** holes so far. The skipped neighbours cost
$o(1)$ in mass. The added mass is
$\tfrac12\log(3/2)+o(1)$, and each weight is smaller than the
width. This covers $\sigma-z$, which lies between
$\log3-1.01+o(1)$ and $\log3-0.99+o(1)$. This proves (2).

## 5. Finite tests of a single parity switch

The [checker](../code/parity.py) imposes modular equations on
selected prime rows, the endpoints and the gap clauses. Other sites
are included. On the lower rows, outside the band
$0.35M<n<0.48M$, only even sites may be omitted. Inside the band
keep one integer $c$ as a buffer and allow even deletions to its
left and odd deletions to its right, or the reverse. Only the gap
and endpoint conditions restrict parity on the high row.
These tests impose neither sum one nor the large-$M$ thresholds.

* In the [three-row example](repairs.md#5-what-can-go-wrong-with-individual-repair-tests)
  at $M=339128$, exactly 2,370 of 44,087 positions work in the
  even-then-odd order, namely $148433\le c\le150802$. None works
  in the reverse order. Allowing either parity throughout the band
  gives 58 assignments.
* At $M=16974$, with high prime 1997 and lower prime 599, neither
  order works for any of the 2,207 buffers. With both parities
  allowed there is one solution. It omits every high multiple and
  the lower multiples with cofactors $11,12,13,14,16,24,26$.
  The first three are in the band, with parities odd, even, odd.
  No single switch can permit this pattern.

The program checks each interval of equivalent buffers by enumerating
modular solutions and comparing with the row solver. It also computes
small exact instances of the extremal problem (4) by branching on
cofactors. These numerical examples are independent of the proof.

## 6. Limit of the reduction

The theorem leaves the high bits to be found. Even for a fixed choice,
the [earlier sieve estimate](dilations.md#3-counting-the-levels-that-may-fail)
allows $O_a(M\exp(-c_a L/\log L))$ levels with a positive fraction
of high contacts. This is much larger than $L^C$ for every fixed
$C$. The fixed-length walks in (5) establish sparsity on sets of
polylogarithmic size. Extending them without controlling the sizes
of the rational products loses the separation of different products
at the same endpoints. The examples concern subsystems only. No
uniform exclusion in the finite range left by
[Peng's preprint](https://hexagonmath.org/pdf/2612.00039v1)
or counterexample to #287 follows.
