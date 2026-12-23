# Where rank improvements disappear in Erdős 302

David Rosa · Developed with OpenAI Codex (GPT-6)

A cover meets every triple of distinct positive integers
$a<b<c$ with $a(b+c)=bc$. Write $f(h)$ for the largest
triple-free subset of $[1,h]$, and $T_p(h)$ for the minimum
cover size using the graph on integers through $h$ with prime
factors at most $p$. Use the [previous stage convention](blocks.md).
For consecutive primes $q,p$ with $p$ at least 5, the old
graph and the graph scaled by $p$ are vertex-disjoint. Their
costs are $T_q(h)$ and $T_p(\lfloor h/p\rfloor)$. The remaining
edges meet both parts and will be called crossing edges.

## 1. An unconditional local separation

At $p=41$, $h=2906$ a [weighted certificate](../code/lost_weights.tsv)
with 727 sets gives **$T_{41}(2906)\ge297$**. We compare this with
a precisely specified class of certificates ignoring crossing
edges. Assign nonnegative weights to nonempty sets of vertices,
with at least one positive weight. It earns
one unit per weight if it contains an edge, two if its contained
edges have empty common intersection and there is at least one.
Allow also lower constraints 276 on the old child and 9 on the
scaled child, on their respective incident vertex sets. Divide the
total weighted requirement by maximum vertex load, then round up.
The usual inequality follows by summing the hits required of
every cover. Here the requirement is 2,962,199,240 and the maximum load
is 10,000,000. The joint certificate uses neither child constraint,
so its integer conclusion needs no imported data.

**Without crossing edges every certificate of this form gives at
most 290.** The [fractional vector](../code/lost_fraction.tsv)
on the old graph is specified in millionths with omitted entries
zero. It has mass 280.661721. On the scaled graph put mass one
on 41 times each of $6,7,10,12,18,20,21,24,66$ and zero elsewhere.
These nine vertices cover that graph, whose cofactor limit is 70.
All positive entries on both sides are incident to child edges.
Hence the two child constraints hold.

To check the old vector it suffices to check single edges and
unions of three pairwise intersecting edges with empty common
intersection. Indeed, two disjoint edges already cost two.
For an inclusion-minimal family with empty intersection choose
for each edge a vertex common to all the others but absent from
that edge. These vertices are distinct, so each edge contains
at least the family size minus one vertices. Four edges would
force the four triples on four vertices. That is impossible
since the two smallest vertices determine the largest uniquely.
This proves sufficiency. The [verifier](../code/lost.py) checks
the single and triple sums by integer arithmetic. A set spanning
both children and containing edges of both automatically gets
two units of mass. Thus all allowed constraints hold for a vector
of mass 289.661721. Summing them against any weights and dividing
by maximum load proves the stated ceiling. This separates the
two certificate classes by at least seven. It does not compare
with exact integer optimization of both child graphs.

## 2. Finding the losses

At each regular height from 1782 through 8191 and stages
from 5 through prime 127 compare the
[prime-127 profile](p127.md) $A$ with the [block profile](blocks.md)
$B$. Record a transition when $B_q(h)>A_q(h)$ but
$B_p(h)=A_p(h)$. It ends one run of strict improvement at that
height. A later run may start again. The [table](../code/lost.tsv)
records $p,h,A_q(h),B_q(h),B_p(\lfloor h/p\rfloor),B_p(h)$.
It detects equality of the profiles, without attributing the
winning value to a particular branch of the forward maximum.

There are 2,369 transitions at 1,381 heights. The most frequent
primes are 61 with 550 and 59 with 494. Block 11 (2816 through
3071) has 190 transitions, block 27 (6912 through 7167) has 105.
At 32 and 8 respectively, the improved child sum ties the
unchanged parent. The example above is one of these ties,
with $276+9=285$.

## 3. Weighted repairs

We searched the ties in those two blocks and the last transition
for each prime in each block. Of 161 distinct trials, 143 yielded
strictly better integer certificates. Their 181,809 sets use the
same charging rule as section 1. The search admitted both child
constraints. Their dual weights were zero in every retained family.
Thus the local rank inequalities are unconditional. For each
header the file gives prime, height, rank, two child weights
and row count. Each following row gives weight and sorted set.
The verifier enumerates the edges inside each set and recomputes
the ceiling exactly.

For the conditional calculations use [the saved block samples](../code/lost_inputs.tsv).
The direct run inserts these 143 bounds at their original points.
The wider run also applies the [transport of integer charges](p127.md)
to the 143 families and the 45 prime-127 families across all
integer heights in the interval at stages 29 through 127. This
recomputes the first and second charge and spends residual
capacity on individual edges. In both runs apply exactly the
[block transfers](blocks.md#4-conditional-replay) including the
regular child samples and reverse cover costs. Merge resulting
anchors by maximum with the actual block anchors, then replay
the fixed forward integration.

| Run | Repaired transitions after local closure | Conditional ceiling |
|---|---:|---:|
| [Direct](../code/lost_direct.tsv) | 1,367 | 0.828122700951564 |
| [Wider](../code/lost_wide.tsv) | 1,455 | 0.828122688792980 |

The wider run repairs 161 transitions in block 11 and 62 in
block 27. The gain over the previous block ceiling is at least
0.115176239 per million after rounding allowances. The target
remains 626.701369820 per million away. The ceilings assume the
earlier imported rank data and [exterior credits](sweep.md#5-result-and-remaining-obstacle).

## 4. Why fixing all recorded transitions alone cannot suffice

Keep the block baseline fixed. Permit arbitrary valid rank inputs
at the 2,369 recorded locations, followed by the same local closure
and forward integration as in the direct run. Grant each location
its [explicit cover upper estimate](blocks.md#2-restricting-explicit-covers-to-earlier-heights).
These estimates use suffix minima of cover sizes, so a stored
jump persists until the next jump. The three interval boundaries
are harmless when decoding by running maximum, since the true
rank is nondecreasing. All local moves use maxima and additions
of fixed quantities, including negative cover costs. The fixed
point reached from these optimistic inputs therefore dominates
any finite sequence of these moves from valid inputs. The
[forward monotonicity argument](minimum.md#3-how-much-could-exact-small-ranks-contribute)
carries this order to the integrated total. Allowing
$670\cdot63000000/10^{24}$ for downward rounding gives a
[method floor](../code/lost_cap.tsv) of **0.827591859072800**.
This exceeds the target by 95.871649640 per million.
It imposes no limitation on new inputs away from the listed
points, such as the wider run, or on new transfer rules.
It gives no lower bound for the actual extremal density.

## 5. Reproduction

Run `python3 code/lost_replay.py --table` from the problem
directory with assertions enabled. This checks the example,
weighted families, local transfers and arithmetic of the saved
integrations. For complete regeneration use the [shared-product
command](shared.md#5-reproduction) with `lost_replay.py` as
the script. It compares both binary profiles, regenerates the
transition list and checks the three stage tables. We ran the
new calculations with saved intermediates. Optional SciPy searches
use `lost_search.py` with shard numbers 0 through 3 in order,
and `lost_example_search.py` for the fractional vector.
