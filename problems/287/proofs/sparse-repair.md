# Changing high rows to repair deficient levels in Erdős #287

David Rosa · Partial result

## 1. Which repairs can be made together?

Use natural logs and set
$$
m=\lceil M/3\rceil,\quad I=[m,M]\cap\mathbb Z,\quad
L=\log M,\quad u=\log L,\quad F=L^a,\quad
V=M/F,\quad U=M/F^{12},\quad D=\operatorname{lcm}(1,\ldots,\lfloor V\rfloor)
$$
for fixed $a>1$. Write $\sigma(A)=\sum_{n\in A}1/n$.

A high site in $I$ is a nondivisor of $D$. Group high sites into
rows by the prime dividing them to a power above $V$. This prime
is unique for large $M$. A row consists of the multiples of $Q$,
the **first** power of that prime above $V$. A configuration
specifies the high bits, with all other sites provisionally included.
It is compatible if both endpoints are included and no two omissions
are adjacent.

Partition the high rows into blocks of at most $B$ rows each. Give
each block a nonempty family of choices, requiring that every
combination across blocks be compatible. Fix a baseline combination.
The [modular application](#5-forced-sites-and-chosen-clauses) uses
families satisfying $D\sigma(A)\in\mathbb Z$, but this is not needed
for the repair theorem itself.

Consider levels $q=p^f\in(U,V]$, $J=J_q=M/q$. A candidate is a site
$$
m<qj<M,\qquad p\nmid j,\qquad P^+(j)>L
$$
where $P^+$ is the largest prime factor. Both parities are allowed.
The candidate itself divides $D$. It is **clear** if neither neighbour
is omitted. Call it **possible** if it is clear in some combination
of the block choices. This tests both neighbours together. When
they lie in the same block, individual inclusion tests need not
suffice.

Let $S$ consist of the levels with fewer than $2J/\sqrt u$ clear
candidates in the baseline. These are the deficient levels of the
[mixed-parity proof](parity.md).

**Theorem.** Fix $\delta>0$. Suppose each $q\in S$ has at least
$\delta J$ possible candidates. The following conclusions hold
for sufficiently large $M$.

1. For fixed $C>0$ and $0\le b<1/2$, if $|S|\le L^C$ and
   $B\le u^b$, one combination clears at least $2J/\sqrt u$
   candidates at **every** $q\in S$ and at least $J/\sqrt u$
   at every other level.
2. There is a constant $\tau=\tau(a,\delta)>0$ such that even for
   $|S|\le\exp(L^\tau)$ and $B\le L^{(a-1)/10}$, one combination
   supplies simultaneous modular corrections at all levels as
   specified in Section 4.
3. For every fixed $0<\varepsilon<1/2$, if $a$ is sufficiently
   large in terms of $\delta,\varepsilon$, the conclusion about
   modular corrections holds for $|S|\le M^{1/2-\varepsilon}$ and
   $B\le L$.

The same conclusions hold for the local changes described in
[Section 5](#5-forced-sites-and-chosen-clauses), even when the
system of high rows has large connected components.

In all three cases, for the resulting configuration $A$ the attainable
sums preserving its high bits, endpoints and gaps at most two include
$$
(\sigma(A)+D^{-1}\mathbb Z)\cap[0.99,1.01]. \tag{1}
$$
In particular if all combinations pass the high modular tests,
one can reach one exactly. In case 1 we meet the original repair
target on the deficient levels. Cases 2 and 3 give coverage directly,
without promising that many clear sites.

[Section 6](#6-removing-the-size-condition-for-modular-families)
removes the bound on $|S|$ for modular families when $a$ is
sufficiently large. It also proves a necessary obstruction at
two successive rows for any failure of grid completion.
[Section 7](#7-a-failure-propagates-through-many-high-rows)
then forces at least $F^{2-\varepsilon}$ distinct high rows
in such an obstruction, without assuming independent blocks.

The conclusions are conditional. In particular they do not
supply an initial modular solution. Under the eventual exclusion
in [Peng's preprint](https://hexagonmath.org/pdf/2612.00039v1)
such a solution to the full high tests is already obstructed at
sufficiently large scales. The assertions about compatible families
and translated grids do not depend on that exclusion.

## 2. A sparse allocation even at bounded row capacity

For any possible candidate at a deficient level draw an edge to
each high row containing a neighbour. Label the edge by
$$
qj+\epsilon=Qh,\qquad \epsilon\in\{-1,1\},\qquad h\le F.
$$
This bipartite graph is simple. Two hits on a given row at the
same level would imply $q\mid h'\epsilon-h\epsilon'$ with
$q>2F$, so the signs, cofactors and sites coincide. For a fixed
$q$ at most two edges use any one $j$. For a fixed $Q$ at most
two edges use any one $h$, because $q$ is the unique maximal
prime-power part above $U$ at the candidate site.

We will discard at most $\delta J/2$ possible candidates at each
deficient level and allocate each remaining edge to its high row.
The key is to limit the number allocated **per row**, even
when many levels compete for the same row.

### Two sources of prime factors

There is a fixed $\gamma>0$ depending only on $a,\delta$ such that,
apart from at most $\delta J/4$ candidates at each level, every
edge from the candidate satisfies the following inequality. Define
$$
T(n)=\prod_{r\mid n,\ r>L^\gamma} r
$$
over distinct primes. Then
$$
T(j)T(h)>2F. \tag{2}
$$

Here is a uniform elementary count. For parts 1 and 2 choose small
$0<\xi<a/16$ and then $0<\gamma<\min(\xi,1/2)$. Apart from $O(J/L^\gamma)$
integers $j\le J$, no prime above $L^\gamma$ divides $j$ twice.
The mean logarithm of the part supported on smaller primes is
at most
$$
\sum_{r\le L^\gamma}\frac{\log r}{r-1}
=\gamma\log L+O(1)
$$
by the prime sum estimate, averaging over $1\le j\le\lfloor J\rfloor$.
Thus outside a fraction at most $\gamma/\xi+o(1)$ we have
$T(j)\ge j/L^\xi$.

For either sign, count prime divisors of $qj+\epsilon$ in
$(L^{2\xi},L^{a/4}]$ excluding $p$. Their mean is
$\mu+o(1)$ with $\mu=\log(a/(8\xi))$, by Mertens' theorem.
Their variance is at most $\mu+o(1)$, since each prime excludes
all but one class for divisibility, two distinct primes give one
class modulo their product, and the total rounding error in the
second moment is $O(L^{a/2}/J)=o(1)$. The proportion with no such
prime is at most $1/\mu+o(1)$. Divisibility by the square of any
such prime costs $o(1)$ in proportion by summing $1/r^2+O(1/J)$.
Consequently, except for at most a fraction
$2/\mu+\gamma/\xi+o(1)$, both neighbours have an exact exponent-one
prime factor in this interval and the bound on $T(j)$ holds.
Make this fraction smaller than $\delta/4$ in the stated order
of choices. On a high neighbour that prime must divide $h$, as
it cannot divide $Q$. Now $j>J/3$ gives
$T(j)T(h)>JL^\xi/3>2F$. The estimates hold for arbitrary $q$
in the range, without averaging over the levels.

### The allocation and a graph if it fails

Remove those exceptional candidates for parts 1 and 2. For part 3
use the different exceptions specified below, again at most
$\delta J/4$. Give each remaining edge
either to its level, with capacity $\lfloor\delta J/4\rfloor$
per level, or to its high row, with capacity $d$ per row. If
successful, discard every candidate with an edge given to the
level. At least $\delta J/2$ possible candidates per deficient
level remain, each with all its requests allocated to high rows.

If this allocation fails, Hall's theorem applied to edges and
copies of their endpoints gives a subgraph with more edges than
the sum of its vertex capacities. Repeatedly remove vertices
whose degree is at most their capacity. The strict inequality
persists. We rule out the remaining nonempty graph for

* $|S|\le L^C$ and a sufficiently large **constant** $d=d(a,\delta,C)$,
* $|S|\le\exp(L^\tau)$ and $d=\lceil L^{(a-1)/20}\rceil$
  for sufficiently small $\tau>0$,
* $|S|\le M^{1/2-\varepsilon}$ and $d=\lceil F/L^5\rceil$ for
  $a$ sufficiently large in terms of $\delta,\varepsilon$.

## 3. Preventing cancellation along a walk

The [earlier sparse graph](parity.md#3-enlarging-the-list-of-prescribed-levels)
used many options at **both** ends of each edge to avoid cancelling
a recorded prime. At a high row the degree here can be bounded.
For parts 1 and 2 we group its edges before walking.

Attach to each edge at $Q$ the set of signed labels
$$
\{(r,+):r\mid T(j)\}\ \cup\ \{(r,-):r\mid T(h)\}.
$$
The signs indicate numerator and denominator of $j/h$ and are
unrelated to $\epsilon$. Each set has size at most
$k=\lceil13a/\gamma\rceil$. No label set is contained in another
at that row. Indeed such containment for hits $(j,h,\epsilon)$
and $(j',h',\epsilon')$ would give
$$
T(j)\mid h'\epsilon-h\epsilon',\qquad
T(h)\mid h'\epsilon-h\epsilon'.
$$
The first follows by eliminating $Q$ modulo the common factors
of $j,j'$ and the second from divisibility of $h,h'$.
The two products are coprime since $qj+\epsilon=Qh$.
By (2) their product exceeds $2F$, forcing identical hits.

A sunflower of size $t$ is a collection of $t$ sets with all
pairwise intersections equal. In the current graph call an edge
usable if it belongs to a sunflower of size $t$ at its high row.
Every member has at least one private signed label by noncontainment.
Any sunflower-free subfamily at that row has size at most
$$
R_k(t)=\sum_{i=0}^k i!(t-1)^i
$$
by the [Erdős–Rado sunflower lemma](https://mathworld.wolfram.com/SunflowerLemma.html)
applied separately by size. To see the bound for size $i>0$,
a maximal disjoint subfamily has at most $t-1$ members. Its union
of at most $i(t-1)$ points meets every set. Sets through any fixed
point remain sunflower-free on deleting that point, so induction
from size zero gives $i!(t-1)^i$.

Repeatedly remove a level with at most $\delta J/8$ usable edges,
recomputing usability after each removal. The edges counted as
unusable **at the time of removal**, over the entire process at
one high row, contain no sunflower of size $t$. Otherwise its
first removed edge was usable then. Thus their total at that row
is at most $R_k(t)$. If $d\ge R_k(t)$ some level must survive,
since removing them all would account for at most the sum of the
original capacities, contrary to the strict inequality from Hall's
theorem. Here $\delta J/8\le\lfloor\delta J/4\rfloor$ for large $M$.

### Endpoint count

Take $n$ pairs of forward and return steps starting from a
surviving level, with $t=2n+2$. At each forward step choose a
usable edge and a witnessing sunflower. Remember a prime in a
private signed label of this edge. The forward slope is $j/h$,
and the return slope on another member of the same sunflower is
$h'/j'$. Privacy ensures that the new prime cannot cancel within
this pair of steps. A private positive label prevents its appearance
in $j'$, and a private negative label prevents its appearance in
$h'$.

On every forward step avoid **all** primes above $L^\gamma$
already occurring in any earlier coefficient, in both $j$ and $h$.
There are $O_k(n)$ such primes. Each forbids $O(J/L^\gamma+1)$
edges by counting $j$ divisible by it or satisfying
$qj\equiv\pm1$ modulo it, with at most two edges per $j$.
Provided $n=o(L^\gamma)$, there remain $\gg_\delta J$ usable
edges. Choose one uniformly. Each previously remembered prime
is absent from its labels, hence from the sunflower core, and
so forbids at most two return members, one per sign. Choose any
other member avoiding all previously remembered primes. The return
edge need not be usable for the next forward choice, as its level
already survived the pruning. Every remembered prime persists
in the reduced numerator or denominator of the slope product.

Write $P$ for that product. Both numerator and denominator are
at most $L^{24an}$, and the ratio of the final to the initial
level equals $P(1+O(n/M))$ since each edge compares consecutive
sites in $I$. If $nu=o(L)$, the separation $L^{-48an}$ between
distinct products in relative terms exceeds the error. Thus the
endpoints determine $P$. For any fixed last level there are
$O_k(n)$ possible remembered primes in this product. At each
forward step, conditional on the history, the probability of
hitting this fixed list is $O_{a,\delta}(n/L^\gamma)$ by the
same count on $j$. Therefore
$$
1\le |S|\,(C_{a,\delta} n/L^\gamma)^n . \tag{3}
$$

For the first regime take a fixed integer $n>C/\gamma+1$ and
$d=R_k(2n+2)$. Inequality (3) fails for large $M$. For the second,
set $\beta=(a-1)/20$ and take
$0<\tau<\min(\gamma/2,1/2,\beta/(2k))$,
$n=\lceil L^\tau\rceil$. Then $R_k(2n+2)=O_k(n^k)\le d$
eventually, and (3) again fails. This proves the first two allocations.

### Longer walks for part 3

Here we use the larger row capacity to record factors on **both**
steps. The issue is that many $h$ at one row might consist mostly
of small primes. We first cancel a common divisor at that row.

Put $z=\varepsilon/4$, choose $g>\max(12,10/z)$ and
$x>10g/\delta$, and assume $a>10(x+3g+10)/z$.
Call primes above $L^g$ large in this argument. The small part
of an integer is its largest divisor supported on the other
primes. Remove candidates whose $j$ has small part above $L^x$.
The same mean logarithm estimate as in Section 2 gives a loss
of at most $(g/x+o(1))J<\delta J/4$. We do not require (2).

Suppose the allocation fails. At each high row split its edges
into groups indexed by divisors $b$ of the respective $h$.
Choose $b$ deterministically as follows. Multiply the small prime
factors of $h$ in increasing order with multiplicity, starting
at one and stopping just before the product would exceed
$F/L^{2g}$, or when they run out. With $H=F/b$ we have
$$
H\ge L^{2g},\qquad h/b\le H,\qquad
\text{small part of }h/b\le L^{3g}.
$$
Indeed when a factor was refused, $b>F/L^{3g}$, and otherwise
the small part is one.

Give the vertex $(Q,b)$ capacity $\lfloor H/L^6\rfloor$.
The sum of these capacities at $Q$ is at most
$F(1+\log F)/L^6\le d$. Thus the strict excess of edges over
capacities persists after splitting. Peel again as in Section 2.
In the remaining graph each level has degree $>\delta J/4$ and
each $(Q,b)$ has degree $>H/L^6$.

Start at one remaining level. For step pair $i$ go from the level
$q_i$ by an edge $(j,h)$ to $(Q,b)$, then back by $(j',h')$ to
$q_{i+1}$. Write $J_i=M/q_i$, $H_i=F/b$. The slope multiplier is
$$
\frac{j(h'/b)}{(h/b)j'}.
$$
Stop the first time that
$$
W=\prod_i J_i H_i\ \ge\ M^{1/2-z}.
$$
There are $O_a(L/u)$ pairs since each factor is at least $L^a$,
and $W\le M^{1/2-z}L^{13a}$.

At each individual step avoid every large prime already used in
**either** cofactor of any earlier step, including the immediately
preceding forward step on a return. Choose uniformly among the
edges left. There are $O_a(L/u)$ primes to avoid. At a level each
costs $O(J_i/L^g+1)$ edges as before. On a return, put $v=h'/b$.
For a forbidden prime $r$, exclude $r\mid v$ and
$Qbv\equiv\pm1\pmod r$ to prevent $r\mid j'$. These exclude
$O(H_i/L^g+1)$ edges since each $v$ gives at most two edges and
the congruences have no solution if $r\mid Qb$. Hence we retain
$\gg_\delta J_i$ forward and $\gg H_i/L^6$ return choices.
Every large prime of $j$ and $v$ survives in the reduced numerator
of the product $P$, since the two cofactors within a step are
coprime.

The numerator of $P$ is at most $W$ and the denominator is at most
$W J_{\rm final}/J_{\rm initial}\le W L^{12a}$. As before the
relative error in the endpoint ratio is $O_a(L/M)$. Distinct
products have relative separation at least $M^{-1+2z}L^{-50a}$,
so even with a variable stopping time each endpoint determines
one product if reachable.

Fix such an endpoint and let $\mathcal P$ be the set of large
primes in its reduced numerator. This set has at most $L$ members.
For $Y\ge 1$ the number of integers up to $Y$ with small part
at most $L^t$ and all large factors in $\mathcal P$ is at most
$$
L^t\sum_{k=0}^{\lfloor\log Y/(gu)\rfloor} L^k
\le 2L^t Y^{1/g}.
$$
This counts ordered lists with repetitions. Conditional on the
history, there are at most $4L^x J_i^{1/g}$ forward edges passing
this test on $j$. For any such edge there are at most
$4L^{3g}H_i^{1/g}$ return edges passing it on $v$. Let $E_i$
require both tests. Although $H_i$ depends on the forward edge,
$$
\mathbb E\left[\mathbf1_{E_i}(J_i H_i)^{1-z}
   \,\middle|\,\text{history before pair }i\right]
\ll_\delta L^{x+3g+6} J_i^{1/g-z}
  \sup_{H\ge L^{2g}} H^{1/g-z}\le 1
$$
eventually, by the choices of $g,a$. After stopping take subsequent
factors to be one. Iterating conditional expectations up to the
deterministic length bound shows that the expected product of
these factors is at most one. Reaching the specified endpoint
forces every test to pass, so its probability is at most
$M^{-(1/2-z)(1-z)}$. Since $(1/2-z)(1-z)>1/2-\varepsilon$,
summing over $S$ gives a contradiction. This proves the third
allocation.

## 4. Simultaneous changes and exact lifting

### Combining individual repairs

The centres of a candidate are the high rows containing a neighbour
of that candidate. There are at most two. We use a symmetric,
reflexive relation on the rows, with at most $B$ rows related to
any row, including itself. Two candidates interact if some centre
of one is related to a centre of the other.

For each retained candidate at a deficient level fix an individual
repair that clears it. We require the following property.

* For any pairwise noninteracting set of these repairs we can make
  them together, clearing all their candidates in one allowed high
  assignment. Every originally clear candidate outside $S$ that
  interacts with none of them must stay clear.

For the theorem take rows in the same block to be related. To
repair a candidate take a witnessing choice in each block containing
a centre, satisfying all its requests in that block. Leave all
other blocks unchanged. Noninteracting repairs use disjoint blocks,
so the property follows. A candidate without centres needs no
change. The rest of the proof uses only this property and the
bound on the relation.

### Random selection

By the allocation, a high row is a centre for at most $d$ retained
candidates across $S$. At any one level, including outside $S$,
it is a centre for at most one candidate. Thus a candidate
interacts with at most $2Bd$ retained candidates and at most
$2B$ candidates of any given level.

Activate each retained repair independently with probability
$1/(20Bd)$ and perform exactly the active repairs with no other
interacting active repair. On retained candidates count as a
success the event that the repair is performed. Outside $S$, on
the originally clear candidates count the event that no interacting
repair is active. Success implies clearance in both cases.
By independence and a union bound, the probabilities are at least
$0.9/(20Bd)$ and $0.9$, respectively.

### Concentration with many repairs per row

Each activation bit is used by at most $R=1+2B$ success indicators
at any one level. We take $B$ integral and at least one.
For any sum $X$ of such indicators with mean $\mu$ we use
$$
\Pr(X\le 2\mu/3)\le \exp(-\mu/(18R)). \tag{4}
$$
This is a special case of the [read-k tail bound of Gavinsky, Lovett, Saks and Srinivasan](https://arxiv.org/abs/1205.1478).
For completeness, for nonnegative functions $f_i$ of independent
bits, with each bit read by at most $R$ functions, we have
$\mathbb E\prod_i f_i\le\prod_i(\mathbb E f_i^R)^{1/R}$.
Integrate out one bit by Hölder on the at most $R$ functions using
it, padding with ones, and repeat on the resulting functions of
the remaining bits. Apply this to $f_i=\exp(-tX_i/R)$ for the
indicators $X_i$. Then
$\mathbb E\exp(-tX/R)\le\exp((e^{-t}-1)\mu/R)$.
Markov's inequality at $t=\log(3/2)$ gives (4).

In the first regime the expected success count at a deficient
level is $\gg_{a,\delta,C} J/B$. Outside $S$ it is at least
$1.8J/\sqrt u$. The magnitude of the exponent in (4) dominates
$L$ since $J\ge L^a$, $a>1$, $d$ is constant and $B\le u^b$.
A union bound over all levels proves the counts in part 1, since
$b<1/2$. These suffice for (1) by the selection and lifting in
[Section 4 of the mixed-parity proof](parity.md#4-simultaneous-selection-without-adjacent-deletions)
with $K=F$, the low grid through $U$ and no additional prescribed
levels. That construction needs only $J/\sqrt u$ clear candidates.

For parts 2 and 3 use the [small-phase estimate in Section 2](parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums)
with cofactor exponents $a,12a$. Fix $\eta>0$ small enough for
that estimate and for $a(1-2\eta)-5\beta>1$ in part 2 or
$2a\eta<1$ in part 3. At any level
$q=p^f$ and any $1\le h<p$, all but $O_a(J\log u/u)$ candidate
cofactors have centred residue $a_j$ of $h/j$ satisfying
$$
|a_j|/p>1/(4J^\eta).
$$
Hence $\gg_\delta J/\sqrt u$ such candidates remain among the
retained sites at a deficient level or the originally clear ones
at any other level. The expected success count
there is $\gg_\delta J/(Bd\sqrt u)$. In both cases
$$
\frac{J^{1-2\eta}}{B^2 d\sqrt u}\gg L^{1+c}
$$
for some $c>0$, since $B^2d\ll L^{5\beta}$ in part 2 and
$B^2d\ll L^{a-3}$ in part 3. Thus (4) suffices for a union bound
over at most $M^2$ level-frequency pairs. Fix one outcome meeting
all the lower bounds up to a constant factor.

Independently flag clear candidate sites with probability $10^{-6}$
and use only isolated flags, as in the mixed-parity proof. Within
one level the flag neighbourhoods are disjoint, so a second
Chernoff bound and union bound preserve a positive constant
fraction of each of the counts just obtained. The low rectangles
can simultaneously avoid all flagged neighbours, by exactly the
bounded-dependency estimate there. The **available energy** at
each nonzero frequency is now
$$
\sum_j (a_j/p)^2
\gg_{a,\delta} \frac{J^{1-2\eta}}{Bd\sqrt u}
\gg L^{1+c'}
$$
for some $c'>0$. The sum is over isolated flags in that level.
The cosine bound and Fourier inversion give all residues there.
The descending correction and final enlargement in the cited proof
now give (1). In all cases the assignment is chosen before the
target sum.

## 5. Forced sites and chosen clauses

To apply the theorem to the high modular tests, fix endpoints and
impose on each high row the integrality of $D$ times its reciprocal
sum at the corresponding prime. These equations together are
equivalent to $D\sigma(A)\in\mathbb Z$ by the
[row reduction](rows.md). Adjacent high sites must have at least
one included endpoint. One may designate an included endpoint of
every **cross-block** clause in the baseline to stay included,
retaining all solutions of the equations and clauses inside each
block subject to those designations. Possibility can be tested by
requiring the high neighbours of a candidate and solving within
their blocks. The designation can rule out a site that is possible
in the undesignated system, as in the selected rows of Section 8.

For a test with no such choices, suppose the full high system is
feasible. Remove any clause that has a specified endpoint present
in **every** solution, explicitly fixing that endpoint to one.
This operation preserves the entire solution set. Form components
of the graph of high rows joined by remaining clauses. The full
solution set is the product over these components. If their sizes
satisfy the block bound, possibility in the theorem is genuine
global possibility. To test it use one feasibility query with
**both** neighbouring high sites required. The test can fail even
though neither site is individually forced absent in a selected
subsystem (Section 8).

In particular, under this component bound and the bound on $|S|$,
if there is no exact completion even allowing changes in the high
bits, some deficient level must have fewer than $\delta J$ globally
possible candidates. This holds for every fixed $\delta>0$ with
the corresponding size hypotheses. For a smaller block partition
obtained by designations it only asserts a failure relative to those
designations. Neither statement gives the component bound itself.

### Local changes in large components

There is another way to apply the theorem. Allow arbitrary nonempty
row families and impose endpoints and all high adjacency clauses.
Assume a compatible baseline. The families may, for instance,
consist of the solutions of each row equation. Work in the row
graph after fixing the universally present clause endpoints as
above, or simply keep all clauses.

Fix an integer $r\ge 1$. Count a candidate as possible for this
version only if it can be cleared by a compatible change to at
most $r$ rows from the baseline. Suppose every deficient level has
at least $\delta J$ such candidates and every ball of radius $2r-1$
in the row graph has at most $B$ vertices. Then the conclusions
of Section 1 apply under their respective bounds on $|S|$ and $B$.
For example, bounded degree and fixed $r$ give bounded $B$,
independent of the component sizes.

Indeed choose a witness changing the fewest rows for each retained
candidate. In the subgraph induced by its changed rows every
component contains a centre. Otherwise revert just that component
to the baseline. All clauses across its boundary have unchanged
rows on the other side, so this preserves compatibility and the
repair, contradicting minimality. Thus every changed row is within
distance $r-1$ of a centre.

Relate rows at distance at most $2r-1$. For noninteracting repairs
the changed sets are disjoint with no edge between them. They also
avoid each other's centres. Overlay the changes on the baseline.
Every clause agrees with the baseline or with one of the individual
witnesses. The fixed bits, row constraints and requested clearances
persist. No originally clear candidate outside $S$ loses clearance
unless it interacts with a repair. This proves the property used
in Section 4. Sections 2 and 3 use only the counts of possible
candidates, so the argument goes through unchanged.

## 6. Removing the size condition for modular families

There is more structure when adding suitable sites to a high row
is allowed. In this section prescribe on each high row the value
of $D$ times its reciprocal sum modulo one, possibly nonzero.
Allow all compatible choices satisfying these prescriptions,
possibly fixing additional inclusions, and suppose a baseline
exists. We can use the blocks of Section 5 with designations on
cross-block clauses, or its local version. Thus this result
applies to translated grids even when the zero prescriptions
are infeasible.

**Modular repair theorem.** Given $\delta>0$, take $a$ sufficiently
large in terms of $\delta$, then $M$ sufficiently large. Suppose
$B\le L$ in either version and each deficient level has at least
$\delta J$ possible candidates in that version. Then (1) holds
with **no restriction on the number of deficient levels**. Here
the grid translate is the same for every allowed assignment.

### Two prime divisors on the high side

Choose a fixed $w>30$ so large that $\mu=\log(w/30)$ satisfies
$2\mu/(\mu-2)^2<\delta/8$ and $\mu>3$. Take $a>10w$.
In this section call a prime in $(L^{30},L^w]$ a column prime.
At each level, except for at most $\delta J/4$ indices $j$, each
of $qj\pm1$ has two distinct column primes occurring to exponent
one. Indeed the count of distinct column primes for each sign
has mean $\mu+o(1)$ and variance at most $\mu+o(1)$ by the
calculation in Section 2, the rounding cost being $O(L^{2w}/J)$.
Chebyshev and the same square estimate suffice.

Write $Q$ for the first power of a high prime $t$ above $V$.
Stratify its row as
$$
Qh=Qt^i y,\qquad t\nmid y,\qquad 0\le i,\qquad y\le F.
$$
Call a site rich if $y$ has two distinct column prime divisors.
Any high neighbour of a nonexceptional candidate is rich. A
column prime occurring exactly once cannot be $t$, since a
high power of that prime would have exponent greater than one.

### How many rich sites can be missing?

First enlarge the baseline by inclusions to an inclusion-maximal
allowed assignment. Existing clear sites stay clear and the set of
deficiencies can only shrink. Possibility in fixed blocks is
unchanged. A witness changing at most $r$ rows from the old
baseline still works from the new one by overwriting those same
rows with their witness values. Outside them only inclusions
have been added.

In each stratum there are **fewer than $F/L^6$ missing rich sites**
in this maximal assignment. To prove this, put $m_t=t^{i+1}\le M$.
The contribution of one such site to the prescribed value is a
fixed unit times $y^{-1}/m_t$ modulo one. Indeed writing
$D=(Q/t)D'$ gives $D/(Qt^iy)=D'/(m_t y)$ with $t\nmid D'$
and $y\mid D'$. Inverses here are taken modulo $m_t$.

For any nonzero frequency modulo $m_t$, cancel its common
factor with $m_t$ to obtain $c/P$ with $P$ a positive power
of $t$, $0<c<P$, $t\nmid c$. Let $a_y$ be the centred residue
of $c/y$ modulo $P$. Uniformly there are $o(F/L^6)$ rich $y$
up to $F$ coprime to $t$ satisfying
$$
|a_y|\le P/(4L^w). \tag{5}
$$
This is a power-saving version of the
[small-phase calculation](parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums)
on a restricted set.

Indeed split the column primes $s$ into $O_a(u)$ dyadic intervals
$[Y,2Y)$ starting at $L^{30}$ and truncate the last. Write
$y=xs$ with $x$ divisible by another column prime. For each
fixed $x$, all counted columns satisfying (5) give the same
integer $b_x=s a_{xs}$ by congruence and size. Then
$xb_x=c+k_xP$ with $|k_x|\le 2F$, and each counted column
divides this nonzero integer. The column sets belonging to
distinct values of $k_x$ intersect in $O_a(1)$ primes since
their common primes divide the difference of the two values.

Those $x$ with fewer than $Y/L^8$ columns cost at most $F/L^8$
pairs in the interval. Among the others there are $O(L^8)$
values of $k_x$. Otherwise take $\lceil4L^8\rceil$ representatives.
Their column sets have union of size at least
$4Y-O_a(L^{16})>2Y$, impossible. For each value, $c+k_xP$
has $O(L)$ prime divisors, one of which divides $x$ and exceeds
$L^{30}$. There are at most $O(LF/(YL^{30}))$ possible $x$
per value. Even counting $2Y$ columns apiece and summing both
bounds over the dyadic intervals proves (5)'s exceptional count.

If at least $F/L^6$ rich sites were missing in a stratum,
reserve one and consider the rest. The energy at each nonzero
frequency is $\gg F/L^{6+2w}\gg L^2$ by (5), using the reduced
modulus for that frequency. The cosine bound and Fourier inversion
on the cyclic group of order $m_t\le M$ give every residue. Add
back the reserved site together with a subset cancelling it.
Inclusions preserve all gap clauses and fixed inclusions, and
the prescription is unchanged. This contradicts maximality.

### Counting requests only at missing sites

There are $O_a(u)$ strata per row since $t^i\le F$. Each missing
site touches at most two candidates across all levels. Thus a row
is asked for an **absent** neighbour by at most
$d=\lceil F/L^5\rceil$ nonexceptional candidates. At every
remaining deficient level keep all possible nonexceptional
candidates, at least $\delta J/2$. This gives the required bound
without a walk, provided requests to already present sites do
not use capacity. We explain that point explicitly.

For each retained candidate call its centres with an absent
neighbour its sources. In the block version use a witnessing
assignment only in blocks containing sources. In the local version
a minimum witness changes rows only within distance $r-1$ of
sources. Indeed a changed component containing no source can
be reverted since all requested sites in it were already present.
Use the same relation as in Section 4 or 5 respectively.

Activate as in Section 4. A retained candidate succeeds if
activated and no **other** active repair has a source related
to **any** of its centres. Make exactly the successful repairs.
Originally clear sites outside the deficient levels succeed if
no active repair has such a source. The rule separates the
changed blocks, or the changed sets and all clauses between them
in the local version. It also protects every centre of a successful
candidate against changes made for other candidates. Thus the
overlay works even when the interference relation is directional.

Each candidate checks at most $2Bd$ other activations. One
activation is still read by at most $1+2B$ indicators per level,
using the one-hit property on **all** centres. This includes
repairs with no sources, which make no changes. The probabilities,
(4), and the rest of the lifting proof for part 3 apply verbatim.
This proves the modular repair theorem.

### A necessary obstruction involving two successive rows

For this obstruction impose no extra fixed inclusions beyond the
endpoints. For sufficiently large fixed $a$, suppose a compatible high
assignment is given and some point of its translated grid in (1)
is unattainable even allowing every change preserving the row
prescriptions. Then for **every** such baseline there is a level
$q$ with $\gg J$ distinct high rows containing omitted neighbours
of its candidates. In each of these rows, in the stratum of the
omitted neighbour, put $H=M/(Qt^i)$. We have $H>L^{60}$.
Of its interior sites $Qt^i y$ with $t\nmid y$ and $P^+(y)>L$,
at most $H/\sqrt u$ have no omitted high neighbour in the
baseline. Thus in each row $\gg_a H$ other distinct high rows
supply actual blocking omissions.

Here are the details. There is an absolute $c_0>0$ such that
for $a\ge 10$ each level has at least $c_0J$ candidates before
blocking. Count multiples of primes in $[J^{1/4},J^{1/3}]$
other than $p$ in $(J/2,3J/4)$ coprime to $p$, as in
[the mixed-parity count](parity.md#1-an-exact-residual-test).
The reciprocal prime sum tends to $\log(4/3)$ and each $j$
is counted at most four times. Fix $0<\delta<c_0/4$ and take
$a$ large enough for the modular repair theorem.

Use singleton blocks. For each high adjacency with only one
included end, designate that end. For those with both ends
included choose one independently and uniformly. In any stratum
with $H>L^{60}$ and more than $H/\sqrt u$ of the indicated
unblocked sites, each such site escapes designation with
probability at least $1/4$. The events within a stratum use
disjoint clauses. By Chernoff and a union bound we can leave
at least $H/(8\sqrt u)$ of these sites undesignated in every
such stratum simultaneously.

At such a stratum we may request any one interior omitted site.
Even excluding that site, the undesignated sites just counted
can compensate its inclusion while keeping the prescription.
Indeed allow their bits to be chosen afresh. Apply the
[small-phase estimate](parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums)
with $L^{60}\le H\le L^a$ and base prime $t$. It applies also to
the reduced moduli $P$ above. In the proof, inverses are taken
only for numbers coprime to $t$, column primes are different
from $t$, and common columns therefore divide the difference of
the lifts even modulo a power of $t$. The size bound uses only
$P\le M$. Thus the same energy and Fourier argument covers the
whole stratum modulus. Every undesignated site is free of
cross-row obligations.

Since the modular repair conclusion fails, for this designation
some deficient level has fewer than $\delta J$ possible candidates.
Discard the exceptions in the two-prime count, and also the at
most two candidates touching endpoints of $I$. There remain
$\gg J$ impossible candidates with rich high neighbours wherever
a high neighbour occurs. Each needs an absent neighbour whose
inclusion is impossible in its row, since two neighbours cannot
belong to the same row and the blocks are independent. Richness
gives $H\ge y>L^{60}$. By the preceding paragraph that stratum
has at most $H/\sqrt u$ unblocked sites of the indicated kind.
It has $\gg H$ eligible sites by the same count with $J=H$.
Each other high row meets that stratum at most once by the
one-hit calculation, now with $Qt^i$ in place of $q$. The
original level also hits each row at most once. This proves
both distinctness assertions, with no claim of disjointness
between the lists belonging to different rows.

## 7. A failure propagates through many high rows

Here we impose only the endpoints, gap condition and the row
prescriptions of Section 6, with **no** additional fixed inclusions.
We give a necessary condition independent of the block, radius and
possibility assumptions. It sharpens the two-step obstruction to
almost quadratic growth in $F$.

**Theorem.** For any fixed $0<\varepsilon<1$ and all sufficiently
large fixed $a$ in terms of $\varepsilon$, take $M$ sufficiently
large. Suppose some point in (1) cannot be attained even allowing
changes to the given compatible
high assignment preserving the row prescriptions. Then from some
deficient level one can reach at least $F^{2-\varepsilon}$ distinct
high rows by following links from eligible multiples to neighbouring
omissions of that assignment as specified below. Each reached row counted
here has an omitted site in a stratum with $H\ge L^2$ where fewer than $H/\sqrt u$ eligible
sites escape blocking by the remaining omissions. The assertion
holds separately for every compatible baseline with these
prescriptions.

In particular, if fewer than $F^{2-\varepsilon}$ high rows have
an omission in any stratum with $H\ge L^2$, the whole translated
grid in (1) is attainable while preserving the prescriptions.
There is no bound required on omissions in smaller strata.

### Removing strata with enough free positions

Index high strata by $Q t^i$ as in Section 6. At a stratum or
an original level write $d=p^f$ for its prime power and $H=M/d$.
An eligible site $dj$ is interior with $p\nmid j$ and $P^+(j)>L$.
At first keep all high strata. Repeatedly remove any high stratum
with $H\ge L^2$ having at least $H/\sqrt u$ eligible sites neither
of whose neighbours is an omission in a still kept stratum.
Use the baseline omissions throughout. Only the list of strata
whose omissions are counted changes.

At termination some original level has fewer than $H/\sqrt u$
eligible sites free of the remaining omissions. Indeed, suppose
otherwise. Start by including every site in the removed strata.
At each such stratum and at each original level there are at
least $H/\sqrt u$ eligible sites free of the remaining omissions.
These lists are disjoint by uniqueness of the maximal prime-power
part above $U$. Flag sites of their union independently and use
isolated flags exactly as in Section 4. In each list we retain
$\gg H/\sqrt u$ sites simultaneously, since $H\ge L^2$, and the
same low-rectangle estimates hold.

In each removed stratum restore the baseline value of $D$ times
its own sum modulo one by deleting a subset of its retained sites.
This uses the prime-power version of the small-phase estimate
explained in Section 6 with $L^2\le H\le L^{12a}$, now applied
to the modulus $t^{i+1}$. These simultaneous corrections preserve
the row prescriptions. The resulting high assignment still has
the same translated grid, and the isolated flags at the original
levels are still available. Descend and enlarge as in Section 4.
This attains the missing point, a contradiction.

### Following an omission

Take such a failing level as the root. From a vertex $d$ with
$H\ge L^2$ and fewer than $H/\sqrt u$ free eligible sites we
will follow an eligible $dj$ to a neighbouring omission
$$
dj\pm1=d'h
$$
in a kept stratum $d'$, where $h$ is coprime to its base prime.
At that stratum the same failure holds whenever $M/d'\ge L^2$,
by the stopping rule.

Choose constants $0<\theta<\phi<1/2$, an integer $k$ and
$0<\zeta<1/4$ such that
$$
(1-2\zeta)\sum_{i=0}^{k-1}\theta^i>2-\varepsilon/2 .
$$
This is possible by approaching $1/2$ from below. Choose
$0<\lambda$ with $2\phi+2\lambda<1$. We only walk $k$ steps.
At step $i$ starting at zero we will have
$H\ge L^{a\theta^i}$, and take $a$ large enough that
$a\theta^k>2$ and $a\theta^k\lambda>1$.

Uniformly there are $\gg_{\theta,\phi,\lambda}H$ indices
$H/2<j<3H/4$ coprime to $p$, with a prime divisor in
$(H^\lambda,H^{2\lambda}]$ and with each of $dj-1,dj+1$
divisible by distinct exponent-one primes whose product exceeds
$H^\theta$. The following moment argument is important
because a neighbour need not be of polynomial size in $H$.

Choose a fixed integer $l$ with $(2l+1)\phi/l<1$.
For each sign let $X_\pm$ count distinct primes other than $p$
in $(H^{\theta/l},H^{\phi/l}]$ dividing $dj\pm1$.
Count representations by one prime of $j$ in the indicated range
other than $p$ and $l$ ordered distinct such neighbour primes
on each side, all $2l+1$ primes distinct. The divisibilities
give one class for $j$ modulo their product, which is at most
$H^{2\lambda+2\phi}$. Excluding multiples of $p$ leaves at
least a constant times $H$ divided by that product by progression
counting. Summing by Mertens gives $\gg H$ representations,
since each prime interval has reciprocal mass bounded below
and collisions cost $o(1)$ in reciprocal weight.

Each $X_\pm$ has bounded $(2l+1)$st moment averaged over the
interval of $j$. For any $i\le2l+1$, expand the falling factorial
of order $i$ and use the same progression count as an upper
bound, since a product of $i$ primes from the interval is below
$H$. The number of choices of the prime of $j$ is bounded.
Consequently the number of representations per index, bounded by
$O_\lambda(X_-^l X_+^l)$, has bounded moment of order
$1+1/(2l)$ by Cauchy–Schwarz. Hölder now gives $\gg H$ distinct
indices. Discarding any square of a prime in the neighbour
interval on either side costs $o(H)$ indices by summing
$O(H/r^2+1)$ over those primes $r$. This proves the assertion.

Only $o(H)$ of these eligible sites are free. Choose one blocking
neighbour per remaining site. Its base prime cannot be any of the
$l$ exponent-one primes on that side, since $d'>V$ and those
primes are smaller than $V$. Thus $h>H^\theta$ and
$M/d'\ge h>H^\theta$, proving the inductive size bound.

### Counting distinct terminal rows

Write $cH$ for a uniform lower bound on the number of choices
just obtained, with $c>0$ depending only on the fixed walk
parameters. Call primes above $L^2$ large here. Insist that the
part of $j$ supported on other primes be at most $H^\zeta$.
This costs at most
$$
H\frac{2u+O(1)}{\zeta\log H}\le
H\frac{2+o(1)}{\zeta a\theta^k}
$$
by the mean logarithm estimate of Section 2. Increase $a$ so
this is at most $cH/4$. On each step avoid in both $j,h$ all
large primes occurring in earlier cofactors. There are $O_{a,k}(1)$
of them, each costing $O(H/L^2+1)$ choices by counting divisible
$j$ and the two congruences $dj\equiv\pm1$. Choose uniformly
from the remaining $\gg H$ possibilities.

The terminal stratum and the root determine the reduced slope
product $\prod j/h$. Indeed all cofactors are at most $L^{12a}$,
the length is fixed, and the relative error is $O_k(1/M)$.
Each large prime of each forward $j$ survives in the numerator.
For a specified terminal stratum, only $O_{a,k}(1)$ large
primes can occur there, with bounded multiplicities. Thus there
are $O_{a,k}(H^\zeta)$ possible $j$ at the current vertex
consistent with that terminal stratum. At step $i$ the conditional
probability of passing this necessary test is at most
$H^{-1+2\zeta}\le F^{-(1-2\zeta)\theta^i}$. Multiplication
shows that any one terminal stratum has probability at most
$F^{-2+\varepsilon/2}$. There must be at least
$F^{2-\varepsilon/2}$ distinct terminal strata. Each is kept,
contains a baseline omission and has $H\ge L^2$. A high row
has only $O_a(u)$ strata, proving the claimed bound.

## 8. What the finite feasibility tests distinguish

Run the [checker](../code/sparse_repair.py) from the repository root.

```sh
python3 -B problems/287/code/sparse_repair.py
```

For these finite illustrations choose $V$ directly. Impose only the
listed high rows, with every other site present. Keep the endpoints,
the row equations and the gap clauses. A contact is a candidate as
in Section 1 with $\sqrt M<q\le V$ and at least one neighbour in a
listed row. We test whether its neighbours can be included, without
yet deleting the candidate. A pin requires the specified site to
be present and designates one end of the only high adjacency in
each two-row example.

| $M$ | $V$ | Rows | Pin | Assignments before pinning | Contacts | Possible before pinning | Possible after pinning | Most together before pinning |
|---:|---:|:---|---:|---:|---:|---:|---:|---:|
|570|285|all|–|1|7|0|0|0|
|111|12|13, 19|39|7|1|1|0|1|
|42259|2112|2113, 2377|19016|6|9|8|5|5|
|10697|562|563|–|7|4|4|4|4|

* At $M=570$ all 48 high rows are singletons and must be omitted.
  For example, $434=31\cdot14$ needs $433$ and $511=73\cdot7$
  needs $512$. These are forced omissions even without pins.
* At $M=111$ the contact $77=11\cdot7$ needs $76$ and $78$.
  One baseline keeps cofactors $3,4,7,8$ at 13 and none at 19.
  Keeping 39 prevents the repair. Switching to $6,7$ at 13 and
  $2,4,5$ at 19 keeps 38 in the clause $38,39$ and clears 77.
  Both rows must change from that baseline.
* At $M=42259$, $38033=521\cdot73$ needs $16\cdot2377$ and
  $18\cdot2113$. Each can be kept separately. At 2377 the
  nonempty allowable cofactor sets before imposing the clause are
  $\{8,9,10,11,12,14,17\}$, $\{7,9,11,12,15,16\}$ and
  $\{6,10,13,14,15,16\}$. At 2113 they are
  $\{8,9,10,11,12,13,14,16,17\}$ and $\{7,10,14,15,16,18,19\}$.
  Keeping both required sites would omit $8\cdot2377=19016$
  and $9\cdot2113=19017$ together, even with no pin. Among the
  other eight contacts at most five can be cleared simultaneously.
* At $M=10697$ a single choice of cofactors $8,9,10,11,12,15,16,19$
  at 563 clears all four contacts.

The program compares feasibility queries against an exhaustive
Cartesian product of row solutions computed with rational arithmetic.
It tests compulsory inclusions by forcing a zero and requiring its
neighbours. For each possible contact it also minimizes the number
of row changes from each pinned baseline, reporting the worst of
those minima. None of these computations verifies the asymptotic
estimates or supplies a set summing to one.

## 9. Remaining obstruction

The [earlier sieve](dilations.md#3-counting-the-levels-that-may-fail)
allows $O_a(M\exp(-c_a L/\log L))$ levels with a positive fraction
of contacts. This applies to deficiencies since before blocking
there are $\gg_a J$ candidates at each level by
[the mixed-parity count](parity.md#1-an-exact-residual-test).
The upper bound exceeds even $M^{1/2}$ by
a factor tending to infinity. In parts 1 and 2 we chose
$\gamma<1/2$, so the avoidance estimate for (3) stops short of
order $L/\log L$ steps. Part 3 permits that length. However,
if both numerator and denominator grow to $M^{1/2+c}$ for
fixed $c>0$, the elementary relative separation bound becomes
$M^{-1-2c}$, smaller than the error in the endpoint comparison.
We have no replacement controlling the number of products for a
specified endpoint in that range.

For modular families Section 6 bypasses this size barrier.
The propagation in Section 7 stops when the cofactors become
too short for simultaneous residue coverage. The required number
of distinct rows remains polylogarithmic in $M$, well below the
number of available high rows.

We have no general lower bound of $\delta J$ on possible
candidates after the high equations and clauses, even allowing
arbitrary changes. The counts for a single pin or for individual
neighbours cannot substitute for joint feasibility. And there is
no uniform bound here on the radius needed to change a feasible
assignment. The theorem neither constructs an assignment passing
all the high tests nor rules one out throughout the finite range
left by Peng. Problem #287 remains open.
