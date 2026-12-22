# Paying once for several prime deletions in Erdős 302

David Rosa · 22 December 2026 · Research note developed with OpenAI Codex (GPT-6)

A reciprocal triple is a set of three distinct integers $x<y<z$
satisfying $1/x=1/y+1/z$. A cover meets every triple under consideration.
Write $f(N)$ for the maximum size of a triple-free subset of $[1,N]$,
so the full minimum cover has size $N-f(N)$.

For primes ordered $3,2,5,7,\ldots,5003$, let $G_j(h)$ be the set
of reciprocal triples through $h$ supported on the first $j$ primes.
Write $\tau$ for minimum cover size. The price of passing from
stage $j$ down to $i<j$ is
$$
 C_{ij}(h)=\tau(G_j(h)\setminus G_i(h)).
$$
The difference is taken on edges. Extending an $i$-cover by a cover
of this difference proves
$\tau(G_i)\ge\tau(G_j)-C_{ij}$. Any upper estimate of the price works.
A union of covers shows $C_{ik}\le C_{ij}+C_{jk}$.

**Results.** Joint deletion reduces the conditional density ceiling
to 0.828173542945073 under the public profile and packing hypotheses
of section 2. Section 4 shows that even optimal joint prices cannot
reach 0.827495987423160 under the specified rules if all stages
before 773 are frozen at the original two-sweep ranks. The numerical
experiment itself allows projections below 773.

## 1. Strict savings even for optimal prices

For $30\le h\le39$ the optimal separate prices for deleting 7 and 5
sum to 4 through height 34 and 5 thereafter. The optimal joint price
is 3 throughout. Here and below a prime deletion refers to a whole
stage including triples in which that prime divides the common scale.

To verify this directly the new triples on adding 5 are
$$
 (4,5,20), (5,6,30), (6,10,15), (10,15,30), (12,20,30).
$$
Adding 7 gives $(12,21,28)$ and, from height 35, $(10,14,35)$.
These lists can be obtained by taking $x<h/2$, $x<y<2x$ and
testing $z=xy/(y-x)$, discarding entries with a prime above 7.
The two 7-triples are disjoint. To cover the five 5-triples with
two points, use one point each on the first and third triples.
The last then forces 20, and the second and fourth would require
different choices on the third. The set $\{5,10,12\}$ covers both lists.

For a density interpretation, partition $[1,N]$ by the part $d$
free of primes through 7. Inside each block use the two new lists
of stages, scaled by $d$ and evaluated at $h=\lfloor N/d\rfloor$.
The sum of optimal separate prices exceeds the joint price by at
least
$$
 \frac8{35}\left(\frac1{30}+\frac1{35}-\frac2{40}\right)N-O(1)
 =\frac2{735}N-O(1)
$$
over all blocks, since $8/35$ is the coprime density and the
difference is nonnegative elsewhere.

This saving alone supplies no new omissions in these blocks. The
rank before adding 5 is 2 by the cover $\{6,12\}$ and the disjoint
triples $(2,3,6),(8,12,24)$. The final rank is 4 by the cover
$\{4,6,10,12\}$ and the same two triples together with
$(4,5,20),(10,15,30)$. Thus even projecting the exact rank gives
$4-3=1<2$. The [small test](../code/joint_test.py) checks every
height in this example by exhaustive branching.

At the other extreme, if the least deleted prime is $p\ge5$ and
$h<p(p+1)/2$, separate optimal prices already suffice. In the
primitive parametrization
$(uv,u(u+v),v(u+v))$, with $u<v$ coprime, a prime $q\ge p$ dividing
any entry forces $u+v\ge q$ and $v>(u+v)/2$. Thus each deleted prime
can occur only in the common scale. At the stage adding $q$ the
new edges are exactly the $q$-multiples of ordinary triples through
$\lfloor h/q\rfloor< p$. Distinct stages then have disjoint support.

## 2. A joint projection on the public profiles

Use the finite rank and packing hypotheses of
[the two-sweep calculation](sweep.md#3-two-sweeps-with-reverse-updates).
In particular, the paid terminal and intermediate profiles are inputs.
We use neither the inherited global coefficient nor the archives of
iterations 14 and 17. Fix the second-sweep ranks $U_j(h)$ through
$X=63000000$ as a common starting point.

[The joint enumerator](../code/joint.cpp) uses the same primitive-pair
description as [the split enumeration](sweep.md#1-which-crossings-give-a-free-omission).
It builds the 668 new edge lists for primes from 5 through 5003.
Group the first 64 stages into consecutive lists of eight, the next
96 into lists of sixteen and the remaining 508 into lists of 64
with a last list of 60. Split each list recursively into halves,
giving the left half the extra stage for odd lengths. This gives
1314 intervals including 668 singletons. Merge the edge lists at
each split, ordered by largest then smallest entry.

For each interval and the entire height range, use a nested cover.
At an uncovered edge select the vertex with most occurrences in
strictly later edges in this order, breaking ties by smaller integer.
Each choice covers the current edge, so every prefix ending after
all edges of maximum at most $h$ has a valid price. Looking ahead to
$X$ affects the choice only. The method permits shared vertices
whatever their prime factors.

Use the same sample heights as in the two sweeps. For singletons take
the better of this price and the earlier divisible-vertex price, with
the same exact small-copy substitution. Run two descending calculations.
The control permits singletons only. The joint calculation also permits
all 646 nonsingleton intervals. At each stage and sample take the
maximum of $U$, the previous sample at this stage, and all bounds
projected from later stages using an allowed interval ending there.
Equivalently each source stage sends its bound less the interval price
to the stage just before the interval. This is acyclic in descending
stage order with increasing heights within each stage.
[The implementation](../code/joinpass.cpp) gives 3475476 stage-height
pairs improving $U$ in the joint run. At 1821191 of them it also beats
the control. These counts do not measure density.

## 3. Forward closure and an upper bound on the joint benefit

For each run, take the maximum of $U$, its projected bounds at
sampled heights, the preceding height, and the ordinary split sum
$$
 V_{j-1}(h)+V_j(\lfloor h/p_j\rfloor)
$$
in increasing stage and height order. Above $X$ use the split sum
alone. The two summands concern disjoint vertex sets. This proves
the [forward update](../code/joint_rank.hpp) by induction. All
additional payments remain internal to the prime 5003 blocks.

The difference between the two runs has a small upper bound even
before integrating their actual profiles. Write $g(h)$ for the
running maximum of the joint minus control projected ranks, over
all stages and sample heights up to $h$, extended constantly past $X$.
It is at most 178. Every strict improvement over the control occurs
at a stage with prime at least 173. Define $D_0=0$ and $D_j(0)=0$.
For positive heights let
$$
 D_j(h)=D_{j-1}(h)+D_j(\lfloor h/p_j\rfloor)
        +{\bf1}_{p_j=173}g(h).
$$
These nondecreasing majorants dominate the differences of the two
forward runs. Indeed at every affected stage the majorant already
dominates $g(h)$, while the two child bounds handle the split.
Monotonicity handles the preceding height. Taking maxima preserves
all inequalities.

By [prime-stage telescoping](overlap.md#4-a-separate-reconstruction-without-the-outside-count-hypothesis),
the integrated difference is therefore at most
$$
 \prod_{p<173}(1-1/p)\sum_{h\ge1}\frac{g(h)-g(h-1)}h
 \le 0.000016083253077,
$$
where the product is over primes. The test recomputes this sum
rationally from the emitted projections. The bound concerns the
specified intervals, prices, samples and forward rules. It does
not limit other joint covers.

## 4. A limitation even with optimal joint covers

Here is a separate comparison starting from the original second-sweep
profiles $U_j$. Freeze every stage strictly before $s$, the stage
of prime 773. Allow the following operations in any order, any
number of times, at **every** integer height through $X$.

* Retain a bound at a larger height of the same stage.
* Use the ordinary prime split in section 3.
* At any $s\le i<j$, project from $j$ down to $i$ by subtracting
  a cover price for the difference of the two edge sets. Allow
  even the exact minimum $C_{ij}$, with no restriction on block length.

Take maxima freely. Above $X$ continue by the ordinary split alone.
With the fixed exterior credits below, no such calculation can give
a ceiling below **0.827497136241656**. This is a limitation of a
method, not a lower bound for $f(N)/N$. The experimental calculation
of sections 2 and 3 also changes earlier stages and hence is outside
this restriction.

**Proof.** Write $J$ for the final stage. For $h\le X$ choose any
nondecreasing $T$ majorizing
$$
 U_J(h)-\sum_{k=s+1}^J U_k(\lfloor h/p_k\rfloor).
$$
The second-sweep split inequalities guarantee that this expression
is at least $U_s(h)$. Let $E$ be any nonnegative nondecreasing upper
bound for $T-U_s$, with $E(0)=0$. Put
$$
 B_s(h)=T(h)+\sum_{a\ge1}E(\lfloor h/773^a\rfloor).
$$
For $s<j\le J$ recursively put
$$
 B_j(h)=B_{j-1}(h)+
 \min\{\tau(G_j(\lfloor h/p_j\rfloor)),B_j(\lfloor h/p_j\rfloor)\},
 \qquad B_j(0)=0.
$$
Set $B_s(0)=0$. These functions are nondecreasing. By induction on
height, each minimum in the sum through $j$ is at least the original
divisible child rank at the same argument. Thus
$$
 B_j(h)\ge U_J(h)-\sum_{k=j+1}^J U_k(\lfloor h/p_k\rfloor)
 \ge U_j(h).
$$
The second inequality again uses the original splits.

Every rank obtained by the allowed operations is bounded both by
the true rank and by $B$. For a forward split this follows from the
minimum in the recursion. At $s$ the lower stage is fixed, so the
same conclusion follows from
$$
 B_s(h)-U_s(h)\ge
 B_s(\lfloor h/773\rfloor)-U_s(\lfloor h/773\rfloor).
$$
Indeed the first term of the added sum covers $T-U_s$ at the
divisible child and the other terms cover its remaining sum.
Use the original split inequality for $U_s$. For reverse
projection, the edges removed on passing from $j$ to $i$ include all
the disjoint divisible children for $i<k\le j$. Their vertices have
largest prime exactly $p_k$. Hence
$$
 C_{ij}(h)\ge\sum_{k=i+1}^j\tau(G_k(\lfloor h/p_k\rfloor))
 \ge B_j(h)-B_i(h).
$$
This handles even repeated reversals. Height monotonicity respects
the majorants.

**Numerical majorant.** The final second-sweep ranks $U_j$ rise by
at most one per height, and only at heights smooth at that stage.
To see this, the backwards pass in
[the earlier sweep](sweep.md#3-two-sweeps-with-reverse-updates) enforces
both properties before the last forward pass. In the last pass a
split has the same properties by induction. The preceding-stage
child can rise only at a nonmultiple of the new prime and the
divisible child only at a multiple. The first stage has rank zero.
Taking the maximum preserves the properties. This argument concerns
the stored lower profiles, independently of any upper bounds on
the actual cover numbers.

For each grid cell $[l,r)$ with $r$ the next grid point or $X+1$,
let $c$ be the sum over $k>s$ of $U_k$ at the last grid point at
most $\lfloor l/p_k\rfloor$, using zero if that argument vanishes.
Bound $U_J$ above by $u=U_J(r)$, except that we use $U_J(l)$ for
unit cells and $U_J(l)+r-l$ for the final cell. Starting with
previous upper value $b=0$, set
$$
 t=\max(b,u-c),\qquad
 T(h)=\max(b,\min(t,U_J(l)+h-l-c)),\quad l\le h<r .
$$
Carry $t$ as the next $b$. This is a nondecreasing majorant of
the required difference. Use for $E$ the running maximum of
$t-U_s(l)$, updated at each left endpoint.

For the integral of $T-U_s$ take the rectangle
$(t-U_s(l))(1/l-1/r)$ and subtract at least
$$
 \frac{a(a+1)+d(d-1)}{2r^2},\qquad
 a=t-T(l),\quad d=U_s(r)-U_s(l)
$$
using $d=0$ on the final cell. Indeed $t-T(h)$ starts at $a$ and
drops at most one per step inside the cell. At the other end
$U_s(h)-U_s(l)$ is at least $d-(r-h)$. Both corrections are
nonnegative, their positive parts add even in overlapping ranges,
and each integer weight is at least $1/r^2$. Write $W$ for the
sum of corrected rectangles, rounding rectangles up and subtractions
down on the $10^{-24}$ grid.

For $h>X$ continue $B_s$ by the split with the frozen lower stage.
The original $U$ profiles also use only the split above $X$.
Writing $D(h)=B_s(h)-U_s(h)$, we have $D(h)=D(\lfloor h/773\rfloor)$
there. Hence $D$ is bounded above by the sum of its restriction
to $1\le h\le X$, extended by zero elsewhere, evaluated at $\lfloor h/773^a\rfloor$ over all
$a\ge0$. For a fixed $t\ge1$ the mass with
$\lfloor h/773^a\rfloor=t$ is
$\sum_{773^a t\le h<773^a(t+1)}1/(h(h+1))=773^{-a}/(t(t+1))$.
Thus multiplying the through-$X$ excess estimate by $773/772$
suffices for the entire tail as well.

At every later stage replace the minimum in the
recursion by its second argument and use that pure split at every
height. These possibly larger profiles still dominate. Their
integrated mass is exactly that at stage $s$, since the split
only partitions the earlier blocks. Consequently the cap is the
original integrated mass through stage $s$ plus at most
$$
 \rho_s\frac{773}{772}\left(
 W
 +\sum_{773l\le X}\frac{E(l)-E(l-1)}{772l}
 \right),\qquad \rho_s=\prod_{p\le773}(1-1/p).
$$
The second sum bounds all repetitions of each jump by a geometric
series, including beyond the cutoff. In bounding the original mass above, allow
$X$ grid units per stage before weighting to cover the downward
rounding in the earlier computation.

[The check](../code/joint_limit.py) uses the [cell table](../code/joint_limit.tsv)
with columns $l,r,t,U_s(l),a,d$.
The internal cap is 0.172262800174418 rounded up. Together with the
fixed exterior credits the unrounded cap gives the stated limitation.
The proof does not cover backward moves in height, separate new
witnesses or transfers reaching a stage below 773.

## 5. Final comparison and reproduction

Use the following fixed exterior credits throughout, with the
disjointness hypotheses and proofs in [the earlier payment audit](balance.md#3-accounting)
and [the full exterior construction](exterior.md).
$$
 L=0.0001743788090915927106+0.0000069278581574980589
 +0.000058721198407+0.000000035718269919384439 .
$$
They lie outside every internal incidence at prime 5003. For each
run integrate the final rank minus its split sum on each prime stage
as in [the two sweeps](sweep.md#4-replay-and-precision). If $I$ is
the resulting lower estimate, the conditional ceiling is $1-I-L$.
Use unrounded rational totals before rounding the displayed columns
outward.

| Calculation | Internal omissions | Ceiling on $\limsup f(N)/N$ |
|---|---:|---:|
| Original two sweeps | 0.171574844939010 | 0.828185091477064 |
| New single-prime control | 0.171586325271682 | 0.828173611144392 |
| Joint intervals allowed | 0.171586393471001 | 0.828173542945073 |

Allowing $670X/10^{24}$ for the rounding error in the control,
the joint profiles improve on its integrated ranks by at least
0.068199277 omissions per million. Most of the change from the
original estimate comes from the stronger single-prime calculation.
The target 0.827495987423160 is still 677.555521913 per million
below the displayed joint ceiling.

[The driver](../code/joint_prices.py) checks all 670 baseline
integrals against the earlier table. [The new table](../code/joint_prices.tsv)
lists the prime and the three corresponding correction sums in units
of $10^{-24}$ before multiplication by the preceding prime product.
The short replay checks the arithmetic with these tables. The long
replay regenerates the first two sweeps, the table in section 4, the
joint price and projection streams, and all three correction columns.
The small test checks monotonicity on all price grids and compares
costs with exact minima through 60. It does not independently verify
the full covers.

Use the [same input files](overlap.md#5-replaying-the-reconstruction)
as before, including the frontier executable. From the problem
directory, on a machine with 32-bit C++ int and 128-bit integer support,
run with assertions enabled.

~~~sh
python3 code/joint_prices.py --table
for x in prices sweep project joint joinpass; do
    c++ -O3 -std=c++17 code/$x.cpp -o /tmp/$x-302
done
python3 code/joint_prices.py /tmp/prices-302 /tmp/sweep-302 /tmp/project-302 /tmp/joint-302 /tmp/joinpass-302 /tmp/frontier302 inputs302 inputs302/koch.zip inputs302/mass.cells.xz
~~~

For a second enumeration of the entire price grid run the following
separate check, allowing about 3 GB of temporary disk space in
addition to the files just produced.

~~~sh
c++ -O3 -std=c++17 code/joint_verify.cpp -o /tmp/joint_verify-302
/tmp/joint-302 /tmp/prices-grid-302.bin
/tmp/joint_verify-302 /tmp/prices-grid-302.bin
~~~

[The verifier](../code/joint_verify.cpp) enumerates divisors of $x^2$
below $x$ using $(y-x)(z-x)=x^2$. It groups triples by largest
prime factor, computes future occurrence counts by a backward pass,
then checks coverage and compares each cumulative cost. This checks
the greedy prices separately from the prime-pair enumeration.
It does not verify the imported ranks.
