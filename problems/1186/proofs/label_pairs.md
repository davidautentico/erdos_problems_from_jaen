# The exact two-label threshold for five-term progressions

David Rosa · Partial result on Erdős #1186 · 23 December 2026

A test in $[n]=\{1,\ldots,n\}$ is a five-term progression of
positive step $t$. A **hit** means that all its points have one
color in a two-coloring. With $r=v_{11}(t)$, its **label** is
the set of digits $\lfloor x/11^r\rfloor\bmod11$ at its points.
The [55 possibilities](labels.md) are
$$
 L(s,c)=\{c-2s,c-s,c,c+s,c+2s\}\pmod {11},\qquad
 1\le s\le5,\quad 0\le c\le10.
$$
The file number is $11(s-1)+c+1$. The support of a coloring is
the set of labels of its hits. Every step counts, even when it
exceeds 44. There is no assumption of independence or of equal
behavior within one label.

## 1. Results

**Every two-coloring of 200 terms has hits of at least three
distinct labels. This is sharp.** The corresponding threshold for
at least two labels is 188. If one also requires that every hit
have step prime to 11, the three-label threshold drops to **180**.

An *allowed* pair may contain the actual support strictly.
An *exact* pair requires both labels to occur. The following
computer-assisted counts are numbers of sets.

| Length | Exact singletons | Exact pairs | Allowed pairs | Exact pairs also passing the three-test criterion |
| ---: | ---: | ---: | ---: | ---: |
| 178 | 5 | 176 | 275 | 32 |
| 179 | 1 | 63 | 63 | 11 |
| 180–186 | 1 | 54 | 54 | 10 |
| 187 | 1 | 42 | 54 | 8 |
| 188 | 0 | 3 | 3 | 0 |
| 189–199 | 0 | 1 | 1 | 0 |
| 200 and above | 0 | 0 | 0 | 0 |

* At 178 the singletons are 38, 42, 44, 46 and 47. For the
  previous restriction $C=\{0,2,5,8,10\}$, file number 28,
  precisely those five partners give allowed pairs. Only 42 and
  44 can occur **with** 28. Pair $(28,44)$ stops at 178.
  Pair $(28,42)$ reaches 187, including 23,192 colorings using
  both at that length, up to color exchange.
* From 179 through 187 the only singleton is 42. Every allowed
  pair at 180 through 187 contains it. At 188 the pairs are
  $(29,42),(37,42),(42,43)$. After that only $(42,43)$ survives,
  giving 15,416 colorings at 199 up to color exchange.
* The [table of all 1,485 pairs](../code/label-pair-ranges.csv)
  gives both labels and their parameters, feasibility under the
  periodic and three-test rules, counts at 178, and the final
  allowed length. Every pair is allowed through 177 by the
  [avoiding word](rare.md). The last two columns are the first
  and last lengths **from 178 onward** with that exact support,
  both blank if none. The observed sets of such lengths have no
  gaps. Exact occurrence need not pass to prefixes, as shown by
  $(32,47)$ at 179 and its absence at 178.
* The number 275 also counts [three-test supports of size two](labels.md#3-exact-classification-on-three-tests).
  The two lists have just 49 pairs in common at length 178.
  These criteria ask different questions. A coloring may avoid
  hitting two particular tests simultaneously. A [joint-hit
  inequality](label_conflicts.md) makes that distinction explicit.

The [enumeration](../code/label-pairs.txt) has one line per
nonempty cell after the search counters. The fields are two
label numbers (zero first for singletons), length, number of
colorings up to exchange and the lexicographically first word
with initial color zero. Thus every positive result has a direct
witness. Multiply counts by two for distinguished colors.

**Quantitative consequence.** Outside any prescribed pair of
labels there are at least
$$
  2.51609\cdot10^{-7} n^2-O(n)
$$
hits in every two-coloring of $[n]$. Section 4 uses only the
178-term part of the enumeration. This is a restricted count.
It cannot simply be added to the [existing total bound](joint.md),
since the same progressions can contribute to both.

## 2. Exhaustion

The [C++ search](../code/label_pairs.cpp) shares prefixes between
all label choices. At every node keep the set of labels of hits
whose five points have already been assigned. Start with two free
slots. On completing a test in one color, ignore a label already
recorded, insert a new one if possible, and reject on a third.
The support can only increase. In particular there is no need to
guess two labels in advance.

For a test ending at $e$ of step $t=11^r u$, the center is
$\lfloor e/11^r\rfloor-2u$ modulo 11. The step class is the
smaller positive representative of $\pm u$ modulo 11. These
are the parameters used by the search.

**Odd positions of 178.** Fix the first color to zero and work
from left to right on the 89 odd positions. The 8,192 jobs fix
the first fourteen odd colors and inspect each internal test in
that prefix directly. When $k$ positions are set, store the last
bit at the low end of a word. Appending a bit completes internal
tests at spacings $1\le h\le\lfloor k/4\rfloor$, of actual step
$2h$. The other four bits lie at offsets $jh-1$, $j=1,2,3,4$.
Gather each of the four lists into masks indexed by $h-1$. The
intersection detects four ones, the complement of the union
four zeros. Remove spacings beyond the boundary and tests with
labels already recorded. Process every remaining hit, including
multiple hits on a single move. For spacings up to 16 the gathering
is a union of bit selections checked at startup on all basis bits.
Larger spacings use direct shifts.

**Even positions.** Consider the remaining tests, skipping those
whose labels have already been recorded. For each of the two colors
retain a test if all its odd members have that color, retaining
both choices for an entirely even test. Assign the even positions
from the middle out, in order $90,92,88,94,86,\ldots,178,2$.
Inspect each retained test at its last even member. A mask checks
whether every earlier even member has the proposed color. If so,
process that hit. When both label slots were already occupied
at the end of the odd search, every such hit is forbidden. When
a slot remained, check the current set on each hit, since the
same new label may recur. This treats each completed test once
unless it is known to have no effect.

**Extensions.** At each surviving leaf restore natural order,
record the word, and try both new colors. Inspect every test
ending at the new point and apply the same rule recursively.
An explicit abort at 250 guards against silent truncation.
The tree dies out before 200. Every longer candidate would
restrict to a surviving prefix. The counts at 178 also show
there is no empty support there.

The run visits 726,956,067,533 odd prefixes from depth fourteen,
including 6,375,745 complete odd classes, and 36,940,485,002
nodes of the even search. It finds 2,010,415 words at length 178
up to exchange. The table contains 687 positive cells. The
counter totals and the [timed log](../code/runs/2026-12-23-labels.txt)
aid reproduction. The negative results require the exhaustive
search. Checking just the examples proves only attainability.

## 3. A shorter obstruction when secondary hits are forbidden

Suppose every hit is primary, meaning its step is prime to 11.
On passing to a suffix deleting $h$ positions, all remaining hit
labels change by the same translation $L(s,c)\mapsto L(s,c-h)$.
This would fail for general hits because of the floors.

If a pair were allowed at 180 with only primary hits, it and
its translations by $-1,-2$ would have to be allowed at lengths
180, 179 and 178 respectively. Checking the table gives no such
pair. More explicitly, it must contain 42 at 180. After shifting,
the pair contains 41. No allowed pair at 179 contains 41 except
$(41,42)$. Shifting once more gives $(40,41)$, absent at 178.
The saved word for $(34,38)$ at 179 has only primary hits.
This proves sharpness.

For example, on $[180]$ itself the [conditioned model](mixed.md)
keeps only primary tests, since no host of length at least 178
and step greater than one fits. No single coloring of that interval
realizes the restriction to any two labels, even if the hit
probabilities can be correlated arbitrarily.

## 4. Counting outside an arbitrary pair

First choose an oriented progression with 178 terms indexed by
$i=1,\ldots,178$. We will impose two congruences on the map
$i\mapsto b+di$ to force a hit off the prescribed pair.
The step $d$ can have either sign.

**Choice of residues.** After interchanging the target labels if necessary,
write them as $L(|5u|_{11},c),L(|hu|_{11},f)$ with $1\le u\le5$ and
$h\in\{3,4,5\}$. The bars give the step class up to sign.
Indeed the ratios $3/5,4/5,1$ together with their inverses
cover all classes up to sign. When $h=5$ require $c\ne f$.
For each such tuple choose $d_0,b_0$ modulo 121 satisfying

1. $d_0\equiv u\pmod {11}$.
2. The pair $L(5,(c-b_0)/u),L(h,(f-b_0)/u)$ is absent from
   the **allowed** table at 178. Here division is modulo 11.
3. For $1\le i\le178-44h$,
   $\lfloor(b_0+(i+22h)d_0)/11\rfloor\not\equiv f\pmod {11}$.

The last range is empty for $h=5$. The loop in
[`orientations`](../code/label_pairs.py) tries the eleven lifts
of $u$ and the 121 translations for each of the 1,760 tuples.
It checks coverage of all unordered pairs. The smallest number
of choices passing all three conditions is 30.

For $d\equiv d_0$, $b\equiv b_0$ modulo 121, a primary relative
test mapping into the target pair has label in the pair of
condition 2. A secondary relative step has the form $11j$,
$1\le j\le4$. Its image has step class $|ju|_{11}$ after
division. The only possible match is $j=h\le4$, when the center
would have to be $f$. Condition 3 excludes precisely this.
Consequently if all hits mapped into the prescribed pair then
all relative hits would be in the absent pair, a contradiction.

**Packing the hosts.** Write $m=177$, $D=|d|$ and let $y$ be the
lower endpoint of a host in $[n]$. A fixed actual hit of positive
step $t$ can be charged only if
$$
 t\equiv \pm j d_0\pmod {121},\qquad 1\le j\le44.
$$
This determines the sign of $d$ and relative step $j$ uniquely
because $d_0$ is a unit and $2\cdot44<121$. Thus $D=t/j$ is
fixed. The first point of the hit in host order determines its
relative first index modulo 121. There are at most two such
indices. If two occur, the lower endpoints differ by exactly
$H=121D$.

Partition the possible positive endpoints into consecutive strips
of length $H$ starting at 1. For the first $2K$ strips give
alternate weights $1,0$, starting with 1. Give the rest weight
$1/2$. Two possible endpoints for the same hit are in consecutive
strips, so their weights sum to at most one, including at the
transition. Charge each host's weight to one guaranteed hit off
the pair. The sum of weights is a lower bound.

For fixed signed $d$ the admissible $y$ lie in one residue class
modulo 121, between 1 and $n-mD$. Put $F_a=(n-aD)_+$. The
total weight for this step, up to $O_K(1)$, equals
$$
 \frac1{121}\left(\sum_{k=0}^{K-1}
 (F_{m+242k}-F_{m+242k+121})+\tfrac12 F_{m+242K}\right).
$$
The positive magnitudes $D$ run over two classes $\pm d_0$
modulo 121, each with one sign. In each class summing $F_a$
gives $n^2/(242a)+O_a(n)$ by arithmetic summation. The resulting
coefficient is
$$
 c_K=\frac1{121^2}\left(\sum_{k=0}^{K-1}
 \left(\frac1{m+242k}-\frac1{m+242k+121}\right)
 +\frac1{2(m+242K)}\right).
$$

**Disjoint scales.** Repeat this argument separately inside each
residue modulo $121^r$ for $r=0,1,2,3$. Use coordinates
$x=121^r z+w$ with $0\le w<121^r$ and start $z$ at 1,
losing at most one position per class. The label of a test in
these coordinates is unchanged on mapping back, by taking floors.
The charged steps have 11-adic valuations $2r$ or $2r+1$, so
different scales have disjoint charges. Summing the squares
of the class lengths gives $n^2/121^r+O_r(n)$. The verifier
checks with rational arithmetic that
$$
 c_{1000}\sum_{r=0}^{3}121^{-r}>2.51609\cdot10^{-7}.
$$
This proves the claimed bound with a linear error.

## 5. When the third label first appears at 200

Here is a restricted three-label classification. Suppose a word
of length at least 200 has at most three labels in total and
at most two on its first 199 points. Its support through 199
must be $(42,43)$. The new label at 200 must be **30 or 44**.
Only 44 can reach 201. The sharp maximum length under this prefix
condition is **207**.

Use the [compressed list](../code/label-extremizers.txt.gz)
of 15,416 words of length 199. The [checker](../code/label_extensions.py)
verifies sorted order, distinctness, the first color and every
hit label by intersecting the two color masks with their shifts.
The count in §1 from the exhaustive search in §2 proves this list complete. To regenerate the
list one can run the same search with both slots initially set
to 42 and 43 and print every word reaching 199, sorting the
output lexicographically. No such restriction is used in §2.

Try both colors at position 200 and count the new labels by
inspecting every test ending there. Exactly 645 extensions add
only 30 and 15,416 add only 44. Every other extension adds at
least two labels. Continue from each retained word, checking
all tests ending at each new point and rejecting a fourth label.
The counts from 201 through 208 are
$15416,14251,14251,14251,13793,1042,1042,0$, all up to color
exchange. The checker prints a 207-term example. This leaves
open the lengths possible when three labels appear earlier.

## 6. Reproduction

From the repository root, the quick audit checks every witness by
direct residue sets, rebuilds counts and ranges from the saved
rows, checks the suffix obstruction and verifies the arithmetic.

```sh
cd problems/1186/code
python3 -B label_pairs.py
python3 -B label_extensions.py
python3 -B label_pairs.py --csv > /tmp/label-pair-ranges.csv
diff label-pair-ranges.csv /tmp/label-pair-ranges.csv
```

For the exhaustive check, continue from that directory. Use
C++17 with unsigned 128-bit integers. Adjust the thread count
if needed. The output is independent of job order.

```sh
c++ -O3 -std=c++17 -pthread -Wall label_pairs.cpp -o /tmp/pairs1186
/tmp/pairs1186 8 > /tmp/label-pairs.txt
diff label-pairs.txt /tmp/label-pairs.txt
```
