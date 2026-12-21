# Research log for #142

## 2026-12-21 · Selection and scope

I checked [the tracker](https://erdosproblemaday.com/problem/142) against [teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) (#142 open, last updated 2025-08-31). I set aside [#813](https://erdosproblemaday.com/problem/813) after the 19 December report of Lean verification of the upper bound. I chose #142 because finite thresholds are testable. There is no objective ranking of difficulty. The [formalization](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/142.lean) distinguishes asymptotic equivalence from upper bounds. The tracker reports progress on upper bounds in OpenAI family 159 in October 2026. I found no complete equivalence.

## 2026-12-21 · Diagonal approach and review

Multiples of a prime p near k hit progressions of step less than p. Step p allows parallel progressions avoiding those multiples. Reversing the argument forces the deleted points to occupy several residue classes modulo p. I searched for mixed van der Waerden numbers with k=r and bounds for composite k. The comparison uses [Maran et al., 2018, Table 1](https://doi.org/10.1216/RMJ-2018-48-3-885). Priority remains unverified.

The first estimate reserved k/2 extra deficit upon encountering a composite gap. The reviewer observed that this gave only t ≤ k/2+g−1, insufficient for the intermediate target (k+g)/2 when g>2. I replaced it with disjoint blocks of cost k. The reviewer also suggested parity in place of counting residue changes. Internal AI review found no remaining objections after checking the revised argument, including endpoints and t>p. See the [proof](proofs/diagonal.md).

Exhaustive search gave W(4)=12, W(6)=28 and W(8)=52. These check the model outside the theorem's hypotheses. For eligible composite arguments up to 1002, the arithmetic comparison was checked without enumerating sets.

**Obstacle.** For fixed k, partitioning into intervals of length W gives only the constant upper density 1−k/W up to a remainder. Repartitioning may count the same deletions. The proof assumes at most k−1 deletions and loses parity control with many bad blocks.

**Next diagonal step.** Classify the case of one disjoint list when t≥g+2. Outside its expansion there are two constant-parity stretches. Determine which step-p classes they can cover simultaneously under the endpoint constraints. Fixed k requires a link between scales.

## 2026-12-21 · Submission

[Submitted revision](https://github.com/davidautentico/erdos_problems_from_jaen/tree/91c92e5670273412cee5cfba0da3673c8ea0036a/problems/142). Receipt `j6nvfu`, partial result, signed David Rosa with AI disclosure. Awaiting verdict.

## 2026-12-21 · Fixed k and counting

I changed the object being counted after the diagonal approach stalled. Let F count all allowed subsets. A maximum set generates a Boolean cube of size 2^r, so the question is how much additional entropy the other sets contribute. [Morris, Ortega and Rué](https://arxiv.org/abs/2607.17746) prove a constant-factor bound on the exponent and obtain the sharp exponent along a subsequence for k≥5. Their prime grids and Theorem 3.6 are the starting point for the [new argument](proofs/counting.md). I found no matching sharp all-scale result in the literature search. Priority has not been established.

### Approaches and objections

* Partitioning all residue classes for each prime yields many matchings, but an edge may recur for several primes dividing its step. The number of distinct such primes is at most log₂ n. This led to a two-stage container argument using an initial large scale change and a smaller final one.
* An internal adversarial reviewer caught an invalid comparison between an arbitrary n and the next dyadic endpoint. The repair compares to a larger power of two far enough away to absorb the incomplete block. The same reviewer suggested adjusting the scales adaptively.
* The written proof uses geometric changes in the logarithm of the scale ratio. It counts small covering sets directly instead of building matchings. The product construction pays for intermediate fingerprints. The reviewer rechecked this argument and a second independent AI reviewer checked the written version and citations. Neither left an open objection. External review is pending.

### Computation

The C++ search enumerated 3-AP-free sets through n=69 before I stopped the run targeting 88. See [the table](code/counts3.txt) and [reproduction instructions](README.md#reproduce-the-counts). The ratio log₂ F/r fluctuates at small sizes. These values do not demonstrate convergence. The estimates in the note are analytic.

### Why the argument stops

The comparison loses a factor d(n/(log n)^A)/d(n), with integer rounding. Its logarithm is small on average over dyadic indices. Monotonicity and a square-root budget on accumulated declines cannot force it to be small everywhere. For example, as an abstract sequence take b_j=floor(sqrt(j)) and d_j=exp(−b_j). Its increments obey the same nonnegativity and cumulative bound, yet the window crossing each square loses at least a factor e. This illustrates the limitation of the averaging step alone. It makes no claim that these are extremal densities. Even an all-scale counting equivalence would require an independent estimate of F to yield an explicit formula.

**Next step.** Try to control the density drop at an exceptional scale by exploiting compatibility of near-extremal restrictions in different prime directions. A testable target is a uniform o(1) bound for log(d(floor(n/(log n)^A))/d(n)). The product estimate alone gives O(sqrt(log log n)). Alternatively, quantify how many covering edges can simultaneously have differences divisible by every small prime, to avoid the polylogarithmic scale change.

## 2026-12-21 · Counting submission

[Submitted revision](https://github.com/davidautentico/erdos_problems_from_jaen/tree/77030d6e425054f60e4c5d8559267edbcf222b90/problems/142). Erdős Problem a Day acknowledged receipt under `dq5mu5`, category partial, signed David Rosa with AI disclosure. Awaiting verdict.
