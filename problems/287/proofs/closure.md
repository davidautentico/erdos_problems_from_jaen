# A fixed set of rows for the high congruence in Erdős #287

David Rosa · Partial result

## 1. What can be decided before seeing any bits?

Write $D(x)=\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)$,
$L=\log M$, $u=\log L$ and $B=D(M^{11/20})$. For
$2\le m\le M/2$ an allowed subset of $I=[m,M]\cap\mathbb Z$
keeps both endpoints and has no two consecutive omissions.
The high test at a rational target $z$ asks whether an allowed
set with reciprocal sum $\sigma$ satisfies
$$
 B(\sigma-z)\in\mathbb Z. \tag{1}
$$
It requires $D(M)z$ integral, which we assume. In #287 take
$z=1$. The upper bound on $m$ includes every possible starting
point at large $M$, by integration.

For each prime $p$ put $e=v_p(B)$, $f=v_p(D(M))$. If $e<f$,
the row consists of the sites divisible by $p^{e+1}$. These
rows are disjoint, since $p^{e+1}>M^{11/20}$. The row test is
$$
 \sum_{n\ \mathrm{in\ row}} x_n p^f/n
      \equiv p^f z\pmod {p^{f-e}}, \tag{2}
$$
using inclusion bits and reducing rationals with unit denominators.
All other terms vanish after scaling. Together the equations
give (1), including any checks on empty rows. The only other
conditions are endpoint inclusions and $x_n\lor x_{n+1}$ on
consecutive row sites when all sites off the rows are present.
See [the residue proof](residue-components.md#2-passing-the-actual-residue-down-a-row).

Call a row with $p>M^{11/20}$ a prime row. Its sites are $pj$,
its height is $H_p=M/p$, and its weights are $1/j$ modulo $p$.
All other rows are called proper-power rows.

**Theorem.** Fix $a>1$. Retain all proper-power rows and all
short prime rows $H_p<L^a$. There is a deterministic choice
of further prime rows, depending only on $M,a$ and having
$$
 \sum_{p\ \mathrm{further}} H_p\ll_a M\exp(-c_a\sqrt{\log M})
 \qquad(c_a>0), \tag{3}
$$
such that for every $m,z$ above, **every** assignment on the
retained rows satisfying (2), every clause between retained
sites and the endpoints there extends to a solution of (1). In fact the same
reserves work for arbitrary residues on all discarded rows.
The proper-power rows themselves have $O(M^{0.725}L)$ sites.
The choice is made without imposing any equations or deducing
any bits on the retained rows.

In particular the high test, including any pins restricted to
the initial rows, is equivalent to its restriction to this
fixed system. The argument counts contacts with **all** sites
of the retained rows. A bound on the number omitted in one
particular solution would not suffice.

By [the lifting theorem](progressions.md#1-statement) the high test
is also equivalent to attaining $z$ exactly for sufficiently large
$M$ in its stated mass range. For example take $m=\lceil M/3\rceil$
and $z=1$. To preserve arbitrary short bits one may instead apply
[the prescribed version](progressions.md#9-keeping-the-short-rows-and-approaching-the-endpoint-sums)
with its short cutoff and margins. Only the prescribed sites above that
part threshold have this further preservation guarantee. Other
retained bits, including proper-power bits outside the prescription,
may change for the final exact sum.

## 2. A finite rule

Use the working interval $M/2<n<M$ for all starts. One may
instead choose $m_0<n<M$ with $m\le m_0\le M/2$, obtaining a
set uniform for starts at most $m_0$. Include as potential
blockers all sites of retained rows from $\lfloor m_0\rfloor$
through $M$, even if they are forced present. Take $m_0=M/2$
by default.

At an unretained prime $p$ let $J_p$ be the cofactors of its
working sites neither of whose neighbours is a potential blocker.
Test the following conditions anew after every batch.

1. If any $J_p$ fails to cover all residues by subset sums of
   $1/j$ modulo $p$, retain **all** such rows and repeat.
2. Otherwise consider the union of the sites in these lists.
   A row passes if its isolated sites (neither neighbour in this
   union) alone give full coverage, or if for all $1\le t<p$
   $$
     \sum_{j\in J_p}\|t j^{-1}/p\|^2
       \ge 10\lceil\log_2 M\rceil . \tag{4}
   $$
   Here $j^{-1}$ is the inverse modulo $p$ and the norm is
   distance to the nearest integer. Retain all rows failing
   both tests and repeat. If all pass, stop.

Subset sums and the energy comparisons require only finite
integer arithmetic. To see the guarantee at stopping, orient
each adjacency in the union independently and fairly. A site
is available if all incident edges point to it, including
isolated sites. Available sites are mutually nonadjacent. Within
a row the indicators are independent by spacing, and their
probabilities are at least $1/4$. We may take $M\ge4$ so
unretained primes exceed two.

For a fixed available list, fair subset bits give nonconstant
Fourier magnitudes bounded by
$\prod_{j\ \mathrm{available}}\exp(-2\|t j^{-1}/p\|^2)$
from the cosine bound. In expectation over orientations this is
at most $\exp(-\frac14\sum_{J_p}\|t j^{-1}/p\|^2)$, since
$1-e^{-2v}\ge v$ for $0\le v\le1/4$. By (4) the expected sum
over all such rows and frequencies is below one, even counting
$M^2$ terms. Thus some orientation gives full coverage in every
row by Fourier inversion. Rows passing on isolated sites need
no estimate. One can find an orientation in polynomial time in $M$. Use
the sum over rows relying on (4) and their nonzero frequencies
of $\prod_j(1-v_j\mathbf 1_{j\ \mathrm{available}})$, where
$v_j=\|tj^{-1}/p\|^2$. This also dominates the Fourier sum since
$e^{-2v}\le1-v$ on $[0,1/4]$. Its initial expectation satisfies
the same bound. Fix each edge to avoid increasing the conditional
expectation. Independence within a row persists under partial
orientations, so the expression can be averaged by rational
arithmetic of polynomial bit length.
Starting with all unretained sites included, delete subsets
in these reserves to meet any targets. This proves extension.

Every newly retained row fails (4) because (4) alone implies
full coverage of the original list. The argument below bounds
the total cost of those failures. The same proof permits adding
one failed row at a time.

## 3. How many contacts does failure need?

Put $X=\exp(\sqrt L)$. A contact here means a site in the
working interval with at least one neighbour in a previously
retained row. Within a batch take any fixed order, charging
only contacts already present before that batch.

* For $L^a\le H_p<X$ every newly retained row has at least
  $b_a H_p$ contacts for some $b_a>0$.
* For $H_p\ge X$ every newly retained row has all but $o(H_p)$
  of its working sites in contact, uniformly.

Here and below estimates are for sufficiently large $M$. Write
$H=H_p$. For $H\le L^{1200}$ in the first assertion there are
$\gg_a H$ indices $H/2<j<3H/4$ with a prime factor exceeding
$L$. When $1<a\le1200$ count multiples of primes in
$(H^{1/a},H^{1/((a+1)/2)}]$ by Mertens and bounded multiplicity.
If a fixed positive fraction of $H$ such sites remains clear,
the [small-phase estimate](parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums)
gives energy $\gg H^{1-2\eta}\gg L$ with $a(1-2\eta)>1$.
This contradicts failure. If $a>1200$ this range is empty.

For $H\ge L^{1200}$ count $j$ divisible by two distinct
primes from $(L^{30},L^{40}]$. There are $\gg H$ such indices
in the same interval. The first moment of the number of pairs
is $\gg H$ by Mertens, and its second moment is $O(H)$ by
expanding into at most four distinct primes, product at most
$L^{160}$. A positive fraction of clear indices of this kind
implies energy $\gg H/L^{80}$ by the
[rich cofactor estimate](cutoffs.md#very-long-lists).
This proves the first assertion.

For $H\ge X$ enlarge the upper end of the prime interval to
$W=\exp(u^2)$. The number of distinct such divisors of $j$
on $[1,H]$ has mean $\mu=\sum_{L^{30}<s\le W}1/s+o(1)$
over primes, tending to infinity. Its variance is at most
$\mu+o(1)$ by the same calculation with rounding cost
$O(W^2/H)$. Thus all but $o(H)$ indices have two of them.

For completeness the rich estimate works here with the new
upper end. At any frequency $0<t<p$ let $a_j$ be the centred
residue of $t/j$. Count $j=xs$ with $s$ a prime of the enlarged
interval, $x$ divisible by another one, and $|a_j|\le p/(4W)$.
In each dyadic range $S\le s<2S$ starting at $L^{30}$, for
fixed $x$ all counted $s$ give the same integer $s a_{xs}$
by size and congruence. Hence $xs a_{xs}=t+k_x p$ with
$|k_x|\le 2H$. Column sets of different $k_x$ meet in $O(L)$
primes since shared primes divide the difference. Those $x$
with fewer than $S/L^8$ columns cost $O(H/L^8)$ pairs.
The others have $O(L^8)$ distinct $k_x$, since $\lceil4L^8\rceil$
representatives would have union size at least
$4S-O(L^{17})>2S$. For each value, $x$ is divisible by a prime
above $L^{30}$ dividing the same nonzero integer $t+k_xp$,
which has $O(L)$ prime divisors. This costs $O(LH/(SL^{30}))$
choices of $x$ per value. Even counting $2S$ columns each and
summing $O(u^2)$ dyadic ranges, the total is $o(H)$.
A positive fraction of clear indices now implies energy
$\gg H/W^2\gg L$. This proves the second assertion.

## 4. Contacts with rows of height below $X$

For any fixed $b>0$, prime rows $p$ of height at least $L^a$
with at least $bH_p$ sites adjoining a prime row of height
below $X$ have total height
$$
 \ll_{a,b} M\exp(-c_b\sqrt L). \tag{5}
$$
Count even contacts outside the working interval, on $[1,M]$.
In a range $Y\le H_p<2Y$, for one sign there are at least
$bY/2$ distinct $j\le2Y$ with
$$
 pj\pm1=h r,\qquad h<X,\qquad r>M/X\text{ prime}.
$$
Each such value avoids primes in $(X^2,X^A]$ for fixed $A>2$
and large $M$. Put $k=\lfloor L/(100 A\log X)\rfloor$.
For any $k$ distinct indices and one sign, each of these sieve
primes excludes $k$ distinct classes of $p$ except possibly
when it divides
$$
 \prod_i j_i\prod_{i<i'}(j_i-j_{i'}).
$$
Discard these prime divisors. The product is nonzero with log
absolute value $O(k^2L)$, so the discarded reciprocal sum
is $o(1)$ uniformly. This step allows $Y$ much larger than $X$.

Apply the [arithmetic large sieve, Theorem 0.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
to $1\le p\le M/Y$ with limit $(M/Y)^{1/3}$.
The full squarefree denominator has product
$\prod_s(1+k/(s-k))\ge\exp(k(\log(A/2)+o(1)))$
over the remaining primes by Mertens. Its normalized weights
have expected log modulus $\sum_s k(\log s)/s\le(1+o(1))L/100$.
Since $Y\le M^{9/20}$, truncation retains at least half the
weight. The count per tuple is $O((M/Y)(4/A)^k)$.
Each row in question supplies at least $(bY/4)^k$ ordered
tuples since $k=o(Y)$, out of at most $2(2Y)^k$ with signs.
Take $A>64/b$. This gives $O((M/Y)2^{-k})$ rows per range.
Multiplying by $2Y$ and summing $O(L)$ ranges proves (5).

Proper-power rows have $O(M^{0.725}L)$ sites in total.
Indeed prime powers of exponent at least two in $[Z,2Z]$
number $O(\sqrt Z L)$, and each has at most $M/Z$ multiples.
Sum dyadically from $M^{11/20}$. All contacts with these rows
can be paid for individually, at most twice per site.

## 5. Missing edges in the very long rows

There is an absolute $\rho>0$ such that outside rows of total
height $O(M\exp(-c\sqrt L))$, every prime row of height
$H\ge X$ has at least $\rho H$ working sites $n$ such that
$n+1$ belongs to **no prime row**. We do not exclude proper
powers from $n+1$ in this assertion.

Take $Y\le H<1.05Y$ with $Y\ge X$, $J=(0.55Y,0.70Y]\cap\mathbb Z$.
For each prime $M^{0.46}<s\le M^{0.49}$ let
$$
 f_s(d)=\#\{j\in J:dj+1\equiv0\pmod s\}.
$$
All $j<s$ since $H\le M^{0.45}$, so $f_s$ is a zero-one
function on the residues with mean $|J|/s$. The sum of means
is $(\log(0.49/0.46)+o(1))|J|$. For $G$ the sum of the
centred functions, the sum of squared Fourier coefficients
is $O(Y)$ by Parseval. The nonconstant frequencies for different
primes are disjoint and have mutual spacing at least $M^{-0.98}$.
Consequently
$$
 \sum_{1\le d\le M/Y}|G(d)|^2
 \ll (M/Y+M^{0.98}L)Y .
$$
Indeed expand the square, bound off-diagonal geometric sums by
the inverse distance modulo one, and sum over each row of
frequencies by spacing, using $2|ab|\le |a|^2+|b|^2$.

Rows getting less than half the mean therefore have total
height $O(M/Y+M^{0.98}L)$ in this range. Summing proves the
exceptional estimate. For any other row, each $pj+1$ accounts
for at most two of the primes counted. Moreover it cannot be
a multiple of a prime above $M^{0.55}$ since
$0.46+0.55>1$. This proves the claim, for instance with
$\rho=10^{-3}$.

## 6. Paying for all rounds together

Let $A$ be the union of working sites of all retained prime
rows with $H\ge X$, and $T$ their total height. Write $E_0$
for an error $O_a(M\exp(-c_a\sqrt L))$, reducing the constant
in the exponential as needed.

Each such row when retained had all but $o(H)$ sites in contact
with earlier rows. By (5) with $b=\rho/4$, at most
$\rho T/4+E_0$ of these contacts need be paid for by rows
of height below $X$. Proper powers cost another $E_0$.
All other contacts can be charged to internal edges of $A$,
apart from at most two edges at the ends of the working interval.
**Each edge can be charged only once**, by its later endpoint.
Hence for sufficiently large $M$ the number of internal edges
is at least $|A|-\rho T/2-E_0$.

Count the same edges by their left endpoints. Section 5 excludes
at least $\rho T-E_0$ of those endpoints, so the number is at
most $|A|-\rho T+E_0$. Thus $T\ll_a M\exp(-c_a\sqrt L)$.

Finally each further row with $L^a\le H<X$ has at least
$b_a H$ contacts. Those with at least half paid for by prime
rows of height below $X$ are covered by (5) with $b=b_a/2$.
All others can be charged to the very long retained rows or
proper powers, at most twice per site. This proves (3) and
the theorem.

## 7. A shorter cutoff at the entropy scale

For $m\le M/2$ we can go further. Let $s(n)$ be the natural
logarithm of the number of different rational sums of subsets
of $1,1/2,\ldots,1/n$, and put
$$
 b=\min\{n:s(n)\ge L\},\qquad W=b/L.
$$
This is the entropy scale in the [prime-row proof](rows.md).
For an absolute constant $C$, one may retain just

* all prime rows of height below $Cb$, and
* an assignment-independent set of other rows, including the
  proper-power rows, with **total site count** at most
  $O(M\exp(-\exp(cW)))$ for some absolute $c>0$.

The universal extension conclusion for (1) is unchanged. The
extra cost is $o(M/L^N)$ for every fixed $N$. The site bound
matters because a small number of long rows could otherwise
still affect many short rows.

### Inputs from the earlier argument

Apply Sections 1–6 with $a=2$. We use two estimates from
[Sections 1–2 of the prime-row proof](rows.md#1-entropy-estimates-and-short-rows).
Here $b$ is called $B$ there. We have
$$
 u/(\log u)^2\ll W\ll u,\qquad s(\lfloor b/2\rfloor)=(1/2+o(1))L.
$$
For some sufficiently large constant $c_0$ let $h=c_0 b$.
There is an absolute $\gamma>0$ with $T=\exp(\gamma W)\le L^{1/4}$
such that, except for $O(M\exp(-T/20))$ primes $p>M/L^2$
through $M$, reciprocal subset sums on $[0.51h,0.94h]$ cover
all residues modulo $p$ after removal of any $\lfloor\sqrt T\rfloor$
positions or fewer. This is the deletion-resistant interval
estimate there. In particular $T$ exceeds every fixed power of
$u$ eventually. We use the interval estimate, not the earlier
total-contact bound.

### Bounding the sites on exceptional rows

Take $C=60c_0$. For a prime row $Cb\le H_p<L^2$ put
$d=\lfloor H_p/h\rfloor$. The test block
$j\in d([0.51h,0.94h]\cap\mathbb Z)$ lies strictly inside
the working span of denominators from $M/2$ to $M$, since
$0.51(1-1/60)>1/2$. Dilation by $d$ is a unit.
Discard from the block all sites adjacent to any other row
of the retained system, counting even contacts outside $I$
on $[1,M]$. If the remainder covers all residues, release
this row. To reconstruct, first set all its sites outside the
remainder to included. This takes care of every incident
clause of the retained system. Correct the residue on the
remainder. Released rows cannot interfere. Then apply the
extension of Section 2 to the discarded long rows.

Rows in this range touching any proper-power or extra row of
Section 1 cost at most $O(L^2)$ per such contact and hence
$O(M\exp(-c'\sqrt L))$ sites. The spectral exceptions above
cost $O(L^2 M\exp(-T/20))$. For the remaining failures, at
least $\sqrt T/2$ indices in the block with a common sign have
$$
 pj\pm1=h' r,\qquad h'<L^2,\qquad r>M/L^2\text{ prime}.
$$
Fix $d$ (at most $L^2$ choices), a sign and
$k=\lfloor T^{1/4}\rfloor$ distinct indices in the block.
Sieve $1\le p\le M$ at primes $L^3<s\le M^{1/(100k)}$.
Each excludes $k$ distinct classes because $j<L^2$ and all
the indicated neighbours avoid $s$. With sieve limit $M^{1/3}$,
the count surviving is
$$
 \ll M(C_1 k u/L)^k.
$$
Indeed $\sum_s 1/s=\log(L/(300ku))+o(1)$ on the sieve
interval by Mertens. Use the same product and mean log estimate
as in Section 4. Every exceptional row supplies at least
$(\sqrt T/4)^k$ tuples from at most $(C_2 L u)^k$ possibilities
for fixed sign and dilation. After summing and paying at most
$L^2$ sites per row, the cost is
$$
 \ll M L^4(C_3 k u^2/\sqrt T)^k\ll M L^4 2^{-k}.
$$
Together these bounds give the stated exceptional site count
after decreasing $c$. Here and in this argument all choices
can be made before reading any assignments.

## 8. How many clauses require joint decisions?

At $z=1$ the remaining row equations reduce to independent
modular subset sums and at most
$$
 O(M/L^2) \tag{6}
$$
binary clauses. The estimate holds even for arbitrary right
sides on all rows except those prime rows with $H_p\le b/2$,
where we require zero. With arbitrary right sides throughout
one can instead obtain $O(M(1+\log u)^2/L^2)$ clauses.
These counts give corresponding bounds on the **exponent** of
the search time apart from polynomial factors in $M$, by
branching on a covering endpoint of each remaining clause.
We give details including how to avoid computing the asymptotic
constants in an implementation.

### Edges between ranges of comparable heights

For any two height ranges $P\le H_p<2P$,
$Q\le H_q<2Q$ with $1\le P,Q\le L^2$, the number of edges
on $[1,M]$ between these prime rows is $O(M/L^2)$ uniformly.
Write $ip\pm1=jq$ with $i\le2P$, $j\le2Q$ coprime to one
another. Then $p=p_0+jt$, $q=q_0+it$. The interval for $t$
has length at most
$$
 Z=2M/\max(Pj,Qi).
$$
For odd sieve primes $s\nmid ij$ the two roots are distinct
since the determinant is a unit. The sieve with limit $Z^{1/3}$
gives a count $O(Z f(i)f(j)/L^2)$ with
$f(n)=\prod_{s\mid n}(1+O(1/s))$ over primes, for instance
$f(n)=\prod_{s\mid n}(1+6/s)$. In detail, use odd primes
through $Z^{1/100}$, omitting divisors of $ij$. The unrestricted
product of $1+2/(s-2)$ there is $\gg L^2$ before omissions
since $\log Z\sim L$. Each omitted factor is at most $1+6/s$.
The mean log is at most $(2/100+o(1))\log Z$, so truncation
retains at least half the weight.

By expansion $\sum_{n\le v}f(n)\ll v$ since
$\prod_s(1+6/s^2)$ converges. Divide $0<\max(i/P,j/Q)\le2$
into dyadic intervals $(w/2,w]$. The sum of $f(i)f(j)$
there is $O(w^2PQ)$, while $Z\le4M/(wPQ)$. Summing the
resulting geometric series proves the edge bound.

### Zero on the shortest rows

For $H_p\le b/2$ any nonempty zero subsum would yield a
nonzero rational value from the list through $\lfloor b/2\rfloor$
whose numerator is divisible by $p$. There are at most
$M^{1/2+o(1)}$ values and each numerator has log size $O(b)$
after clearing the lcm. Thus the exceptional primes here also
cost only $M^{1/2+o(1)}$ sites. The rest of these rows are
empty of inclusions. Reject a missing endpoint or two forced
consecutive omissions, and turn remaining incident clauses
into required inclusions on the opposite sites.

After Section 7 all exceptional sites together contribute
$o(M/L^2)$ incident edges. The remaining variable rows have
$b/2<H_p<Cb$, covered by a constant number of dyadic ranges.
This proves (6).

### Arbitrary residues

In the small range $H_p\le L/u^5$, release leaf rows of degree
zero or one in the full current graph. Determine degrees before
excluding any row touching an exceptional site from eligibility. A row
with no edge only needs its own equation and pins. A row with
one edge either can cover that edge or forces its opposite
endpoint, unless already infeasible. A pair of leaves joined
only to one another may be tested together. Rows excluded due
to touching an exceptional site cost at most $O(L^2)$ per
excluded row in this calculation.

For $Y\le H_p<2Y$ in this small range, an ordered pair of
distinct incident edges gives two distinct conditions
$pj_i+\epsilon_i=h_i q_i$, with $j_i\le2Y$, signs
$\epsilon_i=\pm1$ and $q_i>M/L^2$ prime, $h_i<L^2$.
The signed indices are distinct since a neighbour has at
most one such prime factor. For each fixed pair, at primes
$L^3<s\le(M/Y)^{1/100}$ there are three distinct exclusions
on $p$, including zero for primality of $p$. The same sieve
with limit $(M/Y)^{1/3}$ gives $O((M/Y)(u/L)^3)$ possibilities.
Thus summing over indices and dyadic ranges costs
$O(M(L/u^5)(u/L)^3)=O(M/(L^2u^2))$ ordered pairs.
They pay for every edge incidence at degree at least two.
The remaining heights between $L/u^5$ and $Cb$ fit in
$O(1+\log u)$ dyadic ranges, proving the general assertion.

### Implementation of the bounds

For complexity purposes start at $a=2$ (one may round the
height threshold up using $\lceil\log_2 M\rceil^2$ instead).
In Section 7 simply release any short prime row with full
coverage on all its interior noncontact sites in the retained
system, with both endpoints always reserved. This includes
every release proved using a test block. Check rows forced
empty by testing every possible single inclusion when their
target is zero. Apply the leaf rule and branch on residual
clauses. These reductions can only reduce the required number
of binary decisions. Taking the slightly larger rounded
threshold only changes fixed constants in the proof, with
$s>L^3$ still larger than the cofactor bounds.

All subset-sum tests, (4) and all batches use polynomial time
in $M$ by integer tables. In particular the row moduli in (2)
are at most $M$. A branch only specifies required inclusions,
after which each row is tested separately. The bound is for
deciding (1), with targets reduced modulo one or precomputed row residues.
For $z=1$ it can also be used as a necessary test at any finite
$M$. The lifting theorem has no explicit starting threshold.

## 9. The least universal set

Fix any required seed of rows and either one start $m$ or a set
of permitted starts. Call a superset of the seed **universal**
if, for each such start and every target vector, every assignment
passing the tests on that superset extends unchanged to all rows.
All row residues are independent as targets. In fact for
$z=t/D(M)$ the map $t\mapsto p^fz$ modulo $p^{f-e}$ is
multiplication by a unit at each prime, so use CRT.

There is a **least** universal set under inclusion. Here is a
finite procedure and a way to certify mandatory rows. Begin at
the seed $S$. Take any allowed partial assignment on $S$, meaning
the endpoint and internal gap clauses hold, and set its targets to
the values it supplies. Give the other rows arbitrary targets.
If extension fails, take an inclusion-minimal nonempty set $U$
of other rows on which extension already fails. Only endpoints,
equations and clauses internal to $S\cup U$ are imposed in this
test. Adjoin all of $U$ to $S$ and repeat. If there is no
failure for any of the starts, assignments or targets, stop.

Indeed suppose a universal set $P$ contains $S$ and misses at
least one member of $U$. Extend the witness on $S$ to
$S\cup(P\cap U)$ by minimality. Include every site of the
other rows of $P$. This preserves the clauses and endpoints.
Choose new targets on those other rows to match, keeping all
targets on $S\cup U$ unchanged. Universality of $P$ would
give the impossible extension to $U$. Thus $U\subseteq P$.
Induction proves that the final set lies in every universal set.
The proof also works when only a subsystem of rows is imposed.
It gives no efficient bound on the search for witnesses.

In particular, for a single span with working interval $m<n<M$,
a row added by step 1 of Section 2 is mandatory relative
to the rows already required **if coverage still fails when
endpoint neighbours are ignored as blockers** and $p\ge5$. To see this, for one such row
omit one retained neighbour per blocked interior site, including
everything else on retained rows. Use only nonendpoint neighbours as blockers here. The
chosen omissions are nonadjacent since sites in the new prime
row are spaced by at least five. Then request a missing deletion residue,
equivalently subtract that residue from the all-included row
value. This is a singleton witness $U$. The sufficient rule of
Section 2 may conservatively count endpoint neighbours and uses
the possibly smaller working interval for a uniform guarantee.
It need not be minimal. A witness at one start also certifies
necessity for any family containing that start.

The site bound (3) therefore applies to the least universal set
over the seed in Section 1. This property is stronger than
preserving solvability for one prescribed right side. Changing
targets outside a conflicting subsystem is essential in the proof.

## 10. Finite tests

Run `python3 -B problems/287/code/closure.py` from the repository
root. The [checker](../code/closure.py) uses the entire open
span for each single-start test. Cutoffs on the short heights
are chosen directly in these small examples. They do not measure
the asymptotic constants.

### A second round can matter even at zero

In $[261,782]$ impose only prime rows $283,71,61$, starting
with 283. Both 71 and 61 cover every residue on their own.
The two clauses are the pairs $(283,284)$ and $(426,427)$.
After treating 283 as retained, row 71 has just 60 residues
without site 284. Treating 71 as retained leaves 46 residues
at 61 without site 427. Thus the two step-1 batches add 71
and then 61.

At zero the row for 283 must omit everything. Keeping 284
leaves exactly one solution at 71, with cofactors
$4,5,7,10,11$. This forces 426 absent. No zero solution at
61 includes 427. The first two rows pass together and 61
passes alone. All three are impossible.

### Two rows forced together

In $[99,297]$ consider the two rows 37 and 31. Each represents
every residue on its own. Their only adjacency is $(185,186)$.
At 37 the residues for which 185 is impossible are
$1,5,7,12,21,26,28,32,35$. At 31 the analogous list for 186
is $18,21,22,25$. Exactly 36 of the $37\cdot31$ joint targets
fail. Each gives a minimal two-row witness from the empty seed.
In particular both rows are required for universality even in
the full system. The two-row system passes at zero.

### At zero there need not be a least set

Consider just rows $271,197,241$ in $[724,2170]$. The seed
of rows with $H_p<9$ consists only of 271. The two clauses
join 2168 to each of 2167 and 2169. The latter two sites lie
in the longer rows 197 and 241, which at zero both omit
everything. The zero choices at 271 are the empty set and
the sites with cofactors $3,5,6,7,8$. Only the latter contains
2168. Thus the system is feasible.

If we require extension only at the zero vector, the seed alone
fails because of its empty choice. Adjoining **either** longer
row forces 2168, so every passing assignment on the enlarged
seed extends. The two minimal supersets have intersection equal
to the seed. Hence there is no least one in this fixed-target
version, even in a feasible subsystem. This example concerns
the selected rows. It gives no full representation of one.

### Five rounds in the full high test

Take $m=8732$, $M=26195$, so $\lfloor M^{11/20}\rfloor=269$.
Seed all proper-power rows and prime rows with $H_p<6$.
The 2320 initial rows are followed by step-1 batches of sizes
$454,55,17,10,1$. The last is the row at 317. Its clear list
drops from eleven sites giving 317 residues to eight giving
197 residues. Only 271 and 311 remain outside the retained
set. Both have full coverage on isolated sites. Rechecking
with fixed endpoints never used as blockers certifies the
necessity of each batch. Thus for this span and seed the
computed set is the least universal set.

The checker also exhausts 12,908 combinations of a retained
assignment and an outside target in 64 two-row projections.

## 11. What remains

Even the least universal set may contain rows that are entirely
harmless at zero, as the two-row example shows. Conversely the
three-row example prevents dropping every longer row that passes
separately. Bound (6) still allows many coupled decisions. No
estimate here forces an inconsistent component in every span
between the [finite certificate](mandatory.md#finite-certificate)
and [Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1).
Thus the reduction does not decide #287.
