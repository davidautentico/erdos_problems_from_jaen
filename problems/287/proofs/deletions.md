# Consistency across deletions of free sites

David Rosa · Partial result for Erdős #287 · 23 December 2026

## 1. The question and the depth of the test

If distinct denominators in $[m,M]$ sum reciprocally to one,
then in every row of multiples $jp$ of a prime $p>\sqrt M$
the **included** cofactors have reciprocal sum zero modulo $p$.
Indeed multiply the representation by $p$ and reduce at $p$.
Keeping successive gaps at most two requires the inclusion of
at least one site from every adjacent pair within the span.
Thus we need to know which inclusion requests a row can satisfy
together.

Write $J=[\lceil m/p\rceil,\lfloor M/p\rfloor]\cap\mathbb Z$,
$w_j=1/j$, $v(T)=\sum_{j\in T}w_j$. Let
$$
 Q(R)=\{v(T):T\subseteq R\}\subset\mathbb Q,\qquad
 s(R)=\log|Q(R)|.
$$
Rational values in expressions over $\mathbb F_p$ are reduced
modulo $p$. At a set $A\subseteq J$ of deleted sites put
$R_A=J\setminus A$ and $V_A=v(R_A)$. The true set of holes
is $H_A=\mathbb F_p\setminus (Q(R_A)\bmod p)$.
For $j\in J\setminus A$ write $A+j=A\cup\{j\}$. Splitting the available
subsets according to membership of $j$ gives
$$
 H_A=H_{A+j}\cap(H_{A+j}+w_j). \tag{1}
$$
In particular every hole has **both** predecessors missing.
An occupied position needs at least one occupied predecessor.

Consider a test that uses sets $H_A$ for all $|A|\le d$ and
imposes (1) at every edge within this range. Require the reflection
$H_A=V_A-H_A$ and $0\notin H_A$ at every node. The parameter
$d$ is the **deletion depth**. At the full depth $|J|$ the
additional boundary condition $H_J=\mathbb F_p\setminus\{0\}$
determines the true sets by (1). At lesser depths the conditions
may have other solutions. For any proposed family, the answer
to prescribing **exactly** $T\subseteq A$ included on $A$ is
positive if and only if $-v(T)\notin H_A$.

We show that this test can give essentially arbitrary answers
consistent with rational subset sums through a positive multiple
of $\log M$ levels, even with very few holes at every node.
In a range where the true answer to every two-site prescription
is positive, the depth needed to force this conclusion is of
order $\log M$. This concerns the information in (1), reflection,
and specified bounds below. It is not a complexity lower bound
for algorithms with access to the actual subset sums.

## 2. A family satisfying all deletion orders

Let $L=\log M$, $s(n)=s([1,n]\cap\mathbb Z)$ and
$b=\min\{n:s(n)\ge L\}$. Fix $D>2$ and $0<\epsilon<1$.

**Theorem.** For some $\lambda=\lambda(D,\epsilon)>0$ set
$d=\lfloor\lambda L\rfloor$. For large $M$, apart from at most
$M^\epsilon$ primes $p>\sqrt M$, the following holds for every
interval $J\subseteq[1,\lfloor Db\rfloor]$ of at least $4d$
sites. Choose **any** family of rational values
$$
 0\in W\subseteq Q(J).
$$
There exist proposed hole sets at every depth through $d$
satisfying (1), reflection and all of the following properties.

* At each node $|H_A|\le M^\epsilon$. The root has no holes.
* Every actual sum of at most $d$ terms from $R_A$ is occupied,
  as is the sum of its complement in $R_A$.
* For every $T\subseteq A$ the proposed answer is
  $$
   -v(T)\notin H_A
   \quad\Longleftrightarrow\quad
   \big(v(T)+Q(R_A)\big)\cap W\ne\varnothing. \tag{2}
  $$
  The condition on the right is over the rationals. The same
  $W$ works throughout the family.

Thus a single consistent choice can model all the projections
of the assignments whose rational sum belongs to $W$. The
canonical choice for the true row consists of all rational
values congruent to zero. The truncated equations allow
projections that differ from those of this choice.

### The rational construction

For $|A|\le d$ form the set of allowable translations into
the excluded rational values
$$
 E_A=\{z\in\mathbb Q:z+Q(R_A)\subseteq Q(J)\setminus W\}.
$$
Every $z\in E_A$ belongs to $Q(J)$ and satisfies
$0<z\le v(A)$ by testing $0,V_A$. In particular $E_\varnothing$
is empty. Splitting $Q(R_A)$ into two translates gives the exact
recursion
$$
 E_A=E_{A+j}\cap(E_{A+j}-w_j). \tag{3}
$$
Use the following two sets of holes, reduced modulo $p$:
$$
 H_A=(-E_A)\ \cup\ (V_A+E_A). \tag{4}
$$
Over the rationals they are strictly below zero and strictly
above $V_A$. Over the field we need to exclude unintended
coincidences, uniformly over the choices of $W$.

### Few possible translations, uniformly in the deletions

Use the [bounded terminal blocks](competing.md#2-bounded-blocks-and-a-small-remainder)
of [P. Chen's recursive decomposition](https://hexagonmath.org/pdf/2611.01299v1)
on $[1,n]$ with $n=\lfloor Db\rfloor$. We recall the exact
facts needed. Rational equalities of subset sums separate
on each terminal block of size at most a fixed $K$ and on the
remainder. The remainder can have entropy at most $\delta s(n)$
for any fixed $\delta>0$ by choosing $K$ accordingly.
There are $O_D(L)$ terminal blocks since each contributes
at least $\log 2$ to $s(n)=(D+o(1))L$. Also $n=O_D(L\log L)$.
See the [entropy estimates](rows.md#1-entropy-estimates-and-short-rows).
The separation argument in that decomposition also works for
signed identities with coefficients of magnitude at most two.
At a node of height $t$, each prime $r>4t/\log t$ used in the
split forces the cleared cofactor sum to be divisible by $r$.
Its magnitude is at most twice the usual $t^{1/4+o(1)}$ bound,
still below $r$ after increasing the fixed stopping size.
Iterating gives the assertion.

If $z\in E_A$, choose $B,B'\subseteq J$ with
$v(B)=z$ and $v(B')=z+V_A$. On every terminal block disjoint
from $A$, $R_A$ already contains all available sites of $J$
on that block. By separation of $v(B)+V_A=v(B')$ and positivity,
$B$ uses no such block. Consequently each translation is a
subset sum on the remainder and at most $d$ terminal blocks.
So too are $v(A)$ and every actual sum of at most $d$ terms.
Let $\mathcal Z$ be the set of all these possible subset-sum
values, allowing every choice of at most $d$ blocks through $n$.
For any fixed $\xi>0$, first choosing $\delta$ small and then
$\lambda$ sufficiently small gives
$$
 |\mathcal Z|\le
 e^{\delta s(n)}
 \sum_{i\le d}\binom{\lceil C_D L\rceil}{i}2^{Ki}
 \le M^\xi, \tag{5}
$$
by $\binom{N}{i}\le(eN/i)^i$ for $i>0$. This count includes
all intervals, all deletion orders and all $W$.

### Reduction modulo the row prime

Take $\xi=\epsilon/10$. For each interval $J$ consider the set
of rational numbers
$$
 \mathcal Y_J=\{c\,v(J)+z_1-z_2+w:
       c\in\{0,1\},\ z_1,z_2\in\mathcal Z,\
       w\in\{0\}\cup\{w_j:j\le n\}\}.
$$
This contains $-z$, $V_A+z$, and their translates by a
single $w_j$, for $z\in E_A$. It contains the query positions
$-v(T)$ for $T\subseteq A$ and the short positive sums.
After clearing the lcm through $n$, any nonzero difference
within $\mathcal Y_J$ gives a nonzero integer of log absolute
size $O(n)$ by the prime number theorem. Thus it has $O(n/L)$
prime divisors above $\sqrt M$. Counting all pairs and all
$O(n^2)$ intervals costs $M^{4\xi+o(1)}$ primes. Outside these
exceptions, reduction is injective on each $\mathcal Y_J$.

We can now check (1) over the rationals. In
$H_{A+j}$ the two parts of (4) are negative and greater
than $V_{A+j}$ respectively. In $H_{A+j}+w_j$ they are less
than $w_j$ and greater than $V_A$ respectively. Both mixed
intersections are empty. Indeed, writing $l=\min J$, the
remaining sum $V_{A+j}$ is at least the sum from $l+d$
through $l+4d-1$, since at most $d$ sites have been deleted.
For $l=1$ this tends to $\log 4>1$. For $l\ge2$ it is at
least $3d/(l+4d-1)>1/l$ for large $d$. Thus $V_{A+j}>w_j$.

The unmixed intersections give exactly (4) at $A$ by (3),
with the second intersection reflected. Each set has size
at most $2M^\xi$. The positions of all short sums from $R_A$
are in $[0,V_A]$ over the rationals, so they avoid both parts,
and reflection gives the complements. Finally $-v(T)$ can lie
only in the first part, precisely when $v(T)\in E_A$.
This proves (2) and the theorem.

## 3. Consequences for testing a row

**A proposed joint failure.** For any nonempty $B\subseteq J$
with $|B|\le d$, choose $W=\{z\in Q(J):z<v(B)\}$. The proposed
answers allow the inclusion of every proper subset of $B$ and
forbid inclusion of all of $B$. Indeed the all-included choice
on $B$ only extends to sums at least $v(B)$, while every proper
subset extends by taking no further terms. This works for
any prescribed pair, including a pair of genuine contacts
when present. For a set $P$ of background pins, take $B$ to be
the union of the pins and the pair, with $|P|+2\le d$. Starting
at the node with the pins deleted leaves depth $d-|P|$.
Translate the target by minus the sum of the pins.

The construction applies even when the usual counting constraints
are imposed in the range of near coverage. Restrict here to
actual rows, so $p\le M$. If $s(J)\ge(1+\eta)L$
for fixed $\eta>0$, take $\lambda$ small enough that
$\lambda\log 2\le\eta/2$. Then
$s(R_A)\ge s(J)-|A|\log 2\ge(1+\eta/2)L$ throughout the test.
In particular the number of proposed occupied residues is at
most the number of rational values. For $p\ge M/(Db)$ the
bound $M^\epsilon$ on holes is stronger than
$p\exp(-(\log L)^{10})$ from the
[near coverage estimate](competing.md#7-the-actual-interval-and-the-missing-joint-residue)
where that estimate applies. We do not impose an independent
theorem guaranteeing **full** coverage. The construction tests
what can be deduced without such a theorem.

**Matching order of depth.** Take $h=c_0 b$ for the sufficiently
large constant in the [interval mixing lemma](rows.md#2-a-deletion-resistant-interval-of-cofactors).
Suppose
$$
 M/(1.1h)\le p\le M/h,\qquad 2\le m\le 0.46M.
$$
Outside $o_N(M/L^N)$ primes for each fixed $N$, every exact
two-site prescription in $J$ works at zero. Nevertheless, for
each such pair it takes depth $\Theta(L)$ to force the positive
answer for including both sites by (1), reflection and occupancy
of zero, even if at depth $d$ in the lower bound we also impose
the hole and short-sum bounds of §2.

Indeed take $D=2c_0$ and $\epsilon=1/2$ in §2. The interval
contains $[0.51h,0.94h]$ and has more than $4d$ sites for large
$M$ since $b/L\to\infty$. The false failure proves the lower
bound. For the upper bound we use the
[small correcting set](competing.md#the-order-of-the-distance)
in the mixing proof. The two dissociated sets each have
$\lceil4\log_2 M\rceil$ elements after trimming. The middle
products number $o(L)$. The proof gives every residue on their
union even after removing any two sites, with the indicated
exceptional count. For a prescription on a pair $A$, choose a
correcting subset $B$ disjoint from $A$ of size $O(L)$ with
$v(B)=-v(T)\pmod p$, where $T$ is the prescribed included part.
If $-v(T)$ were a hole at $A$, successively deleting the
members of $B$ and subtracting their weights would force a hole
at zero at $A\cup B$. This is forbidden. Thus depth $2+|B|$
suffices. The small correcting set is used to prove an upper
bound on the depth, with no change to the rules being tested.

The band has order $M/(b L)$ primes by the prime number theorem.
The lower bound concerns failure of a specific proof method,
even on rows where another argument gives the right answer.

### An explicit false conflict with full coverage

Take $p=1409$, $m=2$, $M=18p$, so $J=[1,18]$. At every node
through depth three the true subset sums cover all 1409
residues. Nevertheless the following proposed family forbids
joint inclusion of 13 and 17. Put $B=\{13,17\}$ and set
$$
 H_A^*=
 \begin{cases}
  \varnothing & B\not\subseteq A,\\
  \{121,208\}-Q(A\setminus B)\pmod p & B\subseteq A .
 \end{cases}
$$
Here $121=-v(B)$ and $208=v(J)$ modulo $p$. This is a separate
small example, with no appeal to the asymptotic size assumptions.
The [checker](../code/deletions.py) tests all 988 nodes and
2,772 deletion edges. It verifies full coverage by direct
subset sums, then (1), reflection, occupancy of every sum of
at most three remaining terms and all prescription tests for
the proposed family. Exactly the prescriptions including both
13 and 17 fail. There are 971 nodes with no proposed holes,
one with two and sixteen with four. This concerns a single
row, without requiring the chosen pair to have neighbors.

## 4. Least forced sets and a finite test

We can compute the least reflected solution of (1) containing any specified
seed holes at the root. Start by reflecting those holes and then
propagate them down every edge. If $X$ is forced at $A$, then
$X\cup(X-w_j)$ is forced at $A+j$. After deleting $A$ the
one-way propagation therefore gives the seed set minus all the
subset sums of $A$, independently of deletion order. Next sweep
the edges in decreasing depth, adding
$H_{A+j}\cap(H_{A+j}+w_j)$ at every parent. Sweep forward again
and repeat until no change occurs. Each addition is necessary
in any reflected solution containing the initial holes. The state increases
in a finite lattice. At termination both inclusions of (1) hold
on every edge, proving minimality. Reflection around $V_A/2$
is preserved since each update takes a reflected set to a
reflected set at the next node.

A required occupied position cannot be forced missing. More
generally a set of positions required to contain at least one
occupied position must have a member outside the forced set.
If any upper bounds on hole counts are supplied, test those
as well. If the least solution passes all these tests, that
solution itself gives consistency under these rules. Realizability
as reciprocal subset sums is a further question.

### The sample

Run `python3 -B problems/287/code/deletions.py` from the repository
root. This uses the [47 selected rows](offsets.md#5-counting-the-translates-in-the-finite-sample)
at $m=56878$, $M=157995$. Take primes above $M^{11/20}$,
without endpoint tests. As in that sample, pin each site with
a neighbor that cannot be included in any zero solution of the
neighboring row, in one round. The remaining sites with neighbors
in other rows are the live contacts $C$. Let $F$ consist of
the sites left after removing pins and contacts.

Here we apply (1) to the **private set** $F$, with $A\subseteq F$,
and use sums of **omitted** cofactors as in the
[correlation argument](offsets.md). This changes the targets
but leaves the subset sums and deletion equations unchanged.
For a tested pair $a,b\in C$ let $O=C\setminus\{a,b\}$ and
$U=v(J)$. The seed for joint failure at zero is
$$
 X=U-Q(O)\pmod p.
$$
Indeed, the omissions must sum to $U$, and neither requested
site may be omitted. For the two individual successes, under
joint failure, each of $X-w_a$ and $X-w_b$ must meet the
occupied set at the root. The reflected seed is $X\cup(v(F)-X)$.

Of the 2,061 pairs, 313 have a conflict in which every two
opposing witnesses have different rational values. For each
of these separated conflicts, the checker uses all deletion
sets through size three and every edge between consecutive
levels. It verifies all incoming one-way updates agree, counts
the deletion orders and checks the final identities. It also
checks containment in the actual holes computed independently
by modular subset sums.

| Size of $A$ | Nodes | Forward from $X$ | Forward with reflection | After closure | Actual holes | Nodes enlarged by closure |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 313 | 126415 | 234864 | 470533 | 1352187 | 289 |
| 1 | 975 | 619715 | 1087920 | 1830381 | 4205892 | 957 |
| 2 | 1305 | 1198762 | 1966439 | 2816783 | 5633926 | 1267 |
| 3 | 917 | 1056997 | 1645399 | 2177231 | 3938752 | 790 |

A node counts one pair and one deleted subset, regardless of
order. Each column sums cardinalities after deduplication at
each node. The four levels use the same depth-three closure.
The largest number of productive backward sweeps was eleven.

### Trying to force a false conflict

For the 1,281 pairs with actual joint success, assume instead
that both single requests work but the joint one fails. At each
depth start over, checking that zero remains occupied at every
node, that both single requests have a surviving choice at the
root, and that each hole count is at most the true count at
that node. Using actual counts as upper bounds isolates how
much information these counts give without revealing the
positions of the holes. The 467 other pairs, including five
nonseparated conflicts, are outside both experiments.

| Depth | Passing after forward propagation with reflection | Passing after closure |
|---:|---:|---:|
| 0 | 799 | 799 |
| 1 | 213 | 73 |
| 2 | 8 | 4 |
| 3 | 0 | 0 |

For instance $p=3719$, $a=32$, $b=38$ give $F=\{25,26,29,34\}$.
At depth one the reflected root and four children in increasing
cofactor order have 988, 1716, 1692, 1790 and 1702 forced holes
after the forward pass. Zero is still available everywhere,
and 434 and 293 positions survive in the two single tests.
After six productive backward sweeps all five sets are the
whole field, an impossibility. Directly, the private omission
pairs $\{25,34\}$ and $\{29,34\}$ each give a sum in $X$.
So the joint request really is possible.

This finite gain is within a sample selected for conflicts,
with at most seven private cofactors on the separated examples.
It gives no general bound of three on the depth.

## 5. A counting constraint that makes shallow tests exact

The experiments of §4 give **upper** bounds on the number of
holes. Try the other direction. At each node with remaining
sites $G$ require that the occupied set $S$ have size at most
$2^{|G|}$. Every actual subset-sum set passes. This bound can
be vacuous in §2 but decisive in the finite sample.

**One-level criterion.** Suppose $G$ is nonempty and there
is a site $i\in G$ such that all the following residues are
distinct:
$$
 e w_i+\sum_{j\in G\setminus\{i\}}\delta_j w_j,\qquad
 e\in\{0,1\},\quad\delta_j\in\{-1,0,1\}. \tag{6}
$$
Under (1), reflection, occupancy of zero, and this size cap,
the node and its immediate children force $S=Q(G)\bmod p$.

To prove this, write $S_j$ for the occupied set of the child
deleting $j$. By (1),
$S=S_j\cup(S_j+w_j)$, hence $w_j\in S$. From any $x\in S$
one can move to at least one of $x+w_j,x-w_j$ in $S$. Start
from either $0$ or $w_i$. For any subset of the other directions
make one such move in each direction of that subset, in any
order. Endpoints for different starts or different subsets are
distinct by (6). This gives $2^{|G|}$ occupied residues, so
the cap forces a **unique** endpoint per start and subset,
regardless of order and choices.

For the start at zero and any nonempty subset, each direction
in turn can be used first with positive sign. By uniqueness
of the endpoint and of its representation in (6), every sign
used must be positive. Thus $S$ contains the genuine sums
without $i$. Reflection in $v(G)/2$ supplies all sums with $i$.
The cap proves equality.

If deleting a specified set $Y$ leaves sites satisfying (6),
depth $|Y|+1$ suffices for exactness at the original node.
Determine the set there after deleting $Y$, then restore
its members by (1). When no sites remain, occupancy of zero
and the cap already give exactness.

This also gives an application to the sparse sets of actual
neighbor cofactors in [the contact theorem](offsets.md#3-distinct-sums-on-actual-contacts).
For $M/(L(\log L)^2)\le p\le2M/L$ take the indices $j\le M/p$
with $jp\pm1$ in $[1,M]$ divisible by a prime at least $M/L^2$.
Outside $o_N(M/L^N)$ primes, deleting at most $2N+1$ of these
indices removes all nonzero modular relations with integer coefficients of
magnitude at most two, for fixed positive integer $N$. The
difference of any two expressions in (6) has coefficients in
that range. Thus depth $2N+2$ suffices for the subset sums
on those indices alone or on any subset of them. This does
not apply to a private pool of arbitrary noncontact sites.

**Finite comparison.** On the private sets $F$ of §4 the
checker finds one empty set, 45 rows satisfying (6), and
one other row at $p=4073$. There
$$
 F=\{14,17,18,20,29,34,38\}.
$$
Deleting 14 allows $i=34$ in (6). Thus through depth two
we recover the actual private sumsets on all 47 rows, using
the subset cap without the supplied true hole counts. This
determines every contact pattern on these rows. Of the 73 false
conflicts surviving the earlier depth-one checks, 64 occur on
rows satisfying (6). The other nine are at 4073. We make no
claim that depth two is necessary at 4073.

## 6. The remaining obstruction

The one-level test requires $2\cdot3^{|G|-1}\le p$. Even the
subset cap alone says nothing when $2^{|G|}\ge p$. In the
large rows of §3, the cardinality argument loses its force
through every fixed multiple of $L$ deletions because
$|J|/L\to\infty$. More generally the construction of §2 works
with the stronger distinct-rational-value cap in the range
specified in §3. It satisfies the equations simultaneously on
all overlapping deletion sets. The finite success therefore
does not imply a general criterion in the transition range
where many residues occur but the required one is uncertain.

These tests leave the interval between the
[finite checks](mandatory.md) and
[Peng's eventual exclusion](https://hexagonmath.org/pdf/2612.00039v1)
unresolved. We obtain neither a representation of one with gaps
at most two nor a proof that no such representation exists.
