# Weighted backward bounds for Erdős 302 at heights 1782 through 2047

David Rosa \cdot  Developed with OpenAI Codex (GPT-6)

Write $f(N)$ for the largest size of a subset of $[1,N]$ containing no
distinct $a<b<c$ with $1/a=1/b+1/c$. A cover hits every such triple.
Let $T_p(h)$ denote the minimum cover size on integers through $h$
with prime factors at most $p$. In the computational order 3, 2, 5,
7, ... the stage labelled 2 includes both 2 and 3. The initial
3-only stage has no triples.

We start from the [minimum-cover profile](minimum.md), denoted by
$U$. Its imported rank and exterior assumptions continue to apply.
The interval here begins immediately after the pinned table of
ordinary ranks ends.

## 1. Backward propagation

Let $V$ be the incident vertices at stage $p$ and height $h$, and
let $C$ be a minimum cover there, so $C$ is contained in $V$.
For any later stage $q$ choose a cover $S$ of the triples added
between those stages at this height. Since $C\cup S$ covers the later
graph,
$$
 |C\cap (V\setminus S)| \ge  U_q(h)-|S|.
$$
An old vertex already in $S$ cannot be counted towards the left
side. Each choice of $S$ therefore imposes its own constraint on
where the old cover must have hits.

We combine these requirements with individual triples, earlier
prime prefixes and restrictions to smaller heights as in
[the preceding proof](minimum.md#2-lower-bounds-from-overlaps).
For constraints $|C\cap D_i|\ge b_i$ and positive integer weights $w_i$,
the sum $\sum_i w_i b_i$ is bounded above by $|C|$ times the maximum
vertex load $L=\max_v\sum_{i:v\in D_i}w_i$. We round the resulting
lower bound up. All rank inputs come from the **previous** profile.

The [witnesses](../code/backward.tsv) use the format of the preceding
proof. The 35 sampled heights are 1782 through 2046 in steps of
eight, plus 2047. The 157 certificates use 74,880 triples, 154 prime
prefix constraints, 33 height constraints and 202 extension covers
from primes 53, 59 and 61. Deleting the extension terms, keeping the
other weights and recomputing the maximum load weakens 93 of the
certified values. This diagnostic says nothing about reoptimizing
those weights.

## 2. Intervening heights

Let $B_p$ be the set of distinct largest entries of triples at
stage $p$. We have
$$
 0\le T_p(h)-T_p(h-1)\le \mathbf{1}_{h\in B_p}.
$$
Every newly born edge contains $h$. A single additional vertex
therefore suffices even if many edges appear together.

Take the maximum of the old and certified lower bounds at each
height. In descending height order propagate to the preceding height
after subtracting this indicator. Then propagate increasing maxima
in ascending order. This takes the maximum over every source height
$t$, paying exactly the number of distinct births in $(h,t]$ when
$t>h$. Any change of direction incurs only extra nonnegative costs.
The [integer check](../code/backward.py) compares with applying both
scans to the old profile by itself.

| Stage | Weighted improvements | Improved heights after both scans |
|---|---:|---:|
| 29 | 35 | 266 |
| 31 | 10 | 77 |
| 37 | 35 | 261 |
| 41 | 32 | 244 |
| 43 | 30 | 224 |
| 47 | 15 | 149 |
| **Total** | **157** | **1,221** |

All 1,221 increases are strict also against the two scans alone.
The increases over $U$ sum to 3,774 and peak at eight. These
counts precede integration and cannot be added to the density.

## 3. An upper comparison without ordinary ranks above 1781

The [18 covers](../code/backward_covers.tsv) are for stage 61 at
heights from 1782 to 2047. For each height $h$ and stage through 61
intersect each cover whose height is at least $h$ with that stage's
incident vertices through $h$. Every retained triple is still hit.
The minimum of the resulting sizes is an upper bound for the rank.
This uses only the explicit covers and makes no optimality claim.

For a new prime $p\ge 67$ at least two entries of each new triple
are multiples of $p$, by the equation $bc=a(b+c)$. If only two are
multiples, division by $p$ in that equation forces the sum or
positive difference of their cofactors to be divisible by $p$.
Both cofactors are at most 30, so this is impossible. The new
edges are exactly a disjoint scaled copy of the ordinary problem
through $\lfloor h/p\rfloor$. Add its exact rank, computed by branching on one
hit of an uncovered edge. The largest argument is 30.

Grant the resulting upper values as optimistic rank inputs on all
266 heights, first for stages from 29 onward and then for **every**
stage after the empty initial stage. The earlier anchors and
transfer rules remain fixed. Any valid new rank inputs supported in
the corresponding range are bounded by these values, irrespective
of how they were derived. The forward replay is monotone in these
inputs. Its integrated total is monotone by
[ordinary continuation and telescoping](minimum.md#3-how-much-could-exact-small-ranks-contribute),
even though individual stage corrections can decrease. We allow
$670\cdot 63000000/10^{24}$ for downward rounding of each optimistic
total. This compares one forward replay with the same exterior
credits. It gives no lower bound for the true extremal density.

| Additional inputs on this interval | Result after replay |
|---|---:|
| [Verified weighted anchors](../code/backward_return.tsv) | Conditional ceiling 0.828123180667069 |
| [Optimistic from stage 29](../code/backward_later.tsv) | Method floor 0.828106233218067 |
| [Optimistic at every stage](../code/backward_limit.tsv) | Method floor 0.828104048688658 |

The actual internal floor is 0.171636755749005. With the same
[exterior credits](sweep.md#5-result-and-remaining-obstacle) the gain
over the preceding ceiling of 0.828123184947823 is at least
0.004280711 per million, allowing for rounding. A further reverse
pass with the previously verified prices yielded no new sample.
Even exact ranks in this interval alone cannot reach
0.827495987423160 by the specified forward replay. Changes at
other heights or to the transfer rules remain open.

## 4. Replay

From the problem directory with assertions enabled, run

~~~sh
python3 code/backward_replay.py --table
~~~

This checks the witnesses against the saved rank inputs, computes
the intermediate heights, verifies the upper comparison covers and
integrates the saved tables. To regenerate all three tables, follow
the [full instructions](shared.md#5-reproduction) at this revision
using backward_replay.py in place of shared_replay.py. This checks
the 2,494 inputs against the earlier binary profile. The new stages
were run with saved intermediates. We did not independently verify
the original imported ranks or replay the entire historical chain.

For the optional search compile backward_cover.cpp as C++17 and
run it without arguments for the upper witnesses. For the weighted
search, run backward_search.py with the minimum-cover binary profile
and a second argument 0, 1, 2 or 3 for each of the four subsets of
sampled heights. Concatenate their outputs in that order. The search
uses NumPy and SciPy. It tries the largest prime whose first crossing
is active and the next prime after the current stage as sources.
The supplied integer witnesses suffice regardless of solver choices.
