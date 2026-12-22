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

[Submitted revision](https://github.com/davidautentico/erdos_problems_from_jaen/tree/91c92e5670273412cee5cfba0da3673c8ea0036a/problems/142). Receipt `j6nvfu`, partial result, signed David Rosa with AI disclosure. [VERIFIED on 22 December](https://erdosproblemaday.com/submission/j6nvfu).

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

[Submitted revision](https://github.com/davidautentico/erdos_problems_from_jaen/tree/77030d6e425054f60e4c5d8559267edbcf222b90/problems/142). Erdős Problem a Day acknowledged receipt under `dq5mu5`, category partial, signed David Rosa with AI disclosure. [PARTIAL on 22 December](https://erdosproblemaday.com/submission/dq5mu5).

## 2026-12-21 · Single-progression experiments and an all-scale test

The prime sieve has a worst case. If the step is a multiple of the product of the test primes, every test preserves that progression. A proposal to replace the primes by rounded real dilations also stalled. Rounding can turn an integer second difference of 1 into 0. For example, the points 0, 2, 5 become 0, 1, 2 under floor division by 2. Restricting to a small interval of rounding errors loses a fixed fraction. Neither obstruction proves that extremal sets behave this way.

The new experiment counts sets with exactly one triple alongside those with none. The search fixes the minimum at zero, stores the span and step, and restores translations at the end. Direct enumeration checks the first 16 sizes. The first 64 rows also agree with the old free-set counts. Insertion gives an exact interpretation of kG/F as an expected number of sites, where G counts sets with exactly one k-term progression.

An alternative to comparing adjacent scales is to partition into disjoint subcubes using membership queries. A first version of the argument detected sets with several progressions all sharing the same pair. The first adversarial reviewer observed that retaining one progression and erasing points of the others has bounded multiplicity, since any pair has bounded codegree. This gives a criterion using G alone. The pending tasks are to check a threshold rule independent of r, verify the written proof and finish the numerical comparison. The criterion requires a separate smallness estimate.

## 2026-12-21 · Decision tree and the pointwise obstruction

The revised rule orders queries by the largest (j−1)-th root of the current degree in residual constraints of size j. It uses no extremal-size input. Grouping by the dyadic range of that score and charging new constraints to the next coordinate removed bounds the number of paths, even when the score rises again. A second adversarial reviewer checked the written proof, suggested using the entropy of the leaf index for a quantitative inequality, and rechecked the resulting section. The estimate for log F uses inclusion-exclusion on free points of leaves where each point belongs to few progressions. It is uniform and still requires a combinatorial calculation.

An attempt to bound single-progression insertions separately for every X failed. Section 5 gives an exponential family of counterexamples using separated blocks. Their total probability is exponentially small, so this counterexample does not settle the required average.

## 2026-12-21 · Numerical cross-checks

[Sampling diagnostics](proofs/sampling.md) compare exact span counts, a linear activity grid and a logarithmic grid. The linear Simpson estimate has a fixed-grid bias that must eventually dominate because of the contribution at zero. The logarithmic rule has a deterministic quadrature bound when fed exact expectations. With simulated expectations it still has unknown mixing error. The numerical reviewer checked the coefficient identities and independently recomputed the displayed table. Neither sampling method establishes a limit.

The observed G/(F log₂ F) increases across the tested powers of two. This gives no evidence that the sufficient condition holds in that range. The example in Section 5 rules out the most direct pointwise argument. Even the unconditional Q estimate needs a further structural analysis of its bounded-degree sets. It cannot provide an explicit asymptotic in n by itself.

**Next mathematical step.** For a uniform free set X, group the insertions creating exactly one progression by their witness step. For each dyadic step range, compare the entropy of sets with many witnesses to the unrestricted entropy. In particular, try to prove that sets with a positive fraction of r such insertions have small enough total probability to control their contribution to the mean. The separated-block construction provides a family on which any proposed estimate must be tested. The alternative route is to control the average matching size in Section 4 directly, since the implication via G is only sufficient.

## 2026-12-22 · External reviews and the exact threshold

The [j6nvfu review](https://erdosproblemaday.com/submission/j6nvfu) verified the bound and its comparison to Maran et al. The smallest admissible composite in the original inequality is 12, rather than the 33 mentioned in the review. Indeed 9 and 10 fail and 12 has p=11, g=1 and s=3. The lower certificate on 123 points and the separate exhaustive search on 124 points give W(12)=124. The latter branches on the next hitting point, which cannot exceed the earliest end of an unhit progression in any residue class. This is a finite check of an already known case. The verdict came from a single AI reviewer with no formal proof check.

I returned to the case of one disjoint interval. Keeping every missed-residue interval instead of choosing one per bad gap forces a common index when the prime gap is small enough. First I tried bounding how many possible residues could be supplied by a short prefix. A stronger approach uses modular rigidity to force a long terminal string with gap p. An initial propagation argument overlooked possible extra hits among those lattice points. Bounding the total shortfall below p allows at most two extras. The reviewer suggested using steps through 3s for a clean least-common-multiple contradiction. The resulting [proof](proofs/exact-diagonal.md) closes the interval at 998000 for k=1002. Two independent internal AI reviews checked the written argument. No unresolved mathematical objection remains. Priority is unverified. A possible extension is to allow two disjoint missed-residue intervals and account separately for the extra points between prime-step strings.

## 2026-12-22 · Fixed-length follow-up

The [dq5mu5 review](https://erdosproblemaday.com/submission/dq5mu5) accepted the calculations it rederived but left the container theorem and some estimates unchecked. The [addendum](proofs/counting-addendum.md) replaces the container input with the disjoint decision tree, spells out the exponents and supplies elementary prime-counting and digit estimates. An independent AI reviewer rechecked this derivation. It gives the same logarithmic-density theorem. The [single-progression test](proofs/one-progression.md) supplies a separate sufficient condition valid at every scale. Neither result proves the requested explicit asymptotic. The present obstacle is controlling the average insertion count or the residual matching size without assuming regularity between scales.

The translated-span search completed through n=73. The n=75 run was stopped. The saved table passes the direct checks and matches the independent size enumeration through 69. The simulations remain heuristic. All new results are partial for #142.

## 2026-12-22 · Follow-up submissions

Erdős Problem a Day acknowledged two partial submissions based on [revision 7afb4e3](https://github.com/davidautentico/erdos_problems_from_jaen/tree/7afb4e3d279d8b01b21bcd02724f116da0e35838/problems/142). Both were signed David Rosa with AI assistance disclosed.

| Receipt | Contents | Status |
| --- | --- | --- |
| `28b2n2` | Exact diagonal theorem following j6nvfu, with a note correcting the smallest original example | Awaiting review |
| `8e2d2z` | Single-progression criterion and direct density-one proof following dq5mu5 | Awaiting review |

## 2026-12-22 · Two random sets and the counting gap

The public tracker returned no review page for 28b2n2 or 8e2d2z at this check. The email draft was left unsent.

**Question.** The previous criterion controls the counting gap from one side using sets with exactly one progression. I tried replacing this statistic with the probability that the union of two independent uniform free sets is free. If F counts the sets, this probability is Z(3)/F², where Z enumerates them by size. A single-coordinate argument gave a weak positive constant. The sharp comparison comes from branching on a whole forbidden edge until the first absent vertex. Picking the least likely remaining vertex makes the branch weights a mixture of truncated geometric distributions.

**Proof and review.** The [union note](proofs/union.md) gives the general weighted inequality and its equality cases. One reviewer identified the need to choose an inclusion-minimal edge so that every earlier conditioning is possible. Reviewers contributed the integral comparison for geometric sums and the analytic equality argument. An independent reviewer checked the written proof. The result gives a necessary and sufficient condition for the sharp counting exponent, including a version allowing a small disjoint family of progressions. A further consequence is a subexponential bound in r on the number of maximum sets off exceptional scales. The literature search found related work on independent sets and biased measures but no matching statement. Priority remains unverified.

**Experiment.** The five-vertex checks use exact counts with floating-point comparisons of the logarithmic inequalities. The exact size table at k=3 and n=69 gives F=188000082396 and Z(3)=399107370150523846. Thus the probability is about 0.0000112921 and its negative binary logarithm about 16.4343. The criterion concerns the growth of that logarithm relative to log₂ F. These small sizes do not demonstrate the required decay of the ratio.

**Blocker and next test.** A union of separated blocks taken over a progression-free high digit set can have degree one and still attain the sharp obstruction. Thus a bound using only the number of free coordinates and the maximum residual degree cannot suffice on arbitrary induced subsets. The next test is to weight the leaf pairs by their true completion counts and quantify the contribution of leaves with many isolated residual edges. A family of such leaves carrying probability at least 2 raised to minus o(r) behaves very differently from an individual leaf of exponentially small mass. Establishing a sufficiently likely small-matching event for the full interval and estimating the growth of F independently are both open.

## 2026-12-22 · Conditional union counts

The [same-leaf identity](proofs/leaf-pairs.md) shows that the conditional and unconditional negative log probabilities differ by o(r) if the tree threshold grows. The two sets must be weighted by the square of the completion count in each common leaf. Replacing only the union restrictions on isolated minimal edges by unrestricted choices changes the conditional loss at n=56, L=2 from 3.834939 to 3.800414 bits. A reviewer independently reconstructed the small cases and verified both programs. The separated-block example is an exact obstruction to a uniform argument over arbitrary subsets, but isolated components alone explain little of these finite interval data.

**Next step.** Split each simplified residual hypergraph into connected components. For fixed component-size cutoff, compare the logarithmic loss before and after relaxing all components below that cutoff. To prove the counting asymptotic one still needs a lower bound of 2 raised to minus o(r) on the compatible-pair probability at growing thresholds. No explicit asymptotic scale for r follows yet.

## 2026-12-22 · Component follow-up and submission

[Revision c874790](https://github.com/davidautentico/erdos_problems_from_jaen/tree/c8747900d63e7ee0ad06eb26ca3f8be5f449746a/problems/142) was submitted as partial progress with the decision-tree argument appended for reference. The first request hit the site's hourly limit. After the limit cleared, Erdős Problem a Day confirmed receipt `sf6wc7` under David Rosa with AI assistance disclosed. External review is pending. The later conditional pair experiments are supplementary to the submitted proof.

The [component experiment](proofs/leaf-pairs.md) now relaxes connected components of up to 24 vertices. A reviewer checked the splitting procedure on all 1,024 possible simple pair/triple families on four sites and compared four small cases by direct enumeration. At n=50, L=3, ignoring components up to 16 sites leaves 5.514 of the original 5.557 bits of conditional loss. At L=2 the result changes considerably between n=48 and 50. All tables agree where the original loss is computed by different methods.

**Open step.** The relevant event is that two independent uniform sets have a union containing only o(r) disjoint progressions, with probability at least 2 raised to minus o(r). The next target is a bound on the contribution of the large residual components. Under the common-leaf distribution, weight a leaf by the square of its number of completions. Seek a set of leaves of subexponential probability cost on which the sum of component log losses is o(r) for a growing threshold. Fixed-cutoff data provide no such bound.
