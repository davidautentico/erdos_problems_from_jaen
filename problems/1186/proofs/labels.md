# Which residue labels can occur together?

David Rosa · Partial result on Erdős #1186 · 23 December 2026

A test is a five-term progression in $[n]$ of positive step $t$.
A hit is a monochromatic test. Divide the points by $11^{v_{11}(t)}$,
take floors, then reduce modulo 11. The resulting set is the label.
Write
$$
L(s,c)=\{c+js:-2\le j\le2\}\pmod {11},\qquad
1\le s\le5,\quad 0\le c\le10.
$$
Here $s$ is the step up to sign and $c$ the middle residue.
Listing all 55 sets shows they are distinct. Their file numbers
are $11(s-1)+c+1$. Call tests with $11\nmid t$ primary in this
note. They use the bottom digit.

There are several different questions about simultaneous hits.

* On a **whole interval**, which labels suffice to contain every
  hit? Section 1 gives an eventual answer. The [finite search](label_pairs.md)
  studies the sharp transition for supports of size at most two.
* For **primary tests**, can a coloring give a prescribed yes or no
  answer on each label? From length 45 onward there are exactly
  618 possibilities. Including all steps leaves just two possible
  patterns at length 110.
* For **local coloring laws**, which sets of active labels allow
  pairwise-independent indicators on every family of three tests?
  Section 3 gives exactly 2,103 possibilities. Section 4 identifies
  the maximal proper sets even for eleven primary tests.

## 1. Every label occurs with positive quadratic multiplicity

Let $M_{31}$ count the monochromatic 31-term progressions in a
particular coloring. For **each** label $B$, the number of hits
of label $B$ is at least $M_{31}/55$. This holds separately in
each color if both counts use that color.

Indeed in a monochromatic progression of length 31 and step $d$,
use the tests with relative steps $j=1,\ldots,5$ and relative
starts $0,\ldots,10$. All fit since $10+4\cdot5=30$. After
division by the 11-part of $d$, the five step classes up to sign
are permuted by a unit. At each step the eleven starts give every
center. Hence these 55 tests give each label once. For a fixed
hit of step $t$, each $j$ determines $d=t/j$ if integral. At that step each of
the eleven possible relative starts determines at most one host.
Thus the charge is at most 55. This argument also shows that 31
is the shortest length forcing all labels **inside a single
monochromatic progression**. On $[30]$, step class 5 has only
ten starts for step 5. Step 6 adds no new label in this class,
as reversing it gives equivalent step-5 start residues $3$ through
$8$. No other step there can give that class.

In the notation of [the original problem](../README.md#statement)
the liminf for each label is at least $\delta_{31}/55>0$.
Positivity follows from van der Waerden's theorem and
[finite averaging](bound.md#6-the-gap-on-the-lower-side).
Consequently no proper fixed subset of the 55 labels can support
all hits, even up to $o(n^2)$ exceptions. This does not estimate
$\delta_{31}$ sharply. A quantitative finite obstruction at a
much shorter length for two labels is given separately.

## 2. A coloring that decides primary hits by label

Require every primary test to hit exactly when its label is in
$S$. At $n\ge45$ this is possible **if and only if** $S$ is the
set of monochromatic labels of a coloring of the eleven residues.
These 618 sets can be enumerated using 1,024 binary words up to
complement. Periodic repetition proves sufficiency.

First we give a geometric proof for $n\ge51$. Restrict to $[51]$. The
middle interval $[11,41]$ sees every label by §1, even using
only primary tests. For each label, form the hypergraph of all
its primary tests in $[51]$. Starting at the first middle point
of that residue set, add every edge meeting the current set until
stable. In all 55 cases the resulting component contains **all**
middle points of the five residues. This is the first check in
`primary_core()` below.

Consider the components of the active labels under intersection
of their residue sets. Every component has one color throughout
its middle points. There are at most two components, since each
uses at least five residues. If all active labels have one common
color, let $U$ be their union. Then $S$ consists of exactly the
labels contained in $U$, since each occurs in the middle. Every
such induced family, including the empty one, appears in the
periodic list. The code checks this over the $2^{11}$ possible
unions. The periodic representative need not color all of $U$
one way and its complement the other way.

If two components have different colors, their sizes are five
and six or five and five. In the first case all middle residues
have specified colors, giving a periodic representative directly.
In the second case the two disjoint labels would be the only
active ones. For each of the 55 disjoint pairs, list the points
which complete four members of the first label's reached component
to a primary test of an inactive label. Repeat for the second
component. The two lists intersect in every case, forcing both
colors at a common point. This is the second check in
`primary_core()`. This finishes the proof.

### Sharp transition and all intermediate patterns

For 45 terms the following enumeration gives exactly 618 realizable
patterns. Hence the same classification applies for all $n\ge45$
by restricting to the first 45 positions. For 44 terms there are
621 patterns. For example, take four constant blocks of length 11
of alternating colors. The primary hit set has file numbers
$4,5,6,7,8,9,10,17,18,19$ (checkable directly). A periodic
representative is impossible.

The [enumerator](../code/label_patterns.cpp) runs for primary tests
at lengths 31 through 45 and for all tests at lengths 31 through
110. It reports the label sets themselves and witnesses with
`--list`. Here a pattern prescribes that **every** test of every
selected label hits and every other test misses, in contrast to
merely permitting a label to carry some hits.

Start with each position in a separate class. Selecting a label
merges all five positions of each of its tests into a common
class for that test. If a test now lies in one class, select its
label as well. Repeat to stability. Every coloring realizing the
initial choices must respect these equalities and selections.
This operation is increasing, monotone and idempotent. Enumerate
its closed sets by the increasing-order rule of §3. For each
closed set, give the class of position one a fixed color by
symmetry. Discard tests already meeting both colors. Reject a
fully assigned monochromatic test of an unselected label.
Otherwise take a remaining test of an unselected label with
fewest free positions, and try both colors on the class of its
first free position. When no such test remains, color every
unassigned class blue. This gives a witness. Directly supplied
periodic patterns and the two constant hit patterns can bypass
the search. The program checks every saved witness against every
test. It examines 689 closed sets at length 45 for primary tests.
The [output](../code/label-patterns.txt) gives the length, number
of closed sets, coloring calls and number of realizable patterns.

There is also a simple description from 52 through 110 for
all steps. The nonempty patterns are exactly those produced by
11-periodic words constant on residues $0$ through $\lfloor n/11\rfloor$.
Indeed all secondary tests hit for such words. Their normalized
points are in this constant run, so every label gives a consistent
answer. Counting distinct patterns by the 1,024 residue words
gives respectively 59, 31, 16, 8, 4, 2 and 1 starting at lengths
52, 55, 66, 77, 88, 99 and 110. Adding the empty pattern gives
the entire count in the output at every length. At length 51,
file number 16 alone is realized by
`111100101101010001011010100010110001010101101000010`.
Every 11-periodic solution would include label 3, since the test
starting at 1 of step 11 would hit.

### All steps force a second transition at 110

At length 110, if one label is selected under the all-test rule,
all are selected. Here is a direct proof. Suppose $L(s,c)$ is
selected, $1\le s\le5$. All progression rows of step $s$ starting
at $a\equiv c-2s\pmod {11}$ must hit. Every five consecutive
such rows, starting at $a,a+11,\ldots,a+44$, have the same color.
Indeed $a+44+i(s-11)$ for $0\le i\le4$ gives a test of the
same label visiting the five rows in reverse order. There are at
least five rows, so all of them have one color, say red. Every
point between 21 and 90 in one of these residues lies on a row,
by subtracting its rank times $s$ to get the start.

For a residue $r\in L(s,c)$ represented in $[0,10]$, the three
step-11 tests starting at $22+r,33+r,44+r$ now hit. Their labels
are $L(1,4),L(1,5),L(1,6)$. Thus each block of residues 2 through
8 within a single run of eleven positions is monochromatic,
by overlapping unit steps. These blocks must have the **same**
color. This also follows from the preceding five-row argument
for each newly selected step-one label. The color is red because
the seven residues 2 through 8 meet the original five residues
and the middle interval contains this intersection. In particular the
step-11 tests starting at $2+11j$ for $0\le j\le5$ hit. This
selects $L(1,c)$ for all $2\le c\le7$. Applying the same argument
and overlapping the rows shows that every complete run of residues
0 through 9 is red.

The step-two test ending at 110 has residues $3,5,7,9,0$.
Its translate ending at 99 is red, so it too must hit. This
makes 110 red. The step-11 test ending there gives $L(1,8)$,
forcing residue 10 red as well in the complete runs by overlapping
unit steps. Now there is a red interval of 31 terms and §1 gives
all labels. At length 109 take a periodic coloring with just residue
10 blue. Every primary test hits exactly when its label avoids 10.
All secondary tests hit, and after division their digits are in
$[0,9]$. This proves sharpness.

Thus from 110 onward the only possible patterns are all hits and,
as long as an avoiding coloring exists, no hits. The latter is
possible through 177 and impossible starting at 178 by the
[earlier finite check](rare.md). The witness for 177 is the
corresponding prefix of the displayed word there.

## 3. Exact classification on three tests

Choose a set $S$ of active labels. On **every family of at most
three distinct tests**, ask for a law on actual two-colorings with hit
probability $p$ on active tests, zero elsewhere, and pairwise
independence. Take $0<p\le1/2$. Laws may vary between families.
The result holds for primary tests alone and for tests of all
steps with the normalized labels. We require it for every $n$.
Already $n=91$ suffices for all obstructions below.

**Criterion.** Whenever two distinct intersecting tests with
active labels contain a third test in their union, that third
label must be active. This finite system on labels consists of
2,860 distinct implications, with unordered premises. There are
exactly 2,103 closed sets of labels.

Necessity follows because the intersecting pair hits with
probability $p^2>0$ and must then have one color on its union.
For sufficiency, the empty pattern and any singleton can occur
by the [eleven-test lemma](joint.md#4-colorings-on-arbitrary-families-of-eleven-tests).
For two active tests give their joint hit mass $p^2$ and give
each singleton mass $p-p^2$, with the balance empty. If a third
inactive test is present, one can make it miss. For intersecting
targets it has a point outside the union by the criterion. For
disjoint targets color them oppositely. Any distinct test wholly
inside their union then meets both. A test with a point outside
can always be made to miss. If all three are active, instead give
the triple mass $p^2$, each singleton $p-p^2$ and the empty set
$(1-p)(1-2p)$. This uses the constant coloring for the triple.
With fewer active tests use the empty and singleton patterns.

**Enumerating the implications.** If the two target steps have
different exponents of 11, the higher target lies in one fiber
modulo the next power above the lower exponent. It meets the
lower target in a single point. A third test in the union using
two points of the higher target lies in that fiber, hence equals
the higher target. Otherwise it must use at least four points
of the lower target. A five-term progression sharing four points
with another distinct one is a one-place shift, as seen by
listing the four ranks in each. The new point has different
projected residue from all five old ones, so cannot lie in the
higher target's fiber. Thus no new test arises.

For equal exponents the targets lie in a common fiber. A third
test in their union must use at least three points of one of
them. Normalize that target to $P=\{0,1,2,3,4\}$ by an affine
map over the rationals. Enumerate tests $T\ne P$ through two
points of $P$ by trying the ten rank pairs and retain those
using at least three. For every $x\in T\setminus P$ and every
$p_0\in P$, enumerate the second target $Q$ through $x,p_0$ in
the same way. Keep $T\subseteq P\cup Q$ with $T\ne Q$. This
is exhaustive since the two targets must intersect. All
denominators are prime to 11 and the three projected labels are
distinct, as checked in the loop. The third test cannot project
to a constant because each residue holds at most two union points.

Apply all affine permutations of the eleven residues to the
resulting triples. Conversely each image yields an integer
witness. Clear denominators by their least common multiple $D$.
For desired multiplier $u$ multiply the original rational
coordinates by $D$ times the signed representative of $u/D$
of least absolute value modulo 11. Translate with the required
residue so the smallest point lies in $[1,11]$. A negative scale
only reverses the order. The minimum, over the representations of
each rule, of 11 plus the scaled span is at most 91. All three
steps in this construction are prime to 11.

**Counting closed sets.** Starting with the empty set, add a new
label and close under all implications, then repeat in increasing
order of additions. Reject a branch if the closure added an
unselected smaller label. This reaches each closed set by
successively choosing its smallest missing label. The sizes are
as follows, omitting zero counts.

| Size | Periodic sets | Closed sets |
| ---: | ---: | ---: |
| 0 | 1 | 1 |
| 1 | 55 | 55 |
| 2 | 165 | 275 |
| 3 | 110 | 330 |
| 4 | 55 | 385 |
| 5 | 0 | 275 |
| 6 | 55 | 275 |
| 7 | 110 | 110 |
| 8 | 0 | 55 |
| 9 | 0 | 110 |
| 10 | 0 | 55 |
| 11 | 0 | 55 |
| 12 | 0 | 55 |
| 15 | 55 | 55 |
| 30 | 11 | 11 |
| 55 | 1 | 1 |

For a pair $L(s,c),L(t,f)$ write its type as
$(|t/s|_{11},|(f-c)/s|_{11})$ where bars select the least
absolute residue in magnitude. The lists are invariant under
interchanging the two labels, which can change the displayed type.

* Periodic pairs have precisely types $(1,1),(2,2),(5,1)$.
* The three-test criterion additionally permits $(1,5),(2,0),(5,0)$.

These statements are about the full active set of size two.
A forbidden pair can occur inside a larger closed set.

## 4. Maximal proper sets for eleven primary tests

The verifier takes the inclusion-maximal proper closed sets.
There are exactly two forms.

1. For a residue $r$, take all 30 labels avoiding $r$. There
   are eleven such sets.
2. Take $L(s,c)$ and $L(s,c+5s),L(s,c+6s)$. There are 55
   such triples.

Every one of these sets is periodic in the sense of §2. Moreover
**the same list is exact for maximal proper supports with coloring
laws on every family of at most eleven primary tests**, for
$0<p\le1/10$. Necessity of being contained in a listed set follows
from §3. For each listed set, on a family with $m\ge1$ active tests
put mass $p^2$ on the periodic coloring, $p-p^2$ on each exact
singleton, and the remaining $1-p^2-m(p-p^2)\ge0$ on no hits.
Use the empty pattern when $m=0$. These laws agree on every pair of hit indicators.
No law for all exponents follows from periodic repetition, since
steps divisible by 11 always hit in such a coloring. For a result
at all exponents see [the mixed-label proof](mixed.md).

## 5. Verification

From the repository root run

```sh
python3 -B problems/1186/code/labels.py
python3 -B problems/1186/code/joint.py
c++ -O3 -std=c++17 problems/1186/code/label_patterns.cpp -o /tmp/patterns1186
/tmp/patterns1186 > /tmp/label-patterns.txt
diff problems/1186/code/label-patterns.txt /tmp/label-patterns.txt
```

The first command verifies the finite steps, including the pair
types and both maximal families. Add `--list` for the label numbers
of every closed set. The second checks inputs for the earlier
singleton lemma. The Python programs use only the standard library. The C++17
check needs unsigned 128-bit integers. Run it with `--list` for
all the witnesses and active label numbers.
