# Reverse transfers from 5003 after carrying crossing constraints

David Rosa · Erdős 302 · Developed with OpenAI Codex (GPT-6)

Let $f(N)$ be the largest size of a subset of $[1,N]$ avoiding all
distinct $a<b<c$ with $1/a=1/b+1/c$. A cover is a set meeting all
these triples. Write $\tau_j(h)$ for the minimum cover size on
numbers through $h$ supported on the first $j$ primes in the order
$3,2,5,7,\ldots,5003$. Denote the last index by $J$ and set
$X=63000000$. All height functions vanish at zero. We retain the
[rank and packing assumptions](sweep.md#3-two-sweeps-with-reverse-updates)
and the [same exterior credits](sweep.md#5-result-and-remaining-obstacle).
The comparison starts at the [carried profiles](carry.md) $U_j(h)$
with conditional ceiling 0.828123330190505.

## 1. Which sources pay for the earlier ranks?

A reverse arc $j\to i$ at height $h$ has cost $c_{ji}(h)$ bounding
$\tau_j(h)-\tau_i(h)$ from above. Subtracting it gives a lower
bound at $i$. Use the [aligned blocks](joint-prices.md),
[exchanges](exchange.md) and [multiple replacements](rotation.md)
at the same 69214 regular heights as in the earlier reverse pass.
No cost is extrapolated to a different height. The exact small
single-stage rule and the choice among alternative prices are
unchanged. Stage 1 has rank zero and receives no arcs.

Take the longest path in the acyclic graph of these reverse arcs
of weight $-c_{ji}$ and zero-weight edges to the next height in
the same stage. Initialize sources at the carried ranks $U$.
Use either stage $J$ alone or every stage. Visit stages in
decreasing order and heights in increasing order. Zero can be
retained throughout because prices are nonnegative. In the first
run, only after the propagation take the maximum with $U_i$ at
the receiving vertex. This prevents intermediate ranks from being
used as sources. Write $R_i$ for the resulting projected rank,
including the original rank. The [implementation](../code/joinpass.cpp)
computes both versions simultaneously.

For the forward closure include the new anchors $R$ in addition
to $U$, retaining the same forward rules. These are monotonicity,
ordinary splits and at the 89820 crossing samples all the candidates
$$
 V_i(h)+\sum_{i<k\le j} V_k(\lfloor h/p_k\rfloor)+M_{i,j}(h)
 \qquad(2\le i<j)
$$
from [the crossing proof](carry.md#1-what-is-forced-after-719).
Here $M$ is the fixed cover cost of selected crossings. Above
$X$ continue by the ordinary split alone. Pointwise maxima and
induction in stage and height justify the resulting lower ranks.

### The old prices give a fixed point

The [independent slack check](../code/slack.cpp) visits stages in
ascending order and checks $U_j(h)-U_i(h)\le c_{ji}(h)$ separately
for every arc and sample. For a singleton it checks the minimum
among the applicable price streams including the exact price where
available. It also checks monotonicity on the grid. [The table](../code/slack.tsv)
gives the source and destination primes, counts of equalities
and positive-price equalities, first positive-price equality height,
count and first height of equalities at or above the first possible
crossing of the least deleted prime, and the sum of the slacks
$c_{ji}-U_j+U_i$. Zero denotes no first height.

All $1314\cdot69214=90947196$ inequalities hold, with 12026405
equalities, 6995186 at positive prices. Thus the original reverse
pass gives no improvement, even starting at every stage. Since $U$
already satisfies all the forward rules, **arbitrarily many
interleavings of these same rules leave it unchanged**. This
conclusion holds with the old prices and the specified grids.

### A different price on the first crossing interval

For an added prime $p\ge5$ and $p(p+1)/2\le h<p^2$ put
$m=\lfloor h/p\rfloor$. The minimum cost to hit all the newly
introduced edges alone is exactly the minimum cover size on
$[1,m]$ for the unrestricted reciprocal triples together with
$$
 \{p-v,v\}\qquad (p/2<v\le m).
$$
Indeed, the edges divisible throughout by $p$ are copies of
unrestricted triples since $m<p$. In the primitive representation
$d(uv,u(u+v),v(u+v))$, $u<v$ coprime, the height forces $v<p$.
On a crossing, $p$ must divide $u+v$, so $u+v=p$ and $d=1$.
The nonmultiple $v(p-v)$ is unique to its crossing among the new
edges because this product strictly decreases on the upper half.
A cover using it can replace it by the endpoint $pv$ without
increasing its size. Dividing the remaining multiples by $p$ gives
the stated problem, and multiplying a solution back gives a cover.
This price bounds the increase in the full cover number from above.

For $p=67,m=43$ the ten disjoint pairs on $[24,43]$ and the
triples $(2,3,6),(4,5,20)$ force twelve. A cover of size twelve is
$$
 \{4,6,24,26,28,29,30,33,35,36,40,42\}.
$$
At $h=2898$ the carried ranks at 61 and 67 are 348 and 361.
The new price lifts the rank at 61 to at least 349.

[Local search](../code/pair_price.cpp) targets one less than the
largest observed rank difference at a sample in each band $(p,m)$,
then tries smaller budgets. It adds a vertex of an uncovered edge,
usually maximizing the number of uncovered edges hit, and removes
a different vertex of least current loss if over budget. We rely
only on the [explicit witnesses](../code/pair_price.tsv).
[The verifier](../code/pair_check.py) enumerates reciprocal triples
from divisors of the square of their smallest entry and checks every
pair. There are 2883 covers at 99 primes through 719. No optimality
of the search is required.

A path starting at **5003** works at $h=262312$. The carried rank
there is 38763. For primes $r>719$ we have $h<r(r+1)/2$ and
$\lfloor h/r\rfloor<r$. All new edges are divisible copies.
Summing the pinned unrestricted ranks at these scaled heights
costs 10120. This gives 28643 at prime 719. The certificate for
$(719,364)$ costs 64, leaving **28579 at prime 709**, where the
carried value was 28577.

### Where separate pair prices lose an omission

Consider a consecutive block of primes starting at $P\ge5$, with
$h<P^2$. For a subset $A$ of the products $v(p-v)$ from its
crossings, let $L_p(A)$ be the minimum cost of the same normalized
triple and pair problem at $p$ with the pairs whose products are in
$A$ dropped. Below $p(p+1)/2$ there are no pairs, and below $p$
the entire normalized problem is empty. The exact cost of covering the new edges of the entire
block alone is
$$
 \min_A\left(|A|+\sum_{p\ \mathrm{in\ block}}L_p(A)\right).
$$
Every multiple in layer $p$ is $pn$ with $n<P$. Both factors in
each crossing product are below $P$ because $p-v<v\le h/p<P$.
Thus those products are outside every layer, and the layers are
disjoint. Conditioning on the products selected in a cover now
gives the formula in both directions. Unshared products can be
left out of the minimization by replacing them by a pair endpoint.

For $266\le h<272$ the block $17,19$ costs exactly **11**.
The seven crossings for 17 and the five for 19 are individually
disjoint within each layer. Across layers the only collision is
$70=7\cdot10=5\cdot14$, so eleven of the crossings are disjoint.
A joint cover is
$$
 \{70\}\ \cup\ 17\{9,6,12,4,3,2\}\ \cup\ 19\{9,8,12,6\}.
$$
Using 70 in each separate cover gives the separate upper bounds
seven and five, proving exactness individually too.
[Direct enumeration](../code/pair_block.py) checks all six heights.
This example is independent of the imported data. We did not add
this block as an extra arc in the numerical comparison.

## 2. A bound before recomputing the forward closure

At each stage let $B_j(h)$ be the largest positive surplus
$R_i(t)-U_i(t)$ at any regular sample $t\le h$ and $2\le i\le j$,
or zero if none. Put
$$
 D_j(h)=B_j(h)+\sum_{2\le k\le j}D_k(\lfloor h/p_k\rfloor).
$$
These nondecreasing functions bound the gain $V_j-U_j$. Indeed
they cover all anchor increases. At an ordinary or joint split the
increase over the same candidate in $U$ is at most
$D_i(h)+\sum_{i<k\le j}D_k(\lfloor h/p_k\rfloor)\le D_j(h)$.
The original profiles already satisfy every such inequality.
This also covers the ordinary split at stage 2 with $D_1=0$.
Taking maxima and retaining preceding heights preserves the bound.

Write $I(g)=\sum_{h\ge1}g(h)/(h(h+1))$ and
$\rho_j=\prod_{k\le j}(1-1/p_k)$. Using the
[prime-stage identity](crossings.md#3-an-unconditional-difference-of-densities)
and subtracting consecutive recurrences gives
$$
 \rho_J I(D_J)=\sum_{j=2}^J \rho_{j-1}(I(B_j)-I(B_{j-1})).
$$
The integrals converge by geometric expansion of the scaled terms.
Each $I(B_j)$ is the sum of the jumps divided by their heights.
Rounding each term up to units of $10^{-24}$ bounds the displayed
quantity from above because summation by parts gives nonnegative
coefficients of the individual integrals. Stopping the sum at
stage 709 bounds the terminal gain if only anchors below prime
719 are introduced. In that case $B_j$ stays constant in stage
from 709 onward, though the scaled terms continue to propagate.

## 3. Several rounds with the same prices

We can charge a smaller surplus after allowing for improvements
already carried by scaled children. This also gives a way to bound
repeated backward and forward passes without computing each new
integer-height profile.

Start with $D^0=E^0=0$. In round $r$ use the same all-source reverse
pass with inputs $U+D^{r-1}$. Call the result $T^r$.
This is an upper comparison for the projected values because the
reverse map is monotone. These inputs need not be valid lower bounds.
Define in increasing order of stage and height
$$
 S_j^r(h)=\sum_{2\le k\le j}D_k^r(\lfloor h/p_k\rfloor),
$$
$$
 E_j^r(h)=\max\left\{ E_j^{r-1}(h), E_{j-1}^r(h),
 \max_{t\le h\ {\rm sampled}}\left(T_j^r(t)-U_j(t)-S_j^r(t)\right),0\right\},
 \qquad D_j^r=S_j^r+E_j^r.
$$
Here the samples are the regular reverse grid. The first stage
stays zero. Smaller heights suffice to evaluate the current scaled
child. The two retained terms make $E$ nondecreasing in both
round and stage, and all three functions are nondecreasing in height.
Thus $D^r$ dominates the previous excess everywhere, covers the new
anchors, and satisfies the same split comparison as in section 2.
Induction bounds every round, including any choice of subsets of
the reverse moves. Integration uses the formula in section 2 with
$E^r$ replacing $B$. Each row in the [round calculation](../code/cycles.hpp)
uses a dense prefix through $\lfloor X/p_j\rfloor$ to evaluate
all child values exactly. Only the regular samples are needed above
this prefix, since $E_j^r$ can jump only there.

The reverse comparison may retain its previous values between
rounds, since $D^r$ increases with $r$ and the reverse map is
monotone. The bounds apply to a specified number of alternating
reverse and forward passes. They do not address unlimited
alternations or a change to the prices.

## 4. Checking the profiles and the forward gain

The previous sample stream in the sweep stored reference ranks,
so it cannot serve as the carried input. We repeated the carried
calculation recording every change of
$$
 d_j(h)=U_j(h)-U_{j-1}(h)-U_j(\lfloor h/p_j\rfloor).
$$
A zero height ends a stage. Until the first record the correction
is zero. The [decoder](../code/trace.cpp) reconstructs the sampled
ranks by addition, keeping the dense prefix needed for child
lookups. At stage $j$ that prefix extends through $\lfloor X/p_j\rfloor$.
The order $3,2$ causes no exception in storage because the first
stage has no edges and its entire array starts at zero.

[Forward replay](../code/return.cpp) keeps both the carried and
updated profiles. It partitions the height range at correction
changes, scaled-child changes, sample heights and anchors.
Within a piece the two previous-stage profiles are nondecreasing
and their offsets constant. Hence the maximum of the two resulting
functions, the rank immediately before the piece and any applicable
left-endpoint anchor is already nondecreasing. This is equivalent
to retaining the preceding rank at every integer height.

For integration, the nonnegative split corrections telescope
after weighting by $\rho_{j-1}$, using
$I(g(\lfloor\cdot/p\rfloor))=I(g)/p$. We round down once per
constant interval in units of $10^{-24}$. An interval $[l,r)$
with value $d$ contributes $d(1/l-1/r)$. For the difference
of two integrated profiles the error is bounded by
$670X/10^{24}$ since both individual errors have the same sign.

## 5. What survives

The [projection records](../code/projected.tsv) list prime, height,
all-source projected rank and terminal-source projected rank after
retaining the original rank. We list only strict all-source gains.
The [surplus table](../code/surplus.tsv) gives for each source
mode the count, first height, maximum and sum of positive increases,
then the upward integral of $B_j$ in units of $10^{-24}$.
All increases occur at primes below 719.

| Sources | Improved samples | Maximum increase | Section 2 gain cap per million |
|---|---:|---:|---:|
| 5003 alone | 14201 | 42 | 148.518537609 |
| All stages | 20982 | 42 | 148.555633523 |

Before forward replay, the [iterated estimates](../code/cycles.tsv)
give a first-round cap of 146.896934346 per million and a fourth-round
cap of 589.054014390. The columns are round, prime, maximum
comparison increase at the last sample, and upward integral of
$E_j^r$ in units of $10^{-24}$. These bounds alone exclude reaching
the target in four rounds, allowing for the original rounding error.
The fifth bound is inconclusive.

**Fixed point after actual replay.** For the all-source run we
repeated the reverse calculation on the new ranks. There were
zero improving samples. We also [checked every inequality
directly](../code/fixed.tsv) with the added pair prices. Among
90947196 inequalities there are 12027130 equalities, of which
6995911 have positive price. The updated ranks therefore satisfy
all reverse rules. They satisfy every forward rule by construction.
Any sequence of these operations starting from $U$ is dominated
by this result, by monotonicity of each operation and induction.
The all-source calculation itself reaches the dominating profile
in one reverse and one forward pass. Thus it gives the **greatest
attainable profile** with these moves, even allowing arbitrary
interleavings. This conclusion requires fixing the prices, the
two sample sets, the earlier inputs and the forward rules. It does
not apply to new prices or extra backward moves in height.

[The all-source table](../code/return.tsv) and the [terminal-only
table](../code/terminal.tsv) give prime, carried correction and
updated correction. Their first two columns agree. Apply the same
four exterior credits to all runs.

| Reverse sources | Internal floor | Conditional upper ceiling |
|---|---:|---:|
| None added | 0.171636606225569 | 0.828123330190505 |
| 5003 alone | 0.171636685758566 | 0.828123250657508 |
| All stages | 0.171636712438220 | **0.828123223977854** |

After allowing for rounding, the gain over the carried estimate
is at least 0.079532953 per million for 5003 alone and 0.106212607
per million for all sources. The remaining gap to 0.827495987423160
is 627.236554694 per million. This improves the separate
reconstruction only. The [calculation with the inherited
coefficient](frontier.md) still gives a smaller conditional ceiling.

## 6. Reproduction

From the problem directory with assertions enabled, Python 3.10+
and C++17 with 128-bit integer support, run

~~~sh
python3 code/reproject.py --table
~~~

This verifies all pair covers and checks arithmetic on the saved tables. Full reconstruction
requires the [earlier inputs and frontier binary](overlap.md#5-replaying-the-reconstruction).

~~~sh
for x in bands band_check trace surplus return slack prices sweep project joint joinpass exchange release check_release; do
    c++ -O3 -std=c++17 code/$x.cpp -o /tmp/$x-302
done
python3 code/reproject.py /tmp/bands-302 /tmp/band_check-302 /tmp/trace-302 /tmp/surplus-302 /tmp/return-302 /tmp/slack-302 /tmp/prices-302 /tmp/sweep-302 /tmp/project-302 /tmp/joint-302 /tmp/joinpass-302 /tmp/frontier302 inputs302 inputs302/koch.zip inputs302/mass.cells.xz /tmp/exchange-302 /tmp/release-302 /tmp/check_release-302
~~~

The new stages were executed separately with saved intermediate
files. The original prices reproduced the previous projected
anchors byte for byte. The numerical ceiling still assumes the
earlier imported rank data and exterior hypotheses.

For the optional search compile code/pair_price.cpp the same way.
Its arguments are the decoder's binary regular-grid ranks, the
two-column finite table through 1781 and a search budget of 2500.
The committed witnesses are checked independently of search
order. The file names for the regenerated reverse and forward
streams are local to the temporary directory in the driver.
