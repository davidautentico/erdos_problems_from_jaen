# Which height blocks matter for Erdős 302?

David Rosa · Developed with OpenAI Codex (GPT-6)

Let $f(h)$ be the largest size of a subset of $[1,h]$ containing no
$a<b<c$ with $1/a=1/b+1/c$. A cover meets every such triple.
Write $T_p(h)$ for the minimum cover size after restricting to
integers with prime factors at most $p$. In the code the first
stage 3 allows only powers of 3 and the next stage 2 allows both
2 and 3. Subsequent stages follow the usual prime order.

## 1. Testing whole groups of blocks

Keep the [previous forward calculation](p127.md) fixed. We ask
whether granting improved ranks at selected heights could possibly
give $\limsup f(N)/N\le 0.827495987423160$. All comparisons here
retain the earlier imported rank hypotheses and [exterior
credits](sweep.md#5-result-and-remaining-obstacle).

First freeze the inputs at the end of the actual prime-89 study.
The [early comparison](p89.md) grants upper estimates
through height 4095, starting at prime 37 through height 1781 and
allowing all stages thereafter. Its method floor is 0.827735624063305.
This also holds with the actual prime-89 anchors present since they
are dominated by those grants. The [late comparison](p127.md)
grants every stage at heights 4096 through 8191 and gives
0.827642455205190. Both exceed the target. Thus **each half must
contribute** if the only permitted changes from that baseline are
new rank inputs on those two domains. The combined optimistic
comparison gives 0.827219225831548.

Now retain even the actual prime-127 anchors. Partition heights
1 through 8191 by $j=\lfloor h/256\rfloor$. For each residue $r$
modulo 4 [delete](../code/block_groups.py) the stored optimistic
inputs with $j\equiv r$ from the previous combined comparison,
then restore all actual anchors by maximum. These comparisons
use the original jump lists, before the refinements of section 2.

| Omitted residue | Comparison rounded upward |
|---|---:|
| [0](../code/block_drop0.tsv) | 0.827335186979579 |
| [1](../code/block_drop1.tsv) | 0.827324794650005 |
| [2](../code/block_drop2.tsv) | 0.827333648027874 |
| [3](../code/block_drop3.tsv) | 0.827339665273848 |

Why do four runs suffice? Deleting any one of the eight blocks
in a class leaves a superset of the comparison anchors retained
in its row. Even a jump whose effect extends beyond its own block
can safely be discarded in the grouped test. The forward ranks
are monotone in their inputs. Individual integrated corrections
can fall, but the [telescoping argument](minimum.md#3-how-much-could-exact-small-ranks-contribute)
orders their weighted sums. Upward rounding of the displayed
comparison suffices in this direction. Thus no individual block
is essential to keeping the old optimistic test below the target.
This does not show that the remaining heights suffice in reality.

## 2. Restricting explicit covers to earlier heights

Use the previous covers at stages 61, 89 and 127 and [132 more
covers](../code/block_covers.tsv). Each row gives stage, height,
size and vertices. At the same endpoints 27 new covers at 89 save
37 vertices in total and 105 at 127 save 264. These totals count
different problems separately and have no additive density meaning.

At each earlier stage independently, scan edges through the cover's
endpoint in increasing order of largest vertex, breaking ties in
the order of enumeration. Whenever the edge is still uncovered,
choose a member of the supplied cover on it, preferring higher
degree and then smaller label. This always succeeds since the
smaller graph is a subgraph. Just before selecting at height $c$
all edges through $c-1$ have been hit, even in a tie. Record the
size there and at the endpoint. Take minima over all records at
equal or greater heights. Each record bounds the cost at every
smaller height by restriction. The [implementation](../code/block_upper.py)
checks membership and all required hits during this scan.

Above each final prime use exact disjoint scaled costs as in
[the prime-127 proof](p127.md#1-unconditional-finite-bounds).
Indeed the next primes 67, 97 and 131 exceed twice the respective
maximum cofactors 30, 42 and 62. The equation $bc=a(b+c)$ forces
a prime dividing one vertex to divide another. If just two are
divisible, the sum or nonzero difference of their cofactors is
divisible by that prime, which is impossible. The copies are
disjoint since the next prime squared exceeds the entire interval.
No prime beyond 5003 can contribute at these heights, since its
cofactor is at most one.

Merge these grants with the earlier estimates through 1781 and
all actual prime-127 anchors. The [combined comparison](../code/block_tight.tsv)
gives a method floor of **0.827311386290679** after allowing
$670\cdot63000000/10^{24}$ for downward rounding of integrated
corrections. This narrows the possible margin below the target
from 276.761591612 to 184.601132481 per million. It remains
inconclusive. Such a floor bounds what the fixed forward
calculation can achieve and says nothing about a lower bound
for the actual density.

## 3. Combining lower bounds across the old divisions

We use [75 new families](../code/block.tsv), three at each
$256j+255$ for $7\le j\le31$, together with all 45 families from
the prime-127 study.
For each family keep its original maximum vertex load $C$.
For a set $D$ of weight $w$ charge $w$ once it contains an edge
and another $w$ once the contained edges have empty common
intersection. In the latter case one hit is impossible. The
[transport](../code/p127.py) reserves $w$ at every vertex of
$D$ even when no charge yet applies. It spends remaining capacity
on individual triples in stage order, up to the least residual
capacity at their three vertices. Each such weight counts only
when the triple is present. Adding the inequalities gives total
charge at most $C$ times the size of any cover. Round the quotient
up and maximize over families, never adding competing estimates.

Take prefix maxima in height and also pass each bound at stage
$q$ to the next stage $p$. When $p^2>h$, add the exact ordinary
cost at $\lfloor h/p\rfloor$ because the scaled edges are disjoint
from the older vertices. Every cofactor needed in this step
is at most 90. For each small graph branch on the three vertices of one
edge, removing all hit edges, and minimize one plus the remaining
cost. The empty graph costs zero. At 127 append the later exact
costs from section 2.

The resulting [finite table](../code/block_finite.tsv) gives
unconditional lower and upper bounds on $f(h)$ at each of 6,410
heights from 1782 through 8191. The maximum width is 83, attained
for example at 8099. Over the previous 4096 heights the lower
endpoint improves 3,484 times and the upper endpoint improves
152 times, with 82 simultaneous improvements and no regressions.
In particular
$$
3376\le f(4095)\le3402,\qquad 6734\le f(8191)\le6802.
$$

## 4. Conditional replay

Only now introduce the [65,433 regular samples](../code/block_inputs.tsv)
from the preceding actual profile. The [joint transfer](../code/block_transfer.py)
also allows scaled child ranks at $p\ge5$ even when $p^2\le h$,
using the stage-$p$ graph at the smaller height, all of whose
vertices become multiples of $p$. For reverse transfers subtract
a cover cost of the new edges. For a single height step the new
largest vertex covers every new edge if any. For the 32-height
shortcuts ending at the listed later prime-127 endpoints, and for
whole new layers at primes from 37 onward, greedily cover the
difference graph. Use the smaller of an unrestricted greedy cost
and one confined to a supplied cover of a containing graph.
A cover for the smaller graph plus this difference cover suffices
for the larger graph. Thus subtracting the cost is valid even if
the greedy choice is suboptimal.

Two rounds changed the bounds and the next was stationary.
The [block diagnostics](../code/block_diagnostic.tsv) give block
index, number of regular increases, sum of rank increments and
largest affected prime (zero when no rank rose). Among the 4,150
increases, block 11 (2816 through 3071) has the most changed
samples, 310. Block 27 (6912 through 7167) has the greatest sum
of increments, 2,561. None of these local regular increases
reaches prime 107. These counts do not measure density gains.
A later split may already dominate a better early rank.

Merge the 7,491 resulting anchors with the previous actual ones
by maximum. The [forward integration](../code/block_gain.tsv)
gives an internal floor of 0.171637132446812 and a conditional
ceiling of **0.828122803969262**. The gain is at least
0.128877565 per million including rounding allowances.
The remaining gap is 626.816546102 per million. This is a
partial result, conditional on the same inputs as section 1.

## 5. Reproduction

Run `python3 code/block_replay.py --table` from the problem
directory with assertions enabled. This regenerates the finite
table and conditional anchors and checks the arithmetic on the
six stored integrations. For a complete replay use the
[shared-product command](shared.md#5-reproduction) with
`block_replay.py` as the script. It checks the saved samples
against the previous profile and compares every stage of all
six runs. We used saved intermediate files for the new stages.

Optional searches use `block_search.py` with SciPy and shard
numbers 0, 1, 2 concatenated in that order. Compile
`block_cover.cpp` with C++17 and run with arguments 89 or 127
and 120000, feeding the corresponding previous cover file on
standard input. Keep strictly smaller rows and prepend the stage.
Solver and random choices are unnecessary for verification.
