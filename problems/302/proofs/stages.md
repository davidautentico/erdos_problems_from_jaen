# Which high prime stages matter for Erdős 302?

David Rosa · Developed with OpenAI Codex (GPT-6)

Write $f(h)$ for the maximum size of a subset of $[1,h]$
containing no distinct $a<b<c$ with $a(b+c)=bc$. A cover meets
every such triple. Let $T_p(h)$ denote the minimum cover size
when only integers with prime factors at most $p$ are used.
The [original convention](blocks.md) applies at the initial two
stages. The finite inequalities below are independent of the
imported rank profile. The density comparisons use the same
imports and exterior credits as [the previous study](three.md).

## 1. Three new finite certificates

| Height | Previous profile at 127 | Certified lower bound on $T_{127}$ | Leaves | Later disjoint cost | Upper bound on $f$ |
|---:|---:|---:|---:|---:|---:|
| [3921](../code/stages_3921.tsv) | 535 | 540 | 23 | 130 | 3251 |
| [7095](../code/stages_7095.tsv) | 895 | 900 | 9 | 310 | 5885 |
| [8167](../code/stages_8167.tsv) | 1012 | 1014 | 8 | 382 | 6771 |

We chose regular heights outside the previous interval of 5632
through 6143 where the gaps to explicit covers were large.
The previous profile serves only for comparison.

Each file stores a binary decision tree in preorder as in
[the three-hit construction](three.md#2-splitting-on-cover-membership).
An internal node branches on absence or presence of a vertex in
the cover. A leaf has positive integer weights on sets $D$ with
required hit counts $k_D$ from 1 to 3. To verify each demand
choose a contained edge. After deleting all edges hit by a
chosen vertex of that edge, the residual demand must be at least
$k_D-1$ for each of the three choices. Recursion ends at zero,
rejecting an empty family when positive demand remains.
The [checker](../code/three.py) verifies the height restriction
and the 61,845 inequalities across all 40 leaves.

Let $I,O$ be the vertices fixed present and absent. With
$L_v=\sum_{D\ni v}w_D$, the cover size at a leaf is at least
$$
 |I|+\left\lceil
 \frac{\sum_D w_D k_D-\sum_{v\in I}L_v}
 {\max_{v\notin I\cup O}L_v}
 \right\rceil.
$$
This follows by summing the demands and bounding the load on
each free cover vertex. Take the minimum over leaves. For primes
$s>127$, the cofactor is at most 62, and $2\cdot62<131$.
If $s$ divides one entry the equation forces a second. If there
are exactly two, cancellation modulo $s$ forces a nonzero
difference or positive sum of their cofactors to be divisible
by $s$, which is impossible. The added graphs are thus disjoint
scaled copies of the ordinary graphs through $\lfloor h/s\rfloor$.
The verifier branches on the three possible hits of an uncovered
edge to compute their exact costs. Primes beyond 5003 have
cofactor at most one. Subtract the certified lower bound and
the later cost from the height to get the last column.

## 2. Granting high prime stages in descending order

Keep the [previous comparison baseline](three.md#4-limits-of-local-repairs)
and the refined cover estimates fixed. Always grant the cover
estimates at all stages through 127 on heights 5632 through 6143.
Each additional prime is granted every integer height from 1782
through 8191. The question is whether even these optimistic inputs
leave room to reach 0.827495987423160. They are upper estimates
of minimum cover sizes, so a value below target establishes no
attainable bound.

| Additional stages | Method floor |
|---|---:|
| [None](../code/three_result_band.tsv) | 0.828025274196309 |
| [127](../code/stages_result_127.tsv) | 0.827458766891920 |
| [113 through 127](../code/stages_result_113.tsv) | 0.827457005111741 |
| [109 through 127](../code/stages_result_109.tsv) | 0.827456632912411 |
| [107 through 127](../code/stages_result_107.tsv) | 0.827456249582262 |
| [103 through 127](../code/stages_result_103.tsv) | 0.827455625070042 |
| [101 through 127](../code/stages_result_101.tsv) | 0.827455200778890 |
| [97 through 127](../code/three_result_narrow.tsv) | 0.827454706444560 |
| [97 through 113 only](../code/stages_result_0.tsv) | 0.827455792134754 |

**Prime 127 alone is enough to keep the target open in this
comparison.** Adding 113 produces the largest subsequent change,
1.761780179 per million. All six further stages together change
the floor by 4.060447360 per million. The last row shows that
removing 127 outside the central interval still leaves room.
Consequently no single prime is necessary for the apparent room.
The changes depend on the order in which the stages are granted.

For each row take the maximum with the old regular samples,
apply the fixed [local transfers](blocks.md#4-conditional-replay),
then merge the resulting anchors with the unchanged-run anchors
and apply the forward rules. The local operations are maxima with
ranks shifted by fixed constants. The [telescoping argument](minimum.md#3-how-much-could-exact-small-ranks-contribute)
extends the resulting order to the integrated totals. All method
floors allow $670\cdot63000000/10^{24}$ for downward rounding.
They give no lower bound for the actual extremal density.

## 3. Covering several new layers together

For consecutive prime stages from 97 through 127 take any interval
of layers. Let $q$ immediately precede it and $p$ end it.
Let $J(q,p,h)$ be the minimum cost of covering just those new
edges. Appending such a cover to an old one proves
$$
T_p(h)\le T_q(h)+J(q,p,h).
$$
A joint minimum can be smaller than the sum of the individual
layer minima.

| Height | Separate costs in order 127, 113, 109, 107, 103, 101, 97 | Sum | Joint |
|---:|---|---:|---:|
| 3921 | 4, 4, 4, 4, 4, 4, 5 | 29 | 29 |
| 7095 | 7, 13, 17, 18, 22, 24, 27 | 128 | 126 |
| 8167 | 9, 21, 24, 27, 31, 32, 38 | 182 | 175 |

Here is the [exact calculation](../code/stages_cost.py).
Each edge in layer $s$ contains at least two multiples of $s$.
These vertices cannot be multiples of another prime from
the interval since $97\cdot101>8191$. The third vertex, if
not a multiple of $s$, is checked to be outside all these
multiple sets. Any outside vertex used only once can be replaced
by a multiple on its edge at no extra cost.

Enumerate every subset of outside vertices occurring at least
twice. Pay for that subset, remove all edges hit, and erase
all unselected outside vertices from the remaining edges.
The remaining parts are disjoint between layers. Divide the
multiples by their layer prime and solve separately. Branch on
one edge, minimizing over its possible hits. If that edge has
a vertex of degree greater than one, a degree-one vertex on
it can be replaced by such a vertex. If all its vertices have
degree one any single choice suffices. Empty families cost
zero. Taking the minimum over the enumerated subsets is exact
because every cover can be converted to this form, and every
resulting choice covers the new layers. Only heights where edges
arrive can change the cost. The computation covers all 28
intervals. At 8167 one minimizing choice of shared vertices is
$1950,2170,2310,2346,2622,2652,2860$.

**Tightening the comparison.** Apply these inequalities to the
explicit rank upper estimates before granting all seven stages.
The [iteration](../code/stages_hull.py) also uses the previous
difference-cover bounds between stages and heights. For an
inequality $T_b\le T_a+c$, lower the upper estimate at $b$ to
the minimum of its current value and the estimate at $a$ plus
$c$. Similarly, stage splitting gives
$T_q(h)\le T_p(h)-C_p(\lfloor h/p\rfloor)$ for consecutive
stages with new prime $p\ge5$, where $C$ is the fixed valid
sample lower bound on the disjoint scaled child. Apply height
monotonicity backwards. All updates preserve upper estimates.
The [resulting method floor](../code/stages_result_hull.tsv)
is 0.827475185867529 with the same subsequent rules as section 2.
This narrows the apparent room from 41.280978600 to 20.801555631
per million. The comparison remains inconclusive.

## 4. Actual density calculation

For the actual calculation start from the [40-leaf profile](three.md)
and [its regular samples](../code/stages_inputs.tsv). Transport
the three new trees by recomputing residual hits as in
[the earlier proof](three.md#3-transport-across-stages-and-heights).
Take the minimum over each tree's leaves, then maximize over
the three trees. Include the reverse move from stage $p$ to
$q$ subtracting $J(q,p,h)$ in the local closure. This raises
266 regular samples relative to the starting profile. The
[control calculation](../code/stages_transfer.py) repeats the
closure without the new reverse moves and checks equality at
every local height and stage. The smaller joint costs therefore
give no additional improvement in this calculation.

Merge with the 40-leaf anchors and replay the forward integration.
The [stage totals](../code/stages_result_gain.tsv) give a
conditional ceiling of **0.828121420862515** for the limsup
of $f(N)/N$. The gain is at least 0.928822083 per million after
rounding allowances. The remaining gap to the target is
625.433439355 per million.

## 5. Reproduction

From the problem directory with assertions enabled, run

~~~sh
python3 code/stages_replay.py --finite
python3 code/stages_replay.py --table
~~~

The first command verifies section 1. The second reconstructs
the local estimates, trees, joint costs and transfers and checks
arithmetic on the saved stage totals. Full regeneration uses the
[shared-product command](shared.md#5-reproduction) with
`stages_replay.py` as the script. It checks the input samples
and compares all nine new forward runs with the saved tables.
We ran the new stages using saved intermediate files. The
earlier imported hypotheses were not independently recertified.

Optional search commands for the first tree are

~~~sh
c++ -O3 -std=c++17 code/three_cuts.cpp -o /tmp/cuts302
python3 code/stages_search.py /tmp/local3921 /tmp/cuts302 3921 127
python3 code/stages_search.py /tmp/local3921 540 3921 127 > /tmp/tree3921
~~~

Use the height and rank pairs 7095 and 900, or 8167 and 1014,
for the other two trees. The search needs SciPy and NumPy.
The integer verifiers are independent of solver choices.
