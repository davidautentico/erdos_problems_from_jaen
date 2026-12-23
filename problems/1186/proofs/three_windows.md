# Exact thresholds for two triples of windows in Erdős #1186

David Rosa · Partial result · 23 December 2026

A test is a five-term arithmetic progression in $[n]$ of positive
step. A hit is a monochromatic test. We study which first and
second hit probabilities can coexist with prescribed counts in
overlapping windows. The [previous note](conditioned.md) obtained
sharp two-window thresholds and necessary inequalities for two
triples. Here we determine both triple thresholds and the exact
effect of allowing correlations. A separate [coloring obstruction](off_label.md)
shows why even arbitrary correlations on the chosen support cannot
solve the original counting problem.

## 1. Statements

Use the [previous support](conditioned.md#2-support-and-global-second-moments).
In the two intervals below it has a simple description. In a host of
length 178 through 185, count tests of relative step at most 44.
Keep tests with set of residues modulo 11 equal to
$C=\{0,2,5,8,10\}$. A step divisible by 11 cannot be primary in
any host here, since that would require $n\ge1+177\cdot11$.

Consider these configurations of three hosts each, with **at least
six hits per host**. The first uses the length-185 minimum reported
in [the earlier search](joint.md). For length 178 the six-hit rule
is a deliberately stronger hypothetical constraint. The proofs below
for the Boolean model do not require the earlier searches.

| Length | $n$ | Host step | Starts |
| ---: | ---: | ---: | --- |
| 185 | 207 | 1 | 1, 12, 23 |
| 178 | 378 | 2 | 2, 12, 24 |

Put a Boolean variable on each kept test in the union, with a
common marginal $p$. Require a **single distribution** satisfying
the three minima almost surely. All other tests of the three hosts
must miss. This is a question about count constraints. The Boolean
patterns need not come from one coloring.

**Theorem 1.** With pairwise independence, the minimum $p$ for each
configuration is the first positive root of its polynomial.

| Length | Polynomial | Root to twelve decimal places |
| ---: | --- | ---: |
| 185 | $854442939-8561543340p-1190572582p^2$ | 0.098452215618 |
| 178 | $42-427p+79p^2$ | 0.100218880800 |

**Theorem 2.** Allowing correlations gives the sharp value $p=3/32$
in both configurations. At that value, the smallest possible
$\max_{i\ne j}\Pr(H_j=1\mid H_i=1)$ among the kept indicators is
$1/8$ for length 185 and $1/4$ for length 178.

These thresholds survive the additional requirement that on any
family of up to eleven tests the first and second moments must come
from a law on actual two-colorings. That law may depend on the
family. For this statement indicators outside the chosen union
are set to zero. The full Boolean law ensures positive semidefinite
second moments, including the constant, and respects each minimum
conditioned on any hit or miss of positive probability.

In $[207]$ the conclusions hold simultaneously for **all** hosts of
lengths 178 through 185, even with six hits throughout. Every such
host has step one. Enumeration shows its kept tests are in the
union above and include one of the three 64-element blocks. We make
no analogous assertion for all hosts in $[378]$ or for arbitrary
triples under pairwise independence.

## 2. Reduction to counts

Partition the union into six regions. In order these contain tests
in all three, the first only, the first two only, the last two only,
the last only, and the middle only. No test lies in both outer hosts
without lying in the middle one. The sizes are obtained by listing
each test and checking its five residues.

| Length | $K$ | $A$ | $B$ | $C'$ | $D$ | $E$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 185 | 49 | 8 | 7 | 7 | 8 | 1 |
| 178 | 56 | 4 | 4 | 4 | 4 | 0 |

Use $s$ for these sizes and $x=(k,a,b,c,d,e)$ for hit counts,
omitting the last coordinate at length 178 and treating it as zero.
The necessary and sufficient count restrictions are
$$
0\le x_i\le s_i,\qquad k+\min(a+b,b+c+e,c+d)\ge6
$$
with integer entries. For pairwise independence we require
$$
\mathbb E x_i=s_i p,\qquad
\mathbb E[x_i(x_j-\mathbf1_{i=j})]
=s_i(s_j-\mathbf1_{i=j})p^2.
$$
Necessity follows by summing indicators. For sufficiency, given the
counts, choose independently uniform subsets of the indicated sizes
in the regions. The displayed equations then give the moments for
every test and pair. We may also symmetrize by the reflection $R$
exchanging $a,d$ and $b,c$. This is a symmetry of the count problem.

## 3. Exact proof for independent pairs

Here are reproducible finite certificates. Define a vector $F(x)$
with first entry 1. Next use $x_i+x_{R i}$ for the first index
of each reflection orbit. Finally use
$$
x_i(x_j-\mathbf1_{i=j})+x_{R i}(x_{R j}-\mathbf1_{i=j})
$$
for the lexicographically first unordered pair of each orbit,
including repeated indices. Use increasing index order, starting
at zero, and omit the identically zero $e(e-1)$ orbit. A fixed
orbit is still counted twice in these sums. Denote the degree of
entry $j$ by $d_j$. After reflection symmetrization the equations
of §2 are equivalent to $\mathbb E F_j(x)=F_j(s)p^{d_j}$.

**Necessity.** In that order use the following integer vectors,
one for each length.

```text
185
3417771756 -320251590 -3887415 -176740638 -162474984
5945341 -368424 193392 -1473696 0 3134313 -271566283
1297611 -52259360 27877405 -50761070 67053168

178
672 -61 0 0 1 0 0 0 0 -102 0 0 -51
```

Writing $w$ for the respective vector, we have $w\cdot F(x)\le0$
on every count tuple. The verifier loops over $a,b,c,d,e$ in
their ranges, then over $k$ from the least admissible nonnegative
value through $s_0$. Among 501,327 tuples for length 185 there
are 50 equalities. Among 33,512 for length 178 there are 141.
Substituting the moments and dividing by 4 and 16 respectively
gives the two polynomials in Theorem 1, each required to be
nonpositive. Both start positive and decrease up to the indicated
root. For example the shorter vector gives the inequality
$(56-k)(6-k)\le51(ac+bd+bc)$ after division by two.
There is also a short direct check for this inequality. For $k<6$
put $h=6-k$. When $b=0$, $ac\ge h^2$. When $b=1$,
$ac+b(c+d)\ge(h-1)^2+h$. When $b\ge2$, $b(c+d)\ge2h$.
Each bound is at least $2h-1$, and
$51(2h-1)-(50+h)h=(h-1)(51-h)\ge0$. For $k\ge6$ the left
side of the original inequality is nonpositive.

**Sufficiency.** The six-entry lines of
[`three-windows.txt`](../code/three-windows.txt) give 16 admissible
tuples for length 185. The five-entry lines give 12 for length 178.
For the root $p$ of $a_0+a_1p+a_2p^2$, put
$$
b_0=(1,0),\quad b_1=(0,1),\quad b_2=(-a_0/a_2,-a_1/a_2).
$$
For each listed tuple $x$ solve for the two coefficients $u_x,v_x$
from the rational linear systems
$$
\sum_x F_j(x)(u_x,v_x)=F_j(s)b_{d_j}.
$$
The verifier uses elimination, substitutes back into every row and
checks $u_x+v_x p>0$ at both ends of a rational bracket for $p$.
The brackets have width $10^{-12}$ and left endpoints
$0.098452215617$ and $0.100218880799$. Opposite polynomial signs
are checked. The masses sum to one by the constant row. Choose
a tuple using these masses, reflect with probability one half,
and sample the subsets as in §2. This attains each root.

## 4. Sharp correlation costs

Each block has 64 tests, so $64p\ge6$. At equality all three sums
are exactly six almost surely. In particular $a=c+e$. On a hit of
any fixed test in region $C'$, we need at least one hit in region
$A$. Hence some test there has conditional probability at least
$1/s_A$. This argument uses only one pair of adjacent counts.

The following distributions on counts attain both the marginal
and conditional bounds. The weights are in units of $1/32$.
Use uniform subsets as before.

| Length | Counts | Weight |
| ---: | --- | ---: |
| 185 | $(6,0,0,0,0,0)$ | 3 |
| 185 | $(5,1,0,0,1,1)$ | 3 |
| 185 | $(5,1,0,1,0,0)$ | 5 |
| 185 | $(5,0,1,0,1,0)$ | 5 |
| 185 | $(4,1,1,1,1,0)$ | 16 |
| 178 | $(6,0,0,0,0)$ | 8 |
| 178 | $(5,1,0,1,0)$ | 12 |
| 178 | $(5,0,1,0,1)$ | 12 |

All rows give six in each block. Direct summation gives
$\mathbb E x_i/s_i=3/32$ and for distinct tests in regions $i,j$
the joint probability
$$
y_{ij}=\frac{\mathbb E[x_i(x_j-\mathbf1_{i=j})]}
{s_i(s_j-\mathbf1_{i=j})}.
$$
Ignore a zero denominator. The largest $y_{ij}/p$ is exactly the
lower bound in each case.

## 5. Realizing the same pairs by small coloring laws

Every selected test has step prime to 11 and the same label. By
[the isolation lemma](pair.md#4-realizing-two-or-three-prescribed-hits)
and the [empty and singleton lemma](joint.md#4-colorings-on-arbitrary-families-of-eleven-tests),
any subset of at most three of these tests can be exactly the hits
among any family of at most eleven containing them. This statement
allows additional tests outside the chosen support as required misses.
It suffices to realize the first and second moments locally by
patterns of at most three hits.

For independent pairs on $m\le11$ selected tests take total mass
$\binom m2 p^2/3$ on uniform triples and $mp-\binom m2p^2$ on
uniform singletons, with the balance empty, when $m\ge3$. The
masses are nonnegative for both roots, as follows by substitution
using $0.098<p<0.101$. This gives the prescribed moments. For
$m<3$ use the independent law directly.

For the correlated tables this uniform construction need not work.
By restriction it suffices to consider eleven selected tests at
a time. If the family contains required misses, first extend its
selected part to eleven selected tests, then restrict the resulting
law and invoke isolation on the original family. Let $u_i$ be the
number selected from region $i$. Enumerate $0\le u_i\le s_i$
with sum eleven, retaining the lexicographically smaller of
$(u_A,u_B)$ and $(u_D,u_{C'})$ under reflection, including ties.

The file [`local-triples.txt`](../code/local-triples.txt) specifies
exact triple masses for each profile needing them. A line begins
with the comma-separated profile and then alternates a vector of
counts summing to three and a rational mass. Missing profiles
assign no triples. To verify a profile, start the pair totals at
$$
y_{ij}\,u_i(u_j-\mathbf1_{i=j})/(1+\mathbf1_{i=j})\quad(i\le j)
$$
and the single totals at $p u_i$. For a triple of counts $x$ with mass $w$,
subtract $w x_i(x_j-\mathbf1_{i=j})/(1+\mathbf1_{i=j})$
from each pair total and $w x_i$ from each single total. Put the remaining pair totals
on exact pairs, subtract their incidences from the single totals
and use the remainders for exact singletons. Give the empty
pattern the balance up to one. Uniformly sample inside regions.
This yields the target moments by symmetry. All masses are checked
nonnegative, over 1134 profiles for length 185 and 287 for 178.
Respectively 564 and 164 profiles use triple masses.

These are laws with common **pair** probabilities. The triple
masses of different small laws need not agree. The construction
does not give a single coloring law for the full union.

## 6. Arbitrary triples and the limits of extension

For any three 64-element sets the unrestricted Boolean correlated
threshold is also $3/32$ when the law may depend on the triple.
Here is a direct proof. A test has one of seven nonempty membership
patterns. Partition the union into groups covering each set exactly
twice. To see this, first remove one-fold covers as follows.

* Remove elements belonging to all three one at a time.
* If a singleton membership type occurs, remove it with a
  complementary doubleton if possible. Otherwise the other two
  singleton types both occur. Indeed without their doubleton, either
  of the other sets lacking a singleton would be contained in the
  first, contradicting equal sizes and the first singleton. Remove
  one of each singleton type.

The three sizes stay equal. With only doubletons left, their three
multiplicities must be equal. Group them into triples, one of each
type, giving two-fold covers. The number of one-fold covers removed
is even, so pair them. Select three of the resulting 32 groups
uniformly. Every set receives six and each element has probability
$3/32$. For larger sets, choose a 64-subset in each and add
independent bits of the same marginal elsewhere. This proves feasibility
at $3/32$. If all sizes exceed 64 the minimum may be smaller. This general
argument alone makes no small-family coloring assertion.

Four abstract sets can require more. Take one common element and
four disjoint groups of 21. Each set contains the common element and
all but one group. If the common bit is $I$, summing the four minima
requires at least $\lceil(24-4I)/3\rceil=8-I$ hits in the groups.
Hence $84p\ge8-p$. Equality $p=8/85$ is attained by choosing $I$
with that probability, taking two uniformly in each group and,
when $I=1$, reducing one uniformly chosen group to one. This is an
abstract obstruction, with no claim that these are four arithmetic
hosts.

### Longer intervals at one fixed step

Pairwise independence has a further cost. In $[229]$ take five
length-185 windows starting at $1+11h$ for $0\le h\le4$. On
their union of kept tests, six hits in each window and pairwise
independence require
$$
p>0.098454622947.
$$
This is a necessary bound. We do not claim sharpness.

Let $D=-w\cdot F(x)$ be the nonnegative integer slack from §3 at
length 185. Each of the three consecutive triples has the same
geometry, by translation. Denote the slacks by $D_1,D_2,D_3$.
For the central triple write $k$ for its common count. We claim
$$
D_1+D_2+D_3\ge247000(k-2)(k-6).
$$
For $k<49$ even $D_2$ suffices by the integer loop of §3. For
$k=49$ each adjacent common count is at least 42, since adjacent
triple intersections share 42 tests. If either count is below
49, its slack is at least 499408644 by the same enumeration,
enough since $247000\cdot47\cdot43=499187000$. Otherwise all
three common regions are full. Each of the central triple's two
seven-element regions lies in an adjacent triple intersection.
To see this, the
preceding common region contains 49 tests, 42 of them in the
central common region. Its remaining seven must be in the first
two central blocks only, which is exactly the entire region $B$.
The same reasoning applies to $C'$ on the right. Thus $b=c=7$,
and enumeration gives $D_2\ge4505212684$.

Writing $P$ for the 185 polynomial in Theorem 1, each expected
slack is $-4P(p)$. The right side in expectation uses
$\mathbb E k=49p$ and $\mathbb E[k(k-1)]=2352p^2$. Therefore
$$
12P(p)+247000(2352p^2-343p+12)\le0.
$$
This polynomial decreases on $[0,1]$ and is positive at the stated
decimal, giving the strict bound.

**With correlations**, fix any host step and use all its windows
of lengths 178 through 185 in any interval. With only the Boolean
minimum constraints there is a joint law at $p=3/32$ on the kept
tests. For each host of length 178 take its primary kept tests.
There are at least 64 by [the residue count](conditioned.md#2-support-and-global-second-moments).
Each longer window contains one of these shorter hosts. Group the
short hosts by their start modulo the host step and list each group
in increasing start order, concatenating the lists. Each test
appears in consecutive rows, since its points fix a single group
and impose an interval of possible starts. Tests omitted from
every row can be filled independently.

For rows $1,\ldots,m$ make vertices $0,\ldots,m$. For a test in
rows $i$ through $j$, send flow $p$ on its own arc from $i-1$
to $j$ with capacity one. For each row $r$ send its total back
on the arc from $r$ to $r-1$, with lower bound six and upper
bound the row size. The flows balance across every initial cut,
hence at each vertex. Until integral, the undirected multigraph
of fractional arcs has a cycle, since no vertex can have just one
fractional incident arc. Push flow around this cycle, using signs
according to the arc directions. In either direction stop at the
first integer reached by a varying flow. Both moves are feasible
by integrality of all bounds. Randomize between them to preserve
every mean, using probabilities inversely proportional to the
distances moved. The number of fractional arcs decreases each
time. The final test bits have the required means and the return
arcs still enforce all minima. This proves sharpness for the five
windows by the size of any one block. The argument does not ensure
small-family color laws or simultaneous compatibility across
different host steps.

**Actual obstruction.** The [companion proof](off_label.md) forces
at least $(2/2696595)n^2-O(n)$ hits outside any one prescribed label
in every genuine coloring. Already on $[178]$ one cannot
confine all hits to the chosen support. A model permitting nonzero
moments on additional labels is necessary to address the full
coloring problem. The order of $\delta_k$ for growing lengths and
the true value of $\delta_5$ remain open.

## 7. Reproduction

From the repository root with Python 3.10 or later run

```sh
python3 -B problems/1186/code/three_windows.py
python3 -B problems/1186/code/correlated.py
```

The two checks use exact arithmetic and the supplied text files.
For the isolation inputs see §8 of [conditioned.md](conditioned.md).
The separate C++ check is in [off_label.md](off_label.md).
