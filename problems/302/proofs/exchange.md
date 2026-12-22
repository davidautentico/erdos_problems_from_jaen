# Changing minimum covers at small primes in Erdős 302

David Rosa · Research note developed with OpenAI Codex (GPT-6)

A reciprocal triple has distinct entries $x<y<z$ and $1/x=1/y+1/z$.
A cover meets each triple in the specified family. Write $\tau$ for
its minimum size and $f(N)$ for the maximum size of a triple-free
subset of $[1,N]$. Thus the full minimum on this interval is $N-f(N)$.

## 1. Changes forced by the primitive cutoff

Divide each triple by the gcd of its entries to obtain its primitive
shape. Let $H_p(N)$ consist of triples in $[1,N]$ whose shape has
no prime above $p$. For a cover $A_p$ of this family put
$e_p=|A_p|-\tau(H_p(N))$.

**Theorem.** For arbitrary such covers,
$$
 |A_3\setminus A_5|+e_3+2e_5\ \ge\ 4N/6075-O(1),
 \qquad
 |A_5\setminus A_{11}|+e_5+e_{11}\ \ge\ N/8085-O(1).
$$
In the second inequality the intermediate cutoff 7 can hide the
obstruction. On every block used in its proof both adjacent pairs
of families admit nested minima, yet the endpoint families do not.

**Proof.** For a comparison ending at $q$, partition integers by
the factor $d$ left after stripping primes through $q$. Each triple
lies in one block since the three entries have the same stripped
factor. After dividing by $d$ the vertices are the $q$-smooth numbers
through $h=\lfloor N/d\rfloor$. Retain the respective primitive
cutoffs, including common scales divisible by primes up to $q$.
Minima, excesses and directed set differences in cardinality all
add over these blocks.

For $q=5$ the finite calculation below gives the two minimum sizes
and the vertices in every first minimum and no second minimum.

| Heights | 3 | 5 | Forced out |
|---|---:|---:|---|
|135–149|9|11|60|
|150–161|10|12|60|
|162–179|10|13|36, 60|

In the last row forbidding both vertices in the first family raises
its minimum to 12. Thus missing $k$ listed vertices in the first
cover costs at least $k$ in first excess. If the second cover has
positive excess its doubled excess pays for the whole row. Otherwise
each listed vertex present in the first cover contributes to the
directed difference. In the last row the first minimum
$\{6,12,16,30,32,36,50,54,60,72\}$ extends to a second cover
by adding $\{10,15,20,48\}$. This gives zero directed loss and
second excess one, so doubling matters in that block.
Counting $d$ coprime to 30 by periods gives the coefficient
$$
 \frac4{15}\left(\frac1{135}+\frac1{162}-\frac2{180}\right)=\frac4{6075}.
$$

For $q=11$ take $112\le h<120$. The minima have these statistics.

| Primitive cutoff | Edges | Minimum | Number of minima |
|---|---:|---:|---:|
|5|46|13|333|
|7|60|14|207|
|11|65|15|18|

There are 63 nested pairs from 5 to 7 and 18 from 7 to 11.
Every first minimum meets $\{9,24\}$ and every last minimum avoids
both. Either an excess pays one unit or the difference does.
The coprime density for 2310 gives
$(16/77)(1/112-1/120)=1/8085$, proving the theorem.

For example, start with the first minimum
$\{6,9,12,16,18,20,28,30,32,33,36,40,42\}$.
Remove 9 and add 8, 10 and 84 to obtain a last minimum. The new
edges alone have minimum 8. Holding the original minimum fixed,
the least number of additions is 3, 4, 5 or 6 for respectively
124, 152, 53 or 4 of the 333 choices. Allowing replacement reduces
the best net cost from 3 to 2.

**Finite verification.** [The enumeration](../code/nesting.py) uses
$x<h/2$, $x<y<2x$ and $z=xy/(y-x)$, testing integrality and smoothness.
It checks equal edge lists at the endpoints of each interval
(splitting also at 144 and 160), which suffices by inclusion.
For any nonempty family choose an edge and branch over its vertices.
Choosing $v$ costs one and deletes all edges containing $v$. This
exhausts the minima because any minimum contains a vertex of the
edge and the remainder must be optimal for that branch. The empty
family has just the empty minimum. Keep the cheapest branches and
take the intersection and union of their optimal sets, adjoining
the chosen vertex within each branch first. For the second example
retain the actual sets and deduplicate. To forbid vertices delete
them from each edge, and to require them pay for them and delete
the hit edges. No edge becomes empty in the forbidding test.

**Further blocks.** Allowing larger penalties gives
$$
 |A_3\setminus A_5|+3(e_3+e_5)\ge 203N/194400-O(1).
$$
Indeed at heights 324–359 the minimum sizes are 15 and 18.
At 360–383 they are 16 and 19. In both ranges each of 12, 32
and 144 is compulsory for the first minimum and forbidden for the
second. Thus the loss is at least three for minima and a single
excess suffices otherwise. Adding $(4/15)3(1/324-1/384)$ to
$4/6075$ gives the result.

The same script splits the last range again at 375. For each of
the three vertices it checks the first minimum increases if the
vertex is forbidden, and the second minimum stays unchanged on
deleting all edges incident to it, so requiring it costs one extra.
Here only sizes are needed. The routine solver encodes remaining
edges by a bit mask. When branching on an edge, a degree-one vertex
can be omitted from the choices if another vertex on that edge
has higher degree, by replacing the former with the latter.
If all degrees there are one, pay one and delete that edge.
These reductions preserve minimum size and are used only for
these size tests.

## 2. A computable upper bound for a net increase

Use the stage graphs $G_j(h)$ of [the joint calculation](joint-prices.md)
with all entries smooth through the current prime. Unlike section 1,
the vertex set now grows at each prime. The quantity needed to
project a lower bound backwards is an upper bound on
$$
 \tau(G_j(h))-\tau(G_{j-1}(h)).
$$
The minimum cover size of the new edges is one such bound. We can
also exploit replacements in an earlier minimum. The stage graphs themselves have the following
examples, checked by the same enumeration.

| Prime added | Height | Earlier and later minima | New edges alone | Additions to any earlier minimum | Net increase |
|---|---:|---|---:|---:|---:|
|5|162|7 and 13|8|7|6|
|7|175|13 and 19|10|7|6|

In the first row both earlier minima contain 36, excluded from every
later minimum. In the second all five earlier minima contain 96,
again excluded later. The following sufficient rule targets the
simpler case of rearranging an earlier minimum at zero cost. It need
not attain the exact net increase in either example.

Fix a stage prime $5\le p<773$ and let the old graph be the preceding
stage. For each new edge with maximum $c$, take its entry $x$ prime
to $p$ if there is one. There is at most one by the primitive formula
$(uv,u(u+v),v(u+v))$ with coprime $u<v$. If the scale is divisible
by $p$ there is none.

Start the edge at $c$ unless the following rule delays it. At height
$c$ look for an old edge $\{x,y,z\}$ with $y,z$ of degree one and
either $x$ of degree at least two or $x<\min(y,z)$. Its expiry is
the first height where either leaf has another old incidence, using
$X+1$ beyond $X=63000000$. Delay to the latest expiry among witnesses.

At any fixed height $h$, for each distinct $x$ of a present but
delayed edge select a still valid witness. Its two leaves have
degree one. Neither can be another selected center, since that
would require the same edge with another orientation. If the
center has degree one the smallest vertex is the only eligible
orientation, and if it has higher degree it cannot be a leaf.
Thus the selected pairs of leaves are disjoint and avoid all
centers. In an old minimum insert every missing center in place
of one selected leaf on its witness. Each replacement preserves
coverage, so the resulting minimum hits every delayed edge.
Adding a cover of the edges already started proves the bound.
This argument can choose a fresh minimum at each height and stage.

[The program](../code/exchange.cpp) stores the two earliest old
incidence heights with multiplicity. While inserting an old edge it
records a potential orientation only if neither leaf has an earlier
or equal incidence already stored. A rejected orientation can never
work. The second heights after completing the old graph determine
the actual expiries. All new edges enter the next old graph at
their true maxima.

Order the residual edges by start, largest entry, then smallest.
For an uncovered edge select the vertex with most later occurrences
through $X$, breaking ties towards smaller entries. In a second run
discard selected vertices having no private edge, meaning an edge
hit by that vertex alone. Recheck before each deletion since a
previous deletion may have created private edges. The residual
prefixes increase under inclusion, so the minimum of all sampled
costs from a given sample onwards still bounds its price.

## 3. Integrated comparison

Assume the same finite rank profiles and packing hypotheses as
[sections 2–3 of the joint calculation](joint-prices.md#2-a-joint-projection-on-the-public-profiles).
The historical payment archives for iterations 14 and 17 and
the inherited global coefficient are unused. Both runs keep the
same 1314 intervals, the original singleton prices and exact
small-copy substitutions. For the 134 primes from 5 through 769
both runs additionally allow trimming without delays. Only the
exchange run also takes the minimum with both delayed prices.
[The reverse pass](../code/joinpass.cpp) subtracts each applicable
price from the source bound, takes maxima at its destination and
carries bounds to subsequent sample heights. It uses numerical
rank inequalities, so the chosen minima need never agree across
different arcs.

Among 118056697 new edges in these stages, 2526 were delayed.
Of 3483506 projected samples improving the two-sweep floor, 11475
beat the trimmed control. The sum of differences was 55153 and
the maximum 42. Every strict improvement was at prime 43 or later.
With $g$ the running maximum of those differences over all stages
through height $h$, extended constantly after the final sample,
the [forward majorant](joint-prices.md#3-forward-closure-and-an-upper-bound-on-the-joint-benefit)
with 43 replacing 173 bounds the exchange benefit by
$$
 \prod_{p<43}(1-1/p)\sum_{h\ge1}\frac{g(h)-g(h-1)}h
 \le 0.000144393745205.
$$
This bound applies only to these projections and the specified
forward closure. Even this generous allowance falls short of
the gap from the control to the target.

The earlier [obstruction at 773](joint-prices.md#4-a-limitation-even-with-optimal-joint-covers)
also holds for exact net prices when its early stages are frozen.
Indeed $G_j$ contains $G_i$ and for each $i<k\le j$ the copy
$p_k G_k(\lfloor h/p_k\rfloor)$ on vertices with largest prime
$p_k$. All these families have disjoint supports. Hence the net
price is at least the sum of those child minima, the only lower
bound used there. Our actual comparison allows early changes.

For the numerical comparison, apply the same forward split and
height closure to both projected profiles. As in the previous
calculation, at each stage integrate only the excess over the split
using weights $1/(h(h+1))$, multiply by the coprime density before
this prime and sum. There is no excess above $X$. The external
credits are unchanged. Each constant-height interval is rounded
down to units of $10^{-24}$, so for a difference of integrated
profiles subtract a further $670X/10^{24}$ to cover rounding of
the subtrahend. [The table](../code/exchange.tsv) gives prime,
two-sweep reference, trimmed control and exchange sums in these
units before multiplication by the coprime densities.

| Calculation | Conditional upper ceiling for $\limsup f(N)/N$ |
|---|---:|
| Previous joint intervals | 0.828173542945073 |
| Trimmed control | 0.828173444672132 |
| With exchanges | **0.828173418368533** |

The integrated exchange gain over the trimmed control is at least
0.026303556 per million after the rounding allowance. The difference
of the previous and current rounded ceilings is 0.124576540 per
million. The target 0.827495987423160 is still 677.430945373 per
million below the new ceiling. The changes of minima in section 1
are structural constraints and earn no independent density credit.

## 4. Replay

Use Python 3.10 or later and run from the problem directory with
assertions enabled. The first command verifies the finite examples
independently of the imported data. The second checks the table
arithmetic against the baseline. For full reconstruction use the
[earlier files and frontier executable](overlap.md#5-replaying-the-reconstruction)
and a compiler supporting 32-bit int and 128-bit arithmetic.

~~~sh
python3 code/nesting.py
python3 code/exchange.py --table
for x in prices sweep project joint joinpass exchange; do
    c++ -O3 -std=c++17 code/$x.cpp -o /tmp/$x-302
done
python3 code/exchange.py /tmp/prices-302 /tmp/sweep-302 /tmp/project-302 /tmp/joint-302 /tmp/joinpass-302 /tmp/frontier302 inputs302 inputs302/koch.zip inputs302/mass.cells.xz /tmp/exchange-302
~~~

[The replay](../code/exchange.py) checks all three price streams for
monotonicity and compares them with exact net increases through height
96, then checks the envelope and the integrated rows. For this run
we reused the previous intermediate files and ran the new stages
separately. The small checks do not independently certify all the
large covers or the imported rank hypotheses.
