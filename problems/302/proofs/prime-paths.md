# Joint boundary optimization on prime progressions for Erdős 302

David Rosa · 22 December 2026

Computer-assisted research note developed with OpenAI Codex (GPT-6).
Preliminary. No human verification claimed.

Let $f(N)$ be the largest size of a subset of $[1,N]$ containing no
distinct $a,b,c$ with $1/a=1/b+1/c$. A cover is a set of omitted
vertices meeting every triple.

**Claim.** An additional family forces more than $10^{-5}N$ omissions
asymptotically, beyond the regions charged by Khanukov's v0.3.0
certificate. Taking that computer-assisted estimate as input gives
$$
 \limsup_{N\to\infty} f(N)/N < 0.830773022367.
$$
This is a partial upper bound. The new computation is independent of
the prior ledgers. The combined numerical conclusion relies on those
ledgers, which have not been independently replayed here.

## 1. Exactly what is imported

See the [pinned manuscript, sections on smooth blocks and isolated vertices](https://github.com/khanukov/erdos302/blob/4abf9b466b3e0d920ce918a8a7d7579ed4cf34ae/upper-0830783022367/paper/Erdos302_0830783022367.tex)
and [verification guide](https://github.com/khanukov/erdos302/blob/main/docs/UPPER_0830783022367_VERIFICATION.md).
Set $P=5003$, $L=160000$, $B=5000000$. Define two regions in $[1,N]$.

* Factor each integer uniquely as $m s$, where $s$ contains all prime
powers through $P$ and $m$ has no prime divisor through $P$.
Region A consists of vertices incident to a reciprocal triple in their
own block (common $m$).
* Region D consists of integers having at least two prime factors,
with multiplicity, in $(257,L]$.

The imported lower bound on omissions **in the union** is
$(1-C)N-o(N)$ with $C<0.830783022367$. Indeed the internal block
estimate applies to the omitted incident vertices alone, which already
cover every internal triple. The exterior certificate counts further
disjoint triples outside A, each vertex carrying a product of two row
primes in $(257,L]$, including in the scaled construction. Hence all
its omissions are in D. No assumption that A and D are disjoint is
needed. The scalar bound on $f(N)$ alone would not justify addition.

## 2. New vertices

Let $I(x)$ be the least largest entry of a distinct reciprocal triple
containing $x$, or infinity if none exists. Use the following finite
set of labels $t$.

1. Form the union of 1, primes from 11 through $P$, and products
$p'q'\le10000$ of primes $11\le p'\le257$, $p'\le q'\le P$.
2. Keep those with $I(t),I(2t)\ge6t$.

For verification, when $x$ is the smallest entry the other two are
$x+d,x+x^2/d$ with $d\mid x^2$, $1\le d<x$, by factoring the equation.
When $x$ is on the right, the other entries are $x-d,x^2/d-x$
with the same divisibility and range, excluding $2d=x$ for equality
of the two right entries. This gives exactly the two checks in
[paths.py](../code/paths.py), following Khanukov's first-incidence test.

Let $k$ have no prime factor through $B$. For primes
$L<p<w<q\le B$ with $2w=p+q$ and $q<3p$, use the triple
$$
 kt(pq,2pw,2qw),\qquad 2qw\le N/(kt)<6pw.
$$
The identity follows by adding the two reciprocals. The upper endpoint
puts the block heights at the three vertices strictly below $6t$,
since the respective rough parts are $kpq,kpw,kqw$. Their smooth
parts are $t,2t,2t$. Thus none belongs to A. Each has at most one
prime factor in $(257,L]$, so none belongs to D.

## 3. Shared boundary decisions

A vertex recovers $k$ by removing all primes through $B$. It recovers
$t$ as the odd part of its $P$-smooth part, and its two primes in
$(L,B]$ are unambiguous. Consequently all overlaps are internal to
a fixed $(k,t)$. The odd vertices are private because the end primes
determine the midpoint. Each even vertex corresponds to a pair of
consecutive primes **in the progression**, with gap $g=w-p$. It can
occur only as the left or right pair with that gap. The overlap graph
of triples is therefore a disjoint union of paths, ordered by increasing
first prime at fixed gap and residue modulo the gap. A missing row
breaks the path.

A run of $m$ active rows costs exactly $\lceil m/2\rceil$ omissions
within the selected subfamily. Alternate rows are disjoint and one
can buy each common vertex between successive pairs of rows, plus one
vertex for an odd leftover. This optimizes the shared boundary bits
jointly. Additional constraints in the full problem can only increase
the required cover. Choosing one fixed parity before seeing the active
window can miss the first row of a run.

## 4. Integer integration and reproduction

Write $U=10^{20}$ and $y=kt/N$. Shrink each window to
$$
 \lfloor U/(2qw)\rfloor\ \ge Uy >
 \lceil U/(6pw)\rceil .
$$
For each fixed label and any interval of $y$ of length $l$, the count
of allowed $k$ divided by $N$ tends to $l\rho/t$, where
$\rho=\prod_{p\le B}(1-1/p)$, by periodicity. The number of windows
is finite independently of $N$.

Along a progression both endpoints decrease. For a consecutive list
of rows starting at $i$ and ending at $j$, the intersection width in
units of $1/U$ is the positive part of the last upper endpoint minus
the first lower endpoint, using the rounded integers. Sum these widths
with sign $(-1)^{j-i}$ over all consecutive lists. Pointwise an active
run of length $m$ contributes $m-(m-1)+(m-2)-\cdots=\lceil m/2\rceil$.
Thus if $W$ denotes this integer sum the additional omission density
is at least
$$
 (W/U)\rho\sum_t 1/t.
$$

[paths.cpp](../code/paths.cpp) iterates first prime and midpoint.
The gap is divisible by 6 since the three primes exceed 3. For each
start, it advances while primality and positive intersection persist.
The test $q<3p$ stays true as the progression advances. The signed
128-bit accumulator suffices even for $B\le10^7$ since each start
has alternating nonincreasing widths at most $U$ and there are at
most $B^2$ starts. Pair products fit in signed 64 bits.
[paths.py](../code/paths.py) compares three small ranges with a direct
sweep, rounds the Euler product down after every prime at scale
$10^{30}$, sums labels rationally and checks the strict threshold
$1/100000$ by integer arithmetic. This proves the claimed improvement
with the imported hypothesis of section 1.

Run from the repository root with Python 3.9+ and GCC or Clang
supporting signed 128-bit integers.

```sh
c++ -std=c++17 -O3 problems/302/code/paths.cpp -o /tmp/erdos302paths
python3 problems/302/code/paths.py /tmp/erdos302paths
```

This computation addresses an exterior subfamily. The even boundary
variables have degree at most two within it. In the full graph further
prime factors and other reciprocal representations can couple distinct
paths. The argument supplies no matching lower bound for $f(N)/N$.

## 5. Relation to the general boundary experiment

The separate [joint optimization experiment](../code/joint.py) uses the
[previous separator](boundary.md). Each remaining component produces
a table giving its minimum internal cover size for each assignment on
its adjacent boundary. Retain the constraints wholly inside the boundary.
To eliminate a boundary vertex, sum all tables containing it, add the
cost of its bit, and minimize over that bit pointwise at every setting of
the remaining variables in those tables. Unaffected tables commute with
this minimization. Induction proves exactness. This is ordinary variable
elimination. The number of neighboring variables at elimination controls
the size of the new table. The program uses a minimum-degree heuristic.

In the progression subfamily, eliminating the private vertices of the
triples leaves only path interactions. The alternating integration above
evaluates their joint optimum for all windows at once. The general
experiment plays no role in the numerical certificate.
