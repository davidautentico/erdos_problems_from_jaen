# Actual residues on the remaining rows of Erdős #287

David Rosa · Partial result

## 1. Three conclusions

A row can have too few free sites to cover its whole residue group
and still meet the particular residue needed. The issue is which
neighbours it can keep **together** while meeting that residue.

* Sections 2–3 give an exact test on the remaining high rows.
  A tree of cycles and single edges admits a direct algorithm
  even with arbitrarily many cycles. It also optimizes any linear
  score on the row bits.
* Section 4 gives a zero-residue example using 13 primes. All
  individual propagation tests and even simultaneous fractional
  row choices pass. The integer test fails. The obstruction uses
  two triangles sharing one row and is minimal in the 14 specified
  gap clauses. It rules out the indicated starting denominators
  at 428 consecutive maxima already within the known finite range.
* Sections 5–6 give a sufficient lifting theorem. It allows unequal
  cutoffs at different primes. To get simultaneous corrections it
  suffices to do well against **each weighting** of the remaining
  levels, possibly with different row assignments for different
  weights, under a bound on how many sites of one level a component
  touches. There is also a version using just linear scores.

The exact test concerns the modular and gap constraints. The
lifting step is where additional hypotheses enter. The argument
does not settle #287.

## 2. Passing the actual residue down a row

Let $I=[m,M]\cap\mathbb Z$, $2\le m<M$, and let $E$ divide
$D(M)$, where $D(x)=\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)$.
Assume $D(\sqrt M)\mid E$. For a rational target $z$ with
$D(M)z$ integral we first test
$$
 E(\sigma(A)-z)\in\mathbb Z,\qquad
 \sigma(A)=\sum_{n\in A}1/n. \tag{1}
$$
Keep both endpoints and allow no two consecutive omissions.
Include all divisors of $E$ in $I$ provisionally. Restoring such
sites preserves (1) and the gap condition. For necessary tests
one may omit endpoint requirements or select just some primes
and some clauses.

For each prime $p\le M$ write $e=v_p(E)$, $f=v_p(D(M))$ and
$g=f-e$. When $g>0$ the row is the set of sites $n$ divisible
by $p^{e+1}$. These rows are disjoint. A stratum consists of
the sites $p^{e+i}j$ in that row with $p\nmid j$ and fixed
$1\le i\le g$. Use bits $x_n$ for inclusion. The required
row equation is
$$
 \sum_{i=1}^g p^{g-i}\sum_{p^{e+i}j\in I,\ p\nmid j}
       x_{p^{e+i}j}j^{-1}
 \equiv p^f z\pmod {p^g}. \tag{2}
$$
Reduce rationals with denominator coprime to $p$ in this equation.
Indeed, terms off the row vanish after scaling by $p^f$ and
reducing modulo $p^g$. These tests jointly give (1), including
the check of a possibly empty row.

In particular, for $z=1$ the right sides vanish. One must still
allow carries between strata. Given a remaining target $b$ modulo
$p^i$, require the unscaled stratum sum $s_i$ to agree with $b$
modulo $p$, then pass $(b-s_i)/p$ modulo $p^{i-1}$ down to
the next stratum. Start at $i=g$ with the right side of (2).
For example take $I=[4,12]$, $E=6$ and $p=2$. The row sites
$4,8,12$ have weights $2,1,2$ modulo four. Target two requires
the top bit at 8 to vanish. Both remaining bits together are
impossible for this target, whereas both work at target zero.
This example illustrates the equation alone.

Between consecutive row sites $n,n+1$ put a clause
$x_n\lor x_{n+1}$. They necessarily belong to distinct rows.
A **request** to a row is a set of sites to include, in addition
to its fixed inclusions. It is supported if some solution of (2)
includes all of them. One computes this by subtracting their
weights and testing the remaining residue by subset sums.
For each remaining clause, if a site cannot be included then
require the opposite endpoint. Delete covered clauses and repeat,
rejecting an unsupported row. This is the propagation of the
[prime-row note](rows.md) with the actual right sides. At a
fixed point, either endpoint of each remaining clause can be
included separately within its row.

## 3. Exact combination of local choices

Form a multigraph on the rows with one edge for each remaining
clause. A component is feasible exactly when its edges can be
oriented so that every row supports the sites of all its incoming
edges. Indeed, orient to one included endpoint, or conversely
choose witnesses independently after orientation. Two edges may
ask for the same site.

Thus trees and components with just one cycle always pass after
successful propagation. Orient a tree away from a root, or orient
the cycle consistently and the attached trees outwards. Each row
receives at most one edge. The next case can already fail.

### A component with two independent cycles

Consider a connected graph with one more edge than vertices
after propagation. Strip leaves by orienting their edges outwards
from the part that remains. The minimum degree in the remaining
graph is two and the sum of degrees minus two per vertex is two.
Thus there is either one degree-four vertex or two degree-three
vertices, all others having degree two. Tracing paths through
degree-two vertices gives the following exhaustive list. A cycle
of length two is allowed for parallel edges.

* **Two cycles at one vertex.** A cycle can be covered without
  asking its common vertex for anything if and only if some
  internal row supports both of its cycle incidences. Necessity
  follows by counting edges and sufficiency by directing both
  paths towards that row. Otherwise the common vertex must
  support at least one of the two ends of the cycle. Either one
  suffices by cyclic orientation. Test the resulting requests
  jointly on the common vertex.
* **Three paths between the degree-three vertices.** If an internal
  row can take both incidences, direct that path towards it and
  the other paths in opposite directions. Otherwise each path
  needs one end. Feasibility is then equivalent to at least one
  of the two end rows supporting a pair of incidences from
  distinct paths. Direct those paths to that end and the third
  to the other.
* **Two disjoint cycles joined by a path.** Apply the first rule
  separately at the two attachment vertices. If an internal row
  can take both path edges, direct towards it. Otherwise one of
  the attachment vertices must also accept the path incidence
  along with its cycle requirement. Test both possibilities.

Here supporting both incidences asks for only one bit if they
coincide. A path of length one has no internal row. The three
rules follow also from the general algorithm below.

### Arbitrarily many cycles

A cactus is a graph in which no edge belongs to more than one
simple cycle. Suppose deleting $k$ specified clauses leaves a
cactus forest. With $n_p$ sites and modulus $d_p=p^g$ at row $p$,
and $s$ clauses, feasibility and the maximum of any additive
score $\sum_n w_n x_n$ on the row bits of feasible choices can
be computed in
$$
 O\left(2^k\left(1+s+\sum_p (1+n_p)d_p\right)\right) \tag{3}
$$
elementary arithmetic and comparison operations once the rows
and clauses are given. This is a bound in the **values** of the
moduli. For large moduli direct enumeration of a short row can
be preferable.

Branch on a covering endpoint of each deleted clause, retaining
both choices as separate branches. Root the remaining cactus
components at rows. Their blocks are single bridges and cycles,
joined at articulation vertices in a tree. For instance one
can obtain the blocks by depth-first search, recording each
back edge with its tree path. These cycles have disjoint edges,
and every other edge is a bridge. Process from leaves upwards,
using $-\infty$ for impossible states.

A row sends its parent block the optimum below the row for each
exact pattern of its sites incident to that block, at most two
bits. A bridge sends the parent row a unary score by maximizing
the child message subject to the clause. A cycle sends the
parent row a score on its two incident bits. For each fixed pair
at the parent, removing the parent leaves a path. Maximize the
sum of the other row messages subject to the successive clauses
by carrying the last bit along this path. This costs linear time
in the cycle length since there are at most four states per row.
If the two sites coincide, only equal bits are allowed.

At a row the child scores give unary terms and terms on pairs
of sites. Each site is in at most two pair terms since it has
only two neighbours in $I$ and the cycles use distinct edges.
A term on two copies of one site is unary. Thus on the sites
of this row the pair terms form paths, cycles and isolated sites.
Traverse these pieces in order, keeping the partial weighted
residue of (2) and the last bit. For a cycle keep the first bit
as well to charge the closing term. Pass the residue from one
piece to the next without resetting it. Enforce all fixed bits,
including the tested parent pattern. The target entry at the
end is the desired optimum. The state count per step is at most
a constant times $d_p$. This proves (3) by induction over the
blocks. Backtracking supplies witnesses. For feasibility alone
all finite scores can be zero.

The [reference implementation](../code/residue_components.py)
uses the equivalent elimination order. Suppress a row with at
most two external incidences, maximizing over its bits, and send
the score on the zero, one or two opposite bits. Combine terms
on the same row internally as above. Such a row always exists
in a cactus by taking a leaf block, and suppressing it preserves
the cactus property. The code scans the graph to choose each row
for clarity. Bound (3) uses the linear block schedule.

### Why fractional tests need not suffice

A fractional test gives each row a probability distribution on
its own allowed subsets and asks that the two inclusion
probabilities across each clause sum to at least one. This
includes every inequality obtained by weighting the clauses
nonnegatively and comparing their total weight with the sum of
the maximum incident weights each row can cover. Indeed the
expected incident weight at each row is at most its maximum.

If every row can cover its incidences in two choices, a half
mixture passes. But a cycle can demand a definite inclusion at
an attachment vertex. Two such demands can be incompatible even
when fractional cover is exact on every cycle edge. The next
example uses actual zero right sides throughout.

## 4. A zero-residue obstruction with two cycles

**Finite theorem.** A set of denominators greater than one
summing reciprocally to one cannot have all successive gaps at
most two if
$$
 278975\le M\le279402,\qquad \min A\ge90131,\qquad M=\max A.
$$
This is a structural example inside the [previously checked
range](mandatory.md). It does not extend that range.

Relax the domain to $[90131,279402]$ with no forced endpoints.
By integration $\min A\le M/e+1<106010$ since $e>2.7$.
Thus every consecutive pair in $[106010,278975]$ must have at
least one site included. Only the fourteen pairs below will be
used. At each listed prime $p$, $p^2>279402$ and the reciprocal
sum of the selected cofactors must be zero modulo $p$.

The eight auxiliary rows below have only the empty solution.
The last column is the neighbouring site therefore required by
one gap clause per row.

| Prime | Allowed cofactors | Omitted site | Required site |
|---:|:---:|---:|---:|
|15451|6–18|108157|108156|
|19571|5–14|254423|254424|
|25057|4–11|275627|275626|
|29153|4–9|116612|116611|
|42061|3–6|126183|126182|
|84121|2–3|252363|252364|
|139487|1–2|278974|278975|
|187471|1|187471|187472|

For the five remaining rows, the counts in the last column
are numbers of zero-sum choices with the required cofactors
present and the two indicated bits in order $00,01,10,11$.

| Prime | Cofactors | Required cofactors | Tested cofactors in order | Counts |
|---:|:---:|:---|:---|:---|
|9013|11–30|12, 14, 28|26, 13|7, 2, 3, 0|
|10601|9–26|11, 24, 26|20, 10|1, 1, 2, 0|
|11159|9–25|25|19, 21|3, 1, 2, 0|
|11717|8–23|16|20, 10|0, 1, 1, 0|
|11779|8–23|none|18, 9|1, 2, 3, 0|

The [checker](../code/residue_components.py) verifies the tables
by enumerating subsets after multiplying by the lcm of the allowed
cofactors. For a row $[a,b]$ take $T=\operatorname{lcm}(a,\ldots,b)$,
start with sum zero, and for each $j=a,\ldots,b$ branch by adding
zero or $T/j$. At the end keep multiples of $p$ with the required
inclusions. The largest enumeration has $2^{20}$ subsets.

For each $n$ equal to $212021=19\cdot11159$ or
$234339=21\cdot11159$, take the three clauses
$$
 (n-1,n),\quad(n,n+1),\quad ((n-1)/2,(n+1)/2).
$$
For the first $n$ the outside rows are 10601 and 11779, and for
the second they are 9013 and 11717. Omitting $n$ forces $n-1$
and $n+1$, so by the table neither half can occur. The third
clause rules this out. Both $n$ must therefore occur, contradicting
the row of 11159. This proves the theorem.

In the selected system take, independently in each of the five
rows, a half mixture of one $01$ choice and one $10$ choice.
Every triangle edge receives fractional cover exactly one. The
auxiliary clauses are covered deterministically. All six remaining
clauses survive ordinary forced-bit propagation. Every one of the
fourteen clauses is indispensable in this relaxation. The checker
verifies this by exact search over the contact patterns and tests
each row deletion as well. The further physical adjacency
$200862,200863$ is deliberately unused. Even with it, fractional
cover remains possible by choosing both central alternatives with
cofactor 18 present.

Allowing just one more site at either end of the relaxed domain,
90130 or 279403, restores feasibility of these selected tests.
Both are multiples of 9013. This says nothing about feasibility
for the other primes or about an exact sum. In particular
$\min A\ge90131$ cannot be dropped from this argument.

### How many actual targets show this defect?

Keep the eight auxiliary targets zero. Vary the right sides
in (2) at the five other primes independently, with the fourteen
clauses above. These vectors can be realized by rational targets
by the Chinese remainder theorem. For example take a numerator
over the product of the five primes. Multiplying by any one of
them makes the complementary denominator invertible there, and
the other eight row equations still have target zero.

In each row, after the eight requirements, let $X$ be the set
of residues from choosing neither tested site and varying all
other free bits. Put $v,w$ equal to the two tested weights.
The targets supporting both bits together are $T=X+v+w$.
The targets supporting either separately but never both are
$S=((X+v)\cap(X+w))\setminus T$.

| Prime | Size of $T$ | Size of $S$ |
|---:|---:|---:|
|9013|8825|180|
|10601|5746|1224|
|11159|9537|1346|
|11717|6393|1583|
|11779|8238|2109|

Restrict to the product of $S\cup T$ over the five rows.
Both bits are then individually supported in each row. Failure
is **equivalent** to membership in the product of $S$. Indeed
if any row can take both, either the common row covers both
triangles at its ends or one triangle can be covered without
the common row. This is the first rule of Section 3.
Exactly $990048516603840$ out of $56372165569611483600$
vectors in this restricted product fail, including the zero
vector. The count is for the specified clauses only.

Run `python3 -B problems/287/code/residue_components.py`.
Besides the tables and deletions the checker compares the
weighted algorithm against exhaustive site choices for all
70,830 target vectors summed over $5\le M\le13$ with $m=2$,
$E=D(\sqrt M)$ and endpoints included. It evaluates a fixed
signed score on the row bits. Another 417 tests compare (1)
directly with gap paths at varying cutoffs. The checker includes
a regression for an empty row with nonzero target. With
$I=[8,9]$, $E=6$ and $z=1/8+1/9+1/7$ the 7-row is empty, so
(1) fails even though both nonempty rows pass.
These checks are independent of
the asymptotic argument that follows.

## 5. Leaving the shorter strata to the exact test

Hereafter use $m=\lceil M/3\rceil$, $L=\log M$, $u=\log L$.
Fix $1<b\le a$ and put
$$
 K=L^a,\qquad U=M/K^{12},\qquad V=M/K.
$$
For sufficiently large $M$, choose any
$$
 D(V)\mid E\mid D(M/L^b).
$$
Thus the cut between exact tests and free corrections may differ
by prime. Keep the assumptions on $z$ in Section 2 and require
$0.99\le z\le1.01$. In particular $z=1$ is allowed.

For instance, take the remaining strata from a removal procedure
such as [Section 7 of the sparse graph proof](sparse-repair.md#7-a-failure-propagates-through-many-high-rows).
If necessary retain also all higher powers of the same prime.
Use the retained strata as the exact rows above $E$, keeping all
powers above $M/L^b$. **Retest** with (2) for this $E$. The
original residue of an individual stratum need not be preserved.
The conditions below are evaluated afresh after this choice.

Let $\mathcal A$ be the family of assignments passing (2),
the endpoints and the gap clauses, with the divisors of $E$
included provisionally. Suppose it is nonempty. Split it as
a product of components after the forced inclusions and covered
clause deletions in Section 2. Arbitrary choices across components
are compatible. One may also take a product subfamily by fixing
additional inclusions if only sufficiency is desired.

For each prime power $q=p^i>U$ dividing $E$ write $J_q=M/q$.
Its candidates are
$$
  m<qj<M,\qquad p\nmid j,\qquad P^+(j)>L
$$
where $P^+$ is the largest prime divisor. A candidate is clear
in $A$ if both neighbours are present. It divides $E$, since
$j\le L^{12a}<U$, and belongs to only one level by uniqueness
of the maximal prime-power part above $U$. Put
$$
 c_q(A)=\frac{1}{J_q}\sum_j
       \mathbf 1_{\{qj-1,qj+1\}\subseteq A},\qquad
 l_q(A)=\frac{1}{J_q}\sum_j(x_{qj-1}+x_{qj+1}-1), \tag{4}
$$
where both sums use just the candidates. Then $c_q\ge l_q$.
The second score charges a doubly blocked site twice for its
missing neighbours. Its advantage is linear optimization by
Section 3, with the constant terms for divisors of $E$ included.

A component touches a candidate if one of its neighbours is
a variable site in that component. A bit constant throughout
the family need not count. Let $R_q$ be the maximum of one
and the number of candidates at $q$ touched by any single
component. In particular a row with first power $Q>V$ can touch
at most one candidate of any given level. Two hits
$qj+\epsilon=Qh$ and $qj'+\epsilon'=Qh'$ would imply
$q\mid h'\epsilon-h\epsilon'$ with $h,h'\le K$, forcing the
same hit since $q>2K$. A large component can still have small
$R_q$.

**Weighted lifting theorem.** Assume either

* $R_q\le J_q/(100L u^{2/3})$ for each level, or
* $R_q\le J_q/u^2$ for each level and every component touches
  at most $L^C$ levels for some fixed $C$.

In the second condition the last hypothesis holds, for example,
if all components have at most a fixed power of $L$ rows,
since each row contains at most $K$ sites. Suppose at least
one of the following tests passes.

1. For every probability vector $\lambda$ on the levels there
   is an $A\in\mathcal A$ with
   $\sum_q\lambda_q c_q(A)\ge 2u^{-1/3}$.
2. For every such vector there is an $A\in\mathcal A$ with
   $\sum_q\lambda_q l_q(A)\ge 2u^{-2/3}$.

Then there is a subset with the prescribed endpoints, gaps at
most two and sum **exactly $z$**. With no levels the tests
are vacuous.

Thus if the row test passes, the component bound holds and
completion fails, there is a **single weighting** for which every
assignment clears less than $2u^{-1/3}$ in normalized weighted
count. This conclusion allows the troublesome level to depend
on the assignment. Testing one level at a time does not establish
the hypothesis. For the linear version each weighted maximum
is a sum of independent component optima plus a constant. For
both versions the universal test is finite in principle by
linear programming on the assignment vectors.

## 6. Proof of the weighted lifting theorem

### Making one choice per component

By finite minimax the first test supplies a distribution on
$\mathcal A$ with $\mathbb E c_q\ge 2u^{-1/3}$ for every $q$.
Indeed if the convex hull of the score vectors missed the
orthant above this threshold, a separating linear functional
would have nonnegative coefficients by unboundedness of the
orthant. Normalizing them would give a failing weighting.
The second test gives the analogous statement for $l_q$.

Now sample **independently** from the component marginals of
this distribution. This preserves $\mathbb E l_q$ and makes
a compatible assignment. Under the first test, let $r_j$
denote the old probability that candidate $qj$ was clear.
Its new probability is at least $r_j^2$. If both variable
neighbours belong to the same component their joint probability
is unchanged. For different components each marginal probability
is at least $r_j$, and independence applies. Fixed bits also
obey the bound. There are at most $J_q$ candidates, so
Cauchy–Schwarz gives a new expected clear count of at least
$(\sum_j r_j)^2/J_q\ge4J_q/u^{2/3}$. Thus under either test
the expected clear count $\mu_q$ is at least $2J_q/u^{2/3}$.

For fixed $q$ each independent component choice affects at
most $R_q$ clear indicators. The [read bound](sparse-repair.md#concentration-with-many-repairs-per-row)
applies to arbitrary independent finite choices. In detail,
Hölder in each variable gives
$\mathbb E\prod f_j\le\prod(\mathbb E f_j^{R_q})^{1/R_q}$
for nonnegative functions with this incidence bound. For
$f_j=\exp(-tX_j/R_q)$ with $X_j$ the clear indicators we obtain
$$
 \Pr\left(\sum X_j\le\mu_q/2\right)
 \le \exp(-\mu_q/(8R_q))
$$
by Markov at $t=\log 2$. With the first component bound a
union bound over at most $M$ levels suffices. With the second
the failure probability is at most $\exp(-u^{4/3}/4)$ and a
failure event shares variables with at most
$2 L^{12a+C}$ others. Indeed there are at most two relevant
components per candidate. The [symmetric Lovász local lemma](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec10-14.pdf#page=3)
applies since $e(1+2L^{12a+C})\exp(-u^{4/3}/4)=o(1)$. Fix a choice with at least
$J_q/u^{2/3}$ clear candidates at **every** level.

### Restoring the remaining digits

We give details of the changes to the
[mixed-parity lifting argument](parity.md#4-simultaneous-selection-without-adjacent-deletions).
Flag clear candidates independently with probability $10^{-6}$
and keep only flags with no adjacent flag. At a fixed level the
neighbourhoods are disjoint. The retained count is
$\gg J_q/u^{2/3}$ except with probability
$\exp(-\Omega(J_q/u^{2/3}))$, by Chernoff. This sums to $o(1)$
since $J_q\ge L^b$ and $b>1$.

Simultaneously use the low rectangles through $U$ with parameter
$K$ from the cited proof. Initial lists avoid neighbours of
every site with a prime-power part above $U$. The later
rectangles avoid neighbours of every site with a part above
$V$, protecting against the row omissions since $D(V)\mid E$.
Discard their rows with a flagged neighbour. As there, each row
has at most 100 sites, loss probability at most $200\cdot10^{-6}$
and at most 200 other row events in the same quarter sharing
a flag. Colouring and Hoeffding give simultaneous loss below
one percent in each quarter, since its size is $\asymp K^6$.
This preserves the low grid and makes the chosen deletions
compatible with it.

The [small-phase estimate](parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums)
with exponents $b,12a$ excludes only $O_{a,b}(J_q\log u/u)$
eligible cofactors at any nonzero frequency modulo $p$.
This is $o(J_q/u^{2/3})$. At every such frequency the retained
energy is therefore $\gg J_q^{1-2\eta}/u^{2/3}\gg L^{1+c}$
for some $c>0$ on taking $\eta$ sufficiently small. Fourier
inversion gives every residue as a subset sum of the retained
cofactor inverses at that level.

Initially $E(\sigma(A)-z)$ is integral. Visit powers $q>U$
dividing $E$ in decreasing order, dividing the current modulus
by $p$ after correcting at $q=p^i$. The current $p$-part is
exactly $q$, and the retained weights after scaling are a fixed
unit times $1/j$ modulo $p$. Deleting the appropriate subset
makes the next scaled difference integral. The initial congruence (2) accounts for all
carries needed to start this descent.

At the end the modulus is $D(U)$. All holes so far have a
prime-power part above $U$, hence number $o(M)$ by the
reciprocal prime estimate and summability for higher powers.
The sum is $\log3+o(1)$. The protected low grid followed by
enlargement with unused even divisors of $D(U)$ below $M/2$
skipping all neighbours of holes supplies deletion mass through
$\tfrac12\log(3/2)+o(1)$ starting at $o(1)$, as in the cited
proof. This covers the remaining difference to $z$. The proof
does not require a fixed high assignment for different targets.

## 7. A test of the weighting and the remaining barrier

Consider just the two rows at 2113 and 2377 of the
[earlier example](sparse-repair.md#8-what-the-finite-feasibility-tests-distinguish),
with zero targets at $M=42259$, $m=14087$.
Among its nine contacts exclude 38033, which cannot be cleared.
Give each remaining contact one binary score for clearance,
without the asymptotic normalization. Each of the eight can be
cleared separately. The maximum sum of the eight scores is five.

The best possible minimum clearance probability over the eight
is exactly $1/2$. Sites 14261 and 16640 require 14262 and 16639
respectively and cannot both be cleared. Weighting them equally
gives the upper bound. For the lower bound use equal probabilities
on the following two sets of clear contacts, both realized by
actual assignments.
$$
\begin{split}
 &\{16640,19018,21394,25355,26146\},\\
 &\{14261,14263,19018,25355,33277\}.
\end{split}
$$
Their union has size eight. The checker computes the linear
optimum by elimination and verifies the bounds independently
from all six assignments. This is a finite test of the game.
The hypotheses on the component sizes and heights in Section 5
are asymptotic and are not inferred from it.

The gap in applying the result is twofold. Even at zero targets
there may be a genuine joint obstruction after all one-site
propagation tests succeed. The example in Section 4 detects one
such obstruction, but it does not produce one for each possible
span. Conversely, when the high constraints are feasible, a
distribution of weights can concentrate on levels needing
incompatible repairs. We have no uniform lower bound on the
weighted optima or upper bound on the incidence of a single
component. In particular these results supply neither a
counterexample to #287 nor a uniform exclusion between finite
checks and [Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1).
