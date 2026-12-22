# Consistent pairs and triples of monochromatic progressions in Erdős #1186

David Rosa · Partial result · 22 December 2026

A test is a five-term arithmetic progression in $[n]$ of positive
step. Write $H_i$ for the indicator that test $i$ is monochromatic in
a two-coloring, $A(n;5)$ for the minimum of $\sum_i H_i$, and
$\delta_5=\liminf A(n;5)/n^2$.

## 1. A limit on local counting arguments

The [earlier result](joint.md) gives $A(185;5)=6$ even when counting
only steps through 44, and $\delta_5>3.733\cdot10^{-5}$. Its separate
obstruction for linear inequalities used distributions agreeing on
single hit probabilities. In the small families every pair had
probability zero. In a 185-term window the sum of those probabilities
must be at least $\binom62=15$. This rules out that choice of local
laws as soon as we ask for consistent pairs.

**Theorem.** For every $n$ there are local distributions with the
following properties.

* On any family of at most eleven tests they come from actual
  two-colorings of $[n]$.
* On every arithmetic progression of length 178 through 185, called
  a host, consider all tests inside it of step at most 44 times the
  host step. The distribution here is on Boolean hit patterns with
  **at least six hits**. We allow all such patterns.
* For every set of up to three tests the probability that all hit is
  identical in all rules containing them. Each test has probability
  $x=3/1750$ of a hit.

Coloring distributions may depend on the family. Agreement concerns
the hit indicators only, with no requirement on the colors of
shared points.

Thus we can impose even the fictitious six-hit minimum on the shorter
windows for this feasibility statement. The actual counting rules
allow additional patterns there, including the realizable patterns
of weight below six. An inequality justified only by a fictitious
minimum need not hold for colorings. The theorem applies in particular to the
[earlier model](joint.md#3-a-model-using-joint-colorings) with agreement
extended through degree three.

For example, take any local lower inequalities on multilinear
polynomials in the hits of degree at most three, valid on the
specified patterns. Use nonnegative multipliers with aggregate
coefficients at most one on singles and at most zero on pairs and
triples, moving constants to the right. Evaluating at the common
moments bounds the resulting lower certificate by

$$
x\sum_{t\ge1}(n-4t)_+ = \frac{3}{14000}n^2+O(n).
$$

Section 6 reduces this ceiling to below $1.17003\cdot10^{-4}$ by
removing unused tests. This is higher than the earlier $5.707\cdot10^{-5}$ for the
weaker linear method. Whether consistent pairs can beat that earlier
number is unresolved. Neither ceiling bounds $\delta_5$ from above.

## 2. A table of simultaneous probabilities

For step $t$ let $r$ be the exponent of 11 in $t$. The test lies in
one residue class $f$ modulo $11^r$, called its fiber. Use the least
nonnegative representative. Its label is the unordered set of the
five residues $(i-f)/11^r\pmod {11}$ of its points $i$. There are
55 possible labels. Indeed the progressions with start in
$\mathbb F_{11}$ and step 1 through 5 give distinct sets and cover
both orientations by reversal. A fact used below is that the only
ones meeting $\{0,1,2,3,4\}$ at least four times have step 1 and
start $-1,0,1$. Both checks take 55 trials.

Put $q=9/100$, $b=3/100$. For a nonempty set $S$ of up to three
distinct tests assign moment zero unless

1. all exponents $r$ agree, and
2. within each occupied fiber all labels agree.

Otherwise, with $s=|S|$ and $l$ occupied fibers assign

$$
M(S)=x q^{s-l} b^{l-1}.
$$

Put $M(\varnothing)=1$. This prescription uses only the tests.
In particular, extending a nonempty set by one test increases its
size with the moment multiplied by at most $q$.

## 3. Large hosts

We use a distribution on a uniform subset of random size $K$ out
of $N$ objects. For $1\le j\le3$ the probability of including a
given $j$-set should be $p u^{j-1}$. The following table specifies
laws with $K\ge6$.

| $N$ | $p$ | $u$ | support of $K$ |
| ---: | ---: | ---: | --- |
| 64 | .10 | .09 | 6, 9, 10, 64 |
| 68 | .10 | .09 | 6, 8, 9, 68 |
| 72 | .10 | .09 | 6, 7, 8, 72 |
| 11 | .71 | .71 | 6, 8, 9, 11 |

All decimals are exact. Here are explicit instructions for the
weights. Define a linear functional $L$ on cubics by $L(1)=1$,
$L((z)_j)=(N)_j p u^{j-1}$ for falling factorials of orders 1 to 3.
For each support point $k$ use weight
$L(\prod_{i\ne k}(z-i)/(k-i))$ over the other three support points.
The verifier checks nonnegativity and all four moment equations
directly. The prescription works since the probability given $K$
is $(K)_j/(N)_j$.

Take a host of step $d$ with exponent $r$. Tests of relative
step $j$ with $11\nmid j$ are primary. All have exponent $r$ and
one common fiber. The remaining tests have relative steps
$11,22,33,44$, so have exponent $r+1$. Call them secondary. Mix
the following two experiments, hitting tests of only one kind at a
time. Their probabilities sum to $55x/.10+x/b=1$.

**Primary experiment, probability $55x/.10$.** Choose one label
uniformly among 55. Each label occurs 64, 68 or 72 times. To verify
this, count the sets
$\{a,a+j,\ldots,a+4j\}\bmod 11$ for $0\le a<m-4j$ and
$1\le j\le44$ prime to 11, for each host length $m$. Translation
and multiplication by the unit $d/11^r$ just permute the labels.
Apply the corresponding first, second or third row of the table
to the tests of this label. Including the experiment and label
probabilities gives $x q^{s-1}$ on that label as required.

**Secondary experiment, probability $x/b$.** Split the host indices
by residue modulo 11. These eleven subchains are in distinct fibers
modulo $11^{r+1}$. In each use relative steps 1 through 4 within
the subchain. Its length is 16 or 17. The numbers $T$ of tests are
24 and 28 respectively. The numbers $D$ of equal-label pairs are
one and two respectively, with no label appearing three times.
Indeed only step 1 can have starts 11 apart, and none of these
four steps is the negative of another modulo 11.

Within each subchain prescribe probability $bq$ to each equal-label
pair as the entire local hit set, and singleton probabilities
$b$ minus the incident pair masses. This gives each test marginal
$b$. The probability of a nonempty set is $w=b(T-qD)$, between
$.71$ and one. Couple the subchains as follows.

* Activate a subset of the eleven using the last row of the table.
  This activates at least six and gives three-wise independence
  because $p=u$.
* Independently promote each inactive subchain with probability
  $(w-.71)/.29$ for its own $w$. The indicators retain three-wise
  independence, now with marginals $w$.
* In each activated subchain independently use its prescribed law
  conditioned on being nonempty. Leave the others empty.

At least six tests hit. Up to three subchains have independent
outputs conditional on using this experiment. For a compatible set
of $s\le3$ tests in $l$ subchains the probability, including the
choice of experiment, is $(x/b)b^l q^{s-l}$. All incompatible sets
have zero probability. This proves the claimed agreement even when
the same tests switch from primary to secondary between hosts.

## 4. Realizing two or three prescribed hits

Fix a family of at most eleven tests and a set of $s=2$ or $3$
members with positive moment. We show they can be exactly the hits
in the family. Paint all their points red. Call this union $R$.

Any test with at least four points in $R$ has two of them in one
fiber, so lies in it entirely. Indeed index differences from 1
through 4 are units modulo $11^r$. Its projection in that fiber
cannot be constant since each projected residue holds at most $s$
points of $R$. Normalize the common target label to $0,1,2,3,4$
by an affine change over the field. Orient the targets in this
fiber in the order of those residues. By §2 the new test can be
oriented with projected ranks starting at $-1,0$ or $1$ and
increasing by one. Two of the four red points belong to the same
target. Their ranks agree with their ranks in that target, so the
two affine maps from ranks to actual integer positions agree
identically. Thus any such nontarget is a shift by one place of
a target, with just four red points. Force its extra point blue.

Each fiber now has forced blues only over the two outside residues
$-1,5$ in its normalized coordinates, with at most $s$ over either.
Any test contains at most $s$ forced blues. If it has two from one
fiber it stays there, and its projections are either constant or
all distinct. Otherwise there is at most one per occupied fiber.

Choose independent fair colors elsewhere. Let $r'$ count the
nontargets that forced a blue. Ignore tests already bicolored.
There are $z$ remaining tests meeting red, each with at least two
free points. Among those disjoint from red let $h,a,b',c$ count
tests with three, two, one and zero blues respectively. Then

$$
r'+z+h+a+b'+c\le11-s.
$$

A positive count with $i$ blues requires $i\le\min(r',s)$.
The probabilities of avoiding further all-red and all-blue tests
sum to at least

$$
\left((3/4)^z+(3/4)^h(7/8)^a(15/16)^{b'}\right)(31/32)^c .
$$

Indeed avoidance events for one color are monotone in the same
direction under the product measure, so their intersection has
probability at least the product, as proved in
[the singleton argument](joint.md#4-colorings-on-arbitrary-families-of-eleven-tests).
A sum greater than one suffices. Direct enumeration gives only
three exceptions in order $(r',z,h,a,b',c)$.

* $(2,4,0,3,0,0)$. We must select a blue point from each of four
  sets of size at least two without covering any of three forbidden
  triples. If the four sets are disjoint, choose independently and
  uniformly one of two candidates in each. Each triple is covered
  with probability at most $1/8$. If two sets meet, select a common
  point. If the two remaining sets meet, one more point suffices.
  Otherwise choose from two candidates in each of these disjoint
  sets. Each triple is covered with probability at most $1/4$.
  Color unselected free points red.
* $(3,2,3,0,0,0)$ and $(3,3,2,0,0,0)$. After exchanging the roles
  of the free colors if needed, select a point from each of two
  sets of size at least two while avoiding covering any of three
  sets of size at least two. A common point suffices if available.
  Otherwise there are at least four distinct choices of an unordered
  pair, and at most three are forbidden.

Thus the desired coloring always exists.

## 5. Small laws and a missing global constraint

In each small family assign mass $M(S)$ to every triple as the exact
hit pattern. For each pair assign its moment minus the masses of
its incident triples. This is nonnegative since $9q<1$. Give each
singleton the balance up to $x$ after all patterns containing it
have been counted. Even the sum of its incident pair moments is
at most $10qx<x$. Put the remaining mass on the empty set, possible
since $11x<1$. Positive patterns are realizable by §4 and the
[earlier empty and singleton lemma](joint.md#4-colorings-on-arbitrary-families-of-eleven-tests).
This proves the theorem.

The table even gives consistent restrictions between small families,
since moments through three uniquely determine any law supported on
sets of size at most three. The large laws themselves disagree at
order four. Consider step-one tests starting at 1, 12, 23 and 34.
Their common primary label occurs 68 times in $[178]$ and 72 times in $[185]$.
Evaluating $(x/.10)\mathbb E[(K)_4]/(N)_4$ in the two rows gives
$6031/2177500000$ and $81117/28577500000$, respectively. This only
excludes keeping these particular laws unchanged.

**A failed global test.** Take 34 distinct labels in each of two
different fibers at exponent one. Such tests exist for all sufficiently
large $n$ by lifting representatives with steps $11,22,33,44,55$.
Let $U,V$ be the sums of their indicators in the two fibers. Within
a fiber every pair moment vanishes and between fibers each is $bx$.
The formal second moment of $U-V$ is

$$
2\cdot34x(1-34b)<0.
$$

This excludes a global distribution even on hit patterns. Requiring
the full matrix of second moments to be positive semidefinite
therefore removes this witness.

**Why changing the probabilities alone cannot work.** For $n\ge22265$
take two 185-term hosts starting at 1 with steps 1 and 121. Write
$U,V$ now for their respective hit sums through relative step 44.
They share points 1 and 122. The test exponents in the first host
belong to $\{0,1\}$, those in the second to $\{2,3\}$. Every genuine
coloring has $UV\ge36$ by the 185-term minimum. Thus any moment table
that forbids all pairs of different exponents fails even this one
inequality, regardless of its nonzero entries. To derive this bound one can
sum the valid inequalities $U H_i\ge6H_i$ over tests in the second
host and use $V\ge6$.

There is a quantitative obstruction even using only positive
semidefiniteness with the constant included. Retain the host laws'
six-hit requirement and the second zero rule of §2 within each
exponent, allowing pairs of different exponents. Take $m$ hosts of length 185 with first point
1 and steps $11^{2i}$ for $0\le i<m$, assuming they fit. Let $Z_i$
be the corresponding hit sums. In each host law at most one label
can hit per fiber and exponent, since every excluded pair has
probability zero. Hence $6\le Z_i\le72+2\cdot11=94$ almost surely.
Writing $L$ for formal expectation and $S=\sum_i Z_i$, we obtain

$$
2\sum_{i<j} L(Z_iZ_j)\ \ge\ L(S)^2-100 L(S)+564m
\ \ge\ 36m(m-1)\qquad(m\ge9).
$$

Indeed $L(S^2)\ge L(S)^2$ and $(Z_i-6)(Z_i-94)\le0$ within
each host law. The quadratic is increasing for $L(S)\ge6m\ge54$.
The left side uses only pairs across different exponents. Thus a
positive semidefinite extension in this class must give average
cross-host product at least 36. The strength of these additional conditions
for counting hits and the order of $\delta_k$ as $k$ grows remain open.

## 6. Removing unused tests

We can give probability zero to every test absent from all host rules. Restrict each small hit
pattern to the remaining hits. These smaller sets are still
realizable by the same isolation lemmas, including when a removed
test is one of the required misses. Every moment involving a removed
test becomes zero and the others keep their values. No large law
changes.

For step $t$ let $J=J(t)$ be its largest divisor at most 44 and
$d=t/J$. A test with this step survives precisely when its residue
chain of step $d$ in $[n]$ has length at least 178. Indeed its span
in that chain is only $4J+1\le177$ points, so it fits in a 178-term
window in any such chain. If its chain is shorter, $n<178d$.
Every alternative relative step $j<J$ dividing $t$ then gives
$n/(t/j)<178j/J<177$, too short to fit a host.

When $n\ge178d$ all $n-4t$ starts survive. For
$177d\le n<178d$ exactly $n-177d$ chains have length 178, each
contributing $178-4J$ starts. Below this range there are none.
Thus, dividing by $n$ and integrating in $s=t/n$, the area at
fixed $J$ is

$$
B(J)=\int_0^{J/178}(1-4s)\,ds+
(178-4J)\int_{J/178}^{J/177}(1-177s/J)\,ds
=\frac{J}{178}-\frac{2J^2}{178^2}+
\frac{J(178-4J)}{2\cdot177\cdot178^2}.
$$

Put $D=\operatorname{lcm}(1,\ldots,44)$. The value of $J(t)$
depends only on $g=\gcd(t,D)$, whose periodic density is
$\varphi(D/g)/D$. Riemann sums on each residue class now bound the
limit superior of the certificates divided by $n^2$ by

$$
\frac{x}{D}\sum_{g\mid D}\varphi(D/g)B(J(g))
=\frac{36955462090627177}{315850941391261276000}
<1.17003\cdot10^{-4}.
$$

## 7. Reproduction

Run `python3 -B problems/1186/code/pair.py` from the repository root
with Python 3.10 or later. It checks the projection facts, host
counts, exceptional cases, subset laws and divisor sum using integer and rational
arithmetic. The local theorem uses §4 of [joint.md](joint.md). The last two
obstructions use its 185-term minimum from §1 for actual colorings.
