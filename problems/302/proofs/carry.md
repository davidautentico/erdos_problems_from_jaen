# Carrying reciprocal triple constraints past 719

David Rosa · Erdős 302 · Developed with OpenAI Codex (GPT-6)

We study $N-f(N)$, the minimum number of omissions needed to hit
every triple $a<b<c\le N$ with $1/a=1/b+1/c$.
All statements about numerical ceilings for $\limsup f(N)/N$
use the [previous rank and exterior assumptions](sweep.md#3-two-sweeps-with-reverse-updates).
The cutoff difference in section 1 is independent of those assumptions.

## 1. What is forced after 719

Use primes in the order $3,2,5,7,\ldots,5003$, with $p_s=719$
and $p_J=5003$. On integers through $h$ supported on the first $j$
primes, let $\tau_j(h)$ be the minimum cover size. As in the
[earlier proof](crossings.md#3-an-unconditional-difference-of-densities),
$\beta_j$ denotes the limiting minimum cover density if we require
only the entries after removing their common gcd to have this support.
Write $\rho_j=\prod_{k\le j}(1-1/p_k)$ and
$I(g)=\sum_{h\ge1}g(h)/(h(h+1))$ for functions vanishing at zero.
We have $\beta_j=\rho_j I(\tau_j)$ and
$I(g(\lfloor\cdot/p\rfloor))=I(g)/p$.

For $2\le i<j$ keep the base through prime $p_i$ together and
group the other numbers by largest prime. The child for $p_k$ is
the stage $k$ graph at height $\lfloor h/p_k\rfloor$ multiplied
by $p_k$. A [row](../code/carry.tsv) $(a,p,l,r,x,y,z)$ selects
the edge $\{x,y,z\}$ when $p_i<a$, $p\le p_j$ and $l\le h<r$.
Here $p$ is its largest prime. Let $M_{i,j}(h)$ be the exact
minimum cover number of these selected edges. Then
$$
 \tau_j(h)\ge \tau_i(h)+\sum_{i<k\le j}\tau_k(\lfloor h/p_k\rfloor)
                    +M_{i,j}(h).
$$
Indeed in each child the selected endpoints are disjoint from a
subgraph retaining the full child rank. In the base they are
isolated. In a scaled child we may also truncate just before the
first edge touching any selected endpoint when the rank has stayed
constant since then. Thus every cover pays all the child ranks
outside the selected endpoints and must still cover the crossings.

The [divisor checker](../code/band_check.cpp) tests these conditions
individually as in [the finite proof](crossings.md#2-finite-checks).
Without a rank file it shortens intervals at the first scaled child
contact. For this isolation version no external rank values enter.
With the pinned table of $f(h)$ through 1781 it verifies the longer
intervals. Completeness of the search is unnecessary. The extended
list has 252426 rows, of which 231670 have $p>719$.

Set $A_j=I(M_{s,j})$, with $A_s=0$. At each height the true
single-split corrections through $j$ starting after $s$ sum to at
least $M_{s,j}$. Integration against the decreasing prime weights
and summation by parts give
$$
 \beta_J-\beta_s\ge \sum_{j=s+1}^J \rho_{j-1}(A_j-A_{j-1}).
$$
An edge insertion increases a cover number by zero or one.
[Direct integration](../code/late.cpp) sums the changes at fixed
base 719 on the intervals where they equal one. On $[l,r)$ this
contributes $1/l-1/r$, rounding each signed term down to units of
$10^{-24}$. Adding one unit per term bounds the rounding error.
Both endpoints give the same floors.

* Isolation alone gives **$\beta_J-\beta_s\ge0.000227811264574$**.
* With the finite ranks the corresponding estimate is 0.000227813432947.

This is a lower bound for the whole cutoff difference. Prior payments
can already account for part or all of it.

**A crossing that survives and one that overlaps.** Take base prime
683 and height 1031219, an original sample. The isolation version
through 727 gives exactly the following rows.

| Cut | Arrival | $x$ | $y$ | $z$ |
|---:|---:|---:|---:|---:|
|691|709|930086|477157|979838|
|701|719|957566|491077|1008038|
|691|727|905210|476185|1004714|
|709|727|979838|502357|1030886|

The first two cost two before 727. The third is disjoint from
both, so three omissions are necessary. Choosing 979838 for the
first also covers the fourth, so three suffice. Restarting at base
719 discards both late rows because their cuts are at most 719.

## 2. Simultaneous computation for all bases

Process the rows in order of increasing stage, breaking ties in file
order. For each insertion find the boxes of heights and base indices
where the cover number increases. Begin with the full interval and
all eligible bases. In the edge intersection graph, explore the
component containing the inserted edge among it and earlier active
rows. Ignore neighbours absent throughout the box. If a neighbour
is present in only part of the box, split at a boundary of its
height interval or base range and restart on both parts. Each split
strictly shrinks the two integer boxes. Otherwise the component is
constant and all other components cancel. Compute the minimum with
and without the inserted edge by trying each vertex of one remaining
edge and deleting all edges hit, recursively. The largest component
encountered on the extended list has 20 edges.

For the forward calculation write $V_j(h)$ for the updated profile
and $C_j(h)=\sum_{2<k\le j} V_k(\lfloor h/p_k\rfloor)$.
At each sampled height store $V_i-C_i$ when stage $i$ completes.
Every unit increase above adds one to the scores of the indicated
bases at the indicated heights. Thus just before finishing stage $j$
the score of base $i$ is $V_i-C_i+M_{i,j}$. Add $C_j$ to the best
score, using the current stage at a smaller height for its last term.
This gives the maximum of the joint candidates. [The implementation](../code/carry.hpp)
uses opposite signs at the two height endpoints and range additions
by differences on base indices. The other candidates are the fixed
floors, projections, preceding height and ordinary split as in the
[preceding calculation](crossings.md#4-conditional-reconstruction).
Use exactly the previous 89820 samples, and the ordinary split alone
above $X=63000000$. Induction in stage and height proves validity.

[A separate audit](../code/carry_check.cpp) groups all rows by
connected components without any height or base restrictions. Within
each component it partitions heights and bases at every boundary
and solves each active prefix using memoized branching. Comparing
successive differences in stage, height and base checks the rectangle
updates. On the extended list the two computations agree at all
1658954 keys from 160336 static components.

## 3. A limitation even if all later crossing heights are used

Let $U$ be the previous extended-rank calculation ending its joint
transfers at 719. Freeze stages through $s$, all floors and
projections and the exterior. Allow all the new joint candidates
at **every integer height** through $X$. The first late row
starts at $H=271943$, so below that height only old rows can be
carried across a late split.
Allow the same monotonicity and ordinary splits as before, with
ordinary split alone above $X$.

For $k>s$ let $n_k(h)$ count **all** rows for $p_k$ active in height,
ignoring the base condition and all shared vertices. Set $F_s=0$ and
$$
 F_j(h)=\max_{0\le t\le h}\{F_{j-1}(t)+n_j(t)\}.
$$
This bounds the number that can accumulate along nondecreasing
heights even with separate credit for every late row. In particular
$F_j(h)-F_i(h)\ge\sum_{i<k\le j}n_k(h)$ for $s\le i<j$.
The [chain calculation](../code/chain.cpp) need only visit the sorted
distinct left endpoints of late rows. By induction between these
endpoints $F_{j-1}$ is constant and $n_j$ can only fall.

A transfer from $i<s$ needs an allowance for the old edges too.
At a sampled height $h$,
$$
 U_i(h)+\sum_{i<k\le s}U_k(\lfloor h/p_k\rfloor)+M_{i,s}(h)
 \le U_s(h).
$$
For $g<h<b$ between consecutive samples and $h\ge H$, use the
same inequality at $b$. The rank terms on the left are
nondecreasing. To cover the earlier edges at $h$ we need add at
most one per old row ending in $(h,b]$ to a cover at $b$. Hence
the excess over $U_s(h)$ is bounded by
$$
 U_s(b)-U_s(g)+\#\{\text{old rows ending in }(t,b]\},
 \qquad t=\max(g+1,H).
$$
Charge this value from $t$ if $t<b$. Past the last sample charge
all old rows still unexpired at the next height, using the ordinary
splits for the rank terms.

For $h<H$ compute the positive part of the maximum excess of the
joint candidate over the stage $s$ profile over all $2\le i<s$ directly. Insert all these
heights into a second copy of the score calculation, accepting
joint candidates only at the original samples. Thus every $U_i$
stays unchanged. At stage $s$ compare the best joint candidate
with $U_s(h)$ at each extra height. Keep the running records of
positive excess with a final copy of the last value at $H$.
Let $E$ be the running maximum of these charges, the interpolation
charges above, and zero. On the original grid alone take $E=0$.

For $j\le s$ put $D_j=0$. For $j>s$ define
$$
 D_j(h)=E(h)+F_j(h)+\sum_{s<k\le j}D_k(\lfloor h/p_k\rfloor),
 \qquad D_j(0)=0.
$$
This is well defined and nondecreasing in height by induction.
The enhanced rank at stage $j$ exceeds $U_j$ by at most $D_j$.
For a joint transfer from $i\ge s$, compare with the ordinary
splits iterated in $U$. The extra terms are bounded by $D_i(h)$,
the scaled increases for $i<k\le j$, and the sum of late row counts
over these stages. Their sum is at most $D_j(h)$. For $i<s$ cover
the old crossings first and pay one per active late row. Apply
the bound with $E$ through stage $s$ and then the same argument
from $s$. This handles joint transfers, and also the ordinary
split by dropping the extra crossing cost. Monotonicity, unchanged
anchors and maxima preserve the majorant. Above $X$ it continues
to dominate by the ordinary split inequality.

Subtract consecutive recurrences and integrate. The result is
$$
 \rho_J I(D_J)=\rho_s I(E)+
 \sum_{j=s+1}^J\rho_{j-1}\{I(F_j)-I(F_{j-1})\}.
$$
The integrals converge by successive geometric expansion of the
scaled terms since $E,F_j$ are bounded. For the second sum use
$\sum_h (F_j(h)-F_j(h-1))/h$, rounding each term up to units of
$10^{-24}$. This is safe because after summation by parts all
coefficients of individual integrals are positive. Use the same
rounding for the jumps of $E$.

[The 719 samples](../code/prefix719.tsv) agree between runs.
The [early audit](../code/gaps719.tsv) reports zero throughout
$1\le h<H$. Simple interpolation all the way down to height one
would have given an allowance above 803 per million.

| Contribution to the upper allowance | Per million, rounded up |
|---|---:|
| Weighted [chain terms](../code/chain.tsv) | 570.944758877 |
| $\rho_s I(E)$ | 39.186467692 |
| Total from unrounded terms | **610.131226568** |

The earlier numerical ceiling is 0.828164022074132. Use the exact
weighted sum of the stored [earlier corrections](../code/crossings.tsv)
in the last column, allow another $670X/10^{24}$ for downward
rounding, and keep the same [exterior credits](sweep.md#5-result-and-remaining-obstacle).
Subtracting the allowance above and rounding down yields the
following limitation on the method.

**With stages through 719, external anchors and exterior credits
fixed as above, even adding every specified joint transfer at every
height through $X$ cannot certify an upper ceiling below
0.827553890847521.** This exceeds the target 0.827495987423160.
The limitation is on this recurrence. It gives no lower bound for
the true limiting density. New row families, changed earlier ranks
or new reverse transfers could fall outside the comparison.

## 4. Propagated result

The [stage table](../code/propagated.tsv) contains the prime,
reference correction and new correction. As in the previous
calculation each correction integrates
$V_j(h)-V_{j-1}(h)-V_j(\lfloor h/p_j\rfloor)$ in units of
$10^{-24}$, rounding down per constant interval. Sum with weights
$\rho_{j-1}$. These corrections telescope after integration even
though the individual differences of lower profiles need not
lower-bound the corresponding true differences.

| Last stage using joint crossings | Internal floor | Conditional upper ceiling |
|---|---:|---:|
| 719 | 0.171595914341942 | 0.828164022074132 |
| 5003 | 0.171636606225569 | **0.828123330190505** |

The difference of integrated estimates through 997 is about
18.707987 per million and through 2999 about 44.059694. At 4999
it is 40.757384. The final stage reduces it to about 40.691884.
Since both downward rounding errors lie between zero and
$670X/10^{24}$, subtracting this allowance once gives a gain of
at least **40.691883585 per million**. The remaining gap to
0.827495987423160 is 627.342767345 per million. This improves the
separate reconstruction. The [earlier conditional calculation](frontier.md)
using the inherited coefficient still gives a smaller ceiling.


## 5. Reproduction

From the problem directory with assertions enabled, Python 3.10+
and C++17 with 128-bit integer support, run

~~~sh
for x in band_check late chain carry_check; do
    c++ -O3 -std=c++17 code/$x.cpp -o /tmp/$x-302
done
python3 code/carry.py /tmp/band_check-302 /tmp/late-302 /tmp/chain-302
/tmp/carry_check-302 code/carry.tsv
/tmp/band_check-302 < code/carry.tsv > /tmp/isolated-302
/tmp/carry_check-302 /tmp/isolated-302
~~~

This verifies the isolation result, the cover updates and the chain
table. For the other numerical claims this checks arithmetic on
stored data, including the early audit record. Full replay requires
the [earlier inputs and frontier binary](overlap.md#5-replaying-the-reconstruction).

~~~sh
for x in bands prices sweep project joint joinpass exchange release check_release; do
    c++ -O3 -std=c++17 code/$x.cpp -o /tmp/$x-302
done
python3 code/carry.py /tmp/band_check-302 /tmp/late-302 /tmp/chain-302 /tmp/bands-302 /tmp/prices-302 /tmp/sweep-302 /tmp/project-302 /tmp/joint-302 /tmp/joinpass-302 /tmp/frontier302 inputs302 inputs302/koch.zip inputs302/mass.cells.xz /tmp/exchange-302 /tmp/release-302 /tmp/check_release-302
~~~

[The driver](../code/carry.py) in full mode regenerates the list,
checks the intervals with the pinned finite ranks, recomputes
the early audit and runs through 5003. In this experiment we
executed the new stages separately using saved intermediate files.
No independent verification of the imported ranks is claimed.
