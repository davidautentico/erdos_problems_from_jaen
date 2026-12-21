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
