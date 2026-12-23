# Two residue labels and eleven simultaneous tests in Erdős #1186

David Rosa · Partial result · 23 December 2026

A test is a five-term progression in $[n]$ with positive step $t$.
A hit means all five points have one color. Its label is the set
of the five digits $\lfloor i/11^r\rfloor\bmod11$, where $11^r$
is the largest power of 11 dividing $t$. The test lies in a single
fiber modulo $11^r$. Use the following pair of labels, or **any
common invertible affine image** modulo 11.
$$
A=\{0,1,2,3,4\},\qquad B=\{0,2,4,6,8\}.
$$
These are precisely the pairs with normalized types $(2,2)$ and
$(5,1)$ in [the classification](labels.md). One example consists
of the old label $\{0,2,5,8,10\}$ and the label with step 4 and
center 8.

## 1. What the model permits

Use the [conditioned model](conditioned.md#1-results-and-scope).
Hosts are progressions of lengths 178 through 185. Count only tests
of relative step at most 44. A test is primary in a host if its
relative step is also prime to 11. Keep every test with one of
our two labels that is primary in at least one host. Set the other
bits to zero. On kept bits require a common marginal $p$ and
pairwise independence. We require the following laws to agree
on all their first and second moments.

* A global law on Boolean hit vectors.
* For **each host separately**, a law on all bits enforcing its
  minimum almost surely. This includes conditioning on any external
  hit or miss of positive probability.
* On every family of at most eleven tests a law induced by actual
  two-colorings of the interval.

**Theorem.** The sharp uniform marginal for this support and these
requirements, over all $n$, is given below. The third column is the
limiting expected number of hits divided by $n^2$.

| Minimum used in each host law | Least $p$ | Cost |
| --- | ---: | ---: |
| Six at 185 and five at 178 through 184 | $6/131$ | $539351980245174/4983047036318112905$ |
| Six throughout | $6/127$ | $539351980245174/4830892928338933885$ |

These costs are below $0.000108238$ and $0.000111647$ respectively.
They limit proofs using these local requirements, including the
global moment matrix and the expected products of minimum slacks.
These rules impose higher minima than actual colorings guarantee
at some shorter lengths. This result gives no upper bound for $\delta_5$.
The laws may differ in higher moments. We do not require one law
to enforce the minima of several windows simultaneously.

**Block calculation.** Primary labels in a host are transformed
from its index labels by a common affine permutation. Indeed, divide
out the power of 11 in the host step and use the fixed remainder of
the host start. Listing the relative tests for the 110 affine maps
gives a minimum combined size of 128 at 178 and 132 at 185. The
shorter lower bound persists at intermediate lengths by inclusion.

For $N$ pairwise independent bits of mean $p$, their sum $K$ obeys
$$
0\le \mathbb E[(K-h)(N-K)]=N(1-p)((N-1)p-h)
$$
if $K\ge h$ almost surely. At $q=h/(N-1)$ take all bits with
probability $(Nq-h)/(N-h)$ and otherwise a uniform $h$-subset.
Substitution gives single and pair probabilities $q,q^2$. To
increase the marginal to $p$, independently switch each zero with
probability $(p-q)/(1-q)$. Use just $N$ primary bits and fill all
other kept bits independently. For the first row use $(N,h)=(132,6)$
at 185 and $(128,5)$ elsewhere. For the second use $(128,6)$.
A product distribution gives the global law. In particular for
two host sums the covariance equals the number of shared kept tests
times $p(1-p)$, so expected products of slacks are nonnegative.

The bounds on $N$ give necessity too. Realize any minimizing affine
map by taking the host step $d$ in the desired unit class modulo 11
and congruent to 1 modulo every prime through 44 other than 11.
Choose $d$ arbitrarily large by the Chinese remainder theorem.
Choose the start in $[1,d]$ with the desired residue and take $n=md$
at the minimizing length $m$. No secondary step $jd$, $j=11,22,33,44$,
can be primary somewhere else. Indeed a primary multiplier there
divides $jd$, is prime to 11, and is at most 44, so it divides
$j/11$. The host step would be at least $11d$, too large. Thus
there are exactly $N$ eligible bits in the minimizing host.

The [cost calculation](conditioned.md#4-cost-of-the-support) gives
equal asymptotic size for every label by the same Chinese remainder
argument. The sets of eligible tests are disjoint because each test has a
unique label. Multiply the earlier cost
by $2p/(2/21)$. This gives the table. It remains to justify the
small coloring laws.

## 2. Isolating two hits

In a family of at most eleven tests, of which $m$ are kept, give
each exact pair of kept tests
mass $p^2$, each singleton $p-(m-1)p^2$, and the empty set
$1-mp+\binom m2 p^2$. These are nonnegative at both stated
probabilities and have the desired moments. All other tests of the
family must miss. The [empty and singleton lemma](joint.md#4-colorings-on-arbitrary-families-of-eleven-tests)
handles at most one hit. For two hits at different exponents use
[the earlier lemma](conditioned.md#3-isolating-two-hits-at-different-exponents).
At the same exponent with different fibers or equal labels,
[the same-fiber argument](pair.md#4-realizing-two-or-three-prescribed-hits)
applies. It only requires agreement of labels within each occupied
fiber. We prove the missing case.

**Lemma.** Two tests of equal exponent in one fiber with labels a common affine
image of $A,B$ can be exactly the hits in any family of at most
eleven tests containing them.

Color their union $R$ red. Subtract the first point of the $A$
test and divide by its signed step, choosing orientation so the
shared endpoint residue of the two ordered lists is first. The
actual red coordinates become
$$
R=\{0,1,2,3,4\}\cup\{u+iv:0\le i\le4\},\qquad
u\equiv0,\quad v\equiv2\pmod {11},\quad v\ne0.
$$
Here $u,v$ are rational with denominators prime to 11. These
congruences follow by canceling the common power of 11. Each
label can be traced in just two opposite orientations, by the
[residue calculation](off_label.md#2-passing-to-the-interval).
All tests through two red points have rational coordinates in
this normalization. Tests through two points of these latter
progressions do too.

No third test is wholly red. Its projection cannot be constant
since each residue has at most two red points. Among the 55 labels,
only $A,B$ are contained in $A\cup B$, by listing the ten possible
nonzero steps and eleven starts. If it traces $A$, at most three
of its points come from the second target, so two belong to the
first. Orienting both tests by their residue order gives the same
two ranks and values, determining the progression. The case of
$B$ is identical.

Each other test with four red points forces its remaining point
blue. Let $D$ consist of all points so forced in the family and
$r=\min(|D|,4)$. Each force costs at least one test. The next
section proves two geometric facts.

1. No test disjoint from $R$ contains four forced blues.
2. If $|D|=3$, one can choose at least one point from each free
   pair of a test containing all three blues and disjoint from $R$
   without covering any free pair of a test with three reds and
   disjoint from $D$.

Remove the targets, the forcing tests and all tests already
bicolored. Count prohibitions on the remaining free variables by
$z,k$ for all-red prohibitions on pairs and larger sets, and
$h,a$ for all-blue prohibitions on pairs and larger sets.
There are $c$ tests entirely free, each forbidding both colors
and counted only in $c$. Thus
$$
z+k+h+a+c\le9-r,\qquad h=0\text{ if }r<3.
$$
Larger red prohibitions have size at least three. Larger blue
ones have size at least $\max(3,5-r)$. Try the independent red
probabilities $i/20$, $4\le i\le16$, using the product estimate
in [the earlier proof](conditioned.md#3-isolating-two-hits-at-different-exponents).
For every count vector where that fails, except the three below,
the unrestricted transversal check from the same proof succeeds.
Specifically shrink larger one-color prohibitions to their stated
minimum size or three, split each free test into separate size-five
constraints, and enumerate arbitrary systems on the side of smaller
total size. Test all possible covers of their minimal transversals
by the other side. The code disables the earlier pair restriction by
setting the tracked pair union to empty. Failure of every such cover
certifies a coloring. The exceptions all have $r=3$ and
$(z,h)=(2,4),(3,3),(4,2)$. No larger prohibitions remain. Color
the selected points of fact 2 red and all other free points blue.
This proves the lemma subject to the geometric check.

## 3. Finite verification of the geometry

Here are details of the exact rational algorithm in
[`mixed.py`](../code/mixed.py). We include hypothetical rational
tests as needed. Let $D_*$ contain **all** possible fourth-red
forces, even outside the interval. We have $D\subseteq D_*$.
Represent each point by its coefficients in $1,u,v$.

For four distinct red forms assigned in any order to four ranks
among $0,\ldots,4$, interpolate at the two remaining specified ranks
from the first two. Each equality of values is a linear equation
in $u,v$. The unassigned rank gives a candidate blue form. Discard
it if identically red. The two equations give the following cases.

* Two identities put the form on the whole plane. There are four
  such forms, the left and right extensions of the targets.
* A single independent equation puts it on a line.
* Independent equations give a point. Parallel inconsistent equations
  can be dropped.

Clear denominators and reduce to primitive integer coefficients
with first nonzero entry positive. Reject lines incompatible with
$(u,v)\equiv(0,2)$ and points violating the parameter conditions.
Keeping superfluous candidates is harmless when locating exceptional
parameters.

Now consider any three blue forms at distinct ranks of a test.
Interpolation from two imposes one equation for the third. For
the four plane forms there is no such identity. Add the possible
incidence lines to the previous list. On each line use the plane
forms and all forms assigned to that line. Record all point
intersections with further nonidentical incidence equations, as
well as the intersections of distinct listed lines. Together with
the points from the red equations this gives 15 lines and 159
exceptional points.

Off these lines and points no three candidate blues can share
a test. On a line away from the listed points, eliminate one
parameter and work with affine forms in the remaining parameter.
Remove identically red candidates. List every test through three
blue forms by interpolation and discard tests meeting red identically.
No such test contains four blue forms. For each fixed triple, the
pairs of other positions have a common form. This proves both
facts there, since a single selected point cannot cover a red
pair. Specialization cannot create a missing incidence. Any
nonidentical equation putting three blues on the same test was
included in the point list. This also detects a fourth incident
blue by using it with two of the first three. Coincident blue
values can only reduce the number of distinct forces.

At each exceptional point recompute $R,D_*$ directly. Listing
all tests through three points of $D_*$ disjoint from $R$ gives
no fourth blue on any of them. For each triple of forces occurring
in this list enumerate choices of one free point per blue pair.
Some choice avoids covering every red pair forbidden for that
triple, meaning that **none** of those forbidden pairs is contained
in the selection. This proves fact 2. Interpolation uses both
orientations by taking any two points in sorted order and all
ten choices of their ranks. Thus the finite checks exhaust the
cases without bounds on the steps or the interval.

## 4. Reproduction

Run the earlier isolation checks and the new computation with
Python 3.10 or later from the repository root.

```sh
python3 -B problems/1186/code/joint.py
python3 -B problems/1186/code/pair.py
python3 -B problems/1186/code/conditioned.py
python3 -B problems/1186/code/mixed.py
```

All calculations use the standard library. The new argument does
not need a large coloring search.
