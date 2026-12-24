# Joint tests for affine reparametrizations

David Rosa · Erdős problem 1186 · 24 December 2026

## 1. The question and the result

On an exact affine label cycle of prime length $h<k$ as realized
in §2, the first $k$ terms of a progression visit each of $h$
labels either $m$ or $m+1$ times,
where $k=mh+r$, $0\le r<h$. Varying the start and the direction
moves the extra $r$ visits to an arbitrary affine copy of
$\{0,\ldots,r-1\}$ in $\mathbb F_h$. Suppose we replace all the
imbalance tests for these progressions by **one event** that some
parametrization fails. Can we improve the exponent in the
[cyclic construction](robust.md) this way?

We prove a limitation for this strategy. Put $L=\log k$, $T=DL$,
$\beta=10^{-5}$ and $\alpha=\beta/1000$. Under the conditions
below, for $k\to\infty$ we still have

$$
 (1/2-\eta)\log(1/p)
 \le L/4-(7/4)\log L+O(1). \tag{1}
$$

This bounds the expression used to pay for the flips required on
ordinary progressions. The [earlier ungrouped construction](robust.md#1-statement)
attains both terms. We make no attainability claim for the other
input laws or for every flat dimension. The true lower bound for
progression density and better survival estimates remain open.

Here are three versions. In all three we test the union of **both**
tails over **all** affine parametrizations of a return line.

1. One joint event per line suffices for the obstruction. This
   includes grouping by the unordered set of labels visited.
2. With independent fair outer bits one may also partition the
   lines into arbitrary groups of at most $\exp(\alpha T)$ lines
   each, testing just the union within each group. Supports of
   different groups can overlap in arbitrarily many points. We use
   the exact lopsided condition for these groups. A version for
   balanced sampling without replacement is given below.
3. One may instead test the union over **every line in a flat**,
   for all affine flats of a chosen dimension $1\le d\le\alpha D$.
   This allows overlapping groups and, in the conditional version,
   substantial increases in the conditional probabilities.
   The dimension can depend on the prime.

The small constants keep the estimates explicit. In particular
$\alpha D$ exceeds two eventually in the only regime needing the
argument. Two ingredients are a choice of prime away from the
cutoff and a third-order expansion for avoiding many line events.

### Inherited setup and precise scope

Use the notation and hypotheses of [Intersections, §3](intersections.md#3-the-cyclic-construction-and-the-theorem).
In brief, $D\ge2$, $2\le H<k$ are integers, $q>k$ is prime,
$N=q^D$, $\log N\gg kL$, $0<\eta\le1/4$, $0<p\le1/2$.
The coordinates on $\mathbb Z/N\mathbb Z$ are $x_i(n)=n/q^i$
and $y_i(n)=\lambda x_i(n)$ modulo one, with

$$
 \lambda=\prod_{\ell\le H\text{ prime}}\ell^{\lfloor L/\log\ell\rfloor}.
$$

A label records the $x$ cells of width $w=1/(\lambda k^5)$
and the fine $y$ cells of the [adaptive grid](bound.md#1-coordinates-and-labels).
A word lists the labels of $k$ terms at nonzero step. The first
stage requires both colors to occur at least $(1/2-\eta)k$ times
on ordinary words. These include all words with distinct labels
and all words visiting several coarse $y$ boxes. Fix outer colors
achieving that balance. On words with a repeated label in a single
coarse box, the second stage uses the squared-distance keys and
flips of marginal $p$ from the earlier proof.

Keep the tests on distinct-label words and the entire second stage
of one of the following three models of [Intersections](intersections.md).
On distinct-label words any permutation of the support gives exactly
the same two-sided test. The mixed word and the selected constant
words used in the exceptional probability comparisons there have
distinct keys, so grouping by key set leaves their tests unchanged.
The preliminary flip count for fixed totals in §8 there also uses
consecutive blocks that may repeat a key. It only needs the fact
that an entirely unflipped constant block fails, which is preserved
by grouping.

* **Exact model** (§§3–6). Use the input graphs of §3, with fair
  independent bits on edge-free sets of at most $3k$ labels, and
  independent flips on edge-free sets of at most $2k$ keys. The
  degree limits are $k^{D/100}$ and $q^{1/10}$ respectively.
  The conditional bound on each event is its probability.
* **Conditional model** (§7). Require independence on all edge-free
  sets. Ordinary events have conditional budgets bounded by
  $1-\delta$ for fixed $0<\delta<1$, summed over tails if split.
  Keep the exceptional budgets and tolerance of §7.
* **Fixed totals** (§8). Use the same budgets as §7, with uniformly
  balanced labels and a uniformly chosen fixed number of flips
  after fixing the outer colors and centers.

In each case an event $E$ has a directed neighborhood $\Gamma(E)$,
budget $b_E$ and weight $0\le x_E<1$ satisfying

$$
 \Pr(E\mid\text{none of }\mathcal S)\le b_E\le
 x_E\prod_{F\in\Gamma(E)}(1-x_F)
$$

for every subfamily of nonneighbors other than $E$ with positive
avoidance probability, including the empty subfamily. In particular

$$
 \sum_{F\in\Gamma(E)}\Pr(F)\le\log(1/\Pr(E)) \tag{2}
$$

for positive-probability $E$. The [lopsided condition](https://people.math.sc.edu/lu/papers/randinj.pdf)
means $b_E=\Pr(E)$.

For the repeated ordinary words we only use the following families
of tests. Whenever the prime grid of §2 is realized, require the
chosen line or group tests on such a grid for each prime
$H<h<k$. One grid per such prime suffices. No hypothesis about
other repeated ordinary events is needed beyond the balance of
the fixed coloring. For version 1 use any of the three models.
For version 2 require the lopsided condition on the groups and
either independent fair labels or the fixed totals model. For
version 3 use the conditional or fixed totals model, or the exact
model with independence on all edge-free sets. In all cases
additional event constraints are allowed. The hypotheses do not
prescribe unions that mix unrelated grids, arbitrary supersets
of the failure events, or a single event testing all words together.

## 2. Selecting the return length

It is enough to argue for $D\ge k^{1/3}$ and $p\to0$. Indeed,
an unbounded positive excess in (1) would require $p\to0$.
The unchanged parts of the proof give

$$
 DH\ll\eta^2 k+L,\qquad
 5L+\log\lambda\ll (\log q)/L,\qquad
 \log q\ll pk. \tag{3}
$$

The first two use just the distinct-label triangles of
[Intersections, §4](intersections.md#4-triangles-with-distinct-labels),
with the modifications in §§7–8 there. The third uses the two
constant runs and mixed word of §5 there, with the corresponding
modifications. The only other outer input for those runs is the
deterministic balance on a distinct-label word. The proof of
the third inequality gives $D\gg L/p$, so if $D<k^{1/3}$ we
already have a smaller leading coefficient.

For clarity we extract one numerical constant from the first
selection. Let $M=\min(q,1/w)$, $W=(M/2)^D$. Eventually
$\log W\ge(1-o(1))T$. The number $J$ of private triangles per
required base pair in that selection satisfies
$\log J\ge T/4$ for large $k$ when $D\ge k^{1/3}$. Indeed the
exact and conditional counts are at least
$\lfloor W/(16 k^3(1+\lfloor k^{D/100}\rfloor))\rfloor$,
and the fixed-total count is $\lfloor W^{1/3}/k^2\rfloor$.
The probability $a_0$ of a combined failure on $k$ independent
signs is at least $\exp(-4\eta^2 k-O(L))$, by the modal binomial
mass at $\lfloor(1/2+\eta)k\rfloor+1$ successes. In all cases
$\log J\le2\log(1/a_0)+O(L)$, by the neighbor count or the
tree inequality $J(a_0\delta/k^2)^2\le\log((k-1)/\delta)$
of §7.1, with $\delta/2$ in the fixed-total comparison.
Consequently

$$
 \eta^2 k\ge T/100 \tag{4}
$$

eventually. All $O(L)$ losses here are $o(T)$.

If $H\ge\beta T/\eta^2$ we have the needed return inequality
already. Otherwise choose a prime by Bertrand's postulate with

$$
 H<\beta T/\eta^2<h<2\beta T/\eta^2\le .002 k. \tag{5}
$$

Thus $\log h\ge L/3$ eventually, and $\eta^2 h$ is between
$\beta T$ and $2\beta T$. In particular $h$ need not be the
first available prime above $H$.

**The grid and the support of a word.** Use the interior point
construction of [Intersections, §6](intersections.md#6-triangles-with-returns).
Choose $z$ with all $z+j/h$ at distance at least
$1/(10\lambda k^{12})$ from the $x$ cuts and the pullbacks of
the fine $y$ cuts. The labels of
$(z,\ldots,z)+b/h$ for $b\in\mathbb F_h^D$ are distinct and in
different coarse boxes since $h\nmid\lambda$. Every affine word
$b+i v$, $v\ne0$, is realized by a cyclic progression, by
approximating the initial point and step separately to within
$1/q$ in every coordinate. Equation (3) makes the accumulated
error smaller than the margin.

Conversely, any actual word with the label set of one such line
traverses it in affine order. Indeed replace each $x$ point by
the ideal point of its label. Each second difference changes by
at most $4w$ in circle distance per coordinate. It was zero modulo
one and now belongs to the subgroup of order $h$, so it is still
zero since $4w<1/h$. The step in the ideal word must be nonzero
since the support has size $h$. This justifies version 1 even if
one groups **every** ordinary word with that same support.

## 3. What the union does to the pair coefficient

Write $a$ for the probability of the orbit failure $A$ on one
line under independent fair signs $X_i$, $S=\sum_{i\in\mathbb F_h}X_i$.
Thus $A$ means that at least one of the sums

$$
 m S+\sum_{j=0}^{r-1} X_{b+jv},\qquad b\in\mathbb F_h,\quad v\ne0,
$$

has absolute value greater than $2\eta k$. By affine double
transitivity all distinct pairs have the same coefficient
$c=\mathbb E[1_A X_iX_j]$. Hence

$$
 h(h-1)c=\mathbb E[1_A(S^2-h)]. \tag{6}
$$

The union is not a single weighted threshold. Positivity of the
coefficient for a particular ordering does not prove positivity
for the union.

**Lemma.** For (5) and large $k$,

$$
 e^{-20\beta T}\le a\le e^{-\beta T/2},\qquad
 c\ge\eta^2 a/2. \tag{7}
$$

Indeed $S>2\eta h$ implies failure by averaging the sums over
translations. The same modal mass bound as in §2 gives
$a\ge\exp(-4\eta^2h-O(L))$. For each ordering the sum of squares
of the multiplicities is at most $k(k/h+1)$. Hoeffding's inequality
and a union bound give
$a\le2h^2\exp(-2\eta^2 h/(1+h/k))$.

If $|S|\le\eta h$, failure requires the centered residual
$\sum_{j<r} X_{b+jv}-(r/h)S$ to have absolute value greater than
$\eta k$. The sum of squares of its sign coefficients is
$r(1-r/h)\le h/4$. Thus the probability of failure in this range
is at most $2h^2\exp(-2\eta^2 k^2/h)=o(a)$ by (5), with zero
probability if $r=0$. Now (6) gives
$h(h-1)c\ge (1-o(1))\eta^2h^2 a-ha$, proving (7).

## 4. Arbitrary groups and a third-order test

First take independent fair signs on the grid. For a collection
$\mathcal C$ of $n$ distinct lines let $Q(\mathcal C)$ be the
probability of avoiding their orbit failures. Write
$\tau(\mathcal C)$ for the number of unordered triples of lines
meeting pairwise at three distinct points. Then

$$
 \left|Q(\mathcal C)-(1-a)^n+\tau(\mathcal C)c^3\right|
 \le 65\binom n4 a^4. \tag{8}
$$

Two line events are independent, since they share at most one
sign and are invariant under sign reversal. For three events
the joint failure probability is $a^3$ unless they form a triangle.
Indeed one line meets the rest in at most one point in all other
cases and can be removed. On a triangle it is $a^3+c^3$ by
conditioning on the three intersection signs, as in
[Intersections, §1](intersections.md). The conditional probability
on the side with signs $U,V$ is $a+cUV$.

For four lines start with independent copies of every site on
each line. Identify shared sites by conditioning on their signs
being equal. There are at most six independent equalities, since
a site used by $j$ lines costs $j-1\le\binom j2$ equalities.
The conditioning probability is at least $2^{-6}$, so the joint
failure probability is at most $64a^4$. The Bonferroni bounds
through orders three and four for the actual events, and for
independent events of probability $a$, give (8).

Let $\mathcal A,\mathcal B$ be disjoint **as sets of lines**,
with at most $3e^{\alpha T}$ lines altogether. If there is even
one triangle using lines from both families, then

$$
 Q(\mathcal A)Q(\mathcal B)-Q(\mathcal A\cup\mathcal B)
 \ge c^3/2. \tag{9}
$$

In fact compare (8) on the union to (8) on two independent
copies of the grid, one for each family. The latter experiment
removes exactly the mixed triangles. The errors total at most
$130(3e^{\alpha T})^4a^4=o(c^3)$ by (7),
$\eta^{-1}=e^{O(L)}$ and $L=o(T)$. All avoidance probabilities
here are positive by the union bound. Thus avoiding the failures
in $\mathcal B$ strictly **increases** the probability that some
line in $\mathcal A$ fails.

This sign persists with balanced sampling. By (3) the number of
realized labels is at least $W\ge(k^5/2)^D$. On the whole grid
of $h^D$ sites the [falling factorial comparison](intersections.md#8-sampling-without-replacement)
has relative error $O(h^{2D}/W)\le e^{-2T}$ eventually. This is
$o(c^3)$, so even the difference of the two terms in (9) stays
positive. Group failure probabilities also agree up to relative
error $o(1)$.

**Counting forced neighbors.** Fix a line $l$ in a group
$\mathcal A$ of the partition, and distinct $u,v\in l$. For
each point $z$ outside $l$ take the two joining lines $uz,vz$.
Discard $z$ if either belongs to $\mathcal A$, losing at most
$2he^{\alpha T}$ points. Let $\mathcal B$ consist of the one
or two other groups containing those lines. By (9), at least
one such group must neighbor $\mathcal A$ in the lopsided sense.
One group can account for at most $2he^{\alpha T}$ points $z$.
Thus we need at least $h^D/(4he^{\alpha T})$ neighbors for large
$k$. Different group events are distinct. For instance, for a
specific line in the first group the probability of its failing
and no line of the second group failing is at least
$a-e^{\alpha T}a^2$ by pairwise independence, positive also
after the fixed-total comparison.

Each neighbor and the base event have probability at least $a/2$.
Since $\log h\ge L/3$, (2) would imply

$$
 \frac{h^D a}{8he^{\alpha T}}\le\log(2/a),
$$

contradicting (7). This excludes (5) in version 2. In particular
the groups need not be flats, nor even consist of intersecting lines.

## 5. Whole flats with conditional budgets

Let a test on a $d$-flat be failure on any of its lines, including
all parametrizations on each line. Put $s=h^d\le e^{\alpha T}$.
For independent signs let $b$ be its probability and $f$ its
coefficient on a pair of different points. The pair is arbitrary
by double transitivity on the flat. We have

$$
 a\le b\le s^2a,\qquad f\ge c-s^4a^2\ge c/2. \tag{10}
$$

For the coefficient, first replace the union indicator by the
sum of its line indicators. Only the unique joining line contributes
to the pair coefficient. The expected absolute difference is at
most the sum of pairwise intersection probabilities, bounded by
$s^4 a^2$ since there are at most $s^2$ lines. Use (7) for the
last inequality. This computation includes $d=1$.

**Selecting the flats.** Set $B=1+\lfloor k^{D/100}\rfloor$,
or $B=1$ when comparing to independent signs in the fixed-total
model. We construct a base flat $F$ and $J=\lfloor e^{T/5}\rfloor$
triangles of flats along each edge of a spanning tree on its
$s$ formal points. Each triangle has two further flats meeting
$F$ at the specified two points and meeting one another at just
one new point. All other points are private, and there are no
input graph edges on the selected labels.

To verify this count, choose an unrestricted random affine map
from $\mathbb F_h^d$ to $\mathbb F_h^D$ for the base, with
independent uniform translation and column vectors. For one
edge with image endpoints $u,v$, choose a further independent
uniform point $z$. Use the maps

$$
 (t,y)\mapsto(1-t)u+tz+P y,\qquad
 (t,y)\mapsto(1-t)v+tz+Q y,
 \quad y\in\mathbb F_h^{d-1},
$$

where $P,Q$ have new independent uniform columns. Apart from
the intended identifications, all pairs of formal points are
independent uniform vectors. Their coefficient rows are distinct
and each has total coefficient one on the base translation and
$z$, so two of them are linearly independent. Indeed a nonzero
$y$ distinguishes the new columns of its own side, while with
$y=0$ the two sides at equal $t$ coincide formally only for $t=1$.
The probability of an unintended coincidence or input edge is
$O(s^2 B/h^D)$. A union bound over the tree and averaging give
a fixed base leaving at least half the choices of the new data
good for each edge, since $s^3 B/h^D=o(1)$.

Every new point off the base is still uniform given the base.
Therefore a previously chosen triangle excludes at most
$4s^2 B/h^D$ of the choices for the next one through new points.
Since $4Js^3 B/h^D=o(1)$ the greedy construction succeeds.
For $d=1$ this is just a selection of line triangles.

**Using the triangles.** In version 1 with the exact model and
$d=1$, the signs on any triangle are independent by the $3k$
hypothesis. As in (2) of [Intersections](intersections.md), each
triangle forces a neighbor of $F$ because $f>0$. Distinct triangles
force distinct events since two additional lines from different
triangles have at most one common point, hence independent,
nonconstant indicators. This contradicts $J b\le\log(1/b)$.
The same reasoning applies for larger flats in the exact model
with independence on all edge-free sets.

For the conditional model suppose first that on some edge at
least half the triangles have an additional side in $\Gamma(F)$.
They force at least $J/2$ distinct events by the same private-site
argument. This again contradicts (2). Otherwise on each edge keep
at least $J/2$ triangles with both additional sides outside the
neighborhood, and condition on their avoidance.

For endpoint signs $U,V$ on an edge, avoidance on the additional
sides of one triangle has conditional probability
$(1-b)^2+f^2UV$. These factors multiply given the signs of $F$.
Their products on different edges bias independent tree edge
signs independently. The conditional odds of disagreement on
an edge with $j\ge J/2$ factors are

$$
 \left(\frac{(1-b)^2-f^2}{(1-b)^2+f^2}\right)^j
 \le e^{-Jf^2}.
$$

The conditioning is possible by taking all base signs equal.
By (7) and (10), $Jf^2\ge e^{T/6}$ eventually. Thus with
conditional probability at least $1-(s-1)e^{-Jf^2}=1-o(1)$
the base signs are all equal and the flat fails. This contradicts
the budget $1-\delta$. All these arguments for the conditional
model transfer to fixed totals by the uniform relative comparison
on the entire grid in §4. In particular the conditioning probability
can be very small. No additive approximation is used in this step.

## 6. Consequence

In all versions (5) is impossible. Hence $\eta^2 H\ge\beta DL$
in the regime of §2. By (3) and (4), $DH\ll\eta^2 k$. Eliminating
$H$ gives $D\ll\eta^2\sqrt{k/L}$, whence $p\gg L^{3/2}/(\eta^2\sqrt k)$
by (3) and $D\log q\gg kL$. Put $z=\eta L$. Then

$$
 \log(1/p)\le L/2-(7/2)\log L+2\log z+O(1).
$$

For $z\le1$ this gives (1) at once. For $z>1$ multiplication
by $1/2-\eta$ subtracts at least $z/4$ from half the first two
terms for large $L$, and $\log z-z/4$ is bounded above. This
proves (1).

## 7. A finite example where grouping succeeds

The small-error requirement in (9) matters. The following example
even separates feasibility of the lopsided product criterion
before and after grouping. Use independent fair bits on
$\mathbb F_3^2$, $k=6$, $\eta=1/4$. Each line is read twice,
so the orbit event is monochromaticity, of probability $1/4$.
Take just seven lines $l_i$, numbered $i=3a+b$ for $y=ax+b$,
$0\le i\le6$. Use two groups

$$
 \mathcal A=\{l_2,l_4,l_5\},\qquad
 \mathcal B=\{l_0,l_1,l_3,l_6\}.
$$

With individual events, every line needs a neighbor. Indeed the
triangles have index triples

$$
 (0,4,6),\ (0,5,6),\ (1,3,6),\ (1,4,6),\ (2,3,6),\ (2,5,6),
$$

and each triangle forces at least one outgoing neighbor at every
vertex by (2) of [Intersections](intersections.md). In particular
$l_6$ needs at least three, using the three disjoint opposite pairs
$(0,4),(1,3),(2,5)$. If $x$ is the smallest weight, the product
criterion at a vertex of that weight gives $1/4\le x(1-x)$,
hence all weights are at least $1/2$. The right side at $l_6$ is now at most $1/8$,
impossible.

For the two group events the exact counts of assignments avoiding
each group and their union are respectively $216,156,66$ out of
$512$. To reproduce these integers, loop over $0\le n<512$,
give $(x,y)$ bit $3x+y$ of $n$ (least significant bit first),
and increment a count if each indicated line contains both bits.
Thus

$$
 Q(\mathcal A)Q(\mathcal B)-Q(\mathcal A\cup\mathcal B)
 =-3/8192.
$$

Avoiding either group's failure now strictly lowers the probability
of the other failure. The empty lopsided graph works, with each
weight equal to the corresponding event probability. This is a
gain for the seven-line subsystem only. It also shows why the
single-triangle identity alone cannot settle the joint-event
question.

## 8. When is a single orbit's coefficient positive?

Here we allow an arbitrary real threshold $u$ on the absolute
weighted sum in §3, and write $t=uh/k$. Assume $k>h$ and the
orbit event is nonconstant. Thus $0\le t<h$. These additional
results are independent of the proof of (1).

* If $t\le\sqrt h$ then $c>0$ for every prime $h$.
* For all sufficiently large prime $h$, $c>0$ at every threshold
  if $m\ge100\sqrt{\log h}$. Also $c>0$ for every $m\ge1$
  whenever $t\ge8\sqrt{h\log h}$.
* For each odd prime $h\le29$, every $k>h$ and every such
  threshold, $c>0$ by the finite verification below.

For the first assertion, success implies $|S|\le t$ by averaging
over translations. Since a prime is not a square, $S^2-h$ is
strictly negative on success. Its unconditional mean is zero,
so (6) suffices.

For the second, put $R=k/h$. For $0<z<t$ the residual estimate
in §3 gives

$$
 \Pr(A,\ |S|\le z)\le 2h^2\exp(-2R^2(t-z)^2/h).
$$

Suppose first $t\ge 1.5\sqrt h$. The binomial mass at the
least possible signed sum strictly above $t$ gives
$a\ge e^{-(t+2)^2/h}/(h+1)$. This uses the same modal mass
comparison as §2, allowing the all-positive outcome too.
If $m\ge100\sqrt{\log h}$, take $z=0.8t$. The ratio of the
residual bound to $a$ tends uniformly to zero. If instead
$t\ge8\sqrt{h\log h}$ and $m\ge1$, take $z=0.2t$.
The coefficient of $t^2/h$ in the negative exponent is now at
least $1.28$, while $(t+2)^2/t^2=1+o(1)$ and $t^2/h\ge64\log h$.
Again the ratio tends to zero. In either case
$(1-o(1))z^2>h$, so (6) gives positivity.

In the remaining case $\sqrt h<t<1.5\sqrt h$ and
$m\ge100\sqrt{\log h}$, take $z=.98\sqrt h$. The residual bound
is $O(h^{-6})$. In the region $z<|S|\le\sqrt h$, the loss
$h-S^2$ is at most $.0396h$. Meanwhile $|S|>1.5\sqrt h$
forces failure and contributes at least $1.25h$ per outcome
to $S^2-h$. The probability of this region exceeds $.1$ for
large $h$ by the central limit theorem. Thus the positive
contribution dominates.

### Finite reduction for all lengths at fixed odd prime

For each assignment record $S$ and the minimum $b_-$ and
maximum $b_+$ of the sums of $r$ consecutive signs in affine
order, before subtracting $(r/h)S$. The largest absolute
sum is $V=\max(|mS+b_-|,|mS+b_+|)$. For $m\ge h$ the sign of
$mS$ cannot be changed by adding a residual since $|S|\ge1$
and $r<h$. Thus $V=m|S|+b$ with $|b|\le r$ independent of
$m$. Distinct values of $|S|$ differ by at least two, so their
ranges of $V$ are disjoint and ordered. Within a level of
$|S|$ the ordering, including ties, depends only on $b$.
Consequently all threshold events for $m\ge h$ already occur
at $m=h$ when all real thresholds are allowed.

The [C++ verifier](../code/orbit_sweep.cpp) enumerates
$1\le m\le h$, $0\le r<h$, omitting $k=h$. It marks affine
images and their complements together. The maximum $V$ and
$S^2$ are both invariant on these classes. It accumulates the
class sizes and their moments $S^2-h$ by $V$. Since $V$ has
the parity of $k$, every nonconstant test is represented by
a cumulative sum down through some $V\ge2$, with cut $V-2$.
The program verifies strict positivity by (6) and computes
the least ratio $c/a$ by integer comparisons. Each signed
moment sum is bounded in absolute value by $2^{29}29^2$ and
the cross products after division by $h(h-1)$ by $2^{58}$.

The [output](../code/orbit_sweep.txt) covers 319,371 nonconstant
threshold cases, counting tied events at different cuts separately.
For example at $h=29$ the minimum $c/a$ is $1/134217699$,
attained at $k=36$ with cut four. Small positive coefficients
can occur outside the regime of §3.

## 9. Reproduction

Run these commands from the repository root with Python 3.10+
and a C++20 compiler.

```sh
python3 -B problems/1186/code/orbits.py
c++ -O3 -std=c++20 problems/1186/code/orbit_sweep.cpp -o /tmp/1186-orbit-sweep
/tmp/1186-orbit-sweep | diff -u problems/1186/code/orbit_sweep.txt -
```

The [Python test](../code/orbits.py) independently enumerates every
sign pattern for the five odd primes through 13, $m\le3$ and
cuts through $k/2$. The direct coefficient at the first two
positions agrees with (6) in every case. The counts agree with
the corresponding `small_tests` column in the C++ output. The
minima agree over these five primes. Witnesses need not be unique.

The same script checks (8) on all 4,096 line families in the
nine-point plane. Among 261,625 disjoint nonempty pairs of
families up to exchange, 2,361 have no mixed triangle. Of the
others 253,060 give a positive difference in (9), 876 give zero,
and 5,328 give a negative difference. The first size at which a
negative difference occurs is seven total lines. These are small
examples outside the rare-event regime of (9). The proof of (1)
uses no finite enumeration.
