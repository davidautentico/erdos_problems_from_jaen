# Local gains and necessary omissions in the odd and upper-half construction

David Rosa · Erdős 302 · 22 December 2026

Preliminary research note developed with OpenAI Codex (GPT-6).
No human verification claimed. Logarithms are natural unless indicated.

Call a set legal if it contains no distinct $a<b<c$ with
$1/a=1/b+1/c$. Let $T_N$ be all odd integers in $[1,N]$ together
with all integers in $(N/2,N]$. Write $g(N)$ for the largest legal
size inside $T_N$. For a fixed interval $I\subset(1/4,1/2)$ of
length $\lambda>0$, write $g_I(N)$ for the corresponding maximum
when odd entries in $NI$ are forbidden. Endpoint conventions are immaterial.

**Theorem.** For all sufficiently large $N$ depending on $I$,
$$
 g(N)-g_I(N)\ge e^{-37}\lambda^{5/4} N.
$$
Consequently any sequence of legal subsets of $T_N$ of size
$g(N)-o(N)$ must

* contain at least $(e^{-37}\lambda^{5/4}-o(1))N$ odd entries in
  every such fixed $NI$, and
* omit a positive proportion of the even entries in every fixed
  positive-length interval $NJ$ with $J\subset(1/2,1)$.

These conclusions concern the restricted maximum. For example, taking
$I=(1/4,1/3)$ gives a gain over Cambie's set, but the numerical bound
is weaker than [Koch v2.0](https://doi.org/10.5281/zenodo.25133152).
Koch and [Sokolenko](https://doi.org/10.5281/zenodo.25160008) already
use odd additions and prime-factor filters. We seek a local statement
uniform in the location of the missing interval. The proof uses the
weighted box sieve in [lower.md](lower.md) and a variant of the
prefix argument in [middle.md](middle.md). Those earlier notes are
unverified by the external submission site.

## 1. Uniformity over the starting set

In $T_N$ every triple has odd smallest entry and two even partners
above $N/2$. Indeed $a<N/2$ and $(b-a)(c-a)=a^2$. Thus we may start
with **any** legal set counted by $g_I(N)$, add odd candidates from
$NI$, and check conflicts against the entire upper half. There are
no constraints between two candidates. In the representation
$$
 (a,b,c)=d(uv,u(u+v),v(u+v)),\qquad u<v,\quad (u,v)=1,
$$
obtained by reducing $b/c$, we have $v/u=c/b<2$. Hence any conflict
requires two coprime divisors $u,v$ of the candidate with $u<v<2u$.

First restrict to $v\le R$ with $R$ fixed. We need only a cover of
the remaining triples of size $o_R(1)N$, uniformly in $N$. The
[appendix below](#appendix-a-uniform-tail-cover) proves this directly
and gives the Euler product estimate used here. Take $N\to\infty$
before $R\to\infty$. The [original review](https://erdosproblemaday.com/submission/rh63r5)
was PARTIAL because the submitted version invoked
[Khanukov's stronger quantitative theorem](https://github.com/khanukov/erdos302/blob/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density/erdos302_limit_density.tex#L889-L950).
The appendix was added after that review.

Write $P(z)=\prod_{p\le z}(1-1/p)^{-1}$. Then
$\log z\le P(z)\le e^6\log z$ for $z\ge2$. Let $Z$ be the first
prime with $L=\log P(Z)\ge13$. Thus $\log\log Z\ge7$ and
$13\le L<13.01$. Start with candidates $a$ free of primes through
$Z$, of ambient density $\lambda e^{-L}$ by periodic counting.
They are odd. In a conflict $d,u,v$ are also free of these primes,
and $v>Z$. In limiting density the exponents above $Z$ at any fixed
finite list of primes are independent with tails $p^{-i}$ at exponent
$i$, by congruence counting on $NI$ and then removing exponent caps.

## 2. A profile for all prime prefixes

Set $t=\log(1/\lambda)$, $H=10\lceil100+3t\rceil$, $m=0.9H$.
For real cutoffs $z>Z$ put $h(z)=\log P(z)-L$ and let $\Omega_h$
count prime factors in $(Z,z]$ with multiplicities. Use zero time
and count below $Z$. Take all primes above $Z$ through $2R$ and
extend the list if necessary to reach time $H$. Require squarefreeness
on this finite list and the following bounds at each prime time:
$$
 \Omega_h(a)\le
 \begin{cases}
 0.9h+1 & h\le H,\\
 m+1+0.015(h-H)/\log(1.015)&h>H .
 \end{cases}
$$
Call this decreasing event $F$. We claim $\Pr(F)>e^{-22-0.21t}$.

The squarefreeness condition has probability at least $1-2/Z>0.99$.
Conditionally the indicators of prime divisibility are independent
with probabilities $1/(p+1)$. Couple them below the nonempty-interval
indicators of a rate-one Poisson process on successive intervals of
length $-\log(1-1/p)$, which have probabilities $1/p$.
Require exactly $m$ points by time $H$. Given this event the counts
in $m$ equal bins are exchangeable. At least one cyclic rotation
has all prefix sums at most the number of bins used, by starting
after a maximum of the centered sums. With conditional probability
at least $1/m$ this holds in the original order, giving the first
bound even for partial bins. After time $H$ the independent Poisson
increments $X(s)$ satisfy the second bound with probability at least
$15/1015$, since $1.015^{X(s)}e^{-0.015s}$ is a mean-one martingale
and its chance of exceeding $1.015$ at any of the prescribed times
is at most $1/1.015$ by the first-crossing inequality. This argument
also handles a prime interval straddling $H$.

Thus the probability is at least
$0.99 e^{-H}H^m/m!\cdot m^{-1}\cdot 15/1015$.
Integrating the concave logarithm by the trapezoid lower sum gives
$\log m!\le(m+1/2)\log m-m+1$. The negative log of the probability
is at most
$$
 0.0052H+1.5\log m+1+\log(1015/(15\cdot0.99))<22+0.21t,
$$
using $0.1+0.9\log(0.9)<0.0052$, $H\le1010+30t$ and
$\log m\le\log909+27t/909$.

## 3. Exposing the largest prime in a close divisor pair

Condition on $F$. The following argument controls all early pairs
together. Consider distinct coprime divisors built from factors on the finite list in section 2. For the $i$-th prime factor $p$ of the candidate on that list,
in increasing order, suppose $h(p)\le H$. Then
$$
 \log p\ge \exp(L-6+(i-1)/0.9).
$$
After exposing the first $i-1$ factors, if $p$ is the largest prime
of a coprime divisor pair with ratio in $(1/2,2)$, orient the pair
with $p$ in its numerator. It must lie in one of at most $3^{i-1}$
intervals $(D/2,2D)$, since each previous factor occurs on one side
or neither and exponents are at most one. Here $D$ is the ratio of
the denominator to the other numerator factors.

Given this exact prefix and $F$, the probability that a specified
later prime $p$ divides the candidate is at most $1/p$. Indeed the
prefix fixes only coordinates through the last exposed prime. The
remaining product law is conditioned on a decreasing event, so the
conditional inclusion probability can only fall, by conditioning on
the other coordinates. The probability of being the next factor is
no greater. This bound applies also when no next factor exists.

For $X\ge Z$, primes in $[X,4X]$ have reciprocal sum at most
$4/\log X$. For each of the two consecutive doubling intervals starting
at $s=X,2X$, take $n=\lceil s\rceil$. Its primes larger than $n$
divide the central binomial coefficient of order $2n$, so their log
sum is at most $2n\log2$ plus $\log n$ for the possible endpoint.
Dividing by $s\log s$ gives at most $2/\log s$. Intersecting a
ratio-four interval with the lower bound on $p$ preserves that
ratio bound. Sum over the possible index of the largest prime.
The conditional probability of any early pair is at most
$$
 4e^{6-L}\sum_{i\ge1}(3e^{-1/0.9})^{i-1}<0.30.
$$
Thus the remaining candidate density is at least
$0.70\lambda e^{-L-22-0.21t}$.

## 4. Paying for the late pairs

Put $J=2^j\le v<2J$, $Y=J^{1/192}$ and $h=h(Y)$.
For a surviving conflict some prime of $uv$ has time above $H$.
It is at most $2J$. The product bounds give
$h(2J)-h(Y)\le6+\log(384)<12$ for these scales.
Hence $h>H-12$ and $Y>Z$.

Apply the ambient deletion test of [middle.md, section 4](middle.md)
to upper partners only, with threshold $e^{L+26+1.25t}$.
Specifically delete a partner $n$ if at any relevant scale
$$
 1.37^{\Omega_h(n)}> e^{L+26+1.25t}
 \prod_{Z<p\le Y}(1-1/p)/(1-1.37/p).
$$
In ambient limiting density, normalized products form a mean-one
martingale over the primes. Deletions cost at most $e^{-L-26-1.25t}$
by first crossing. The log of the product is at most $0.37h+10/Z$
by expanding the logarithm.

Write $x=1.015^{-55}$, $y=1.37^{-0.55}$,
$A=4-2xy-y^2-xy^2$ and
$W=x^{\Omega_h(a)}y^{\Omega_h(b)+\Omega_h(c)}$.
The profile and partner tests give
$$
 \log W^{-1}\le -0.088H+3+0.825h+
     1.1(L+26+1.25t+0.37h+10/Z).
$$
For $h\ge H$ use $0.9\cdot55\log(1.015)<0.737$.
For $H-12<h<H$ the excess over the continued linear bound costs at
most $12(0.825-0.9\cdot55\log(1.015))$ in addition to
$55\log(1.015)$, together less than 3.

For clarity, the limiting sum of $W$ at this scale divided by $N$
is at most $48e^{-3L-Ah+20/Z}$ **on the rough triples**. Enlarge
the box to $d\le N/J^2$, $u,v\le2J$. The weights on $d,u,v,u+v$
are respectively $xy^2,xy,xy,y^2$ per medium prime factor.
The mean for $d$ with the roughness restriction is at most
$e^{-L-(1-xy^2)h+10/Z}$ by the geometric law. Apply the
[two-variable sieve](lower.md#5-the-two-variable-sieve) with small
odd-prime exclusions on $u,v$ and medium activations
$1-xy,1-xy,1-y^2$ on $u,v,u+v$. Permuting the three forms preserves
the proof since any two lines meet only at the origin modulo each
prime. The box factor is at most
$12e^{-2L-(3-2xy-y^2)h+10/Z}$, giving the asserted bound.

As checked in [middle.py](../code/middle.py),
$A-0.825-1.1\cdot0.37>1.006$.
Extract $e^{-0.005(H-12)}$ and sum $e^{-1.001h}$ over $j$,
using $e^{-h}\le\min(1,300e^L/j)$ and integral comparison.
This last sum is at most $300\cdot1001e^L<e^{13+L}$.
Since $48e^{31/Z}<e^4$, the log of the remaining conflict density
is at most
$$
 4+13+3+28.6+0.06-0.9L+1.375t-0.093H
 <-L-30-1.25t.
$$
Here $H\ge1000+30t$. Delete the candidate from each remaining conflict.
The gain after all costs is at least
$$
 e^{-L-1.25t}(0.70e^{-22}-e^{-26}-e^{-30})
 >e^{-37}\lambda^{5/4}.
$$
The strict margin is independent of the primitive cutoff after passing
to limiting densities. Choose $R$ large enough that the appendix's deletion fraction is
less than half this margin. For this fixed $R$, take $N$ large enough
to absorb the finite-cutoff errors in the remaining margin. Deleting
the tail cover from the augmented set leaves a legal set, even if some
of the deletions are from the starting set.

## 5. Necessary omissions in each upper interval

The first consequence follows by removing the selected odd entries
in $NI$ from a near-optimum. Fix an open interval $J$ inside $(1/2,1)$.
Choose a smaller interval $I$ whose doubled closure lies inside $J$.
For some $\eta>0$, whenever $a/N\in I$ and $1<v/u<1+\eta$,
both $a(1+u/v)/N$ and $a(1+v/u)/N$ belong to $J$.

By the [Maier–Tenenbaum close-divisor theorem, Theorem 1, p. 122](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46612/222_2005_Article_BF01388495.pdf#page=2)
almost all integers have such a pair of divisors, reducible to coprime
$u,v$. For any $\epsilon>0$ we can restrict to $v\le B(\epsilon,\eta)$
with exceptional upper density below $\epsilon$, by the finite-window
argument in [components.md](components.md#3-escape-from-bounded-components).
In brief, under probability proportional to $n^{-s}$ as $s\downarrow1$
the full event tends to probability one by partial summation. Choose
$s>1$ sufficiently close to one and then a finite window with probability above $1-\epsilon$.
The window is increasing in finitely many prime exponents, whose
tails $p^{-ks}$ are dominated by the natural-density tails $p^{-k}$.

Take $\epsilon<e^{-37}|I|^{5/4}/2$. At least $\epsilon N$ selected
odd entries eventually have such a witness. Since $uv\mid a$ the two
partners are integers, both even, and at least one must be omitted.
For fixed $u,v$ and choice of partner the map from $a$ is injective.
Thus at least $\epsilon N/(2B^2)$ even entries in $NJ$ are omitted.
This also explains why keeping the entire upper half cannot give a
linear gain from the new odds.

The argument does not show that $g(N)$ approximates the unrestricted
optimum or that its density exceeds $51/80$.

## 6. Finite experiment

Run `python3 problems/302/code/odd.py` from the root. Start with odd
candidates in $(N/4,N/3]$ and index conflicts by smallest entry. For
each candidate with one live pair, credit both endpoints with one.
Omit all upper endpoints scoring at least three, and repeat on the
remaining pairs. Each batch of size $b$ releases at least $3b/2$
candidates because each credited candidate contributes at most twice.
Keep every candidate without a live pair. Exhaustive triple enumeration
checks the result. For $N=10^6$ this retains 659042 entries after
37 upper omissions, exceeding $51N/80$ at this particular size.
The computation does not establish an asymptotic density.

## Appendix. A uniform tail cover

This is a qualitative version of the argument in [rate.md](rate.md).
It does not require the numerical rate there. For every $R$ sufficiently
large and every $N$, we can meet all triples with $v>R$ by deleting
at most $\delta(R)N$ integers, where $\delta(R)\to0$.

**Elementary estimates.** The harmonic sum through $\lfloor z\rfloor$
gives $P(z)\ge\log z$. Primes in $(2^{i-1},2^i]$ divide
$\binom{2^i}{2^{i-1}}$, so their log sum is at most $2^i\log 2$.
Thus $\sum_{p\le z}\log p/(p-1)\le 2\lceil\log_2 z\rceil\log 2
\le4\log z$. Changing the exponent in the finite Euler product from
$1$ to $1+1/\log z$ costs at most 4 in its logarithm by differentiation.
The resulting product is bounded by the full series, at most $1+\log z$
by integration. This gives $P(z)\le e^6\log z$ for $z\ge2$ and hence
$\sum_{p\le z}1/p=\log\log z+O(1)$ by expanding the logarithm.

Write $\Omega_y(x)$ for the number of prime factors through $y$ with
multiplicity. Set $D=21/20$, $q=2/3$. For $m\ge1$,
$$
\frac1N\sum_{x\le N}D^{\Omega_{2^m}(x)}
\le\prod_{p\le2^m}\frac{1-1/p}{1-D/p}\ll m^{D-1}.
$$
Indeed expand each local factor on integers as
$1+\sum_{i\ge1}(D^i-D^{i-1})1_{p^i\mid x}$ and bound each divisibility
probability by the reciprocal modulus. The log product has linear
terms $(D-1)/p$ and a summable remainder.

**Two box averages.** For independent uniform integers $u,v$ in
$[1,2^m]$ and a uniform integer $d$ in $[1,2^\ell]$, $\ell\ge m$,
$$
\mathbb E q^{2\Omega_{2^m}(uv(u+v))}\ll m^{-A},\qquad
\mathbb E q^{3\Omega_{2^m}(d)}\ll m^{-B},
\qquad A=5/3-1/100,\quad B=19/27-1/100.
$$
Here and below box exponents are positive integers. For large $m$ put
$z=2^{m/(1000\log m)}$. Independently mark primes through $z$ with
probability $w=1-q^2$ or $1-q^3$ respectively. The probability of
avoiding marked divisors bounds each average from above, since it
counts only distinct small factors. With independent uniform residues
at each prime, the failure probabilities are $w(3/p-2/p^2)$
(the three lines meet only at the origin) and $w/p$ respectively.
The avoidance products are therefore $O((\log z)^{-5/3})$ and
$O((\log z)^{-19/27})$. The powers of $\log m$ cost at most the
displayed $1/100$ losses for large $m$.

For completeness let $M=2\lceil50\log m\rceil$. Bonferroni sums
of orders $M-1,M$ bracket avoidance. In the independent model their
gap is at most $(4e\log m/M)^M=O(m^{-10})$ since the sum of failure
probabilities is at most $4\log m$ for large $m$. In the actual boxes
each intersection has probability within $2z^M/2^m$ of its model value
by the Chinese remainder theorem and the last incomplete period in
each coordinate. The marks have the same law in both models. There
are at most $z^M$ distinct squarefree products in either sum, so
the total comparison error is $O(z^{2M}/2^m)=O(m^{-10})$.
Bounded $m$ are absorbed in the implied constants.

**Deletion.** Put $r=\lfloor\log_2 R\rfloor$, $n=\lceil\log_2 N\rceil$.
For a tail triple let $j=\lfloor\log_2 v\rfloor\ge r$ and $k=n-2j$.
Since $dv(u+v)>d2^{2j}$, we have $k\ge1$ and $d\le2^k$.
First delete every $x$ with $\Omega_{2^{j+1}}(x)>D\log j$ for
any $j\ge r$. Grouping $J\le j<2J$ for $J=r,2r,4r,\ldots$ and
using the moment bound at $m=2J$ gives a deleted fraction
$$
\ll\sum_J J^{D-1-D\log D}=o(1)
$$
by $D\log D>D-1$.

For a surviving triple set $m=\min(k,j+1)$. Add the three
prime counts at cutoff $2^{j+1}$. Each of $u,v,u+v$ occurs twice
and $d$ occurs three times. Lowering only the cutoff for $d$ gives
$$
3\Omega_{2^m}(d)+2\Omega_{2^{j+1}}(uv(u+v))\le3D\log j.
$$
Raise $q$ to the left side and sum over the full box of lengths
$2^k,2^{j+1},2^{j+1}$. Each survivor contributes at least
$q^{3D\log j}$, and the box volume is at most $8N$. The two averages
give at most $O(Nj^{-C}m^{-B})$ survivors with $C=A+3D\log q$.
Here $0<B<1$, $C>0$ and $B+C>1$ since $\log(3/2)<0.41$.
For $k\ge j$ the sum divided by $N$ is $O(r^{1-B-C})$.
For $k<j$ we have $j>n/3$ and each $k$ occurs once, giving
$O(n^{-C}\sum_{k\le n} k^{-B})=O(r^{1-B-C})$ whenever nonempty.
Delete one vertex per surviving triple. Both costs tend to zero
uniformly in $N$, as required.
