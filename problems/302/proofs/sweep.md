# Isolated triples at prime splits and reverse transfers for Erdős 302

David Rosa · 22 December 2026 · Research note developed with OpenAI Codex (GPT-6)

Let $f(N)$ be the largest size of a subset of $[1,N]$ containing no
distinct $x<y<z$ with $1/x=1/y+1/z$. A cover meets each such triple.
Its minimum size is $N-f(N)$.

**Finite result.** At the 668 prime splits from 5 through 5003,
through height $X=63\,000\,000$, exactly 6811 crossing triples are
isolated from the two child graphs at birth. They use 20433 distinct
integer vertices. The direct integrated weight of their eligible
intervals is between 7.630529745 and 7.630529746 omissions per million.
Even the forward propagation scheme of section 2 can gain at most
43.815400952 per million from these triples. These computer-assisted
statements use no prior rank certificates.

**Conditional application.** Combining the two prime sweeps with
the disjoint exterior payments gives $\limsup f(N)/N\le
0.828185091477064$ under the rank and packing hypotheses in section 3.
Section 5 explains the remaining gap and a quantitative limitation
of one further projection.

## 1. Which crossings give a free omission?

Order primes as $3,2,5,7,\ldots,5003$. At stage $j$ and height $h$
use the graph of reciprocal triples on integers through $h$ with
prime factors among the first $j$ primes. Write $\tau_j(h)$ for its
cover number. For $p=p_j\ge5$ the partition by divisibility by $p$
gives the preceding stage at $h$ and a copy of the current stage at
$\lfloor h/p\rfloor$. Call their union the child graphs. The two
parts are disjoint. A crossing triple is eligible while present and
incident to no vertex of any triple in the child graphs.

All triples have the unique form
$$
 d(uv,u(u+v),v(u+v)),\qquad 1\le u<v,\quad (u,v)=1,
$$
by reducing $y/z$ and using $x=yz/(y+z)$. Classify each triple by
the largest prime of its three vertices. For prime $p\ge5$ there
are exactly two ways to enter that class.

* The largest prime of $uv(u+v)$ is $p$ and $d$ is $p$-smooth.
* That largest prime is smaller than $p$ and $d$ is $p$ times a
  $p$-smooth integer.

The [enumerator](../code/prices.cpp) also initializes the union of the first
two prime sets using primitive maximum prime 3 and 3-smooth scales.
No primitive triple has maximum prime below 3 since $u,v,u+v$
are pairwise coprime and $v,u+v>1$.

Before processing the crossings at $p$, register all new triples
whose three vertices are divisible by $p$. Keep for each vertex the
earliest maximum among its registered triples, initialized to $X+1$.
For a crossing with maximum $c$, let $b$ be the minimum of these
three values. It is eligible exactly on $[c,b)$ if $b>c$. Afterwards
register all new triples. This procedure tests the entire child graphs
regardless of the lower ranks used later.

The computation examines 174752680 new triples at stages $p\ge5$.
For every nonempty interval an insertion test into a single initially
empty set succeeds for each of the three vertices. In particular
the eligible crossing count $m_j(h)$ gives
$$
 \tau_j(h)\ge \tau_{j-1}(h)+\tau_j(\lfloor h/p\rfloor)+m_j(h).
$$
Restrict a cover to the incident vertices of each child and count
the eligible triples on the remaining vertices. In fact the minimum
cover of just these crossings has size exactly $m_j(h)$.

## 2. A limitation of forward propagation

Write $\rho_j=\prod_{i\le j}(1-1/p_i)$. A split correction $d_j(h)$
on $[a,b)$ of value one pays $\rho_{j-1}(1/a-1/b)$ by
[prime-stage telescoping](overlap.md#4-a-separate-reconstruction-without-the-outside-count-hypothesis).
Summing this over the eligible intervals gives the direct weight above.
It need not be earned in full when another rank wins a maximum.

Consider two sweeps with common fixed lower anchors. At each position
take the maximum of the anchors, the preceding height and the split
sum. In the enhanced sweep include $m_j(h)$ in the split sum through
$X$. Above $X$ continue both by the split sum alone. Fixed identical
height jumps added to the preceding height are also allowed through
$X$. No reverse updates enter this comparison.

Define $D_0=0$ and for all heights let
$$
 D_j(h)=D_{j-1}(h)+D_j(\lfloor h/p_j\rfloor)
             +\#\{[c,b)\text{ eligible at stage }j:c\le h\}
$$
with $D_j(0)=0$. This majorant is nondecreasing. By induction on
stage and height, the difference between the two profiles is at most
$D_j(h)$. For the preceding height use monotonicity of $D_j$.
For the split use the two child bounds and count even expired intervals.
For common anchors the difference is zero. Taking maxima preserves
the estimate. Integrating the majorant gives
$\sum_j\rho_{j-1}\sum_{[c,b)}1/c$, since counting roots up to $N/c$
coprime to earlier primes gives density $\rho_{j-1}/c$. Upward rounding
gives the stated ceiling. This limitation also applies to any choice
of subfamilies of these isolated triples with the same forward rules.
It places no such ceiling on joint optimization with the child covers.

## 3. Two sweeps with reverse updates

For the numerical density application assume the public finite rank
inputs and exterior packing hypotheses of
[the reconstruction](overlap.md#4-a-separate-reconstruction-without-the-outside-count-hypothesis)
and the two-distinct-prime condition of the
[November payment audit](balance.md#2-two-disjoint-classes).
This includes the paid terminal rank data as lower bounds, Koch's
tables and the intermediate reference profiles. We use no iteration
14 or 17 archives, inherited global coefficient or outside-count
hypothesis. This calculation does not independently verify the imported
finite ranks.

Use the same old ranks, reference thresholds and final frontier
anchors as the reconstruction. A sweep takes the following steps
at each stage.

1. Run the forward maximum through $X$. The first sweep uses the
   baseline split. The second includes the eligible count, the
   additional anchors and the jumps described below.
2. Run backwards. From a bound at $h$ subtract one if a triple can
   have maximum $h$ and zero otherwise. Take the maximum with the
   bound at $h-1$. Indeed the single vertex $h$ covers all new edges.
   For $h=dv(u+v)$ the stage required for the whole triple is
   determined by the primes of $h$ and $u$. The
   [sieve](../code/sweep.cpp) minimizes the largest such prime over
   the primitive pairs and scales. The first stage has rank zero.
3. Run forward again with the ordinary split sum and monotonicity,
   retaining larger bounds already obtained. Above $X$ use the split
   sum alone. Integrate the difference from the final split sum at
   each stage, exactly as in the reconstruction. In particular no
   bonus is paid twice.

**Projection.** Sample the first sweep at heights starting at 1 with
step $\max(1,\min(1024,\lfloor h/1024\rfloor))$. To pass a lower
bound at $p\ge5$ to the previous prime at the same height, subtract
the size of an explicit cover of all new triples. Indeed such a cover
extends any cover at the previous prime. Visit the new triples of
section 1 in increasing order of maximum and then smallest entry.
Whenever a triple is uncovered, select its smallest entry divisible
by $p$. At least two entries are divisible by $p$. This gives one
nested cover throughout the sampled heights.

For $h<p(p+1)/2$ no primitive triple through $h$ has a prime $p$
since $u+v\ge p$ would give $v\ge(p+1)/2$. Thus the added graph is
just the divisible copy. When $\lfloor h/p\rfloor\le1781$ use its
exact ordinary cover number instead, since $\lfloor h/p\rfloor<p$.
At each sample the [descending pass](../code/project.cpp) uses the
maximum of the first-sweep rank, a projected rank from the next
prime and retained projections at earlier heights. Send only strict
improvements over the first sweep and earlier retained projections to
the second sweep. Stop at the stage with primes 3 and 2. No price is needed for
removing 2.

**Jumps.** For $h=pn$ with $p$ odd, $2n<p+1$ and $n\le1781$,
at every stage containing $p$ the nonmultiples have not changed
since $h-1$. The divisible part is an ordinary copy. Therefore
the rank jump is exactly $1-f(n)+f(n-1)$ by the
[frontier argument](frontier.md#2-two-ways-to-extend-a-rank).
In the second sweep enforce a jump of one forward or a cost of zero
backward as applicable. Also use the exact ordinary ranks through
$\min(p,1781)$ at stages $p\ge5$.

## 4. Replay and precision

Use the [reconstruction input instructions](overlap.md#5-replaying-the-reconstruction)
including the frontier compiler step. Run from the problem directory
on a 64-bit machine with 32-bit C++ int and a compiler with 128-bit
integers. Keep assertions enabled.

~~~sh
for x in sweep prices project split_test; do
    c++ -O3 -std=c++17 code/$x.cpp -o /tmp/$x-302
done
python3 code/sweep.py --table
python3 code/sweep.py /tmp/prices-302 /tmp/sweep-302 /tmp/project-302 /tmp/frontier302 inputs302 inputs302/koch.zip inputs302/mass.cells.xz
~~~

For an independent check of the event stream and price grid through
height two million, use the following commands.

~~~sh
/tmp/prices-302 /tmp/costs302 /tmp/intervals302 > /tmp/log302
/tmp/split_test-302 /tmp/costs302 /tmp/intervals302
~~~

The [test](../code/split_test.cpp) factors the square of the smallest
entry and uses $(y-x)(z-x)=x^2$. It enumerates 4957708 triples,
finds 132 eligible starts and checks the truncated events and all
prices for primes from 5 through 5003 on that part of the grid. This check is independent of the
primitive-pair enumeration. The test reuses the same mathematical
definitions.

[The table](../code/sweep.tsv) gives one row per prime in stage order.
The columns give the prime, first and second correction integrals
before multiplication by the preceding prime product, number of new
triples tested, eligible count, eligible reciprocal width and the
sum of reciprocals of eligible starting heights. All masses are in
units of $10^{-24}$. The first two integral columns use downward
rounding on each constant interval and the last two columns use
inward and upward rounding respectively. For the width at most two
units are lost per interval. As in the earlier code, division precedes
multiplication by the length with the remainder retained, so even
$10^{24}$ times a rank through 63000000 fits a signed 128-bit integer.
[The driver](../code/sweep.py) checks the rows and combines them with
exact rational prime products. Its two-stage comparison concerns
computed lower estimates.

## 5. Result and remaining obstacle

The first and second internal estimates, rounded down, are
0.171427229956658 and 0.171574844939010. Just before stage 5003
the second estimate exceeds the first by about 1409.169 per million.
The stage 5003 correction drops from about 1267.394 to about 5.840
per million. Earlier stages are now paying for much of the same
terminal rank. The difference between the integrated lower estimates
after that replacement is about 147.615 per million.

Add the mutually disjoint exterior credits from
[the reconstruction](overlap.md#6-what-the-reconstruction-recovers)
and [Koch's two retained classes](balance.md#3-accounting).
They avoid every internal incidence through prime 5003. This gives
$$
 \limsup f(N)/N\le
 1-0.171574844939010-0.0001743788090915927106
 -0.0000069278581574980589-0.000058721198407
 -0.000000035718269919384439
 \le 0.828185091477064 .
$$
The gap from this ceiling to 0.827495987423160 is 689.104053904
per million. The earlier 842.990476046 figure compared outside
estimates only. The present comparison includes the inside estimate
and the additional disjoint exterior rows.

**One further projection.** Run the descending projection of section 3
once more on the final sampled ranks. It produces 60758 improving
anchors, all at primes at least 317. Let $g(h)$ be the running maximum
over all stages of their excess over the second sweep at their own
height, starting at zero. The full replay checks that its increases
occur at the following heights.

| Height | 50471 | 101788 | 2416524 | 2977676 | 2978700 | 3986316 |
|---|---:|---:|---:|---:|---:|---:|
| $g$ | 1 | 2 | 4 | 6 | 12 | 13 |

Consider closing these anchors and the second-sweep profiles under
the ordinary split and monotonicity alone. The second sweep already
satisfies both rules through $X$. Continue by split alone above $X$.
In the majorant of section 2 replace the count of eligible births
by $g(h)$ at prime 317 and zero at all other primes. This dominates
the increase. Indeed the majorant is nonnegative, nondecreasing in
height, and at least $g(h)$ at every stage from 317 onwards. Thus
each new anchor fits, and the same induction handles both forward
rules. Its integrated value is
$$
 \rho_{\text{before }317}\sum_h \frac{g(h)-g(h-1)}h
 \le 0.000003223955862 .
$$
Even allowing for interval rounding errors of at most
$670X/10^{24}$ in the second-sweep certificate, this step cannot
close the gap with the same exterior credits. This bound concerns
one additional list and forward closure. It does not cover new
witnesses, improved prices or further alternating reverse passes.
