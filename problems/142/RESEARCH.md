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

The [j6nvfu review](https://erdosproblemaday.com/submission/j6nvfu) verified the bound and its comparison to Maran et al. The tracker corrected its first example from 33 to 12 and independently confirmed W(12)=124 by SAT. Indeed 9 and 10 fail and 12 has p=11, g=1 and s=3. The lower certificate on 123 points and the separate exhaustive search on 124 points give W(12)=124. The latter branches on the next hitting point, which cannot exceed the earliest end of an unhit progression in any residue class. This is a finite check of an already known case. The verdict came from a single AI reviewer with no formal proof check.

I returned to the case of one disjoint interval. Keeping every missed-residue interval instead of choosing one per bad gap forces a common index when the prime gap is small enough. First I tried bounding how many possible residues could be supplied by a short prefix. A stronger approach uses modular rigidity to force a long terminal string with gap p. An initial propagation argument overlooked possible extra hits among those lattice points. Bounding the total shortfall below p allows at most two extras. The reviewer suggested using steps through 3s for a clean least-common-multiple contradiction. The resulting [proof](proofs/exact-diagonal.md) closes the interval at 998000 for k=1002. Two independent internal AI reviews checked the written argument. No unresolved mathematical objection remains. Priority is unverified. A possible extension is to allow two disjoint missed-residue intervals and account separately for the extra points between prime-step strings.

## 2026-12-22 · Fixed-length follow-up

The [dq5mu5 review](https://erdosproblemaday.com/submission/dq5mu5) accepted the calculations it rederived but left the container theorem and some estimates unchecked. The [addendum](proofs/counting-addendum.md) replaces the container input with the disjoint decision tree, spells out the exponents and supplies elementary prime-counting and digit estimates. An independent AI reviewer rechecked this derivation. It gives the same logarithmic-density theorem. The [single-progression test](proofs/one-progression.md) supplies a separate sufficient condition valid at every scale. Neither result proves the requested explicit asymptotic. The present obstacle is controlling the average insertion count or the residual matching size without assuming regularity between scales.

The translated-span search completed through n=73. The n=75 run was stopped. The saved table passes the direct checks and matches the independent size enumeration through 69. The simulations remain heuristic. All new results are partial for #142.

## 2026-12-22 · Follow-up submissions

Erdős Problem a Day acknowledged two partial submissions based on [revision 7afb4e3](https://github.com/davidautentico/erdos_problems_from_jaen/tree/7afb4e3d279d8b01b21bcd02724f116da0e35838/problems/142). Both were signed David Rosa with AI assistance disclosed.

| Receipt | Contents | Status |
| --- | --- | --- |
| `28b2n2` | Exact diagonal theorem following j6nvfu, with a note correcting the smallest original example | [VERIFIED](https://erdosproblemaday.com/submission/28b2n2) |
| `8e2d2z` | Single-progression criterion and direct density-one proof following dq5mu5 | [VERIFIED for the single-progression test](https://erdosproblemaday.com/submission/8e2d2z) |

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

[Revision c874790](https://github.com/davidautentico/erdos_problems_from_jaen/tree/c8747900d63e7ee0ad06eb26ca3f8be5f449746a/problems/142) was submitted as partial progress with the decision-tree argument appended for reference. The first request hit the site's hourly limit. After the limit cleared, Erdős Problem a Day confirmed receipt `sf6wc7` under David Rosa with AI assistance disclosed. [VERIFIED on 22 December](https://erdosproblemaday.com/submission/sf6wc7). The later conditional pair experiments are supplementary to the submitted proof.

The [component experiment](proofs/leaf-pairs.md) now relaxes connected components of up to 24 vertices. A reviewer checked the splitting procedure on all 1,024 possible simple pair/triple families on four sites and compared four small cases by direct enumeration. At n=50, L=3, ignoring components up to 16 sites leaves 5.514 of the original 5.557 bits of conditional loss. At L=2 the result changes considerably between n=48 and 50. All tables agree where the original loss is computed by different methods.

**Open step.** The relevant event is that two independent uniform sets have a union containing only o(r) disjoint progressions, with probability at least 2 raised to minus o(r). The next target is a bound on the contribution of the large residual components. Under the common-leaf distribution, weight a leaf by the square of its number of completions. Seek a set of leaves of subexponential probability cost on which the sum of component log losses is o(r) for a growing threshold. Fixed-cutoff data provide no such bound.

## 2026-12-22 · Prior work and public reviews

The [exact diagonal review](https://erdosproblemaday.com/submission/28b2n2) and [single-progression review](https://erdosproblemaday.com/submission/8e2d2z) now say VERIFIED after two AI readings apiece. These verdicts concern partial results. The latter does not revise the PARTIAL verdict on dq5mu5. The former notes the earlier case g=1 of Maran et al. and [Huilgolkar's November release](https://github.com/hrishikeshio/mixed-van-der-waerden-proofs) for g=2. I checked the repository statement and did not rebuild the Lean project. The comparison for our range now starts at g=3.

A renewed search located the [27 November preprint by Jordan Pollard and OpenAI Codex](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) reporting the logarithmic-density-one theorem for all fixed k. This predates our submission. I have amended both counting notes. I found no matching all-scale proof or matching statement of the component and overlap bounds in this search. Priority has not been established. The tracker returned no public page for sf6wc7 at the start of this investigation.

## 2026-12-22 · Attacking large connected components

**Removing pins.** The [leaf note](proofs/leaf-pairs.md) now distinguishes the original common-leaf law from one retaining only full progressions on free coordinates. Removing pin restrictions from both the individual samples and the union changes the log cost by o(r) at growing thresholds. At n=52, L=4 even this model retains 7.320 of 8.256 bits after relaxing all components of up to 24 vertices. Large components persist in the finite calculation.

**Actual unions.** I tried to control the components present in a union by assigning its two-colourings to maximal free subsets. This gives the [exact expansion](proofs/union-components.md) and exponential suppression by the cover number. Section 4 proves that a direct sum of the upper estimates is always exponentially large on intervals. Most sites are blocked, and translating a maximum set supplies too many possible extensions. Keeping the forced singleton constraints separately is a possible improvement. For triples at n=31 the negative log probability of compatibility is 7.633 bits. Requiring only that every component have at most 3, 6 or 12 sites gives 5.115, 3.124 or 0.659 bits. No fixed-size experiment establishes the limiting estimate.

**Overlap.** Conditional on the first set and the part of the second outside it, the intersection is a uniform independent set with residual rank at most k−1. A weighted count and the earlier interpolation inequality give a [joint exponential moment](proofs/overlap.md) for the intersection and the total cost of hitting the union's progressions. A subexponentially likely intersection of at least one quarter of log₂ F is necessary and sufficient for the sharp exponent. At n=28 for triples this event requires at least five common sites. The mean cover number drops from 3.166648 to 1.683327 under that conditioning. The cost of the event itself remains to be bounded.

**Residue cuts.** I then tried to pay for cutting components from the increase in count when ignoring all progressions crossing residue classes. The disjointness of the entire decision subcubes avoids an extra leaf count in the exponential moment of the number of cut constraints. The [cutting argument](proofs/cuts.md) makes the remaining components arbitrarily small relative to r at any fixed precision outside O(√J) dyadic intervals up to index J. This is a fixed-precision result about fragmentation only. Many small components can still cost linearly in total. Also the growth of the two log counts across a bounded change of scale need not be regular on the remaining intervals by this argument.

**One-sample test.** A first attempt to transfer typical insertion patterns from a set with all pins removed failed. The entropy cost of removing the pins can exceed the tiny probability exponent from the degree bound. Working directly on minimal residual constraints with neighborhoods including all redundant labels avoids this loss. The [switch proof](proofs/switches.md) bounds the compatibility cost on arbitrary collections of components. Thinning a random subset of a maximum set gives the converse. A common marking of fixed points resolves labels shared by several insertion patterns and gives lower bounds on a linear range of exact progression counts if the counting conjecture fails by a fixed fraction.

**Internal review.** Independent AI reviewers rederived the inequalities, checked the code against small instances and identified two scope issues. The disjoint-edge identity uses uniform edge size. The parity experiment reports largest nontrivial components, excluding isolates from that statistic. Both are now explicit. The cut proof uses tree bounds uniform in L and only requires convergence separately for each fixed modulus. A first experimental switch search included bits outside the current set in one test. I discarded that run, corrected the mask and checked the new implementation against independent enumeration.

**Stronger overlap bound.** The final version charges two separate covers, each using only points exclusive to its own sample. Under a biased product law one can pay an exponential weight for every absence in a residual-edge search. Hölder interpolation cancels the normalization cost under the conditional uniform law. Every edge in a nontrivial component meets both disjoint covers. The bounded number of progressions through any pair then gives a penalty proportional to the sum of square roots of component sizes, even at unbounded degree. Two internal AI reviewers checked this strengthening. Numerical tests covered all 7,580 antichains on five sites.

**Parity data.** At n=50 and L=3 the mean largest nontrivial component under the original activity-three leaf law falls from 22.707 to 12.296 after removing crossing constraints. The log increase in the weighted count is 4.190 bits against an upper bound of 9.331. This experiment retains the pin weights. It checks the count increase in the first inequality of the cut note. It does not estimate the asymptotic cost of the fragments.

**Next step.** For pairs with intersection near H/4, condition on X and the exterior B of the second set. Keep the sites forced absent by B separate from the rest of the residual constraints. Estimate how often the resulting family on X has entropy within o(H) of |X|. The estimate must include the probability of choosing such an X and B. Bounding the cover number alone fails by the translated-set calculation. An alternative is to bound the sum of the remaining component costs after the residue cuts, including lengths where the activity-three count drops sharply.

## 2026-12-22 · Exclusive covers and single-site exclusions

The first proof of the exclusive bound used Hölder interpolation with coefficient $-\log_2(1-2^{1-k})$. The current proof gives $(k-1)/(2^{k-1}-1)$ instead. For triples this increases the coefficient from about 0.415 to 2/3. The new argument charges one absent point in each branch and uses the geometric mixture from the union note. A single edge saturates the auxiliary inequality for every tilt. Two AI reviewers independently rechecked the new induction and the subsequent conclusions. Sharpness concerns the auxiliary lemma.

For triples I split the exclusive cover into the individual exclusions and an ordinary graph cover. At n=28 the intersection threshold is five. Of 1,670,343,942 ordered pairs passing this threshold, 4.49% require an additional deletion. The [marked-projection identity](proofs/forced.md) explains how to bound the mean extra cost using larger overlaps. It is valid at every fixed rank. A separate reviewer checked the inverse map and the size bound for the components that survive. Another reviewer checked the search. I aligned the endpoints accepted by the program and checker and reproduced all 28 rows. The strengthened moment inequalities and the identity pass the five-site enumeration.

**What remains.** The new argument controls the cost conditional on an overlap. It does not give the needed lower bound for the frequency of that overlap. The next test is to estimate the intersection tail via the number of individually permitted sites of Y inside X, separately on each high-weight tree leaf. A bound on the unconditioned mean can miss a family of subexponential probability.

## 2026-12-22 · Overlap and fragmentation submission

[Revision 3e10b9f](https://github.com/davidautentico/erdos_problems_from_jaen/tree/3e10b9f4386aac6fc1e4e250486692c329418b3c/problems/142) was submitted as partial progress. The body contains the stronger overlap moment proof including exclusive covers, and the residue-cut proof. It references the switches, forced-site and actual-component notes in the repository. The website first returned its hourly limit. When the next slot opened it confirmed receipt `5r89ga`, signed David Rosa with AI assistance disclosed. External review is pending.

## 2026-12-22 · Is the square root an artifact of the proof?

The [connected example](proofs/connected-example.md) answers this for induced subsets. Linking separated blocks by progressions through zero makes the system connected. Selecting zero is exponentially unlikely at activities 1 and 3. With a fraction of order s to the power −1/4 of the indices active, the loss in compatibility is of order s to the power 3/4, while the intersection tail costs order √s. The proof passed adversarial AI review. This example does not model a bounded-degree leaf. An important remaining question is whether a bounded-degree component that remains connected after removing a small proportion of its sites has a stronger estimate. The full-interval overlap lower bound and explicit asymptotic for the extremal number remain open.

## 2026-12-22 · Supplement and union review

The connected construction was submitted separately as a supplement to 5r89ga with [revision 5fb6a39](https://github.com/davidautentico/erdos_problems_from_jaen/tree/5fb6a394536834057ae43afecd77442a0b7fbe82/problems/142). After the hourly limit cleared, the tracker confirmed receipt `k33pfn` under David Rosa with AI assistance disclosed. Both new submissions are partial and await external review.

The [sf6wc7 verdict](https://erdosproblemaday.com/submission/sf6wc7) is now VERIFIED. Two AI reviewers rederived the union comparison and checked the disjoint-progression extension. The report lists independent finite counts and randomized checks. No formal verification was performed. The reviewers observed that n=k already proves sharpness among all intervals for a constant required to hold at every n. I corrected the statement in the union note. They also noted that the elementary avoidance estimate follows from the interpolation theorem at the zero endpoint. The direct proof in the actual-union note remains independent of that deduction.

**Final enumeration.** The switch search completed through n=50. The 690,413,019 triple-free sets there include 2,575 with no simultaneous switch, and the negative binary log of the mean of $2^{-\sigma}$ is about 6.276671 bits. The first 48 rows match the earlier version exactly. The checker verifies the totals against independent size counts, the maximum-set masks, the cube counts and the thinning inequality throughout. Direct enumeration of all insertion families in the checker stops at n=14. The finite data do not establish the needed limiting bound.

## 2026-12-22 · Diagonal review follow-up

The [updated original review](https://erdosproblemaday.com/submission/j6nvfu) now agrees with the local check. The original upper bound is 130 at k=12. The hitting set on 123 sites and the exhaustive search on 124 sites give the exact value 124. The latter visited 10,308 nodes.

The [exact theorem review](https://erdosproblemaday.com/submission/28b2n2) prompted a correction to the checker's novelty label. The first admissible gap-two case, k=159, is covered by the earlier proof of Maran et al.'s Conjecture 4.1. The checker now distinguishes the first eligible cases for gaps 1, 2 and at least 3. It tests the lower certificate and the arithmetic hypotheses for k=352, p=349, g=3, s=18. The theorem supplies the upper bound. These are attribution and reproducibility updates to the existing results. No new claim is being submitted.

## 2026-12-22 · Overlap lower bounds and the remaining exceptional lengths

**Result.** The [fixed logarithmic comparison](proofs/grid-threshold.md) works with one shorter length up to $n/((1+\eta)\ln n)$ for any fixed $\eta>0$. It also works in reverse by testing a longer interval against the current length. A fixed fractional failure of the counting equivalence requires a fixed fractional drop in entropy per site on both sides, uniformly over the indicated ranges. We have no proof ruling out those drops. The explicit asymptotic for #142 also remains open.

**Attempts.** Taking both samples in a maximum set gives a linear cost in the entropy deficit. Revealing the first missing site repeatedly on a large leaf leaves many fair, unexamined bits. This gives a [quadratic cost](proofs/lower-overlap.md) in the density change, plus the tree error. Entropy subadditivity on a large leaf gives a separate bound without any exceptional lengths at thresholds tending to zero. Raising that argument to a fixed threshold costs a fixed fraction of the entropy in its present form.

The first prime-grid estimate still needed an arbitrarily slowly diverging multiplier on $\ln n$. Simply using a fixed multiplier left an uncontrolled remainder and too many residual edges. Splitting into strips of length $qm$ and repeating from the other end solves the remainder problem. Averaging the entropy cost of cutting minimal constraints instead of deleting all surviving edges removes the diverging multiplier for the entropy criterion. Compare [Pollard and OpenAI Codex](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) and [Morris, Ortega and Rué](https://arxiv.org/abs/2607.17746). No priority claim is made.

**Obstructions.** A prescribed step divisible by every small grid step gives a matching on a set of size comparable to the maximum free size. Long grids retain almost all its deletion cost even under an exact fractional partition. This example does not have known high weight in the full interval. The scalar profiles in the fixed comparison note also allow repeated simultaneous drops while satisfying the local upper bound. These two examples address different limitations.

**Checks.** At n=28, threshold five and tree parameter 2, the finite bound gives 38,075 ordered pairs. The path refinement gives 6,843,746 against the actual 1,670,343,942. The [program](code/lower_overlap.py) checks both bounds through 28 and 360 grid partitions on prescribed-step examples. The [partition test](code/grid_threshold.py) covers 651 length pairs and 1,468,225 site pairs. Independent AI reviewers checked the tree, the finite and asymptotic bounds, the two partition orientations and the induced matching. They checked the scripts against independent small cases. These are mathematical and computational checks without formal verification.

**Next step.** For a putative exceptional interval, select a leaf of near-maximal entropy and ask how many of its constraints can be confined to steps divisible by all primes up to a given fraction of $\ln n$. A useful bound has to use the weight of the leaf. The induced matching rules out using degree and cardinality alone. Alternatively, exploit constraints between neighboring strips to exclude the two consecutive drops in entropy density.

## 2026-12-22 · Overlap lower-bound submission

[Revision d39d484](https://github.com/davidautentico/erdos_problems_from_jaen/tree/d39d484ceab391fb36853123dddadfc8e5601099/problems/142) was submitted as **partial progress** under David Rosa with AI assistance disclosed. The tracker confirmed receipt `7gu5c5`. The submission includes the fixed-factor proof in both directions and the quantitative overlap argument, with pinned links to the notes and code. I requested particular attention to the weighted separation in the first note and the common untouched coordinates in the second. External review is pending. Neither earlier receipt `5r89ga` nor `k33pfn` had a public verdict at the last check.

## 2026-12-22 · Quantifying both drops and testing concentration

**Current result.** [The new note](proofs/blocking-entropy.md) improves the comparison from any fixed multiplier above one to the endpoint itself. For deficit at least $\varepsilon H$, set $v=\varepsilon/\log_2(2/\varepsilon)$. Both density drops must be at least $d_k v^2$ fractionally, even with the multiplier on the natural logarithm decreased from one to $1-b_k v$. This is a necessary condition, and the proof still allows two sufficiently steep nearby drops. The explicit asymptotic in #142 remains open.

**Method.** Counting minimal constraints in decision leaves gave a cut constant deteriorating exponentially in the degree bound. Instead I weighted blocked insertions by the conditional surprise of absence given earlier membership bits. The mutual information between two sides telescopes as sites are revealed. Whenever the opposite side and the past certify a block, this pays for the weight. Coloring the grids independently gives an estimate with no degree factor. The previous tree now only encodes a sparse subset of sites with small conditional probability. Including primes slightly above the cutoff introduces a cost quadratic in the extra width, which yields the endpoint. The note uses [the interpolation argument](proofs/union.md), [the tree](proofs/one-progression.md) and [the two strip orientations](proofs/grid-threshold.md).

**Obstruction.** With a flat comparison at a smaller multiple of the logarithm, the new argument forces almost all positive weight onto sites where every possible insertion witness has a highly divisible step. This applies to the actual uniform law, for every fixed reveal order. A doubling estimate excludes the previous matching confined to about half the interval, even with sparse additions. It also excludes the old flat scalar extremal profile. Taking geometric means of the old profiles with the identity restores doubling while retaining repeated pairs of drops. Thus the scalar growth estimate alone cannot finish the argument.

**Checks and review.** Two adversarial AI readers checked the proof through the concentration, two-sided estimates and doubling calculation. The checker ran 2,818 partition and order tests for k=3 and 4, including every binary split through n=9. For triples at n=13 it gives F=1117, B about 2.109299 bits and W about 1.622654 in natural order. Independent enumeration reproduced the summary values. The second program checked 200 packings. These finite checks supplement the proof. Public verdicts for the three immediately preceding #142 submissions were unavailable at the latest check.

**Next step.** Try to exclude concentration simultaneously across disjoint parts of the interval. A lower bound on witness-step entropy near $\log_2 n$ in one order would contradict Section 4 on a shorter plateau. It must use the full distribution and accommodate multiple witnesses per blocked site. For sharp drops without a plateau one still needs a bound coupling different interval lengths beyond growth and subadditivity.

## 2026-12-22 · A fixed-step test for the concentration obstruction

I combined the grid cuts with the earlier one-progression insertion map. With a fixed fractional deficit and a flat comparison at ratio at least $\beta\ln n$ for fixed $0<\beta<1$, the [fixed-step result](proofs/single-steps.md) forces $G_d/F\ge n^{\beta-o(1)}$ for some step. The transfer keeps a prescribed label when removing all but one progression. Two AI readers checked the label choice, the two discard estimates and the preimage bound. The condition on the shorter length is essential to this deduction.

The [weighted experiment](code/witness_steps.py) at n=24 gives 3.269304 bits of step entropy against a maximum of 3.459432. About 66.79% of the weight comes from sites with a unique witness. In the [unweighted test](code/single_steps.py) at n=73, the largest step count is 259,796,004,651 at step 3, about 0.44958623 times F. These small sizes do not determine the exponent. The test restoring translations uses each row of width w with multiplicity n+1−w.

**Concrete next step.** Bound the maximum over fixed steps of the one-progression count divided by F. A subpolynomial bound would eliminate the obstruction on every such plateau. It would leave the case of simultaneous drops already occurring at ratios smaller than every fixed positive multiple of the logarithm.

## 2026-12-22 · Blocking entropy and fixed-step submission

The tracker confirmed receipt `qptbrh` for [revision 41fb3f6](https://github.com/davidautentico/erdos_problems_from_jaen/tree/41fb3f6d18b722ab2d9adfc527888b2b9cdc4199/problems/142) as partial progress under David Rosa with AI assistance disclosed. An initial attempt hit the hourly limit. After a slot opened the submission included the blocking entropy proof, the linked fixed-step consequence and the four reproducible checkers. All four programs were rerun, and an independent AI reviewer checked the computations, including reconstruction of the step totals from the existing span data. External review is pending. The sharp all-length exponent and the original asymptotic formula remain open.

## 2026-12-22 · The prescribed-step peak and an obstruction to entropy arguments

**Interval result.** The [new argument](proofs/run-charge.md) bounds every $G_d/F$ by two sharp multiples of the entropy quantities $B$ and $W$ from the [blocking proof](proofs/blocking-entropy.md). Equality at $n=k$ certifies the constants for inequalities required at every length. A single comparison across $(1+\eta)\ln n$ bounds the peak linearly in the entropy excess $A$, removing the logarithm that would arise by going through the previous estimate for $B$. The dyadic sum of the relative peaks through index $J$ is $O_k(J^{1/\lceil\log_2 k\rceil}\log(2J))$. This does not prove a subpolynomial bound at all lengths. The [earlier fixed-step implication](proofs/single-steps.md) therefore still has a missing input.

**What worked.** Fix the prefix before a missing site. If insertion gives a unique progression with at least one later term, the run of present predecessors in that step fixes the position of the hole. One extra predecessor would produce another progression. Removing any nonempty subset of the later terms after insertion yields disjoint images with the site present. The absent and present probabilities give an entropy inequality for any concave function vanishing at zero and one half. I also obtained an inequality averaged over activities from one to two, with the largest step chosen separately at each activity.

**What failed.** A direct sum over steps loses the multiplicity when reconstructing the later terms. One repaired set may come from distinct steps. Taking a single activity out of the integral would require a further regularity estimate. I tested this by trying to build two competing families. An open chain allows a long empty prefix followed by full choices without paying a transition penalty. Closing the chain fixes the count. Including both orientations of a link would create an unintended triple of permutation vectors, so the construction uses a directed cycle.

**New obstruction.** The [connected construction](proofs/step-obstruction.md) has two main contributions. One is the power set of a maximum free set. The smaller contribution permits many choices with precisely one prescribed triple. Their ratio is tuned by balanced rounding of the local widths. A cyclic permutation order gives a dimension-efficient embedding. A final congruence permits every prescribed step up to $N/400$, including the highly divisible steps of the plateau test. For these induced sets the deficit tends to zero while the peak is $N^{1-o(1)}$. Their support, even with sparse additions and a subexponential list of candidates, contributes at most $2^{-(5/8-o(1))H}$ to the full-interval ratio. The obstruction applies to methods that ignore the ambient weight.

**Verification.** Two adversarial AI readers checked the arguments and an independent reviewer tested the programs. I made the factor of three for the large color explicit. The run checker verified 1,170 step/position/activity identities and the triple table inequality through 69. At 69 the observed peak is 0.4430426 versus a bound of 8.1445574 from $B$. The cyclic transfer was independently recomputed by summing over the other layer. The small geometries test the formulas outside the asymptotic regime. For the actual parameters at $D=64$ exact arithmetic verifies the core deficit below 0.023 bits and the ratio above $2^{304}$. The finite proof uses inequalities and does not construct that large core.

**Next step.** For a full-interval sample count insertions with the same step after conditioning on sites outside a collection of parallel runs. Bound the total weight of exterior patterns that permit a second family with many nearly complete runs. The test must retain the probability of those patterns even when the conditional counting deficit is tiny. Neither the exceptional lengths nor the original asymptotic formula have been resolved.

## 2026-12-22 · Prescribed-step submission

The tracker confirmed receipt `dq399k` for [revision eedb78f](https://github.com/davidautentico/erdos_problems_from_jaen/tree/eedb78fcd609090ce1eac27500144c128fc4b7e8/problems/142), category partial, under David Rosa with AI assistance disclosed. The submission gives the sharp interval inequality and the full induced construction, with links to both proofs and all four checkers. All four programs were rerun from the published tree. External review is pending. The example concerns induced subsets. The maximal single-step ratio on full intervals, the exceptional lengths and the original asymptotic question remain open.
