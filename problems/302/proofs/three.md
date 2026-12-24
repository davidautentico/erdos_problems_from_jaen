# Three-hit certificates at height 5922 for Erdős 302

David Rosa · Developed with OpenAI Codex (GPT-6)

Let $f(h)$ be the largest size of a subset of $[1,h]$ containing
no distinct $a<b<c$ with $a(b+c)=bc$. A cover meets every such
triple. Let $T_p(h)$ be the minimum cover size on integers through
$h$ with prime factors at most $p$. We prove unconditionally
$$
774\le T_{127}(5922)\le814,\qquad 4868\le f(5922)\le4908.
$$
The [preceding study](runs.md) gave a rounded two-hit optimum
of 764 and a profile value of 769 there. The integers below
are verifiable without that profile.

## 1. A three-hit inequality

Consider $D=\{15,24,30,40,48,80,120\}$. It contains the edges
$$
(15,24,40),\ (30,48,80),\ (24,30,120),\ (30,40,120),\ (48,80,120).
$$
Two hits must use one vertex from each of the first two disjoint
edges. The last edge forces the second choice to be 48 or 80,
leaving the first choice to be both 24 and 40. Thus three hits
are necessary. The [old fractional vector](../code/runs_local.tsv)
at 127 puts mass 2.79080171 on this set. This violated inequality
has weight 121,765,067 in the [unsplit certificate](../code/three_base.tsv).

More generally a row $w,k,D$ consists of positive integer weight,
required number of hits $1\le k\le3$, and a sorted vertex set.
For each row enumerate the triples inside $D$. To verify the
requirement, accept $k=0$, reject a positive demand on an empty
edge family, and otherwise take one edge. For each of its three
vertices remove all edges hit there and verify demand $k-1$ on
the remainder. Require all three checks. Every cover contains
at least one of the tested vertices, proving the rule by induction.

## 2. Splitting on cover membership

Fix disjoint sets $I$ and $O$ whose vertices respectively belong
and do not belong to the cover. Put
$$
L_v=\sum_{D\ni v}w_D,\qquad
A=\sum_D w_D k_D-\sum_{v\in I} L_v,\qquad
C=\max_{v\notin I\cup O} L_v .
$$
Here sums count rows with multiplicity. For positive $C$, summing
the verified inequalities shows that the free vertices in the
cover contribute at least $A$ in load. Hence the cover size is
at least $|I|+\lceil A/C\rceil$. Take the minimum over both
children at each split. The weights may differ between leaves.

The unsplit quotient is 768.720405629. A single split already
passes 769. For [vertex 980](../code/three_980.tsv) both capacities
are $10^9$. When 980 is absent the numerator is 770,325,090,413,
giving 771. When it is present the residual numerator is
768,234,647,129, giving $1+769=770$. The separate splits at
[720](../code/three_720.tsv) and [2352](../code/three_2352.tsv)
also give 770.

| Certificate | Leaves | One-hit rows | Two-hit rows | Three-hit rows | Minimum |
|---|---:|---:|---:|---:|---:|
| [Unsplit](../code/three_base.tsv) | 1 | 1,274 | 153 | 316 | 769 |
| [First tree](../code/three_772.tsv) | 9 | 11,585 | 1,400 | 2,490 | 772 |
| [Second tree](../code/three_774.tsv) | 40 | 51,418 | 6,414 | 10,237 | 774 |

Trees are stored in preorder. A row $(v,0)$ branches first on
absence, then on presence. A row $(0,n)$ introduces $n$ weighted
sets. Single-split files instead give the vertex followed by the
row count and rows for each child in that order. The
[checker](../code/three.py) verifies the complete partition and
every weighted row. In the second tree 36 leaves give 774,
three give 775 and one gives 776.

The [explicit cover](../code/three_cover.tsv) has 814 vertices.
For each prime $s>127$ the cofactor is at most 45. If $s$ divides
any entry, the defining equation forces a second multiple. If
there are just two, cancellation modulo $s$ forces a positive
sum or nonzero difference of their cofactors to be divisible by
$s$, impossible since $90<131$. Hence the remaining graphs are
disjoint ordinary copies scaled by $s$. The exact small costs,
computed by minimizing over the three choices on an uncovered
edge, sum to 240. Primes beyond the table ending at 5003 have
cofactor at most one. Subtracting the total cover bounds from
5922 gives the stated interval.

## 3. Transport across stages and heights

The [transport](../code/three_transfer.py) evaluates every branch
again at every integer height from 1782 through 8191 and every
prime stage from 29 through 127. Regard a cover as a subset of
a common universe. A vertex absent at a smaller stage or height
is necessarily out. Impossible branches may receive any finite
lower bound since every actual cover still follows a feasible path.

For each weighted set, enumerate its current edges, discard
those already hit by $I$, and erase vertices of $O$ from the
others. Compute the required hits on the residual edges up to
three using section 1. An empty residual edge means that branch
is impossible. Within each stage, adding edges in order of largest
entry records exactly when each of the three thresholds is first
reached. A single edge insertion can trigger several thresholds
in the impossible case.

Reserve the original loads on all free vertices, irrespective
of which thresholds are reached. Assign available capacity to
individual current triples in stage order, up to the minimum
remaining capacity of their three vertices, giving fixed vertices
no spare capacity. Sum earned charges, divide by the maximum
original free load, round up and add $|I|$. There is no further
subtraction since the calculation uses residual edges. Minimize
over the leaves of each tree, then maximize over the separate
trees and the unsplit certificate.

The first run uses all certificates through the nine-leaf tree.
The second adds the 40-leaf tree. Both apply the [fixed block
transfers](blocks.md#4-conditional-replay) with the same
[previous samples](../code/three_inputs.tsv), then merge the
resulting anchors with the previous actual anchors by maximum
before forward integration. The counts of improved regular
samples after closure are 35 and 79 respectively.

| Run | Conditional ceiling for the limsup of $f(N)/N$ | Minimum gain per million |
|---|---:|---:|
| [Nine leaves](../code/three_result_772.tsv) | 0.828122519954178 | 0.068313857 |
| [Forty leaves](../code/three_result_774.tsv) | **0.828122349684641** | 0.238583394 |

Both gains are measured against the [unchanged-run calculation](runs.md)
and include the rounding allowance. Both ceilings retain the same
imported rank assumptions and [exterior credits](sweep.md#5-result-and-remaining-obstacle).
The remaining gap to 0.827495987423160 is 626.362261481 per million.

## 4. Limits of local repairs

Keep the previous samples and transfer rules fixed. Allow
arbitrary true rank inputs in each specified region. Grant them
the [refined explicit cover upper estimates](runs.md#5-what-remains-possible-for-other-kinds-of-certificate).
The local closure is monotone in these inputs, since every step
uses a maximum and additions of fixed quantities. The earlier
off-grid anchors are merged after closure. The [telescoping
argument](minimum.md#3-how-much-could-exact-small-ranks-contribute)
orders the total integrated corrections. Allowing
$670\cdot63000000/10^{24}$ for downward rounding yields the
method floors below. For each comparison we also check directly
that both actual anchor lists are dominated by the closed
comparison values, including regular samples and height monotonicity.
The universe here is heights 1782 through 8191 and stages through
prime 127.

| Region granted | Method floor |
|---|---:|
| [Heights 5632 through 6143](../code/three_result_band.tsv) | 0.828025274196309 |
| [Same heights plus all stages from 97](../code/three_result_narrow.tsv) | 0.827454706444560 |
| [Heights from 4096 plus all stages from 97](../code/three_result_cap.tsv) | 0.827383624996672 |

These are unions of regions. The first comparison excludes the
target with rank repairs confined to the indicated 512 heights
under these rules. The last two leave it open. Upper estimates
of ranks cannot certify an attainable density bound. None of the
three floors gives a lower bound for the actual density.

## 5. Reproduction

Run from the problem directory with assertions enabled.

~~~sh
python3 code/three.py
python3 code/three_replay.py --table
~~~

The first command verifies the unconditional result. The second
also reconstructs the local transfers and comparisons and checks
the arithmetic on the five stage tables. For full regeneration
use the [shared-product command](shared.md#5-reproduction) with
`three_replay.py` as the script. We ran the new stages using
saved intermediate files. The earlier imported hypotheses remain
conditional.

The optional searches use SciPy, NumPy and C++17.

~~~sh
c++ -O3 -std=c++17 code/three_cuts.cpp -o /tmp/cuts302
python3 code/three_search.py /tmp/local302 /tmp/cuts302
for i in 0 1 2; do python3 code/three_branch.py /tmp/local302 "$i"; done
python3 code/three_tree_search.py /tmp/local302 772 > /tmp/tree772
python3 code/three_tree_search.py /tmp/local302 774 > /tmp/tree774
~~~

The first search uses five-edge cycles and low-mass extensions
of intersecting triples of edges. For the upper cover use
`block_cover.cpp` with arguments 127 and 2500000, starting from
the prime-127 cover at 5984 in `block_covers.tsv` restricted to
5922. Supply one row with the new height, size and vertices.
Solver and random choices may vary. Only the integer witnesses
are needed for verification.
