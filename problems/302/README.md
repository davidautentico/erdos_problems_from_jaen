# Erdős 302 · Sums of two unit fractions

[Problem index](../../README.md) · [Original statement](https://www.erdosproblems.com/302) · [Research log](RESEARCH.md) · [Proofs](proofs/) · [Code](code/)

[Results](#what-the-results-tell-us) · [Reproduction](#reproduction) · [Submissions and review](#external-review-record--22-december-2026) · [Contribute](#contribute)

## Statement

Estimate the maximum size $f(N)$ of a subset of $\{1,\ldots,N\}$ with no three distinct elements $a,b,c$ satisfying
$$
 1/a=1/b+1/c.
$$
In particular, is $f(N)=(1/2+o(1))N$? Cambie disproved this using the odd integers up to $N/4$ and all integers above $N/2$. The [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/302.lean) asks for the limiting value.

**Open question.** The limiting density $\alpha=\lim_{N\to\infty}f(N)/N$ exists. What is its exact value? The latest work checks which omissions can be counted together when combining upper bounds.

## What the results tell us

### Why overlap matters

Every forbidden triple must lose at least one member. A set of omitted integers meeting all triples is a *cover*, and the smallest cover has size $N-f(N)$. Two lower bounds on omissions can count the same integer. To add them we need to locate the omissions or bound the number counted twice.

| Calculation | Conclusion | What it depends on |
| --- | --- | --- |
| [Overlap audit](proofs/overlap.md) | At least 57.562506493 omissions per million asymptotically outside two specified regions | Computer-assisted exterior enumeration, independent of the inherited rank tables |
| [Terminal ranks](proofs/frontier.md) | $\alpha\le 0.827549195312679$ conditionally | Khanukov’s v0.4 draft, two Koch tables and the stated assumptions on where omissions occur |
| [Separate reconstruction](proofs/overlap.md#6-what-the-reconstruction-recovers) | $\alpha\le 0.828333464205933$ conditionally | Specified ranks and v0.3 packing inputs, without the global coefficient from iteration 23 |
| [Minimum-cover exchanges](proofs/exchange.md) | $\alpha\le 0.828173418368533$ conditionally | Same inputs as the separate reconstruction, with joint projections and exchanges below 773 |
| [Multiple replacements](proofs/rotation.md) | $\alpha\le 0.828168401685621$ conditionally | Same rank and exterior inputs, with [exact local tradeoffs](proofs/surcharge.md) and a [limitation from 727](proofs/drawdown.md) |
| [Incompatible minimum covers](proofs/crossings.md) | $\alpha\le 0.828164022074132$ conditionally | Same reconstruction with joint splits through 719. The separate cutoff difference in section 3 is unconditional. |
| [Crossings through 5003](proofs/carry.md) | $\alpha\le 0.828123330190505$ conditionally | Same reconstruction. The [all-height limitation](proofs/carry.md#3-a-limitation-even-if-all-later-crossing-heights-are-used) rules out reaching the target by extending these transfers alone. |
| [Backward projection and paired covers](proofs/reproject.md) | $\alpha\le 0.828123223977854$ conditionally | Same reconstruction with new prices. Repetition of the tested forward and reverse rules has reached a fixed point. |
| [Shared crossing products](proofs/shared.md) | $\alpha\le 0.828123204841715$ conditionally | Joint prices improve the previous fixed point. The 41 and 43 example is unconditional. |
| [Simultaneous deletions](proofs/removal.md) | $\alpha\le 0.828123190544019$ conditionally | The unconditional 41, 43 and 47 example saves one beyond the exact joint price. |
| [Minimum old covers](proofs/minimum.md) | $\alpha\le 0.828123184947823$ conditionally | At height 1680 every minimum old cover meets at least eight crossing products. The net increase is at most 33 unconditionally. |
| [Weighted backward propagation](proofs/backward.md) | $\alpha\le 0.828123180667069$ conditionally | Even exact ranks at all stages on heights 1782 through 2047 alone cannot reach the target by the same forward replay. |
| [Explicit covers through prime 89](proofs/p89.md) | $\alpha\le 0.828123127131912$ conditionally | The independent finite certificate gives $3375\le f(4095)\le 3402$. |
| [Transport through prime 127](proofs/p127.md) | $\alpha\le 0.828122932846870$ conditionally | Unconditional intervals for every height 4096 through 8191. At the endpoint $6731\le f(8191)\le 6802$. |
| [Height blocks and joint transport](proofs/blocks.md) | $\alpha\le 0.828122803969262$ conditionally | $6734\le f(8191)\le6802$ unconditionally. No single block is essential in the previous optimistic comparison. |
| [Lost transitions and joint certificates](proofs/lost.md) | $\alpha\le 0.828122688792980$ conditionally | $T_{41}(2906)\ge297$ unconditionally. Ignoring crossing edges limits the specified certificate class to 290. |
| [Unchanged prime runs](proofs/runs.md) | $\alpha\le0.828122588268078$ conditionally | Exact rounded two-hit optima at height 5922. The method floor is 0.828108791367845 under fixed transfers. |
| [Three-hit certificates](proofs/three.md) | $\alpha\le0.828122349684641$ conditionally | $774\le T_{127}(5922)\le814$ and $4868\le f(5922)\le4908$ unconditionally. |
| [High prime stages](proofs/stages.md) | $\alpha\le0.828121420862515$ conditionally | $f(3921)\le3251$, $f(7095)\le5885$ and $f(8167)\le6771$ unconditionally. |
| [Proposed combination](proofs/overlap.md#3-a-sufficient-condition-on-iterations-14-17-and-23) | **Target only** $\alpha\le 0.827495987423160$ | The allowable loss is 4.354616974 omissions per million. This has yet to be proved. |

The audit excludes vertices in triples whose prime factors after dividing out the common gcd are all at most 160,000. It also excludes vertices with at least two prime factors in $(257,160000]$, counted with multiplicity. These exclusions account for the identified internal ranks from iteration 23. The remaining inherited omissions still need to be located.

### Earlier numerical bounds

The earlier [exterior construction](proofs/exterior.md) used a cutoff of 5,003 for primitive prime factors. It forced at least 58.721198407 omissions per million asymptotically outside the regions defined with that smaller cutoff and the same two-prime exclusion. Its twelve groups are new replacements. Koch's twelve individual contributions remain unavailable. With that earlier construction, reaching 0.827495987423160 would allow a loss of at most 0.000005513308888 when the new vertices are excluded. This remains open.

The [height-by-height merger](proofs/frontier.md) gives a conditional upper bound of 0.827549195312679 using the v0.4 draft and two tables from Koch. It separates the gain beyond height 285,000. Applying that gain to Koch's exploratory 0.827498141106223 requires support data missing from Supplement U. The proof states a sufficient condition for that further step.

The [combined upper bound](proofs/combined.md) addresses the overlap with Koch. Keeping the full November certificate gives an upper bound of 0.830302. Replacing its last exterior contribution gives 0.830300. Both depend on imported computations. Later work reports stronger conditional estimates. The [four reviewer replies](proofs/review-notes.md) include a reproducible separator count, exact source locations and a one-round example.

**Correction to the numerical context.** The earlier comparisons missed [Koch's upper bound](https://doi.org/10.5281/zenodo.24447987) of 0.830311602828140 and stronger lower bounds including [Sokolenko](https://doi.org/10.5281/zenodo.25160008) and [Koch v2.0](https://doi.org/10.5281/zenodo.25133152), which reports a limiting density above 0.625481675466. Thus our prime-path, lower and middle notes do not set numerical records. Koch v2.0 also describes a qualitative two-hit removal and bounded-block argument around Theorem 5. No priority claim is made for that strategy. Further refinements with additional assumptions appear in the [Bitmatico reviews](https://erdosproblemaday.com/submission/qa6exv) and [follow-up](https://erdosproblemaday.com/submission/ggaaqh). The external computations have not all been independently replayed here.

### Convergence and local estimates

The [rate note](proofs/rate.md) proposes the following estimate for $N\ge2$.
$$
 \left|\frac{f(N)}N-\alpha\right|\le e^{300}\lceil\log_2 N\rceil^{-1/150}.
$$
Existence of $\alpha$ was known. The note gives a rational series with prescribed error. Even the first term requires an infeasible enumeration. The estimate leaves the known numerical interval for the optimal density unchanged.

The [appendix on uniform truncation](proofs/odd.md#appendix-a-uniform-tail-cover) supplies the qualitative estimate used in the local stability argument. Its separate internal AI review leaves the stronger quantitative rate above unverified.

## Reproduction

Run the following from the repository root. Start with the small finite check using Python 3.9 or later and the standard library.

```sh
python3 problems/302/code/check.py
python3 problems/302/code/greedy.py
```

The first program bounds logarithms with rational arithmetic and compares two counts for $1\le N\le48$. The final line of `check.py` should be `48 41`. The second tests greedy packings and reports the cutoff, traversal direction and finite bound. The asymptotic proof is analytic.

### Replay the overlap arithmetic

```sh
python3 problems/302/code/exterior.py --tables
python3 problems/302/code/overlap.py
python3 problems/302/code/rebuild.py --table
```

The last two scripts report integer units of $10^{-15}$. Look for `57562506493` as the retained floor, `4354616974` as the spare units and `828333464205933` as the reconstructed ceiling. These checks use saved data. See [the full replay instructions](proofs/overlap.md#5-replaying-the-reconstruction) for the external inputs and C++ programs.

### Connected components

The [second note](proofs/components.md) gives a nonnegative series for the density deficit, a lower bound on truncation error and a proof that bounded components have vanishing asymptotic mass as the cutoff grows. The optimal value remains open.

```sh
python3 problems/302/code/components.py
python3 problems/302/code/weights.py
```

The first program computes component sizes and verifies a triple packing. The second enumerates patterns and computes rational weights. Columns show the cutoff, maximum size, included mass and incremental density loss.

### Local insertion decisions

The [third note](proofs/local.md) gives a recursive criterion for a triple to reduce the optimum, a rational series obtained from local Boolean tests, and an error bound for limiting the depth. Even the first primitive type produces arbitrarily long chains with alternating decisions. The lower bound on unavoidable errors applies to normalized neighborhoods without absolute integer labels. The series has prohibitive cost and the numerical optimum remains open.

```sh
python3 problems/302/code/local.py
```

This checks all insertions through N = 48 against an exact cover search, verifies the path examples and evaluates small coefficients.

### Boundary compression

The [fourth note](proofs/boundary.md) reduces a loose path to one or two edges with an exact offset. It also bounds the size of a separator in the graph joining all pairs from reciprocal triples. This gives a polynomial-space exact algorithm for each finite instance with running time
$$
 2^{O(N/(\log N)^{1/320})}.
$$
The limiting density remains open. The asymptotic guarantee does not imply a practical speedup at small sizes.

```sh
python3 problems/302/code/boundary.py
python3 problems/302/code/check_boundary.py
```

The first script checks exponents, pinned paths and exact optima. The second compares the depth-two rule against exact elimination for every insertion at primitive levels 2 and 3 through N = 48.

### Joint boundary optimization on prime progressions

The [fifth note](proofs/prime-paths.md) gives an additional omission density greater than 1/100000 outside the regions charged by [Khanukov's v0.3.0 certificate](https://github.com/khanukov/erdos302/tree/4abf9b466b3e0d920ce918a8a7d7579ed4cf34ae/upper-0830783022367). Using that computer-assisted result as an input gives
$$
 \limsup f(N)/N < 0.830773022367.
$$
This is a partial result. The new computation checks the increment. It does not replay the earlier certificate. Run from the repository root with Python 3.9+ and GCC or Clang with signed 128-bit integer support.

```sh
python3 problems/302/code/joint.py
c++ -std=c++17 -O3 problems/302/code/paths.cpp -o /tmp/erdos302paths
python3 problems/302/code/paths.py /tmp/erdos302paths
```

The first command tests joint boundary elimination in small full instances. The last two check the extra omission density on a separate family of paths.

### Lower construction and interacting path families

The [sixth note](proofs/lower.md) proposes, for all sufficiently large N,
$$
 f(N)\ge (5/8+e^{-614})N.
$$
This strengthens the specific explicit increment in [Khanukov's overlay](https://github.com/khanukov/erdos302/tree/main/lower-lean/explicit-overlay). The gain is tiny and does not close the gap to the upper bound. The proof uses the prior truncation theorem and controls all new triples after adjoining selected even integers. Separately, an eight-state computation handles two interacting path layers.

```sh
python3 problems/302/code/lower.py
```

This checks rational inequalities, overlap and path examples, and the structure of conflicts at small roughness cutoffs. The proof of the asymptotic lower bound is analytical.

### Grouping by the middle denominator

The [seventh note](proofs/middle.md) proposes the improved eventual bound
$$
 f(N)\ge (5/8+e^{-62})N.
$$
It treats the divisor events for a given middle jointly and uses one prime-factor condition across scales. The full limiting value is still open. Even if every eligible addition worked, the template would have density at most 51/80.

```sh
python3 problems/302/code/middle.py
```

The program checks numerical margins with rational arithmetic and compares two exact enumerations of conflicts. It reports the number of additions, triples, distinct middle entries, middles spanning multiple scales, pairs within and across scales, and retained size.

### Odd additions and local stability

The [eighth note](proofs/odd.md) studies the restricted maximum among subsets of the odds and upper half. Forbidding all odd entries in any fixed subinterval of (1/4,1/2) of relative length λ costs at least exp(−37) λ^(5/4) N for all sufficiently large N. Near-optima must also omit a positive proportion of even entries in every fixed upper subinterval. This does not establish a new numerical density record.

```sh
python3 problems/302/code/odd.py
```

The finite experiment uses just the interval (N/4,N/3] for additions. It prints candidate counts, conflicting candidates, triples, size without upper deletions, upper deletions and final size.

## External review record · 22 December 2026

These are Erdős Problem a Day’s AI review verdicts on the submitted versions. For the two conditional results, a second reader worked blind to the first. The verdicts cover the implications under the stated assumptions. They do not certify the upstream computations or constitute human peer review.

| Note and verdict | Checked | Still unchecked by the site |
| --- | --- | --- |
| [Rate · UNVERIFIED](https://erdosproblemaday.com/submission/kh2gmh) | Elementary setup, finite code | Weighted scale sum, second sieve, constants |
| [Components · UNVERIFIED](https://erdosproblemaday.com/submission/42ts33) | Examples and small weights | All three analytic arguments |
| [Local decisions · UNVERIFIED](https://erdosproblemaday.com/submission/e6exv3) | Small insertions, coefficients and 2/27 arithmetic | Error, positivity and parity obstruction |
| [Separators · UNVERIFIED](https://erdosproblemaday.com/submission/5zybhb) | Small exact instances and separator size 2,362 | Two-hit sieve, separator bound and runtime |
| [Prime paths · PARTIAL](https://erdosproblemaday.com/submission/k3awka) | New computation reproduced | Imported ledgers, exact support and other overlaps |
| [Lower construction · UNVERIFIED](https://erdosproblemaday.com/submission/z4ez3c) | Setup and examples | Martingales and sieve, superseded internally by the next note |
| [Middle entries · UNVERIFIED](https://erdosproblemaday.com/submission/3mgybz) | Divisor parametrization and examples | Barrier, sieve and constants |
| [Local gains · PARTIAL](https://erdosproblemaday.com/submission/rh63r5) | Argument including the two-variable sieve | Khanukov’s truncation proof and the subsequent [appendix](proofs/odd.md#appendix-a-uniform-tail-cover) |
| [Combined paths · VERIFIED conditionally](https://erdosproblemaday.com/submission/3ka43d) | Six integrals and both constants | Khanukov v0.3.0 and Koch November ledgers |
| [Terminal ranks · VERIFIED conditionally](https://erdosproblemaday.com/submission/hkw8dj) | Propagation, jumps, three gains and 0.827549195312679 | Khanukov v0.4 chain, Koch’s tables and support assumptions |

The [four clarifications](proofs/review-notes.md) left the earlier verdicts unchanged. The terminal-rank review does not certify the exploratory 0.827495987423160. The separate exterior submission `f5deyb` has no public verdict recorded here.

The log also records two partial submissions awaiting external review on 22 December 2026.

| Submission | Revision | Receipt |
| --- | --- | --- |
| Uniform tail cover and attribution correction | [d3018a0](https://github.com/davidautentico/erdos_problems_from_jaen/blob/d3018a07bcf55c9af7d9bec412f8f908852bbeae/problems/302/proofs/odd.md#appendix-a-uniform-tail-cover) | `787j6q` |
| Overlap audit and reconstruction | [7abf489](https://github.com/davidautentico/erdos_problems_from_jaen/blob/7abf489c70f4200f5064171d62fab7f56cc0d634/problems/302/proofs/overlap.md) | `94k8h2` |

## Contribute

Trace the omissions carried from iterations 14 and 17 through iteration 19. For each contribution still in use, record the supporting triples and test whether the vertices fall in either region excluded by the audit. Bound the total unmatched contribution without counting superseded entries. The [research log](RESEARCH.md#22-december-2026--locating-the-inherited-payments) lists the archives already checked.

An independent check of the [uniform tail argument](proofs/odd.md#appendix-a-uniform-tail-cover) would also help. Its review is separate from the earlier verdict on local gains.
