# Removing vertices while covering several new triples in Erdős 302

David Rosa · Developed with OpenAI Codex (GPT-6)

Let $f(N)$ be the largest size of a subset of $[1,N]$ containing no
distinct $x<y<z$ with $1/x=1/y+1/z$. The minimum size of a cover
meeting all such triples is $N-f(N)$. This note uses the same
[finite rank and exterior packing assumptions](sweep.md#3-two-sweeps-with-reverse-updates)
as the preceding [projection experiment](exchange.md#3-integrated-comparison).
It does not use either historical archive for iterations 14 and 17.

Two separate results explain the design and limits of the calculation.

* [The exact cost of choosing the new cover first](surcharge.md)
  gives a budget curve for primitive cutoffs 3 and 5, plus explicit
  replacements achieving net cost six in both stage examples.
* [The obstruction from prime 727](drawdown.md) permits even exact
  net prices and arbitrary consecutive stage deletions, with earlier
  stages frozen. The calculation here changes earlier stages.

## 1. Removing members of an unknown old minimum

In the stage graphs, let $A$ be the old edges and $B$ the new edges.
For any cover $S$ of $B$, mark all vertices whose every incident
edge in $A$ meets $S$. Let $\mathcal M$ be a matching of edges of $A$
contained entirely in the marked set. Then
$$
 \tau(A\cup B)-\tau(A)\le |S|-|\mathcal M|.
$$
Indeed, remove from any old minimum all vertices on the matching.
At least one is removed per edge by disjointness. Adding $S$ restores
coverage of every affected edge and covers all new edges.
The statement still holds if a removed vertex is subsequently added
back. More generally the minimum cover size of the old edges induced
on the marked set can replace the matching size by the same argument.

At height 540, adding prime 5 to the 3-smooth graph, take
$$
 S=\{6,20,30,40,45,60,80,90,100,108,120,144,150,162,180,192,240,360\}.
$$
The two old edges $(81,108,324)$ and $(162,243,486)$ qualify.
For example 81 also occurs on $(54,81,162)$ and 324 on
$(108,162,324)$. Both edges meet $S$ even though 81 and 324
are not leaves. The vertex 108 hits four new triples. This gives
a price at most 16. The [small check](../code/rotation.py) tests
the edges directly. No optimality is claimed here.

[The static search](../code/release.cpp) runs at sample heights
$p(p+1)/2\le h\le50000$ for prime additions $5\le p\le317$.
Select the vertex on most uncovered new edges, breaking ties towards
smaller vertices, until all new edges are covered. In selection order
drop any vertex whose deletion preserves coverage. In the retained
order, for each selected vertex seek a disjoint qualifying old edge
incident to it, taking the first by maximum then minimum entry.
Recheck the matching at each height even if the new list is unchanged.
Both the full cost and the discounted cost are used only at the tested
height. A price involving removals from the old graph need not be
monotone.

The 141269 tests gave 21479 positive discounts with 25222 matched
edges in total. In 3182 cases the selected vertex used to find the
matched edge was incident to multiple new triples. These counts
include repetitions across heights. A [separate verifier](../code/check_release.cpp)
uses $(y-x)(z-x)=x^2$ to enumerate triples from divisors, verifies
every selected cover, tests the old edges and all incidences of their
vertices, and checks disjointness. The witness file is regenerated
during replay.

## 2. Replacing vertices within the new cover

The [streaming search](../code/exchange.cpp) extends the previous
two-leaf delays and redundant-vertex deletion to all 668 primes
from 5 through 5003. It enumerates 174752680 new triples through
$X=63000000$, with 16041 delays. We use both immediate and delayed
orders. The old proof applies without the previous restriction to
primes below 773.

An active edge is private if exactly one selected vertex hits it.
When an uncovered triple arrives, score each candidate vertex by
looking back at its last 32 active incidences, or all if fewer.
Count private triples among these whose owner has just one private
triple in the whole active list. Each such owner could individually
be removed after the candidate is added. Choose the largest score,
breaking ties by most later incidences and then by smaller vertex.

Maintain exact private counts. Upon adding a vertex, queue owners
losing their last private triple. Remove a queued owner only if its
count is still zero when visited. An earlier removal can give another
owner a new private triple. The score therefore guides selection
only. Actual deletions preserve coverage inductively. Take suffix
minima of these cover sizes on the sample grid because the residual
lists in each order are nested. The old cover used to justify
delays may change with height.

Across the two orders there were 6241503 insertions removing at
least one previous selection, including 156045 removing two or more.
These are algorithmic counts, with no density interpretation.

## 3. What survives projection

Use the [previous joint intervals](joint-prices.md#2-a-joint-projection-on-the-public-profiles)
and original single-prime prices in both runs. The control also
allows the two-leaf and trimming rules across all stages, plus the
undiscounted static covers. The combined run adds both the matching
discounts and the scores of section 2. At each sample subtract
the best applicable price for each allowed reverse transfer.
[The descending pass](../code/joinpass.cpp) carries improved bounds
to later heights. The combined run improves the original two-sweep
floor at 3960383 samples. At 3892528 it beats this control.

A third projection disables only the matching discounts. Relative
to it the combined projection gains exactly one at 195 samples,
all at eight primes between 241 and 281 and heights 44603 to 45824.
The [forward comparison](joint-prices.md#3-forward-closure-and-an-upper-bound-on-the-joint-benefit)
with prime 241 and $g(h)={\bf1}_{h\ge44603}$ therefore bounds the
effect of the matching discounts alone after forward closure by
$$
 \frac1{44603}\prod_{p<241}(1-1/p)\le0.000002268334434.
$$
This bounds the effect of this particular list of discounts with
the other prices held fixed.

For control and combined runs, take the forward maximum of the
two-sweep floor, the projected anchors, the preceding height and
the ordinary split. Above $X$ use the split alone. Use the same
[interval integration and rounding](exchange.md#3-integrated-comparison)
and exterior credits as before. [The table](../code/rotation.tsv)
records prime, two-sweep reference, control and combined correction
sums before the coprime-density factors in units of $10^{-24}$.

| Calculation | Conditional upper ceiling for $\limsup f(N)/N$ |
|---|---:|
| Previous exchanges below 773 | 0.828173418368533 |
| Expanded control | 0.828170253606722 |
| Combined | **0.828168401685621** |

The difference of the previous and combined rounded ceilings is
5.016682912 per million. The combined improvement over the expanded
control is at least 1.851921057 per million, allowing $670X/10^{24}$
for rounding the subtrahend. The target 0.827495987423160 is still
672.414262461 per million below the new ceiling. The
[727 limitation](drawdown.md#4-keeping-the-gains-already-achieved-below-727)
applies even after retaining the combined gains below that prime.

**Separate integration of the matching discounts.** Run the same
forward closure on the third projection, with scores active and the
old-edge discounts disabled. All 670 reference and control correction
sums match. The [difference table](../code/attribution.tsv) lists
the 81 nonzero differences of combined minus undiscounted correction
sums, before weighting. They can be negative locally because an
improved child reduces the amount still payable at a later stage.

Summing with the preceding coprime densities, the extra integrated
omission mass from the matching discounts is between **0.000189448
and 0.000189456 per million**. Each pair of downward-rounded sums
has an absolute difference error at most $X/10^{24}$ since both
rounding errors lie in the same interval of that length. Weight
these allowances by the same densities and round outwards.
This comparison introduces the matching discounts last. It measures
their contribution given the other prices, including the scores.
The gain beyond control before introducing the discounts is at least
$1.851921057-0.000189456=1.851731601$ per million.

## 4. Replay

From the problem directory with assertions enabled, Python 3.10+
and a C++17 compiler with 32-bit int and 128-bit integer support,
run the following short checks.

~~~sh
python3 code/surcharge.py
python3 code/drawdown.py --table
python3 code/rotation.py --table
python3 code/attribution.py --table
~~~

For full reconstruction use the [previous input files and frontier executable](overlap.md#5-replaying-the-reconstruction).

~~~sh
for x in prices sweep project joint joinpass exchange release check_release; do
    c++ -O3 -std=c++17 code/$x.cpp -o /tmp/$x-302
done
python3 code/rotation.py --attribute /tmp/prices-302 /tmp/sweep-302 /tmp/project-302 /tmp/joint-302 /tmp/joinpass-302 /tmp/frontier302 inputs302 inputs302/koch.zip inputs302/mass.cells.xz /tmp/exchange-302 /tmp/release-302 /tmp/check_release-302
~~~

The optional flag --attribute repeats the forward integration for
the third projection and [checks all differences](../code/attribution.py).
[The driver](../code/rotation.py) also checks monotonicity of the five
streaming price streams, exact net lower tests through height 96,
both projections with and without matching discounts, and the
[727 table](../code/drawdown.tsv). For this experiment the new
stages were run separately using saved intermediate files.
The independent divisor check covers the static search. It does
not certify the streaming prices or verify the upstream rank inputs.
