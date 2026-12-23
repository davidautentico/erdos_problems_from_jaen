# Unchanged runs and the limits of two-hit certificates in Erdős 302

David Rosa · Developed with OpenAI Codex (GPT-6)

Let $f(h)$ be the largest size of a subset of $[1,h]$ containing
no distinct $a<b<c$ with $a(b+c)=bc$. A cover meets every such
triple. Let $T_p(h)$ be the minimum cover size on integers through
$h$ with prime factors at most $p$. We use the [previous stage
convention](blocks.md) at the initial primes.

## 1. Where the ranks stayed unchanged

Compare the regular [block samples](../code/lost_inputs.tsv)
with the [wider loss repair samples](../code/runs_inputs.tsv).
At each of the 1,898 regular heights from 1782 through 8191, take
the maximal consecutive runs of primes from 59 through 127 on
which the two profiles agree. Equality refers to the same prime
in two successive calculations. Ranks may increase along a run.

The [run table](../code/runs.tsv) gives height, first and last
prime, length and the sum over that run of the differences
between the [explicit cover estimates](blocks.md#2-restricting-explicit-covers-to-earlier-heights)
and the newer profile. These sums count overlapping information.
There are 2,831 runs with 25,608 points, including 698 runs of
all 15 primes. The largest sum is 807 at height 5922 over primes
67 through 127.

## 2. A sharp local calculation independent of imported ranks

Give nonnegative weights to nonempty sets of vertices, with
positive maximum load. Each set earns one unit of charge per
weight if it contains an edge, and a second unit if its contained
edges have empty common intersection. A set without edges earns
nothing. Every cover pays at least the charge on each set.
Summing and dividing by maximum vertex load, then rounding up,
gives an integer lower bound on $T_p(h)$. Denote the largest
such rounded bound by $L_p(h)$. This class uses only these
charges, with no imported child constraints.

At height 5922 the [integer and fractional witnesses](../code/runs_local.tsv)
certify the following exact rounded optima. The profile column
is supplied for comparison only. The last column bounds the
same certificate class when crossings at all steps after 61
are discarded.

| Prime | Prior profile | $L_p(5922)$ | Ceiling without crossings after 61 |
|---:|---:|---:|---:|
|61|598|608|608|
|67|613|626|620|
|71|641|644|631|
|73|652|661|642|
|79|661|677|651|
|83|679|690|660|
|89|701|704|669|
|97|714|716|677|
|101|728|726|685|
|103|740|736|693|
|107|749|744|700|
|109|756|751|707|
|113|763|758|714|
|127|769|764|720|

**Verification.** Each header gives prime, claimed integer $r$,
number of weighted sets and number of fractional entries. The
[checker](../code/runs_local.py) counts hits on each set by
enumerating all triples. Total integer charge divided by maximum
load lies in $(r-1,r]$. The fractional vector, given in units of
$10^{-8}$ with unlisted coordinates zero, has mass at most $r$.
Its mass on each set is at least the required number of hits.
It suffices to check single edges and unions of three pairwise
intersecting edges having empty common intersection. Two disjoint
edges already cost two. In a minimal family with empty intersection,
each omitted edge exposes a distinct vertex common to the others.
Thus every edge contains at least the family size minus one vertices.
Four edges would require all four triples on four vertices, impossible
since the two smallest entries uniquely determine the third.
This is the [earlier local argument](lost.md#1-an-unconditional-local-separation).
Summing the fractional inequalities against any weights proves the
upper bound after rounding.

At each subsequent prime $s$ the new edges that have all vertices
divisible by $s$ are a copy of the stage-$s$ graph through
$\lfloor5922/s\rfloor$. Other new edges cross between multiples
and nonmultiples of $s$. Discard these crossing edges. The
remaining copies are disjoint by largest prime factor. Their
cofactor limits are at most 88. Branching on the three possible
hits of an uncovered edge, removing all hit edges and minimizing
one plus the remaining cost gives their exact cover sizes. Add
these indicator covers to the stage-61 fractional vector. Any
set containing edges of two components gets mass at least two,
and within each component the inequalities already hold.
This yields the final column. **At prime 127 crossing edges
improve the certificate optimum by at least 44**, but even the
optimal joint bound 764 falls five short of the existing profile.
The local calculation gives no upper bound on the integer cover
number from its fractional mass.

## 3. Conditional density calculations

For each block of 256 heights we searched several stages of
the run with largest summed difference and selected additional
runs containing primes 59, 61, 67, 71, 79 or 97. From 295 trials
we retained [154 strictly improving families](../code/runs_weights.tsv).
The headers give prime, height, rank and row count. The rows
give a weight followed by the vertices. All integer charges
are rechecked. The raw rank increments sum to 1,257 before
propagation. We transport the families together with the 45
previous prime-127 families across stages 29 through 127 and
every integer height in the interval, reserving their loads and
spending unused capacity on individual edges as in [the earlier
transport](p127.md). Every resulting bound is at most the optimum in
section 2. Sets extending outside a smaller graph can be intersected
with its vertices without losing any contained edge. This can only
reduce the maximum load.

Apply [the fixed block transfers](blocks.md#4-conditional-replay)
using the wider loss profile's regular samples and fixed child
ranks. This improves 3,207 regular samples, including 2,443
previously unchanged points. Merge the resulting anchors by
maximum with the previous wider anchors and run the forward
integration. The [stage totals](../code/runs_actual.tsv) give
a conditional upper bound of **0.828122588268078** for the
limsup of $f(N)/N$. The gain is at least 0.100524860 per million.
The target 0.827495987423160 is still 626.600844918 per million
away. The imported rank assumptions and [exterior credits](sweep.md#5-result-and-remaining-obstacle)
remain in force.

## 4. A limitation valid for arbitrary one-hit and two-hit families

Fix the baseline of section 3. Allow any certificates from
section 2 at **every integer height from 1782 through 8191 and
every prime from 29 through 127**. Take their maximum at each
location. Then use exactly the same local closure, merge and
forward integration as in section 3. Even allowing every such
input, the [comparison](../code/runs_fraction.tsv) gives a method
floor of **0.828108791367845**. This misses the target by
612.803944685 per million.

To prove this, use [101 fractional vectors](../code/runs_vectors.tsv)
for prime 127 at heights $1791+64j$ for $0\le j\le100$.
Each header gives height and number of entries. Vertex weights
are in millionths. The [checker](../code/runs_fraction.py)
verifies the single and triple inequalities from section 2 at
every endpoint. The same vector works on any earlier stage
and smaller height. Keep only the coordinates on vertices of
the remaining edges. Indeed each required inequality has a
witness consisting of one edge, two disjoint edges or three
edges, all of whose vertices survive. The verifier records
each vertex's first incident height and sums the weights whose
first height has arrived. Minimize the upward-rounded mass over
all eligible vectors. Also minimize with any available integer
cover bound, since $L_p(h)\le T_p(h)$.

These bounds dominate every permitted input before the local
closure. Each closure move takes a maximum with a rank plus a
fixed quantity, including the fixed scaled child data or the
negative cost of a cover of newly introduced edges. Hence the
stationary comparison dominates any sequence of those moves.
The previous off-grid anchors enter only in the subsequent merge.
The [telescoping argument](minimum.md#3-how-much-could-exact-small-ranks-contribute)
orders the integrated totals despite possible decreases at
individual stages. All method floors allow $670\cdot63000000/10^{24}$
for downward rounding before rounding the floor down again.

This limitation permits unrestricted choice of weights and one
ceiling per family before closure. It does not cover using
the resulting rounded inequalities as new constraints inside
a second weighted family. It gives no lower bound for the
actual density.

## 5. What remains possible for other kinds of certificate?

The same comparison with integer cover estimates alone tests
arbitrary valid rank inputs. In each row also grant all [2,369
lost transitions](lost.md) from the previous study, including
those below prime 59. The first union contains 27,151 locations.
The next two contain 96,818 each.

| Additional locations and cover estimates | Method floor |
|---|---:|
| [Unchanged runs](../code/runs_runs.tsv), previous estimates | 0.827469975637279 |
| [Every integer height](../code/runs_all.tsv) at 59 through 127, previous estimates | 0.827466945501081 |
| [Every integer height](../code/runs_tight.tsv) at 59 through 127, refined estimates | 0.827471456962353 |

Here every integer height means 1782 through 8191. For the
refinement use [3,053 stage-specific covers](../code/runs_covers.tsv)
with rows giving prime, height, size and vertices. At the listed
stage process edges through the endpoint by increasing largest
vertex. Whenever still uncovered, choose a vertex from the supplied
cover on that edge. Immediately before a choice at height $c$ the
selected set covers everything through $c-1$. Record that size
and the final size at the endpoint. Take suffix minima together
with the preceding upper estimates. The [code](../code/runs.py)
checks membership and all required hits during this process.

The refined comparison leaves 24.530460807 per million of
apparent room. Its inputs are upper estimates. Achievability
remains open.

## 6. Reproduction

Run `python3 code/runs_replay.py --table` from the problem
directory with assertions enabled. The local calculation alone
uses `python3 code/runs_local.py`. For complete regeneration use
the [shared-product command](shared.md#5-reproduction) with
`runs_replay.py` as the script. It checks the binary sample
inputs and all five new stage tables. We ran the new stages
from saved intermediates. We did not recertify all upstream inputs.

Optional SciPy searches use `runs_local_search.py` for section 2
and `runs_search.py` and `runs_fraction_search.py` with shards
0 through 3 concatenated in order for sections 3 and 4.
For each prime from 59 through 127 and primes 41, 43 and 53,
pipe `runs_seed.py P` into the C++17 build of `block_cover.cpp`
with arguments P and 75000, then prepend P to each output row.
The checkers do not depend on reproducing random or solver choices.
