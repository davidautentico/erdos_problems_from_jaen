# A lower bound from parity and overlapping windows

David Rosa · Partial result on Erdős #1186 · 23 December 2026

Write $A(n;5)$ for the minimum number of monochromatic five-term
arithmetic progressions in a two-coloring of $[n]$. Count each
progression once, with positive step. We prove the computer-assisted
bound
$$
 \delta_5=\liminf_{n\to\infty}\frac{A(n;5)}{n^2}
 >4.57145\cdot10^{-5}.
$$

The [earlier packing](joint.md#2-mixing-different-window-lengths)
gave $3.733\cdot10^{-5}$. Two facts yield a gain. A test of large
relative step can occur at few starts of a sliding window. Also,
in a 186-term window one can discount all hits that cross the two
parity classes. These facts can be used simultaneously. The proof
does not require the classification of pairs modulo 11 or a value
of $A(186;5)$.

## 1. The finite inputs

In one host progression, use its positions as coordinates. A hit
is a monochromatic five-term subprogression. We use two previously
established computer-assisted results.

* In lengths $178,179,180,181,183,185$ there are at least
  $1,2,3,4,5,6$ hits respectively at relative steps at most 44.
  See [the rare-hit computation](rare.md) and the [185 proof](joint.md#1-three-overlapping-windows).
* In length 186, count only steps at most 44 for both the internal
  counts and the total. If one parity class has at most two internal
  hits and the total is at most seven, then there
  are exactly seven at those steps plus at least one of step 45.
  See [the 186 computation](joint.md#a-necessary-condition-at-186).
  An internal test of step 46 can fit, but the search omits it.
  The internal steps counted are exactly $2,4,\ldots,44$.

Thus, in 186 terms, with $E,O$ counting respectively even-
and odd-step hits **through step 45**,
$$
 E+\tfrac34 O\ \ge\ 6.
$$
Indeed, either both classes contain at least three hits and
$E\ge6$, or there are at least eight hits through step 45. Checking
the step-45 contribution matters in the second case. We will count
only steps through 45, including in longer chains.

## 2. Three ways to count within each chain

Fix a positive host step $t$ and split $[n]$ into chains of that
step, one per residue modulo $t$. For each integer parameter $p$
below, the rule gives a guaranteed weighted number of hits and a
maximum charge $C_p(j)$ on each test of step $jt$. All other steps
have charge zero. Sum the guarantees over all chains.

**Rule zero.** Place 185-term windows at chain positions
$1,182,363,\ldots$ as long as they fit. In the remaining suffix
starting at the next scheduled position, use the longest available
shorter window in §1. Distinct windows share at most four points.
Thus $C_0(j)=1$ for $1\le j\le44$ and $C_0(45)=0$. A chain of
length $L$ earns one unit whenever
$$
 L\ge 1+b+181h,\qquad b\in\{177,178,179,180,182,184\},\quad h\ge0.
$$
Indeed each full window earns six and the last suffix earns the
indicated remaining increments.

**Positive and negative rules.** For $p>0$ use length $m=185$
and count hits through step 45 with weight one. For $p<0$ use $m=186$ and
give odd relative steps weight $3/4$, even steps weight one.
Write $w_m(j)$ for these factors. Both window lengths allow
steps through 45 and have guaranteed weight six. Put
$R=m-4$ and $K=|p|$, with $1\le K\le R$.

Place windows at all starts $1+i+hR$ with $0\le i<K$ and
$h\ge0$ for which they fit. Give each window weight $1/K$.
A test of step $jt$ can be inside at most $m-4j$ consecutive
possible starting positions. This is at most one period, so
at most $K$ selected starts can contain it. Hence
$$
 C_p(j)=w_m(j)\frac{\min(K,m-4j)}{K},\qquad 1\le j\le45.
$$
Each chain earns $6/K$ per selected start. This is the same
threshold count as in rule zero with $b=m-1+i$ and period $R$
in place of 181.

## 3. Combining steps

Write every host step uniquely as $t=du$, where $d$ is coprime
to all primes through 43 and $u$ has only prime factors through
43. This works for test steps as well. Every $1\le j\le45$
has only these prime factors, so the first factor of $jt$ is
still $d$. No test is charged by two different values of $d$.

The [integer table](../code/residue-packing.txt) partitions
$177\le n/d<\infty$ into consecutive bands $x\le n/d<y$.
The last $y=0$ denotes infinity. In each row after $x,y$ come
triples $u,p,a$ giving a nonnegative multiplier $a/10^7$ on the
rule at step $du$. Use no rules below 177. In each row the
[verifier](../code/residue_packing.py) checks, for every
product $v$ occurring, that
$$
 \sum_{(u,p,a),\ 1\le j\le45:\ uj=v} a C_p(j)\le10^7.
$$
It clears a common denominator for these rational charges.
Consequently the weighted guarantees sum to a lower bound for
the actual number of hits.

## 4. Integrating the guarantees

A chain starts at one of $1,\ldots,\min(t,n)$. The number of
chains of length at least $1+z$ is
$$
 n\, T_z(t/n),\qquad
 T_z(s)=(1-zs)_+-(1-(z+1)s)_+.
$$
Set $s=d/n$. For each rule let $G_{u,p}(s)$ be the sum of
$T_{b+hR}(us)$ over the thresholds in §2 multiplied by their
unit reward, either 1 or $6/K$. When $K=R$ the sum telescopes
to $6(1-(m-1)us)_+/K$ for $s>0$. Only these latter rules are
used in the infinite band. All other bands use finite sums
on their integration intervals.

Integers $d$ coprime to all primes through 43 form a periodic
set of density $P=\prod_{q\le43,\ q\ \mathrm{prime}}(1-1/q)$.
Dividing by $n^2$ and taking Riemann sums in each residue
class of that period gives
$$
 \delta_5\ge\frac{P}{10^7}\sum_{\rm rows}\sum_{(u,p,a)}
 a\int_{1/y}^{1/x} G_{u,p}(s)\,ds,
$$
where $1/y=0$ at the infinite end. The finitely many endpoints
have no effect on the limit.

The program evaluates a primitive from $1/x$ to infinity. For
one triangle with $z=b+hR$ the integral is
$$
 \begin{cases}
 0 & x\le zu,\\
 (x-zu)^2/(2zu x^2) & zu<x<(z+1)u,\\
 1/(2uz(z+1))-u/(2x^2) & (z+1)u\le x.
 \end{cases}
$$
Within a single series at most one triangle is in the middle
case. For the last case the program precomputes sums of
$1/(2z(z+1))$ rounded down individually to multiples of
$10^{-26}$, adding one unit per summand for upper bounds.
The integral for $K=R$ follows directly from the positive
part. Subtract an upper estimate at $x$ from a lower estimate
at $y$ and round the weighted contribution of each triple
down once more before multiplying the total by $P$.

There are 214 bands and 26,217 triples. The resulting exact
lower estimate is
$$
 \frac{24691163525317540558909161}{540116600419330596923828125000}
 > 4.57145\cdot10^{-5}.
$$

## 5. A ceiling even with arbitrary placements

Consider any nonnegative combination of the individual window
inequalities used here, allowing arbitrary starts, lengths from §1
and steps, subject to a combined coefficient at most one on each
test. Even adding every valid linear inequality on up to eleven
hit indicators of actual colorings, the limit superior of the resulting
lower bound divided by $n^2$ is less than $7.61\cdot10^{-5}$.
This limits the method alone.

Take the fractional vector in [§5 of the previous proof](joint.md#5-a-simultaneous-fractional-assignment)
and multiply it by $4/3$. The old entries are nonnegative, at most
$1/11$, and have sum at least six through relative step 44 in
every 185-term window. They also satisfy all shorter minima in §1.
Thus the scaled vector satisfies every window rule here. For 186
terms restrict to the first 185, where even after the parity
discount every scaled entry contributes at least the old entry.
All scaled entries are at most $4/33<1/8$.

In fact every point of $[0,1/8]^m$ for $m\le11$ is a vector
of hit marginals on any $m$ distinct tests. By convexity it is
enough to realize the corners. Call the $k$ tests with value
$1/8$ active. When $k\le8$ give each active singleton mass
$1/8$ and the remaining mass to the empty pattern, using the
[empty and singleton lemma](joint.md#4-colorings-on-arbitrary-families-of-eleven-tests).

If $k\ge9$, start with all points red and choose one point of
each inactive test to turn blue, skipping any test already
meeting blue. There are at most two such changes. If $s$ active
tests are still red just before a choice, at most two of them can
meet the inactive test in four points. They would be one-place
shifts, as in the singleton lemma. The others meet it in at most
three. Summing the numbers of survivors over the five choices
gives at least $2s-2$. Some choice therefore leaves at least
$\lceil(2s-2)/5\rceil$ survivors. For $k=9$ we can keep at least
four and then two. For $k=10$ we keep at least four, and with
$k=11$ all survive. No all-blue test is possible. Give this
coloring mass $1/8$ and give a singleton mass $1/8$ for each
active test it missed. At most eight nonempty patterns are needed,
so the balance can go to the empty pattern. This proves the
marginal claim. Only individual marginals are shared across
families. The realizing distributions may differ.

Evaluating the combination on this vector bounds the right side
by its total mass, since every combined coefficient is at most one.
The [earlier cost calculation](joint.md#6-certificate-cost) gives
a limiting upper bound strictly below
$(4/3)5.707\cdot10^{-5}<7.61\cdot10^{-5}$.
The earlier ceiling did not impose the new 186-term rule.

## 6. Reproduction

Run from the repository root with Python 3.10 or later.
The verifier needs only the standard library.

```sh
python3 -B problems/1186/code/residue_packing.py
python3 -B problems/1186/code/residue_independent.py
python3 -B problems/1186/code/joint.py
```

The independent second verifier enumerates circular start offsets
to compute maximum charges. It integrates the actual chain rewards
by linear interpolation between changes of chain length. The third
checks the earlier inputs for the ceiling.

For the finite inputs use the [reproduction commands](../README.md#reproduction)
through 186. The [earlier timed runs](../code/runs/2026-12-23.txt)
and [additional 186 log](../code/runs/2026-12-23-labels.txt)
record the local checks. The cost of the proof is dominated by
those finite inputs. The arithmetic result separately verifies the
implication from the two inputs in §1.

An optional [numerical fit](../code/residue_fit.py) uses SciPy
and NumPy. Its linear programs maximize the estimated integral
in each band subject to the displayed charge constraints and
individual multipliers at most one. They only select candidate
weights. Solver choices and hence certificates may vary. To
attempt a fresh fit from the repository root run

```sh
python3 -B problems/1186/code/residue_fit.py > /tmp/packing1186.txt
```
