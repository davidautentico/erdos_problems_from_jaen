# Common prime divisors of competing reciprocal sums

David Rosa · Partial result for Erdős #287 · 23 December 2026

## 1. The three numerator lists

Suppose distinct denominators in $[m,M]$, with $m>1$, give sum
one. For each prime $p>\sqrt M$ form the row of sites $jp$ with
$j\in J=[\lceil m/p\rceil,\lfloor M/p\rfloor]$. Multiplication by
$p$ and reduction modulo $p$ show that the set $S$ of selected
cofactors must have
$$
 v(S):=\sum_{j\in S}1/j\equiv0\pmod p.
$$
Call such a set a witness. To avoid a gap of at least three, each
omission forces its immediate neighbors inside the span to be
included. In the row, write $P$ for the pinned cofactors requiring
inclusion. For distinct $a,b\in J\setminus P$ put
$$
 X=\{v(P)+v(E): E\subseteq J\setminus(P\cup\{a,b\})\},
 \qquad
 A=X+1/a,\quad B=X+1/b,\quad C=X+1/a+1/b .
$$
A hit means $p$ divides a reduced numerator in the list. Separate
support for $a,b$ with no joint support is exactly a hit in each of
$A,B$ and none in $C$. Equivalently take the gcd of the two products
of numerators for $A,B$ and strip the primes in the third product.
Call the conflict **separated** if the two sets of hitting rational
values are disjoint. The pinned contribution cancels when comparing
a value in $A$ to one in $B$. It must be kept for the actual hits.

Write $L=\log M$, $u=\log L$, and $s(E)=\log|\{v(S):S\subseteq E\}|$.
Put $s(n)=s([1,n])$, $b_*=\min\{n:s(n)\ge L\}$ and $W=b_*/L$.
All intervals of sites or cofactors are restricted to integers.

* At heights through any fixed multiple of $b_*$, outside at most
  $M^\epsilon$ primes, every separated conflict requires changes at
  $\gg_\epsilon L$ sites between **any** two opposing witnesses.
  The implicit constant also depends on the height multiplier.
  In the reduced row system, almost all of these changes can be
  required to occur away from every contact, with the larger
  exceptional set of $o_N(M/L^N)$ primes in §4.
* There is a band of heights comparable to $b_*$ in which almost
  every prime admits $\gg L^2$ separated pairs under varying pins
  drawn from a fixed pool of $O(L)$ sites. In the same rows all
  actual contacts of the reduced system can be satisfied together.
  A variant allowing additional pins attains distance $\Theta(L)$.
* For $m\le M/2$ and $M/p\le D b_*$ with fixed $D>2$, outside
  a negligible set of rows,
  $s(J)\ge(1+\eta)L$ leaves very few missing residues even after
  any $u^5$ prescribed bits. Above $(2-\sigma)L$ no residues are
  missing for some absolute $\sigma>0$. Sections 7–8 give the
  bounds and the problem with applying the first estimate at zero.

These results limit an approach to the
[long-path problem](propagation.md#7-limitation). They do not decide
whether gap two can hold for a representation of one.

## 2. Bounded blocks and a small remainder

For fixed $D>0$ take $n=\lfloor D b_*\rfloor$. By
[the entropy estimates](rows.md#1-entropy-estimates-and-short-rows),
$$
 s(n)=(D+o(1))L,\qquad u/(\log u)^2\ll W\ll u.
$$
We use the terminal decomposition of P. Chen,
[Optimal entropy extraction and exact absorption capacities of rational sumsets](https://hexagonmath.org/pdf/2611.01299v1),
§§1–3, building on his
[recursive entropy argument](https://hexagonmath.org/pdf/2611.01291v1).
Here are details of the version we need.

For every fixed $\delta>0$ one can partition $[1,n]$ into blocks
of size at most $K=K(\delta)$, called terminal blocks, and one
remainder $R$ with $s(R)\le\delta s(n)$. Equality of two rational
sums forces equality on every block separately and on $R$.
Thus the entropies add. The terminal union $U_0$ has at most
$Ks(n)/\log 2$ sites.

Indeed, at a node consisting of a dilate of $[1,t]$, stop if
$t\le K$. Otherwise remove the dilation for the calculation.
Split off the children $r[1,\lfloor t/r\rfloor]$ for primes
$4t/\log t<r\le t$. They are disjoint. Any equality restricts
to each child by multiplying by $r$ and reducing modulo $r$.
The signed cofactor sum on clearing its lcm has magnitude at
most $t^{1/4+o(1)}<r$ by the prime number theorem. The leftover
sites at this node have entropy at most $C_1 t/\log t$. Their
log lcm is bounded by the prime contribution through $4t/\log t$
plus $O(\sqrt t\log t)$ for higher powers, and the sums lie
between zero and $1+\log t$.

Combine the leftovers from all nodes into $R$. To prove the
entropy bound by induction, choose a fixed $J_0$ with
$$
 \sum_{j\le J_0}\frac{s(j)}{j(j+1)}>2C_1/\delta .
$$
This is possible since the primes alone give $s(j)\ge\pi(j)\log 2$.
Choose $K\ge J_0$ so large that for every $t>K$ all primes in
$(t/(j+1),t/j]$ for $j\le J_0$ give children, and the combined
entropy of these children exceeds $C_1t/(\delta\log t)$ by the
prime number theorem. They are terminal. Their entropy times
$\delta$ pays for the current leftover. Induction bounds the
remaining cost by $\delta$ times the combined entropy of the
other children. The entropy of a union of disjoint sets is at
most the sum of their entropies, which suffices for this induction.
The asserted equality property follows down the tree, and subtracting
the terminal sums gives the equality on $R$.

## 3. A distance bound uniform in the pins

Fix $D>0$ and $0<\epsilon<1$. There is $\lambda>0$ such that
for sufficiently large $M$, apart from at most $M^\epsilon$
primes $p>\sqrt M$, the following hold simultaneously.

1. If $S,S'\subseteq[1,n]$ have distinct rational sums congruent
   modulo $p$, their rational sums differ on at least $\lambda L$
   terminal blocks.
2. In every interval $J\subseteq[1,n]$ a nonempty witness meets
   at least $\lambda L$ terminal blocks and omits at least one
   site of $J$ in each of at least $\lambda L$ terminal blocks.

Choose $\delta$ so that $s(R)\le\epsilon L/8$ and let $A_0 L$
bound the number of terminal sites. For (1), count possible signed
differences with fewer than $\lambda L$ changed block values. The
number is bounded by
$$
 e^{2s(R)}\sum_{0\le i\le\lambda L}
     \binom{\lceil A_0 L\rceil}{i}3^{Ki}.
$$
Each block of unchanged value contributes exactly zero regardless
of the masks. The sum is at most $e^{\epsilon L/4}$ for sufficiently
small fixed $\lambda$, by $\binom{N}{i}\le(eN/i)^i$ for $i>0$.
Clearing the lcm through $n$ gives an integer of log absolute size
$O(n)$ for every nonzero difference. Thus it has $O(n/L)$ prime
divisors above $\sqrt M$. This proves (1) with room to spare.

Comparison to the empty set gives the first half of (2). For
the other half fix $J$ and count sums agreeing with the full
selection on all but at most $\lambda L$ terminal blocks, with
arbitrary choices in $R\cap J$. The same bound works, now with
$e^{s(R)}$ in front. Positivity identifies full selection on each
block by its value and excludes zero rational sum for a nonempty
choice. Even the $O(n^2)$ intervals and the divisor factor together
keep the total exceptional count below $M^\epsilon$.

In particular (1) applies to separated conflicts. In fact, if
$a,b$ lie in different parts of the partition (counting $R$ as
one part), every conflict is separated. Otherwise two equal hitting
values would allow us to replace just the part containing $b$ in
the first witness by that of the second, retaining every pin and
including both contacts. This would give a hit in $C$. The same
replacement inside a single part localizes an equal-value exchange
when both contacts lie there.

## 4. Which sites can a neighbor request?

Work in the reduced system of
[the fixed-row argument, §7](closure.md#7-a-shorter-cutoff-at-the-entropy-scale)
for $2\le m\le M/2$. It retains prime rows of height $M/p<C_0 b_*$
and exceptional rows with $o_N(M/L^N)$ sites for every fixed $N$.
We may include all prime rows of height at most $L^2$ when
upper bounding contacts with the first group. A contact is a
site adjacent to another row site. Count endpoints as two extra
possible requests. We consider the rows of height at most $D b_*$
even if some of them have been released.

Except for $o_N(M/L^N)$ primes for each fixed $N$, at most $u^5$
sites of each such row can receive requests. Count neighbors
throughout $[1,M]$ so that the estimate for prime neighbors is
uniform in $m$. Neighbors of exceptional sites cost at most twice
the number of those sites, since a site has at most one owner
among primes above $\sqrt M$.

Here is the sieve estimate for prime neighbors, following
[the contact count](closure.md#bounding-the-sites-on-exceptional-rows).
If the bound fails without exceptional neighbors then for some
fixed sign at least $u^5/3$ indices $j\le D b_*$ have
$jp\pm1=i q$ with $i\le L^2$ and $q\ge M/L^2$ prime. Choose
$r=\lceil u\rceil$ distinct such indices in order. For fixed
indices, sieve all integers $p\le M$ by primes
$L^3<\ell\le Z=M^{1/(100r)}$. Each excludes $r$ distinct roots
of the forms $jp\pm1$. The
[arithmetic large sieve](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/LargeSieve1.pdf)
with limit $M^{1/3}$ gives
$$
 \ll M(C_2ru/L)^r
$$
survivors. Indeed the denominator includes the expansion of
$\prod_\ell(1+r/(\ell-r))$ truncated at squarefree products
through $M^{1/3}$. Its full size is at least $(L/(C_2ru))^r$
by Mertens, and the expected log product under normalized weights
is $\sum_\ell(r/\ell)\log\ell\le(1/100+o(1))L$. Markov's inequality
retains at least half the weight. There are at most $(D b_*)^r$
tuples and each offending prime contributes at least $(u^5/4)^r$.
The resulting bound $O(M(C_3r/u^3)^r)$ has the claimed saving.

Consequently, in §3(1) all but at most $u^5$ of the changed
terminal blocks avoid every possible request site, outside this
enlarged exceptional set. This statement concerns the reduced
system. A neighbor in an arbitrary row of prime above $\sqrt M$
need not be counted by this sieve.

## 5. Many common divisors survive the third list with free pins

Take $h=c_0 b_*$ with the sufficiently large absolute $c_0$ of
[the interval mixing lemma](rows.md#2-a-deletion-resistant-interval-of-cofactors).
Use $D=2c_0$ in §§2–4 and fix $\epsilon=1/2$. For
$$
 M/(1.1h)\le p\le M/h,\qquad 2\le m\le 0.46M,
$$
we have $m/p\le0.506h$, so $J$ contains $[0.51h,0.94h]$. The band has
$\asymp M/(b_* L)$ primes. Outside $o_N(M/L^N)$ of them for
each fixed $N$, both of the following properties hold.

* All contact and endpoint bits counted in §4 can be prescribed
  simultaneously, in any way, for the row congruence alone.
* There are $\gg L^2$ distinct unordered pairs $a,b$ in different
  terminal blocks for which some pins $P\subseteq U:=U_0\cap J$
  give a separated conflict at zero. The pairs themselves are
  in $U$, and $|U_0|=O(L)$. The pins can depend on the pair and
  the prime. Every such conflict needs at least $k-1$ pins, where
  $k=\lfloor\exp(\gamma W/2)\rfloor$ with an absolute $\gamma>0$.

For the proof use the mixing lemma with $T=\exp(\gamma W)$.
Except at $O(M\exp(-T/20))$ primes, deleting any at most $k$
sites leaves every residue attainable on the indicated interval.
We can therefore prescribe any $k$ bits in the row, correcting
the target on what is left. Since $k$ exceeds every fixed power
of $u$ eventually, this proves the first assertion by §4, as
well as the minimum pin count in the second.

Call a subset of $U$ supported if some witness contains it. Join
two sites of $U$ if they occur together in an inclusion-minimal
unsupported subset of $U$. Choose a supported set $X_0$ of
maximum cardinality and a witness realizing it. Its trace on
$U$ is exactly $X_0$. There is at least one terminal site in $J$:
otherwise mixing would give at least $p$ values on $R$, impossible
by §3's bound on $s(R)$. Hence the witness is nonempty.

By §3(2), at least $\lambda L$ terminal blocks have nonempty
trace $Y$ on $J$ with $Y\not\subseteq X_0$. Fix one of them.
The whole of $Y$ is supported since $|Y|\le K<k$. Delete from
$X_0$ all sites outside $Y$ joined to some site of $Y$, and add
all of $Y$. This new set is supported. Indeed any minimal
unsupported subset in it would have to meet both $Y$ and its
exterior, contradicting the deletion rule.

Take an extending witness with trace $X_1$ on $U$. The value
on the chosen block has strictly increased, so the two rational
sums differ by §2. By §3(1),
$$
 |X_0\mathbin{\triangle}X_1|\ge\lambda L.
$$
Since $|X_1|\le |X_0|$, at least $\lambda L/2$ sites of $X_0$
were lost. Every lost site was among the deleted neighbors.
This counts at least $\lambda L/2$ edges to other blocks for
each of at least $\lambda L$ blocks. Each edge is counted at most
twice. For any counted pair $a,b$, take a minimal unsupported
set $F$ containing it. Pin $F\setminus\{a,b\}$. Minimality gives
both individual hits and forbids the joint hit. Splicing as in
§3 proves separation.

Thus even a fixed cofactor pair, chosen for given $M,m$ by averaging
over the $O(L^2)$ pairs in $U_0$, can have both hits and no joint
hit for a positive fraction of the primes in the band when pins
are allowed to vary. Also $L^2=b_*^{2-o(1)}$, so counting the
possible pairs under arbitrary pins cannot give a fixed power
saving over the square of the height in general.

### The order of the distance

One can repeat the second assertion with extra background pins
and obtain distance $\Theta(L)$ for all the resulting pairs.
The mixing proof already covers every residue after the same
deletions on a set $E$ of $O(L)$ sites. Indeed trim each of its
two dissociated sets to $\lceil4\log_2 M\rceil$ sites before the
collision estimate. Its middle set of prime products has size
$O((L/u)W/\log W)=O(L)$ by the prime number theorem. The proof
obtains the Fourier bound on their union before adding unused
positions. Pin every site of $J\setminus(U\cup E)$ to included
and use support relative to those background pins. Any $k$ requests
in $U$ are still supportable, since the free part of $E$ corrects
any target. The same maximum argument works throughout. In the
resulting conflicts all witnesses agree outside $U\cup E$, giving
the upper bound. This variant can use more than $O(L)$ pins.

## 6. Exact counts for cofactor intervals on the path

Run `python3 -B problems/287/code/competing.py`.
Use $m=56878$, $M=157995$ and the
[55 path rows and their selected pins](propagation.md#6-a-zero-target-path-with-55-rows).
Here take prime rows $q>M^{11/20}$ as in that experiment, without
endpoint tests. A site is **forced** in this experiment if it has
a neighbor in another such row that cannot be included in any
witness of that row. A site is **live** if it has a neighbor
in another such row that can be included. Both can hold, using
different neighbors. These definitions use only one round, with
no pins in the neighboring row tests.

For each path row keep its cofactor interval, ordered contacts and
selected pin cofactors fixed, and try every row prime giving that
exact interval. A trial is a template and a prime. New trials need
not occur on a path. Multiply each list by the interval lcm.
For each list take the product of its distinct integers modulo
the product of the candidate primes and take the gcd with that
modulus. Intersecting the first two gcds and removing the factors
in the third gives the conflict primes. To test separation remove
also primes hitting the list intersection $A\cap B$. A modular
subset calculation with inverse weights checks the three hit flags
independently. The column AB counts trials with hits in both
individual lists, even if the joint list also hits.

| Trials | Total | A | B | C | AB | Conflict | Separated |
|---|---:|---:|---:|---:|---:|---:|---:|
| All templates and their candidate primes | 1110 | 851 | 847 | 811 | 684 | 153 | 147 |
| Selected pins all forced | 384 | 288 | 298 | 263 | 234 | 85 | 83 |
| As above, both contacts also live | 146 | 118 | 120 | 74 | 106 | 63 | 61 |
| Original path only | 55 | 55 | 55 | 0 | 55 | 55 | 55 |

The third list removes 531 of 684 simultaneous hits in the first
line. The live test does not check that the contacts are unforced,
or that all forced sites are pinned. The original rows were selected
for conflicts, which affects the entire table.

For a second comparison take each of the 357 primes in the 22
interval classes once. Try all unordered pairs outside the pins,
with $a<b$. The checker computes modular hit flags by rotating
bitsets, then joins exact sums on two halves of the free sites by
residue for each conflict to check separation.

| Pairs | Total | A | B | C | AB | Conflict | Separated |
|---|---:|---:|---:|---:|---:|---:|---:|
| No pins | 69183 | 67442 | 67643 | 67752 | 66370 | 847 | 825 |
| Pin all forced sites | 16205 | 4302 | 4120 | 4090 | 2674 | 593 | 583 |
| As above, both contacts live | 7908 | 2171 | 2155 | 2083 | 1338 | 319 | 313 |

The separated conflicts in these three lines occur in 92, 54
and 47 rows, respectively. The last line has 313 separated
conflicts even after pinning all forced sites and limiting the
pairs to live unforced contacts. These are local counts in a
selected finite range, with no assertion of global consistency,
asymptotic frequency or a new range checked for #287.

## 7. The actual interval and the missing joint residue

One can narrow the range where contacts may matter using the
entropy of $J$ itself. Fix $D>2$, $0<\eta<1$, $2\le m\le M/2$
and $M/p\le D b_*$. Except at $o_N(M/L^N)$ primes for each
fixed $N$, uniformly in $m$, we have the following.

* If $s(J)\le(1-\eta)L$, the only witness is empty.
* If $s(J)\ge(1+\eta)L$, after prescribing any at most $u^5$
  bits the number of missing residues is at most
  $p\exp(-u^{10})$.
* If $s(J)\ge(2+\eta)L$, under the same prescriptions every
  residue is attained.

These are interval and prescription variants of the collision
and Fourier method in [Chen, §§2–5](https://hexagonmath.org/pdf/2611.01291v1)
and [the earlier interval proof](rows.md#2-a-deletion-resistant-interval-of-cofactors).
Here the factor two is just a sufficient bound. Chen gives a
smaller sufficient factor for ordinary coverage of initial intervals.

For the first assertion there are $O(n^2)$ possible intervals,
each with at most $M^{1-\eta}$ rational sums under the hypothesis.
Count the prime divisors of each nonzero numerator as in §3.

For the other assertions $H=M/p$ must exceed $b_*$. Set
$T_1=u^{10}$. Reserve a set $E$ in $J$ having $o(L)$ sites
whose remaining fair-bit sum after deletions has all nonconstant
Fourier coefficients of magnitude at most $\exp(-2T_1)$. Here
and below deletions number at most $u^5$. We justify this step
because the constant in the earlier two-flank construction was
chosen large.

Choose $h=c b_*$ with $c$ a nonnegative integer power of $1.1$
such that $h\le H<1.1h$. Only finitely many $c$ are needed.
Take the middle products
$$
 E=\{rs:60L\le r\le66L,\ cW/100\le s\le cW/90,\ r,s\text{ prime}\}.
$$
They lie in $[0.60h,0.74h]\subset J$ and number
$O_D(LW/(u\log W))=o(L)$. The middle-block calculation of
[§2 of the interval proof](rows.md#2-a-deletion-resistant-interval-of-cofactors)
works for each such fixed $c$, independently of the dissociated
sets. In detail let $a_{rs}$ be the centered residue of $z/(rs)$
modulo $p$, $0<z<p$. If $\sum_{r,s}(a_{rs}/p)^2\le2T_1$, at
least seven eighths of the $\sim6L/u$ rows have all entries
$O(p\sqrt{T_1u/L})$. In each such row the integers $s a_{rs}$
are equal, being congruent and $o(p)$ in magnitude. Write
$r s a_{rs}=z+p k_r$. All these $k_r$ share one residue modulo
$P=\prod_s s$ and are $O_D(W\sqrt{L T_1u}+1)$ in magnitude.
Since $\log P\sim cW/900$ and $W/\log u\to\infty$, for fixed
common residue each $k_r$ has at most
$\exp(u/2-c_1W)$ choices for some $c_1>0$. Decrease $c_1$ if
necessary using $W=O(u)$.

Record the common class, the indices of
$t=\lceil 2L/\log(60L)\rceil+1$ good rows and their $k_r$.
These data determine $(p,z)$ since the product of those $r$
exceeds $M^2$ and divides $zp'-z'p$ for two matches. The
log count is at most
$$
 \log P+O(L/u)+t(u/2-c_1W)\le L-c_2LW/u
$$
for some $c_2>0$. Discard these primes. Deletions reduce the
energy by at most $u^5/4$, leaving at least $T_1$. Multiplying
$|\cos(\pi x)|\le e^{-2\|x\|^2}$ gives the stated Fourier bound.

Now $s(J\setminus E)\ge s(J)-o(L)$. For the second assertion
take this entire remainder as one set. For the third split it
into two disjoint sets each of entropy at least $(1+\eta/3)L$.
Indeed take an initial segment until reaching this entropy,
overshooting by at most $\log 2$, and use subadditivity for the
rest. Make the choices before seeing the prescribed bits.

For each interval and scale fix one mask per distinct rational
sum on each chosen set and sample uniformly among these masks. Let $\rho_p$ be
the probability that two independent samples agree modulo $p$.
Over primes $M/(D b_*)\le p\le M$,
$$
 \sum_p p\rho_p\ll M^{1-\eta/3}+Mn/L.
$$
The diagonal contributes the first term. For every other pair
apply the numerator bound of §3. Hence apart from
$o_N(M/L^N)$ primes all these laws satisfy $p\rho_p\le e^{T_1/10}$,
even after a union bound over the $O_D(n^2)$ interval and scale
choices. For any deletions condition on a most frequent pattern
at the deleted positions. Its probability is at least $2^{-u^5}$,
so the collision probability increases by at most $4^{u^5}$.
Subtracting the common deleted contribution just translates the
law. In particular $p\rho_p\le e^{T_1/5}$ on the remaining
positions. The selected pattern need not equal the prescribed
bits, which we can now insert separately as another translation.

Use the unnormalized forward Fourier transform of probabilities.
For one such law convolved with the remaining fair bits on $E$,
Parseval bounds $p$ times the squared distance in $\ell^2$ from
uniform by $e^{-4T_1}e^{T_1/5}$. Each missing residue contributes
$1/p$ to this quantity. For two laws the sum of magnitudes of
the nonconstant Fourier coefficients of the convolution with
$E$ is at most $e^{-2T_1}e^{T_1/5}$ by Cauchy–Schwarz. Inversion
gives strictly positive mass everywhere. This proves all three
claims.

## 8. Full coverage below twice the counting threshold

In the third assertion of §7 one can replace $2+\eta$ by
$2-\sigma$ for an absolute $\sigma>0$, keeping the same deletion
budget and exceptional estimate. The following variant of
[Chen's four-point majorant method, §5](https://hexagonmath.org/pdf/2611.01291v1)
uses the pair $2w,3w$. His pair $w,2w$ can be absent throughout a
truncated interval. We give no numerical value for $\sigma$.

### A law on the four values from two sites

Scale the values from $2w,3w$ by $6w$ to get $0,2,3,5$.
With probability $1-d$ use the uniform law on the four values,
and with probability $d$ choose uniformly between $2,3$.
At frequency $2x$, centering at $5/2$ gives the real transform
$$
 f_d(x)=(1-d)\cos(2x)\cos(3x)+d\cos x.
$$
For all sufficiently small fixed $d>0$ the following holds for
all real $x$:
$$
 |f_d(x)|\le G_d(x):=
 \frac{2+\cos(4x)+\cos(6x)}4
 +d\left(\frac{\cos(4x)-1}4+\cos(4x)-\cos(6x)\right).
$$
Indeed $G_0$ is the mean of the squares of $\cos(2x),\cos(3x)$.
Equality at $d=0$ requires $x\in(\pi/5)\mathbb Z$. At $x=k\pi/5$
we have $f_0=(-1)^k\cos^2(2x)\ne0$ and
$\cos x=(-1)^k\cos(4x)$. Hence the derivative in $d$ of
$G_d-|f_d|$ at zero is $\sin^2(2x)/2$, strictly positive except
at multiples of $\pi$. Near zero the sign of $f_d$ is positive
for small $d$, and
$$
 \partial_d(G_d-f_d)=(8-6)x^2+O(x^4).
$$
Thus the difference is nonnegative on a fixed neighborhood of
zero and its translates by $\pi$. At the other equality points
use continuity of the derivative in fixed neighborhoods. The
complement in a period is compact with strict slack at $d=0$.
This proves the inequality.

In particular $G_d$ is a nonnegative Fourier transform of a
probability on $0,\pm2,\pm3$ at frequency $2x$ with zero atom
$1/2-d/4$, since its cosine coefficients are positive for small
$d$. Its support lies in the difference set of the four values.
Undoing the scaling gives the same majorant at the actual sites.

As an independent exact check, $d=1/64$ works. Write $y=\cos x$.
Expanding the cosines gives
$$
 256(G_d-f_d)=(1-y)Q(y),\qquad
 Q(y)=136-624y-96y^2+2424y^3+96y^4-1920y^5 .
$$
For each $-16\le i<16$ expand $Q((i+t)/16)$ in the basis
$\binom5k t^k(1-t)^{5-k}$, $0\le k\le5$. The least of the
192 coefficients times $10\cdot16^5$ is $990208$, as checked
by `majorant()` in the [code](../code/competing.py) using
the coefficients $\binom{k}{r}/\binom5r$ for $t^r$ when $k\ge r$
and zero otherwise (by the binomial theorem). This proves
$G_d\ge f_d$ throughout. Replacing $x$ by $\pi-x$ gives
$G_d\ge-f_d$ too.

### Enough pairs in the interval

Use the tree of §2 on $[1,\lfloor H\rfloor]$, stopping at a
sufficiently large absolute constant $K$. Keep each node's
leftover as a separate part. At every internal node of height
$t$, mark all terminal children for primes
$0.28t<r<0.32t$. They have size three. There are $\gg t/\log t$
of them, while the combined entropy of the node's leftover and
**all** its immediate terminal children is $O_K(t/\log t)$.
This follows from the leftover estimate in §2 and the prime
number theorem since each terminal child contributes at most
$K\log 2$. Sum over internal nodes. The marked children number
at least $\kappa s(\lfloor H\rfloor)$ for an absolute $\kappa>0$
whenever the root is internal.

If the dilation at a node is $a$, then $at$ is at least
$0.95H$ for all internal nodes once $K$ is sufficiently large.
In fact each descent to an internal child of height $j$ retains
a proportion greater than $j/(j+1)$ of the previous upper
endpoint. Internal heights more than double when traced backwards
since $j\le(\log t)/4$. The sum of the reciprocal internal heights
along a branch is thus at most $2/K$, also allowing the initial
rounding from $H$ to $\lfloor H\rfloor$. Consequently the sites
$2ar,3ar$ of each marked child lie above $H/2$ and at most $H$,
and hence in $J$.

Remove the set $E$ from §7 and up to $u^5$ prescribed positions.
This loses $o(L)$ entropy and spoils at most $o(L)$ marked pairs.
In the remaining set $V$ there are still at least $\kappa L/2$
intact marked pairs when $s(J)\ge(2-\sigma)L$ and $0<\sigma<1$.
Equality of rational sums continues to separate the parts after
restriction. Within each intact child even the bits separate,
since the eight sums from $1,2,3$ as denominators are distinct.
Thus each intact pair can be its own part, splitting off the
first site if present. All other parts have entropy $o(L)$
individually: terminal sizes are bounded, and for leftovers use
$O(t/\log t)=o(L)$ uniformly up to the root, since
$s(t)/(t/\log t)\to\infty$ and $s(\lfloor H\rfloor)=O_D(L)$.

### Two majorants

Independently use the new law on each intact pair and sample a
uniform distinct value on each other part. Call the resulting
sum law $\mu$. Construct two probability laws $K_1,K_2$ on
differences by convolving local laws as follows.

* For a marked pair take the law with transform $G_d$ at its
  proper scale in both products.
* For every other part put the difference of two independent
  uniform distinct values on one side and a point mass at zero
  on the other. Assign to the side with smaller accumulated
  negative log zero atom.

Both transforms are nonnegative and
$|\widehat\mu|\le\sqrt{\widehat K_1\widehat K_2}$ at every
frequency, also after reduction modulo $p$. Rational zero atoms
multiply, because any zero sum of local differences comes from
an equality of two subset sums and separates by parts. The
ordinary parts give their entropy on one side, with final
imbalance $o(L)$ by the greedy allocation. Each intact pair
gives $\log 2+\beta$ on **each** side, where
$\beta=-\log(1-d/2)>0$. Thus for $i=1,2$,
$$
 -\log K_i(\{0\})\ge s(J)/2+\beta\kappa L/2-o(L)
      \ge(1+\sigma)L
$$
on choosing a sufficiently small absolute $\sigma>0$.

For each fixed interval, scale and deletion set use these laws
before choosing the prime. The same divisor average as in §7
bounds $\sum_p p K_i(0\bmod p)$ by
$O(M^{1-\sigma}+Mn/L)$. There are at most
$\exp(O_D(u^6))$ choices including deletions. Hence, outside
$o_N(M/L^N)$ primes, $p K_i(0\bmod p)\le e^{T_1/5}$ for both
laws simultaneously for every choice. By inversion this bounds
the sum of each nonnegative transform over frequencies modulo $p$.
Cauchy–Schwarz bounds the sum of magnitudes for $\mu$ by the same
quantity. Convolve with the remaining fair bits of $E$. The sum
over nonconstant frequencies is now at most $e^{-2T_1+T_1/5}<1$,
giving full coverage, unchanged by translating for prescribed bits.

## 9. A limit of the majorant method

There is a specific obstruction to pushing §8 all the way to
$s(J)=(1+o(1))L$. We apply the unrestricted-support argument
of [Chen, Theorem 6.1](https://hexagonmath.org/pdf/2611.01299v1)
to the truncated row. See also his Lemma 3.2 on singletons near
the upper endpoint and §5 on weighted laws for three sites.

In the same tree as in §8 mark instead the children with
$0.6t<r<0.9t$. They are singletons and their denominators
exceed $H/2$. Exactly the same node count supplies
$\gg s(\lfloor H\rfloor)$ singletons. Even after removing $E$
and the prescribed positions, $\ell\gg L$ survive when
$s(J)\ge L$. Write their denominators as $v_1,\ldots,v_\ell$
and let $Y$ be the set of rational sums on the other remaining
positions. Then $2^\ell|Y|=\exp(s(V))$. The separation proof of
§2 still works with signed coefficients of magnitude at most
three by increasing $K$ if necessary, since the numerator bound
only gains a constant factor.

Consider **any** probability $\mu$ on the subset sums of $V$
and any two finitely supported probability laws $K_1,K_2$
with nonnegative transforms majorizing $|\widehat\mu|$ by their
geometric mean at all real frequencies. The laws may use
correlations across the parts. Use positive signs in the Fourier
exponent. Multiply $\widehat\mu(\theta)$ by
$$
 \sum_{y\in Y} e^{-iy\theta}\prod_{j=1}^\ell h(\theta/v_j),
 \qquad h(x)=\frac{1+e^{-ix}}{\sqrt2}(1-\tfrac12\cos x).
$$
Here $|h|\le1$ by maximizing $\sqrt2 z(3/2-z^2)$ for
$z=|\cos(x/2)|\in[0,1]$. Its frequencies are $-2,-1,0,1$,
with coefficients $3/(4\sqrt2)$ at $-1,0$. Averaging over
$[-T,T]$ as $T\to\infty$ extracts the constant coefficient.
For each subset sum only its own residual value in $Y$ and the
negatives of its singleton bits can contribute, by separation.
Thus the average is $(3/(4\sqrt2))^\ell$. On the other hand
Cauchy–Schwarz bounds its magnitude by
$|Y|\sqrt{K_1(\{0\})K_2(\{0\})}$. Hence
$$
 \min_i(-\log K_i(\{0\}))
 \le s(V)-\tfrac12\ell\log(9/8)\le s(J)-cL
$$
for some absolute $c>0$. Thus for $L\le s(J)\le(1+c/2)L$
these laws cannot both have the small zero atoms used in §8.
This blocks that particular sufficient condition even with
arbitrary correlations. It gives no missing residue by itself.

## 10. Where the argument stops

Take $D>\max(2,C_0)$ and $0<\eta<1-\sigma$. Outside
the stated exceptions every request arising from retained contacts
or endpoints fits the prescription budget. Thus conflicts with
pins and contacts confined to those sites require
$$
 (1-\eta)L<s(J)<(2-\sigma)L .
$$
Even in the upper part of this interval very few missing residues
do not suffice. For the free cofactor sums the three required
targets are exactly
$$
 -v(P)-1/a,\qquad -v(P)-1/b,\qquad -v(P)-1/a-1/b.
$$
They form a prescribed triple. For a fixed pair and pins with $|P|+2\le u^5$, varying
the row target uniformly would put the third target in a hole
with probability at most $\exp(-u^{10})$ above $(1+\eta)L$.
The actual row target is zero. Neither the collision estimate
nor the two successful single requests give such randomization.
The bound $p\exp(-u^{10})$ still tends to infinity here.
Moreover, the interval below $(1+\eta)L$ need not have near
coverage by this argument. Resolving these directed tests and
controlling exceptional rows would still require an argument
for every maximum between the finite checks and
[Peng's eventual exclusion](https://hexagonmath.org/pdf/2612.00039v1).
