# Relative colors and the limits of changing the dependency graph

David Rosa · Erdős problem 1186 · 23 December 2026

## 1. What changes when we use relative colors?

The [previous note, §§6–7](robust.md) gives a construction for
nearly monochromatic progressions and a limit on its probability
estimates when failures are charged at every essential variable.
That leaves a real possibility. On a pencil of lines through one
point, all the two-sided balance failures are **mutually independent**
under fair independent colors. We could use relative colors instead,
and seek a much smaller dependency graph.

We determine the exact saving on an affine space in §2. For the
actual cyclic construction we show in §§3–6 that even **arbitrary
lopsided dependency graphs** with the usual asymmetric product
criterion still force the same two leading terms in the bound on
the flip exponent. The random variables may be changed, including
allowing correlated colors and flips within large blocks. Section 3
specifies the joint laws covered. Section 7 also studies a version
that allows conditional probabilities to increase. Section 8
handles balanced colors and a fixed total number of flips sampled
without replacement. This is a result on proof methods
for [Erdős #1186](https://www.erdosproblems.com/1186). It leaves the
order of the guaranteed density open.

Consider a family of events $E$ and for each a set $\Gamma(E)$ of
other events. We allow directed neighborhoods. The lopsided condition
we use is

$$
\Pr(E\mid\text{none of }\mathcal S)\le\Pr(E)
\quad\text{for every }\mathcal S\text{ outside }\Gamma(E)\cup\{E\}
$$

whenever defined. In the ordinary dependency condition $E$ is independent
of the joint indicators outside its neighborhood and itself. See
[Lu and Székely, §1](https://people.math.sc.edu/lu/papers/randinj.pdf)
for the negative dependency formulation. The product criterion requires
weights $0\le x_E<1$ with
$\Pr(E)\le x_E\prod_{F\in\Gamma(E)}(1-x_F)$.
In particular, for positive-probability $E$,

$$
\sum_{F\in\Gamma(E)}\Pr(F)\le\log(1/\Pr(E)). \tag{1}
$$

We only need these necessary conditions. Graphs need not come from
the supports of the variables.

**Relative coordinates.** Take independent fair signs $X_v$ on a
finite set of points. Choose a rooted spanning tree. The root sign
and all products $X_v X_{\mathrm{parent}(v)}$ are independent fair
signs, by bijectivity. If sets meet only at a common point, take
that point as root and attach their other points directly. Each
complement-invariant event on a set is determined by its own edge
products. More generally, suppose that each connected component
formed by a family of sets (joining points in a common set) meets a
test set $T$ at most once. Root a tree in each component at its
point in $T$, if present. The component events, when invariant under
simultaneous color reversal, are jointly independent of the colors
on $T$. This justifies deleting many dependencies at once.

**The first obstruction.** Suppose three tests $E,F,G$ use sets
intersecting pairwise at three distinct points and otherwise disjoint.
Assume all three tests are complement-invariant. For $E$, let
$U,V$ be the two shared
signs on it and write $a_E=\Pr(E)$, $c_E=\mathbb E[1_E UV]$.
Then $\Pr(E\mid U,V)=a_E+c_E UV$ by symmetry. Define the other
coefficients likewise. With independent fair signs on the union,
the tests are pairwise independent, but

$$
\Pr(EFG)=a_Ea_Fa_G+c_Ec_Fc_G. \tag{2}
$$

This follows by conditioning on the three intersection signs and
multiplying. Their three pair products multiply to one. In particular
if all probabilities lie strictly between zero and one and the
coefficient product is positive, then

$$
\Pr(E\mid F^cG^c)-a_E=\frac{c_Ec_Fc_G}{(1-a_F)(1-a_G)}>0.
$$

At least one of $F,G$ must be a neighbor of $E$, even for the
lopsided condition. This conclusion depends only on the joint law.

For a two-sided imbalance test $E=\{|\sum m_i X_i|>2\eta k\}$
with positive multiplicities summing to $k$, assume the indicator
is nonconstant. Some pair has positive coefficient. Indeed the
covariance of $1_E$ with $(\sum m_i X_i)^2$ is strictly positive
and equals $2\sum_{i<j}m_i m_j\mathbb E[1_E X_i X_j]$.
For equal weights every pair works.

## 2. Exactly how many neighbors on affine lines?

Take all lines of $\mathbb F_h^D$, $h$ a prime power, $D\ge2$,
with independent fair signs at the points. Use a nonconstant
two-sided imbalance test with equal weights on each line. For
**directed** neighborhoods, the minimum possible number of neighbors
at each line, simultaneously, is

$$
 h^D-h. \tag{3}
$$

This holds for both ordinary and lopsided dependency. For a fixed
line $T$ and point $z$ outside it, the $h$ lines joining $z$ to
the points of $T$ can contain at most one nonneighbor of $T$ by
(2). Sum over $z$. Each line meeting $T$ in one point is counted
$h-1$ times, so at least $h^D-h$ neighbors are required.

Conversely, mark one point on $T$ and include as neighbors just
the other lines meeting $T$ at an unmarked point. Each of the
$h-1$ unmarked points lies on $(h^D-h)/(h-1)$ such lines. In the
remaining family those points are isolated, so the component
argument of §1 applies. The choice can be made separately for every
$T$. Thus the saving over charging every intersection is exactly
a fraction $1/h$.

### Ordinary independence and longer cycles

In a linear hypergraph (any two edges meet in at most one point),
with nonconstant equal-weight two-sided tests and independent fair
signs, the component condition in §1 is also **necessary** for
ordinary dependency. If the nonneighbors connect two points of
$T$, choose a shortest chain of nonneighbors joining distinct
points of $T$. Together with $T$ this is a cycle with only single
intersections between consecutive edges, all at distinct points.
Indeed a repeated junction or an extra intersection would give a
shortcut. Conditioning on the junctions as in (2), the joint
probability on this cycle is the product of the probabilities plus
the product of the positive pair coefficients. Only the empty set
and the whole cycle use each junction an even number of times.
Every proper subfamily is independent by the same expansion.
Thus ordinary independence fails. For the lopsided condition,
inclusion-exclusion gives a violation from this cycle when its
length is odd. The sign is reversed at even lengths.

As a consequence the maximum degree for **undirected ordinary**
dependency on the affine lines must be at least $h^D-h+1$.
Otherwise equality in (3) holds everywhere. For each $T$ all
disjoint lines must then be nonneighbors, since the lower bound
already counts only intersecting lines. The retained nonneighbors
meeting $T$ must all pass through the same point of $T$. Indeed
if two pass through different points, they either meet outside
$T$ or can be joined by a line disjoint from $T$. To see the latter,
translate $T$ through the origin and project modulo its direction.
Choose a point off $T$ on each of the two lines. If their projected
directions agree, choose equal nonzero projections. Otherwise the two
projections are linearly independent. In either case their joining
line avoids $T$. The component criterion now gives the contradiction.

By equality the entire pencil through the marked point of each $T$
must be retained, excluding $T$ itself. Symmetry forces every other
line of this pencil to mark that same point. Two distinct marked
points are impossible by considering their joining line, while one
point cannot lie on all lines. This proves the strict improvement
for undirected ordinary dependency.

## 3. The cyclic construction and the theorem

Use the [original coordinates and partitions](bound.md#1-coordinates-and-labels)
with parameters satisfying the following conditions as $k\to\infty$.

$$
 L=\log k,\quad 2\le H<k,\quad D\ge2,\quad
 q>k\text{ prime},\quad N=q^D,\quad \log N\gg kL,
 \qquad \lambda=\prod_{\ell\le H\text{ prime}}\ell^{\lfloor L/\log\ell\rfloor}.
$$

Here $D,H$ are integers. On $\mathbb Z/N\mathbb Z$ use circle
coordinates $x_i(n)=n/q^i$, $y_i(n)=\lambda x_i(n)$ modulo one,
$1\le i\le D$. A label records the $x$ cells of width
$w=1/(\lambda k^5)$ and the adaptive fine $y$ cells in coarse
intervals of width $k^{-3}$. Words list labels on $k$ terms of
nonzero step. A word is exceptional if some label repeats and
all $k$ terms lie in one coarse product box. All others are ordinary. A key appends the
integer part of $\|qy-Z_C\|^2$ to the label, for a fixed center
per coarse box, using representatives in $[0,1)$.

Use two applications of the product criterion.

* Color labels by fair bits. On each ordinary word forbid either
  color having fewer than $(1/2-\eta)k$ positions, $0<\eta\le1/4$.
  Use the combined event, or split both tails into separate events
  for each word. Fix a coloring meeting all these requirements.
* Flip each key with marginal probability $0<p\le1/2$. On each
  exceptional key word forbid at most $t$ disagreements with a
  constant target, where $0\le t\le\lfloor k/8\rfloor$ is an integer.
  Again allow either the combined event or both targets separately.

The choice of combined or split tests can vary by word.
Identical events may be identified. In each stage require the
lopsided condition and product criterion of §1 on the events in
that stage. The following relaxation of independence is allowed.

* On the labels there may be an arbitrary graph of maximum degree
  at most $k^{D/100}$. Any independent set of at most $3k$ labels
  must carry independent fair bits.
* On the keys there may be an arbitrary graph of maximum degree
  at most $q^{1/10}$. Any independent set of at most $2k$ keys
  must carry independent bits of bias $p$.

These graphs specify where correlations are allowed in the **input
law**. They need have no relation to the neighborhoods of events
in (1). For example one can sample a balanced string independently
in each even block of labels of permitted size, or pair labels by
opposite bits. Arbitrary joint laws within independent blocks are
allowed subject to the marginals. The proof does not assume full
independence between blocks if the stated small sets are independent.

**Theorem.** Under these assumptions the optimistic exponent from
the balance and flip parameters satisfies

$$
 (1/2-\eta)\log(1/p)
 \le L/4-(7/4)\log L+O(1). \tag{4}
$$

The [earlier construction](robust.md) attains these two terms.
For general correlated laws (4) only bounds the indicated parameter
expression. It does not estimate the survival probability under an
arbitrary law. In particular the theorem does not rule out obtaining
a gain from a different estimate of that probability.

### A counting rule for the first stage

For $s$ distinct independent labels with arbitrary multiplicities
summing to $k$, the failure probability $a$ of a word is at least
$\exp(-O(\eta^2s+\log s))$ as $s\to\infty$. This holds even
for just one specified tail. To recall the [binomial argument](robust.md#7-lower-bounds-from-actual-words),
take $m=\lfloor(1/2+\eta)s\rfloor+2$ one-bits, $u=m/s$.
Their probability is at least
$\exp(-4s(u-1/2)^2)/(s+1)$ by comparing the modal mass at bias
$u$ to the mass at bias $1/2$ and using $\log x\le x-1$.
Given this count, the expected weighted fraction of ones is $u$,
so the probability of exceeding $1/2+\eta$ is at least $1/s$.

Suppose a fixed test is in $J$ triangles of the form (2) with the
same multiplicity pattern up to permutation on all sides. Require
positive pair coefficients and independent signs on each triangle.
Suppose also that different triangles have disjoint new labels
outside the fixed side, with the union of any two triangles free
of input graph edges. In the applications we will ensure the entire
chosen label set is free of edges. Write $a$ for the combined
probability. The combined test is nonconstant since a successful
outer coloring exists and the all-one assignment fails.

For the fixed side take its combined event if available, otherwise
one specified tail. Each triangle forces a neighbor among the
events of the other two sides. Indeed avoiding all their events
avoids their combined events. Given this avoidance the probability
of the fixed combined event increases strictly by (2). If split,
either tail has half the combined probability before and after
conditioning by global sign reversal on this triangle.

Each forced neighbor has probability at least $a/2$. These neighbors
are distinct even after merging identical events. On each other
side both intersection labels are essential since the pair
coefficient is positive. They remain essential for each separate
tail by sign reversal. One of them is private to the triangle,
and comparing two sides from different triangles requires only
$2k$ independent labels. Thus (1) gives $Ja/2\le\log(2/a)$, and

$$
 \log J\ll\eta^2 s+\log s. \tag{5}
$$

## 4. Triangles with distinct labels

Let $B=1+\lfloor k^{D/100}\rfloor$ and $P=(w+1/q)^D$.
A uniform residue has any specified label with probability at most
$P$. Revealing base-$q$ digits from least significant upwards, the
next $x$ coordinate is on a translated grid of mesh $1/q$. Each
interval contains at most $qw+1$ choices.

Draw independent uniform residues $X,Y,Z$. Use the three words
on the sides $XY,XZ,YZ$, where $UV$ has terms $(1-i)U+iV$,
$0\le i<k$. Identify the common endpoints at indices zero and one.
Any two different formal points give independent uniform residues.
Their coefficient vectors sum to one each and are distinct modulo
$q$ since $q>k$ and only the endpoints have singleton support.
Thus they are linearly independent modulo $q$, and a two-column
minor is invertible modulo $q^D$.

Except with probability $O(k^2BP)$ the labels are all distinct
apart from the prescribed intersections, and form an independent
set of the input graph. Put $M=\min(q,1/w)$. Then
$P\le(2/M)^D$ and $D\log M\ge\min(\log N,5DL)\ge10L$
eventually. Also $\log B\le DL/100+O(1)$. Thus $k^2BP=o(1)$.
A successful triangle consists of three ordinary words, with all
pairs of positions having positive coefficients for the combined
test by §1. The test is nonconstant because the fixed successful
outer coloring exists and the all-one assignment fails.

Fix $X,Y$ leaving at least half the choices of $Z$ successful.
Each formal point outside $XY$ has a unit coefficient of $Z$.
For any chosen triangle, the fraction of all $Z$ giving an outside
label equal or adjacent in the input graph to one of its outside
labels is at most $4k^2 BP$. Greedy selection therefore gives
$J\ge1/(8k^2 BP)$ triangles as in (5). The bound also excludes zero steps from
all selected words since the labels on each side are distinct.
Taking logs and using (5) with $s=k$ gives

$$
 D\min(\log q,5L+\log\lambda)\ll\eta^2 k+L.
$$

Here the $D\log2$ and $DL/100$ losses are absorbed using
$\log M\ge L$. Since $D\log q\gg kL$, this forces

$$
 5L+\log\lambda\ll (\log q)/L,\qquad
 DH\ll\eta^2 k+L. \tag{6}
$$

For the second bound, $\log\lambda\gg H$ since $\lambda$ contains
the least common multiple through $H$, divisible by the central
binomial coefficient of order $H$ by the factorial valuation formula.
In particular $q$ now exceeds every fixed power of $\lambda k$.

## 5. The second stage needs a different intersection

We can assume $p<1/8$ since otherwise (4) is immediate. Constant
outer colors can make intersecting monochromaticity events positively
correlated, so just counting them as neighbors would be invalid.
We construct a mixed word and many constant words for which the
correlation has the other sign.

**A color boundary.** Use the actual residues $n=j q^{D-1}$, so
only the last coordinate moves. In the first coarse interval write
$y=\lambda j/q$ without wrapping. Work in
$[.26,.32]k^{-3}$, where $x=y/\lambda$. In this scale the $x$
cuts have spacing $k^{-5}$. The fine $y$ cuts have consecutive
spacings between $.2k^{-7}$ and $k^{-7}$ here, by the geometric
cuts with increment $k^{-4}(y+N^{-1})$ before the midpoint.
Use the combined partition by both kinds of cuts. Call a cell short
if its length is below $k^{-10}$. No two interior short cells
are consecutive, since among three distinct endpoints two would
be cuts of the same kind at distance less than $2k^{-10}$.

There are cells of both outer colors of length at least $k^{-10}$
strictly inside this range. Indeed choose a start with
$y\in[.27,.28]k^{-3}$ and integer index step
$\lceil q/(\lambda k^6)\rceil$. All $k$ terms stay in the interior
and visit distinct labels. The start can avoid all short cells
at every term. There are $O(k^4)$ cells, and the number of excluded
starting indices is $O(k^5(1+q k^{-10}/\lambda))=o(q k^{-3}/\lambda)$
by (6). Outer balance on this ordinary word gives the assertion.

Take two consecutive long cells in the list of long cells between
those visits whose colors differ. Any intervening short cell has
one of their colors. On the index lattice there is consequently
a boundary between different colors with at least
$R=\lfloor q/(2\lambda k^{10})\rfloor$ consecutive indices of
one color immediately to the left and at least $R$ of the other
immediately to the right. Trim each run to exactly the $R$ indices closest
to the boundary. These two runs together use at most three labels
in one coarse box, since they stay in the two long cells and
possibly the intervening short cell. In particular every
$k$-term progression inside them is exceptional for large $k$.
Along the two runs each key occurs at most twice in total.
The scaled last coordinate has spacing $\lambda\ge1$ and the
center is fixed, so on either side of the projected center
successive squared distances differ by at least one.

**Choosing a mixed word.** Put the boundary between indices $-1,0$
by translation of the index. Take $m=\lfloor k/2\rfloor$ terms on
the left and $k-m$ on the right, with index step $v$ and term at
position $m$ equal to $u$. Put $A=\lfloor R/(4k)\rfloor$.
Choose $A\le v<2A$ and $0\le u<A$. All terms are in the two runs.
There is a choice giving distinct keys with no input graph edges.
Write $B'=1+\lfloor q^{1/10}\rfloor$. For a given pair of positions,
the two indices determine $u,v$. For each of $O(R)$ first indices,
at most $2B'$ second indices are prohibited. The loss of
$O(k^2 R B')$ choices is $o(A^2)$ by (6).

Let $E$ be the combined event on this mixed word, or one specified
target in the split version. Its probability is at least $p^k$
by exact agreement. On $E$ at least $m-t$ positions have flipped.
Thus some key $K$ on the word satisfies
$\Pr(K\text{ flipped}\mid E)\ge(m-t)/k>p$.

**Constant words through the selected key.** From its index take
the longer direction in its own run and use all positive step
magnitudes through $A$ in that direction. Retain words whose other
keys are distinct, avoid all keys of the mixed word, and have no
input graph adjacency within the word or to any mixed key.
For any fixed positive position, as step magnitude varies, each
key occurs at most twice. This bounds exclusions against fixed
keys, but by itself does not control pairs of varying positions.

We impose one additional condition **before** choosing $u,v$.
For either direction, among all anchor indices in the two runs and
all step magnitudes through $A$ staying in the same run, at most
$O(k^2 R B')$ pairs have an internal collision or input graph edge.
Indeed two positions determine the anchor and step, just as above.
Exclude anchors with more than $A/4$ such magnitudes in either
direction. This costs $O(k^2 R B'/A)$ anchors. A specified anchor
at a specified mixed position costs at most $A$ pairs $u,v$, so
the extra loss $O(k^3 R B')$ is still $o(A^2)$. The selection of
$K$ is therefore valid even with this condition.

At most $2k^2 B'$ further step magnitudes meet a mixed key or
its input graph neighborhood at a positive position. At least
$A/2$ choices remain. Greedily avoid equal or adjacent keys
between positive positions of different constant words, losing
at most $2k^2 B'$ choices each time. This gives
$J\ge A/(4k^2 B')\ge\sqrt q$ words for large $k$.

For each constant word take its combined event $F$, or in the split
version the target agreeing with its outer color. It has probability
at least $(1-p)^k$. Its probability conditional on flipping $K$
is strictly smaller than conditional on leaving $K$ unchanged.
For the combined event the latter minus the former is

$$
 \Pr(\mathrm{Bin}(k-1,p)=t)-\Pr(\mathrm{Bin}(k-1,p)=k-1-t)>0,
$$

and in the split case only the first term occurs. The two words
share just $K$ and their joint inputs are independent apart from
that shared bit. Hence $\Pr(F\mid E)<\Pr(F)$, forcing $F$ into
$\Gamma(E)$. These events are distinct by the independent inputs
on each pair of constant words and their essential private keys.

By the product criterion,

$$
 p^k\le\Pr(E)\le[1-(1-p)^k]^J.
$$

If $p\le k^{-2}$, then the right side is at most
$(kp)^J\le p^{J/2}$, impossible. Thus $J e^{-2pk}\le k\log(1/p)
\le2kL$. Taking logs, (6) and $J\ge\sqrt q$ imply

$$
 \log q\ll pk,\qquad D\gg L/p\gg L. \tag{7}
$$

## 6. Triangles with returns

By (6) and (7), $H=o(k)$. Put $U=\max(H,\lceil k^{1/3}\rceil)$
and take a prime $U<h<2U$. Use the common interior
point of [§7 of the earlier note](robust.md#7-lower-bounds-from-actual-words).
More explicitly, choose $z$ so that all translates $z+j/h$ avoid
$x$ cuts and pullbacks of fine $y$ cuts by distance
$1/(10\lambda k^{12})$. First avoid coarse endpoints by
$2k^{-6}$ in $y$, costing length at most $4hk^{-3}$. Now only
$O(k^4 L)$ fine cuts per half matter by geometric growth away
from endpoints. Including $x$ cuts costs an additional
$O(h(k^5+k^7 L)/k^{12})=o(1)$ in excluded length.

Each point $b\in\mathbb F_h^D$ gets the label of the ideal point
$(z,\ldots,z)+b/h$ on the torus. This assignment is injective.
Distinct points also have different coarse boxes as $h\nmid\lambda$.
Every parametrized affine line $b+i c$, $c\ne0$, is realized as
a label word for $0\le i<k$. Choose residues for start and step
approximating the ideal start and $c/h$ respectively to within
$1/q$ per coordinate by successive digit choices. The error
$k/q$ stays within the chosen margin by (6). Thus each line gives
an ordinary word with $h$ labels, repeated according to index
residues modulo $h$.

Choose two residues with positive pair coefficient for this
multiplicity pattern, using §1. The test is nonconstant because
of realizability and outer balance. Any two distinct vertices of
a line can be placed at the chosen residues by affine
reparametrization. Now sample $X,Y,Z$ independently uniformly in
$\mathbb F_h^D$. Parametrize the three sides to put their endpoints
at the chosen residues. The same formal-point argument as in §4
applies to the $h$ positions per side. Distinct formal points are
independent uniform field vectors. The probability of any unintended
coincidence or input graph edge is $O(h^2 B/h^D)=o(1)$, since
$\log h\ge L/3$ and $D\gg L$. Fix $X,Y$ keeping half the choices
of $Z$. Each new formal point outside $XY$ has a nonzero coefficient
of $Z$, so greedy selection gives $J\ge h^D/(8h^2 B)$ triangles
with no unintended intersections or input edges. Applying (5) with
$s=h$ yields

$$
 DL\ll\eta^2 U+L,\qquad DL\ll\eta^2 U.
$$

When $H<\lceil k^{1/3}\rceil$ we have $D\ll k^{1/3}/L$ and
$p\gg L^2/k^{1/3}$ by (7), stronger than needed. Otherwise
$DH\ll\eta^2 k$ by (6), absorbing $L$ since $D\gg L$ and
$H\ge k^{1/3}$. Multiplication gives $D\ll\eta^2\sqrt{k/L}$
and $p\gg L^{3/2}/(\eta^2\sqrt k)$. With $z'=\eta L$ this reads

$$
 \log(1/p)\le L/2-(7/2)\log L+2\log z'+O(1).
$$

For $z'\le1$ this gives (4) directly. For $z'>1$, multiplying by
$1/2-\eta$ costs at least $z'/4$ from the first two terms for
large $L$, and $\log z'-z'/4$ is bounded above. This proves (4).

## 7. Allowing increases in the conditional probabilities

A positive shift in (2) might be very small. We next show that
accumulation of such shifts still forces (4) under a variant of
the assumptions. In this section require independence on **every**
independent set of each input graph, with the same marginals and
degree bounds as before. Independent blocks with arbitrary internal
laws still qualify. Replace the lopsided condition by

$$
 \Pr(E\mid\text{none of }\mathcal S)\le b_E
 \le x_E\prod_{F\in\Gamma(E)}(1-x_F)
$$

for every eligible subset as in §1, including the empty subset.
Allow the following budgets for fixed $0<\delta<1$ and $C>0$.

* On each ordinary word require only that the budget of the combined
  event, or the sum of the budgets of the two separate tails, be at
  most $1-\delta$.
* On exceptional words take $0\le t\le pk/4$ and allow
  $b_E\le e^{Ck}\Pr(E)$.

**Claim.** Equation (4) still holds. In particular these hypotheses
permit much larger conditional probabilities on rare events.
They cover the two tests and tolerances used by the earlier
independent construction for all sufficiently large $k$. Use
$b_E=\Pr(E)$ with its original weights and ordinary dependency graph.

### 7.1. Conditioning on triangles along a tree

For any two-sided ordinary failure on $s$ independent signs in
§§4 and 6 there is a pair with coefficient
$c\ge a\delta/k^2$, where $a$ is the combined probability.
In fact the two conditional means of the squared weighted sum,
on failure and on success, differ by at least one since the values
are integers on opposite sides of a threshold. Its covariance with
the failure indicator is at least $a(1-a)\ge a\delta$. Use
$2\sum_{i<j}m_i m_j\le k^2$ in §1.

Fix a spanning tree on the $s$ formal label positions before
sampling the base side $T$. For each of its $s-1$ pairs produce $J$ triangles
attached at this pair. Require the two additional sides of each
triangle to have coefficient $c$ at their respective junctions,
and all labels away from $T$ to be private to their triangle.
Require no input edges anywhere on the chosen labels. In §4 take
$s=k$, and in §6 take $s=h$. We justify the counts below.

On $T$ use its combined event $E$ if available, otherwise the tail
with smaller budget. For any one tree edge, if at least $J/2$
triangles have an event of an additional side in $\Gamma(E)$ then $Ja/4\le\log(2/a)$
by (1) and the essential private labels as in §3. Hence (5) holds.
Otherwise keep at least $J/2$ triangles per tree edge with all
additional side events outside the neighborhood, and condition on
avoiding all these side events.

Given the signs $U,V$ at the two attachment points, the probability
of avoiding both additional combined failures of one triangle is

$$
 (1-a)^2+c^2 UV.
$$

Indeed condition also on the third junction, use the two conditional
probabilities from §1, and average its sign. All these factors
multiply given the signs on $T$. Since $0<c\le1-a$, the tree edge
products, initially independent fair signs, remain independent
with their respective biases. On an edge with $j\ge J/2$ factors,
the conditional odds of disagreement to agreement are

$$
 \left(\frac{(1-a)^2-c^2}{(1-a)^2+c^2}\right)^j
 \le \exp(-Jc^2).
$$

Only the two additional sides need positive coefficients at the
chosen junctions. No coefficient condition is needed on the base
of a tree edge. The conditioning has positive probability by taking all the signs
on $T$ equal. Thus the conditional combined failure probability is
at least $1-(s-1)e^{-Jc^2}$. Reversal symmetry gives half of this
lower bound on either individual tail. The budget of the chosen
event therefore forces $Jc^2\le\log((s-1)/\delta)$. The lower
bounds on $c,a$ give $\log J\ll\eta^2 s+L$. This weaker form of
(5) suffices in both applications.

Here are the simultaneous counts, which also explain why one can
choose the attachment points freely.

* In §4 fix the base word through $X,Y$. For a chosen pair of its
  positions, use those two formal points as the starts of the two
  new sides and $Z$ as their common next term. Each new formal
  point off the base has a nonzero coefficient of $Z$ modulo $q$.
  At equal nonzero indices the two new forms coincide only at
  index one, because the two base points have different coefficient
  vectors. Thus the same two-column minor argument applies. The
  probability that a random base and third point fail for **any**
  tree pair is $O(k^3 BP)=o(1)$. Fix a base leaving at least half
  of all third points good for every pair. In turn select
  $J=\lfloor1/(16 k^3 BP)\rfloor$ triangles per edge, since each
  previous triangle excludes at most $4k^2 BP$ of all choices
  for the next pair. The extra polynomial loss still gives (6).
* In §6 use a fixed parametrization of the base. Make the two
  chosen points the endpoints on the base, and parametrize each
  new side so the selected coefficient $c$ applies between its
  base point and the new vertex. The formal points off the base
  are the same affine combinations as above, over $\mathbb F_h$.
  Now the failure probability is $O(h^3 B/h^D)=o(1)$ and we can
  take $J=\lfloor h^D/(16h^3 B)\rfloor$. This uses (7), obtained
  next, and yields $DL\ll\eta^2 U+L$ as before.

### 7.2. Conditioning on constant words

To prove (4) it suffices to work on any sequence with $p\to0$.
Indeed a violation by an unbounded additive amount requires this
along a subsequence. Use (6) from §7.1 and the mixed word from §5.
Take its combined event or one available target event $E$. Fix
one target included in $E$. For each mixed position initially
disagreeing with that target, select $J\ge\sqrt q$ constant
words through its key, simultaneously. This is possible by the
bad-anchor exclusion in §5 and the same greedy argument with
$J=\lfloor A/(8 k^3 B')\rfloor$. Each earlier choice excludes
at most $2k^2 B'$ step magnitudes at any subsequent anchor,
and all positive positions avoid the mixed keys and their input
neighbors. Thus the chosen words use private additional keys,
with no input edges across the entire selection.

For each constant word use its combined failure or the separate
failure for its original color. If at least $J/2$ of these events
at any one anchor are neighbors of $E$, apply the product estimate
in §5 with $J/2$ in place of $J$ to get (7). Otherwise, for each
anchor condition on avoiding at least $J/2$ nonneighbor failures
of this kind. Given the mixed keys the conditioning factors over
the additional words. There is positive probability of avoidance
given either value of any anchor, since its private positions can
supply an intermediate number of flips. The mixed bits therefore
remain independent with changed biases only at the chosen anchors.

Let $b_1,b_0$ here denote the probabilities of avoiding a single
constant failure given a flipped or unflipped anchor. From §5,

$$
 b_1-b_0\ge\tfrac12\Pr(\mathrm{Bin}(k-1,p)=t)
 \ge\tfrac12 e^{-2pk}
$$

for large $k$. The opposite binomial mass has ratio
$(p/(1-p))^{k-1-2t}=o(1)$. For the last inequality use
$\binom{k-1}{t}p^t\ge1$ for $1\le t\le pk/4$ by
$\binom{k-1}{t}\ge((k-1)/t)^t$, and the case $t=0$ directly.

If $pk\ge(\log q)/16$ we already have (7). Otherwise for
$p\ge k^{-2}$ the conditional odds of no flip to flip are at most

$$
 p^{-1}\exp(-J e^{-2pk}/4)\le k^2\exp(-q^{3/8}/4)=o(1/k).
$$

For $p<k^{-2}$ we have $t=0$, $b_0\le kp$ and $b_1\ge1/2$.
The odds are at most $p^{-1}(2kp)^{J/2}=o(1/k)$ uniformly,
by substituting $k^{-2}$ at the maximum. All chosen anchors thus
flip with conditional probability $1-o(1)$ jointly. The untouched
mixed positions stay unchanged with probability at least
$(1-p)^k$ independently. Exact agreement with the target gives

$$
 (1-o(1))(1-p)^k\le b_E\le e^{Ck}\Pr(E)
 \le e^{Ck}2^k p^{\lfloor k/2\rfloor-t}.
$$

The last inequality sums over the at most $2^k$ flip patterns.
This is impossible for $p\to0$. Consequently (7) holds, and §7.1
and the final optimization of §6 finish the claim.

## 8. Sampling without replacement

There is a genuinely dense alternative to the input graphs.
Give the realized labels a uniformly random balanced coloring,
choosing either majority color with equal probability if the
number of labels is odd. After fixing successful outer colors
and the centers, on the set of all realized keys choose
a **uniform subset of prescribed size** to flip. Write $p$ for
its size divided by the number of keys, with $0<p\le1/2$. Keep
the other assumptions of §7, including the conditional budgets,
but remove both input graph conditions.

**Claim.** Bound (4) still holds. In these laws even distinct
single-site indicators can be correlated. We use a smaller part
of each triangle family, on which a uniform likelihood comparison
also transfers probabilities after conditioning on very rare events.

For a uniform subset of size $m$ in $n$ sites, a particular pattern
on $r$ distinct sites with $u$ selected has probability

$$
 \frac{(m)_u(n-m)_{r-u}}{(n)_r},
$$

where the factorials are falling. Relative to independent bits
of bias $m/n$ this is $1+o(1)$ uniformly in the patterns if
$r^2=o(\min(m,n-m))$. Indeed each falling factorial divided by
the corresponding power is between $1-O(r^2/\min(m,n-m))$ and
one. Either rounding of half the population gives the same
comparison to fair bits by an additional factor $1+O(r/n)$.
By summing, every event has probability between $1-o(1)$ and
$1+o(1)$ times its independent probability, including when both
probabilities are zero. Division gives the same comparison for
conditional probabilities whenever the conditioning has positive
probability. This also preserves positivity of every pattern and
hence distinctness of the events distinguished by private sites.

**First selection.** Use no input edges in §4 and put
$W=(\min(q,1/w)/2)^D$. There are at least $W$ realized labels
by the single-label mass bound. We have
$\log W\ge(1-o(1))10L$. In §7.1 use only
$J=\lfloor W^{1/3}/k^2\rfloor$ triangles per tree edge. This
fits the greedy bound since $P\le1/W$. The selected family uses
$O(k^2 J)=O(W^{1/3})$ sites. Compare to independent signs on this
whole family. If many neighbors are charged, each still costs
at least $(1-o(1))a/2$ and the fixed event has the same lower
bound, with $a$ computed under independent signs. Otherwise its
conditional probability has the lower bound in §7.1 multiplied
by $1-o(1)$. The proof there applies with $\delta/2$ in place
of $\delta$ for large $k$, including the bound on $a$. Thus
$\log W\ll\eta^2 k+L$, giving (6). The chosen outer coloring
still satisfies the deterministic balance requirements.

**Number of available flips.** For the second law, the conditional
criterion ensures that avoidance has positive probability. To see
this, induct on the number of events avoided in a conditioning
set. The conditional probability of an event outside that set is
at most its $x_E$. Conditioning first on avoiding nonneighbors
gives the bound $b_E$, and dividing by the chance of avoiding
the remaining neighbors costs at most the reciprocal of the
product of their $1-x_F$ by induction and the chain rule.
Positivity at each size follows from the preceding size since
all weights are below one.

In one of the trimmed constant runs of §5, take disjoint consecutive
groups of $k$ indices. These are exceptional progressions and each
needs at least one flip in any avoiding outcome. Each key occurs
at most twice on the run. The prescribed number of flips is
therefore at least $\lfloor R/k\rfloor/2\ge\sqrt q$ for large
$k$ by (6). At least as many keys remain unflipped.

**Second selection.** Apply §7.2 with no input edges, keeping
$J=\lfloor q^{1/10}\rfloor$ words per required anchor. There are
$O(k^2 J)$ keys altogether and their count squared is $o(\sqrt q)$.
So the uniform comparison applies on these keys even if $p$ is
tiny. As in §7.2 we need only consider $p\to0$.

If $J/2$ neighbors are charged at an anchor, the mixed event
has probability at least $(1-o(1))p^k$ and each neighbor at least
$(1-o(1))(1-p)^k$. For $p\le k^{-2}$ we use instead that each
neighbor has probability at least $1-kp$ by the union bound on
flips under the true law. This gives
$(1-o(1))p^k\le(kp)^{J/2}$, impossible. Otherwise (1) gives
$J e^{-2pk}\ll kL$, proving (7).

If there are fewer neighbors at every anchor, compute the odds
under independent flips as in §7.2. We can assume
$pk<(\log q)/40$, since otherwise (7) holds directly. Now
$J e^{-2pk}\gg q^{1/20}$ suffices for the bound when
$p\ge k^{-2}$, and the small-$p$ argument is unchanged.
Both the conditional lower bound and unconditional upper bound
in the last display of §7.2 transfer with relative errors $o(1)$,
so the contradiction persists.

**Return selection.** Finally in §6 the entire affine space uses
$h^D\le k^D$ labels. By (6), $W\ge(k^5/2)^D$, so
$k^{2D}=o(W)$. The comparison thus holds on the whole space.
Use the same argument as for the first selection, now with the
original triangle count of §7.1 for $s=h$ and no input edges.
This recovers $DL\ll\eta^2 U+L$ and proves (4).

## 9. Reproduction and limits

From the repository root run

```sh
python3 -B problems/1186/code/intersections.py
```

The [diagnostics](../code/intersections.py) use Python 3.10 or later
and no external packages. They enumerate every coloring and every
candidate nonneighbor set for each fixed line in the affine planes
of orders two and three, testing monochromaticity. In these planes
monochromaticity is a nonconstant equal-weight two-sided test. The
192 and 24,576 cases respectively give directed minima two and six
for both criteria. For ordinary dependency every case agrees with
the component test.

The code enumerates loose cycles of lengths three through seven.
On three-point edges the shift from conditioning on avoiding the
other failures is $1/36$ for the triangle and $-1/108$ for the
four-cycle. Among 200 weighted tests, two have zero coefficient at
the first pair, illustrating why §6 chooses the two residues.
Exact binomial weights check 156 mixed and constant event comparisons
and the reversed sign for two constant words.

A separate finite model uses two adjacent runs, squared bands and
an input edge between the bands of $i$ and $2i$ on the same side.
All tested positive steps at zero fail the input condition. For
a different mixed word the greedy selection finds 74 to 130
constant words per anchor. This tests the selection mechanism
in isolation. The proof for the actual cyclic group is in §5.

Direct enumeration for §7 gives an example of accumulation.
On a base of three sites, attach $j$ triangles of three-point
edges per edge of a two-edge path. Given avoidance of the extra
monochromatic lines, the base is monochromatic with probability
$(1+(4/5)^j)^{-2}$. Enumeration gives $25/81$ and $625/1681$
at $j=1,2$ respectively, up from $1/4$. The code also checks
the second-stage conditioning by enumerating a mixed four-site
word with two additional constant words.

For §8, 7,274 exact counts of fixed-total patterns agree with
the likelihood formula. On a three-site path with one attached
triangle per edge, the conditional failure probability increases
from about $0.302872$ at population 32 to $0.308640$ at population
65,536, close to the independent $25/81$. These are balanced
populations with the remaining sites left unobserved.

Sections 3–6 cover the exact lopsided condition with limited
independence. Section 7 allows larger conditional probabilities,
assuming independence on all graph-independent sets. Section 8
uses uniform global totals instead. The proof leaves open input
laws outside these cases, or joint tests replacing the individual
word failures.
