# Reducing the prime-row constraints for Erdős #287

David Rosa · Partial result

## What the reduction decides

Fix $a>1$. Write $L=\log M$, $u=\log L$, $V=M/L^a$,
$D=\operatorname{lcm}(1,\ldots,\lfloor V\rfloor)$.
Take an integer $2\le m\le M/e+1$ and $I=[m,M]\cap\mathbb Z$.
The upper bound on $m$ is necessary for a representation of one
by integration. Consider sets $A\subseteq I$ containing both
endpoints, with successive gaps at most two. We test

$$
D\sum_{n\in A}1/n\in\mathbb Z. \tag{1}
$$

This necessary relaxation of #287 tests *all* prime powers above
$V$, including powers of small primes. It does not impose sum one.

For $p\le M$ prime set $e_p=\lfloor\log_p V\rfloor$,
$Q_p=p^{e_p+1}$. A row is the set of multiples of $Q_p$ in $I$,
ignoring empty rows. They are disjoint for large $M$ since $V^2>M$.
Its allowed choices $S$ of included sites must respect the endpoints
and make $p^{e_p}\sum_{n\in S}1/n$ integral at $p$ (reduced denominator
prime to $p$). These tests are exactly (1), since every term off
the row becomes integral at $p$ after that scaling. For $p>V$ the
row is simply $pj$ and the test is
$\sum_{pj\in S} j^{-1}=0$ in $\mathbb F_p$.

Include every site outside the rows. A solution of (1) can always
be put in this form by adding such sites. Between two adjacent
row sites at least one must be included. These binary clauses are
the only remaining constraints.

Let $s(n)$ be the natural logarithm of the number of **distinct
rational values** of reciprocal subset sums from $[1,n]$ and let
$B=\min\{n:s(n)\ge L\}$. This is Chen's $b(M)$.

### Theorem

Fix $0<\delta<1$. For large $M$ one may reduce (1) as follows.
All exception estimates are uniform in the indicated $m$, and
the same exceptional rows suffice for all $m$. Here and below a
prime row means $p>V$.

* Short prime rows with $M/p\le(1-\delta)B$ have no nonempty
  modular choice, apart from at most $M^{1-\delta+o(1)}$ exceptions.
  Reject forced omissions at endpoints or in adjacent pairs and propagate the
  resulting forced inclusions.
* There is an absolute $C$ such that long prime rows with
  $M/p\ge CB$, $p>V$, can be dropped, with the exceptions below.
  Even prescribing **arbitrary** inclusion bits on every contact
  with another row and on both endpoints leaves the modular
  equation solvable. Here a contact is a site with a neighbour
  in any other row. In particular set all its contacts to included
  and remove its incident clauses.
* For every fixed $N>0$, all exceptional rows together, including
  the rows with $Q_p>p$, number
  $O_{a,\delta,N}(M/(B L u^N))$. Thus the remaining unrestricted
  search has $O(M/(B L))$ rows. Up to those exceptions their primes
  lie in the constant-factor band
  $M/(CB)<p<M/((1-\delta)B)$.

Reduction preserves feasibility in both directions. The row counts
do not bound the number of assignments by a polynomial. The assertion
about dropping rows holds also for any subsystem of the original
rows. Thus its content does not require the full system to be feasible.

For finite computation one can test a sufficient condition for dropping
a row by checking whether the reciprocal subset sums at the noncontact,
nonendpoint positions cover all residues. No numerical value of
the asymptotic constant $C$ is needed for this safe test.

## 1. Entropy estimates and short rows

We include the relevant part of [P. Chen, Recursive Entropy and
Optimal Modular Coverage of Harmonic Subset Sums, §2](https://hexagonmath.org/pdf/2611.01291v1).
For $n$ large, split $[1,n]$ into the disjoint blocks of multiples
of primes $r>4n/\log n$ and the rest. In any signed relation with
coefficients in $\{-1,0,1\}$ the sum on each prime block vanishes
separately. Indeed multiplying by $r$ and reducing modulo $r$ forces
the signed cofactor sum to vanish modulo $r$. Its numerator on
clearing the lcm through $\lfloor n/r\rfloor$ has absolute value
at most $n^{1/4+o(1)}<r$, by the prime number theorem.
The remaining block has log lcm $O(n/\log n)$, by summing $\log p$
for primes through $4n/\log n$ and allowing $O(\sqrt n\log n)$
for higher powers. Its sums are bounded by $1+\log n$.

The distinct-value counts therefore multiply. Grouping primes by
$\lfloor n/r\rfloor$ gives
$$
s(n)=\frac n{\log n}
\left(\sum_{j\le\log n}\frac{s(j)}{j(j+1)}+O(1)\right).
$$
Indeed the number of primes in $(n/(j+1),n/j]$ is
$n/(j(j+1)\log n)$ with relative error
$O(\log\log n/\log n)$ uniformly here by the classical prime
number theorem with error term. Use $s(j)\le j\log 2$ for the
error and for extending the sum from $(\log n)/4$ to $\log n$.
The sum diverges as $s(j)\ge\pi(j)\log 2$ by taking primes alone,
and changes by $O_c(1)$ when $n$ is replaced by $cn$ for fixed
$c>0$. Hence $s(\lfloor cn\rfloor)\sim c s(n)$.
Substitute the trivial bound once and the resulting
$s(j)\ll j\log\log j/\log j$ a second time to obtain
$s(n)\ll n(\log\log\log n)^2/\log n$ for large $n$.
Since $s(B)=L+O(1)$ and the prime lower bound gives $B\ll Lu$,
we have
$$
u/(\log u)^2\ll W:=B/L\ll u. \tag{2}
$$

For a short row, any nonempty zero subsum comes from a nonzero
rational value at height $\lfloor(1-\delta)B\rfloor$. There are at
most $M^{1-\delta+o(1)}$ such values. Each numerator after clearing
the lcm has log size $O(B)$, hence $O(B/L)$ prime factors above $V$.
This proves the first assertion.

### Localizing distinct subset sums

Call a set dissociated if all its reciprocal subset sums are distinct.
Write $f(n)$ for the maximum size in $[1,n]$. Here is a short way
to recover the order of magnitude needed from Chen's Lemma 6.2.
We claim that for a sufficiently small constant $\kappa>0$,
$$
f(n)\ge\kappa(s(n)+n/\log(n+1)).
$$
Indeed, the separate vanishing on prime blocks gives
$f(n)\ge\sum_{4n/\log n<r\le n} f(\lfloor n/r\rfloor)$ over primes
by taking the union of dilated dissociated sets. In strong induction
the corresponding sum of $s$ terms is $s(n)-O(n/\log n)$ by the
remainder estimate above. The sum of the extra terms satisfies
$$
\sum_{4n/\log n<r\le n}\frac{\lfloor n/r\rfloor}{\log(1+\lfloor n/r\rfloor)}\gg\frac{n}{\log n}\sum_{j\le(\log n)/5}\frac1{(j+1)\log(j+1)}
$$
by the same prime count. This absorbs the loss and supplies
$n/\log(n+1)$ for all sufficiently large $n$, independently of
$\kappa$. Decreasing $\kappa$ handles the finite base.

For fixed $0<\alpha<\beta<1$, put $H=cB$ and choose a fixed integer
$t_0>\alpha/(\beta-\alpha)$. At $x=\lfloor\beta H/t_0\rfloor$,
take a maximum dissociated set. Discard its elements up to
$\epsilon x$, losing at most $s(\lfloor\epsilon x\rfloor)/\log 2$
elements by distinctness. For small fixed $\epsilon>0$ regular
variation leaves $\gg_{\alpha,\beta}cL$ elements. The intervals
$[\alpha H/t,\beta H/t]$ for consecutive integers $t\ge t_0$
overlap, and a fixed finite number cover $[\epsilon x,x]$ for
large $M$. Dilate the largest piece by the corresponding $t$.
This gives a dissociated set of size $\gg_{\alpha,\beta}cL$ inside
$[\alpha H,\beta H]$.

## 2. A deletion-resistant interval of cofactors

Choose $c$ sufficiently large to obtain dissociated sets $E_1,E_2$
with $2^{|E_i|}\ge M^4$ in $[0.51H,0.55H]$ and $[0.84H,0.94H]$
respectively. Put $T=\exp(\gamma W)$ with a small absolute
$\gamma>0$. By (2), $T$ exceeds every fixed power of $u$ and we
can ensure $T<L^{1/4}$.

**Interval mixing lemma.** Except at $O(M\exp(-T/20))$ primes
$V<p\le M$, remove any at most $\lfloor\sqrt T\rfloor$ positions
from $[0.51H,0.94H]$. Choose each remaining integer independently
with probability $1/2$. Every residue modulo $p$ occurs as the
reciprocal sum with probability $(1+O(e^{-T}))/p$, uniformly over
the deletions. The assertion holds also on $[H/2,H]$ by convolution.
This combines the counting scale of Chen's Theorem 1.3 with
localization and deletion tolerance. Compare his Theorem 8.2 at
the larger scale $O(Lu)$ with a different deletion budget.

### Two dissociated sets

For each $E_i$ use independent fair bits, so that its rational
values are equiprobable. The collision probability after reduction modulo
$p$ is denoted by $\rho_p$. We have
$$
\sum_{V<p\le M}p\rho_p\ll M B/L+1.
$$
Indeed the diagonal contributes at most $M^2/M^4$.
Every nonzero difference, after clearing the lcm through $H$,
has log absolute numerator $O(B)$, so contributes at most
$O(MB/L)$ before averaging. Except at $O((MB/L+1)e^{-T/10})$
primes, we have $p\rho_p\le e^{T/10}$
for both sets by Markov's inequality. Deleting a position at most
doubles collision probability, since restoring it replaces a law
$\mu$ by $(\mu+\tau\mu)/2$ for a translate $\tau\mu$, with squared
norm at least $\|\mu\|_2^2/2$ by nonnegativity. Thus after the
allowed deletions $p\rho_p\le e^{T/5}$ for the new laws.

### A middle block without small outer denominators

We adapt the rational reconstruction in Chen's Lemma 6.1. The
difficulty here is that the outer denominators themselves need not
belong to the allowed interval. We recover their small residues
using a column in each row instead.

Take primes $r\in[60L,66L]$ and $s\in[cW/100,cW/90]$.
Their products are distinct, in $[0.60H,0.74H]$. Let $R,S$ be
these prime sets and $P=\prod_{s\in S}s$. Then
$|R|\sim6L/u$, $\log P\sim cW/900$. For $1\le h<p$ write
$a_{rs}$ for the centered residue of $h/(rs)$ modulo $p$.
We claim that the number of pairs $(p,h)$ with
$$
\sum_{r,s}(a_{rs}/p)^2\le 2T
$$
is at most $M\exp(-c_1 LW/u)$ for some $c_1>0$.

For such a pair at least $7|R|/8$ rows have all entries bounded
by $p\sqrt{16T/|R|}$. In each such row all $s a_{rs}$ agree as
integers, since their magnitudes are $o(p)$ and they agree modulo
$p$. Denote the common integer by $v_r$. Then
$$
rv_r=h+pk_r,\qquad
|k_r|\ll L W\sqrt{T/|R|}+1,\qquad
k_r\equiv -h p^{-1}\pmod P.
$$
Given the common class, the logarithm of the number of possibilities
for each $k_r$ is at most
$u/2+\gamma W/2+O(\log u)-\log P$
when the ratio of the size bound to $P$ exceeds one, and $O(1)$
otherwise. Thus it is at most $u/2-c_2 W$ with $c_2>0$ small,
by (2) and the choice of $\gamma$.

Record the common class, a set of
$k=\lceil 2L/\log(60L)\rceil+1$ good rows and their integers $k_r$.
Two pairs with the same record satisfy $r\mid hp'-h'p$ on these
rows. Their product exceeds $M^2$, hence $h/p=h'/p'$ and the pairs
coincide. The log count of records is at most
$$
\log P+|R|\log 2+k(u/2-c_2W)\le L-c_1LW/u
$$
for large $M$. This proves the claim without any union over deleted sets.

Outside the exceptional primes just counted, after any
$\lfloor\sqrt T\rfloor$ deletions the energy still exceeds $T$.
The unsigned random subset sum (independent fair bits) on the
remaining products therefore has all nontrivial Fourier coefficients
bounded in magnitude by $e^{-2T}$, by multiplying
$|\cos(\pi x)|\le e^{-2\|x\|^2}$ where the norm denotes distance
to the nearest integer.

### Combining the three sets

Convolve the two remaining fair-bit laws with the middle one.
By Parseval with unnormalized forward transform on probabilities,
the sum of squared Fourier magnitudes of each flank law is its
$p\rho_p\le e^{T/5}$. Hence the sum of magnitudes of all nonconstant
coefficients of the convolution is at most $e^{-2T+T/5}$ by
Cauchy–Schwarz. The blocks are disjoint, and adding independent
bits at all unused remaining positions cannot increase this bound.
Fourier inversion proves the claim. Both exceptional counts are
$O(M\exp(-T/20))$ by (2).

## 3. Contacts and elimination

For $J=M/p\ge20H$ dilate the cofactor interval by
$d=\lfloor J/H\rfloor$. The products $j$ so obtained satisfy
$0.484J<j\le0.94J$, hence $pj$ lies strictly inside $I$.
Scaling multiplies modular sums by the unit $1/d$. If there are
at most $\lfloor\sqrt T\rfloor$ contacts in this row, remove them
from the block and the remaining positions can correct any residue.
Set all other unprescribed bits to zero, for example. The constraints
on that row are now harmless even if every contact bit is prescribed.
(Row positions cannot be consecutive within one row.)

Here is a bound for the total number of contacts. Proper power
rows number $O(\sqrt M)$ and contain at most $O(\sqrt M L^a)$ sites,
so their contribution, including both neighbours, is negligible.
For two prime rows we have
$$
ip\pm1=jq,\qquad 1\le i,j\le L^a,\qquad p,q>V.
$$
For each choice of sign and coprime $i,j$, the solutions have
$p=p_0+jt$, $q=q_0+it$ in an interval of length
$O(M/(ij))$. Sieving both forms gives
$O_a(Mu^2/(ijL^2))$ solutions. For detail, apply the
[arithmetic large sieve](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
with length $Z=2M/(ij)$ and limit $Q=Z^{1/3}$.
For every prime $l>L^{2a}$ through $Q$ the two roots are distinct
since the determinant is $\pm1$. The sieve denominator is at least
the sum over squarefree $n\le Q$ supported on
$L^{2a}<l\le Q^{1/20}$ of $\prod_{l\mid n}2/(l-2)$.
The unrestricted Euler product over these primes is
$\gg_a (L/u)^2$ by Mertens. Weighting by that product's expansion,
the expected $\log n$ is at most $(1/10+o(1))\log Q$, so truncation
retains at least half. This proves the bound.

Summing gives $O_a(Mu^4/L^2)$ contacts. At most
$O_a(Mu^4/(L^2\sqrt T))$ rows exceed the deletion budget.
Together with the spectral, short and proper-power exceptions this
is $O_{a,\delta,N}(M/(BLu^N))$ for every fixed $N$ by (2).
The transition band has $O(M/(BL))$ primes by the prime number
theorem. This finishes the reduction, with $C=20c$.

## 4. A sufficient condition for exact lifting

Here we specialize to $m=\lceil M/3\rceil$, $K=L^b$ for fixed
$b>1$, $a=12b$, so $V=M/K^{12}$. For a sufficiently small fixed
$\eta>0$ impose the following extra requirement on the row assignment.

* Include every **odd row site** in $[0.34M,0.481M]$ unless it
  has a prime-power divisor greater than $M/K$. Allow exceptions to
  this requirement in at most $\eta K^6$ rows of one's choice.

**Lifting lemma.** For sufficiently large $M$, any assignment
satisfying (1), the gap and endpoint tests and the extra requirement
extends to a set summing to one, with all row bits unchanged. In
fact every point of $D^{-1}\mathbb Z$ between $0.99$ and $1.01$
is attainable with those bits.

This is conditional. The proof does not give existence of a passing
assignment. The construction also works for arbitrary row bits
respecting the combinatorial constraints and extra requirement,
without (1), with grid $\sigma(A_0)+D^{-1}\mathbb Z$ instead,
where $\sigma(A)=\sum_{n\in A}1/n$ and $A_0$ includes all nonrow
sites and the assigned inclusions. This version allows application
to subsystems without assuming the full modular tests pass.

To prove this claim, let $H_0=I\setminus A_0$. These holes are
all nondivisors of $D$, and there are $o(M)$ of them by the prime
reciprocal estimate and summability over proper prime powers.
Repeat the [grid proof](mandatory.md), Sections 1–4, with these
holes. Below are the changes needed to verify the hypotheses at
each step.

1. The initial even sites $wn$ are strictly between $0.39M$ and
   $0.475M$, with $N=\lceil K^{40}\rceil$, $M/N<w<1.01M/N$.
   Here we can protect against **all** holes. Use the original
   sieve estimate with cofactor bound $K^{12}$ instead of $K$.
   This only increases the fixed power of $L$ in the cutoff for
   small sieve primes and the upper bound on the lcm of cofactors.
   The probability for a fixed list of length $h$ is still
   $L^{-h+o(1)}$, so the same union bound works. Proper powers
   above $V$ affect $O(K^{12}\sqrt M)$ integers through $M$ by
   counting possible prime bases and using their least qualifying
   power. For any one $n$ and sign each such integer forbids at most
   one $w$. Even summed over all $n\le N$ this costs $o(M/N)$
   choices. The starting width and
   alternatives are therefore unchanged in order.
2. In the later rectangles the even sites $qdxs_i$ are strictly
   between $0.35M$ and $0.48M$. Their neighbours are divisible
   respectively by primes $u_0,v_0\in(2K,4K)$, denoted by $u,v$
   in the grid proof. Remove any row $x$ for which a column has
   its corresponding neighbour divisible by $u_0^2$ or $v_0^2$,
   respectively. Indeed $x$ is in a progression of step
   $2u_0v_0$ with $O(K^6)$ positions before excluding multiples of
   $p$. Since $qds_i$ is coprime to $u_0v_0$, the extra divisibility
   excludes just one class of progression indices modulo the
   corresponding prime per column. This costs $O(K^5+1)$ rows
   over the bounded list of columns. A neighbour divisible exactly
   once by $u_0$ cannot have a prime-power divisor above $M/K$.
   A power of a different prime would leave cofactor at least
   $u_0>K$, and $u_0$ itself is too small. The same holds for
   $v_0$.
3. A hole still threatening this rectangle comes from an allowed
   exception. **Each exceptional row hits at most one rectangle
   site at this level.** Indeed write the neighbour as
   $qdxs_i+\epsilon=h Q_l$, with $\epsilon=\pm1$, $h\le K^{12}$.
   We have $qd\asymp M/K^{10}$, much larger than $2K^{12}$.
   Two hits from the same row would imply
   $qd\mid h'\epsilon-h\epsilon'$. Thus signs and cofactors
   agree, giving the same site. Products in the rectangle have
   already been made distinct. Discard each affected $x$ and all
   its columns. This loses at most $\eta K^6$ further rows.
   Before these losses every quarter has at least $c_* K^6$ rows
   with a fixed $c_*>0$ by the progression count in the grid proof.
   Choose $\eta<c_*/100$. The retained proportion of the original
   progression in the first quarter is now at least
   $(0.99)(2/3-o(1))$. If 90 percent of those retained were quiet,
   their proportion in the original progression would still exceed
   $1/2$, more than the $1/4$ needed in that proof. The last three
   quarters still supply more than twice the first quarter. Thus
   both the energy and width arguments survive.
4. At the final enlargement skip neighbours of **all** holes. This
   costs $o(M)$ sites, so the same limiting mass is available.
   Every optional deletion throughout divides $D$, hence belongs
   to no row. The original width argument applies with
   $\sigma(A_0)=\log 3+o(1)$.

This proves the translated-grid version. Under (1) the translation
is zero modulo $1/D$, proving the lifting lemma.

**Where the extra requirement matters.** It only affects rows with
$Q_p\le M/K$. Among prime rows these all have $J\ge K\ge20H$
for large $M$. The correcting interval of Section 3 lies above
$0.484M$, so every droppable row can still be dropped by setting
the required bits to one as well as all contacts and endpoints.
The exception count for the long prime rows and proper powers
remains $O_{b,N}(M/(BLu^N))$ for every fixed $N$.

In particular, suppose the unrestricted relaxation for these
endpoints is feasible but there is no exact representation with
these gaps and endpoints. Then **every** feasible assignment must
omit odd sites in the indicated band without a prime-power divisor
above $M/K$, in **more than $\eta K^6$ different exceptional rows**.
Otherwise keep all retained rows fixed and reconstruct the dropped
rows with the extra bits included. Every clause incident to a
reconstructed row holds and the lifting lemma gives equality.

More precisely, after that reconstruction some one lower prime-power
level must have **more than $\eta K^6$ distinct exceptional rows
touching its rectangle by such holes**. Fix the initial dilation
and the rectangles of the grid proof in advance, with the protections
in steps 1 and 2. If every level had at most that many hits, step 3
would work separately at every level regardless of the total number
of exceptions. This local condition is stronger than a lower bound
on their total. The global upper estimate on exceptional rows is too
large to preclude such concentration.

## 5. Finite propagation certificates

The [checker](../code/rows.py) represents attainable residues by
bit sets. For $f=\lfloor\log_p M\rfloor$ the weights are $p^f/n$
modulo $p^{f-e_p}$, cancelling powers of $p$ before inversion.
If a site cannot occur given the current forced inclusions, its
neighbour in each incident clause must occur. Iterate, rejecting
infeasible rows. If undecided, branch by including one or the other
endpoint of an uncovered edge. This is exhaustive since making both
inclusions remains possible in either branch when consistent. The
script compares the solver with and without row elimination against
exact path enumeration for all $2\le m<M\le20$ and
$\lfloor\sqrt M\rfloor\le V\le M$.

Here are two paths of prime rows. An edge $x,y$ is listed in path
order, with its first site in the earlier row.

| Primes in order | Edges | Excluded maxima |
|---|---|---|
| 89, 71, 61, 367 | 356–355, 426–427, 366–367 | 427–609 |
| 1619, 883, 1009, 937, 1499 | 9714–9713, 7064–7063, 13117–13118, 7496–7495 | 13118–13244 |

At the largest maximum in each range take **all** cofactors from
one through $\lfloor M/p\rfloor$, relaxing the lower endpoint.
The caps are $(6,8,9,1)$ and $(8,14,13,14,8)$. The script enumerates
all subsets by clearing the cofactor lcm. Each end row has only
pattern $0$ at its contact. Each internal row has exactly
$00,01,10$ at its two contacts. Thus $r$ rows can cover at most
$r-2$ of the $r-1$ edges. Equivalently a forced inclusion propagates
all the way to a contradiction. No edge alone is contradictory.

All edges lie in the required span throughout the respective ranges,
using $e>2.7$. Smaller maxima can only restrict the choices. At
$m=2$ throughout 569–609 and 13119–13244 respectively, the caps
are unchanged and neither endpoint meets a row. The script confirms
that deleting any one clause or any one row restores feasibility
in the selected subsystem. These minimality claims concern only
the indicated subsystems. Other primes can give easier contradictions
in the same ranges.

**Failure of a simpler lifting test.** At $m=190,M=570,V=400$,
omit all row sites. They are the primes above 400 through 570
together with 512 and 529. Neither endpoint is lost and no two
omissions are adjacent. The remaining sites divide $D$, so (1)
holds. Their sum exceeds one, and deleting all even interior sites
with both neighbours present lowers it below one, as checked with
exact fractions. Yet the first path rules out equality even if the
row assignment is changed. Thus modular feasibility and enough
removable mass alone do not suffice in general. This finite example
makes no claim about the threshold of the asymptotic lifting lemma.

## Remaining gap

The reduction gives no uniform contradiction for all maxima in the
finite range left by [Peng's preprint](https://hexagonmath.org/pdf/2612.00039v1).
A sparse exceptional set need not be empty. Neither the distribution
estimate nor the two finite paths force any particular conflict at
an arbitrary maximum. The lifting lemma only concerns one choice of
first denominator and requires extra bits. Hence #287 remains open
in this work.
