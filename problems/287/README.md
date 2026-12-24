# Erdős 287 · Denominator gaps in Egyptian fractions

[Problem index](../../README.md) · [Original statement](https://www.erdosproblems.com/287) · [Research log](RESEARCH.md) · [Proofs](proofs/) · [Code](code/)

[Results](#what-the-results-tell-us) · [Reproduction](#reproduction) · [Submissions and review](#submissions-and-review) · [Contribute](#contribute)

## Statement

For integers $k\ge 2$ and $1<n_1<\cdots<n_k$ satisfying
$\sum_{i=1}^k 1/n_i=1$, must $\max_{1\le i<k}(n_{i+1}-n_i)\ge 3$?
The example $(2,3,6)$ attains three.

**Open.** Write $M=n_k$. The [finite certificate](proofs/mandatory.md) covers every $M\le 2^{256}-1$, and the [asymptotic argument](proofs/packing.md) covers all sufficiently large $M$. The two ranges have yet to meet. The finite check here covers a smaller range than earlier work cited in the [research log](RESEARCH.md).

## What the results tell us

### Why missing pairs matter

Every representation starts at or below $M/e+1$. Two consecutive integers missing between the first and last denominators force a gap of at least three. The [mandatory omission test](proofs/mandatory.md) finds such pairs by ruling out multiples of certain primes.

For sufficiently large $M$, the [packing argument](proofs/packing.md) uses [Peng’s weighted estimates](https://hexagonmath.org/pdf/2612.00039v1) to force at least $CM/(\log M)^K$ disjoint missing pairs in $[M/e+1,M]$, where $C>0$ and $K=26\cdot2^{16000000}$. It also bounds the number of large prime factors left in the reduced denominator if all gaps are at most two.

### Can individually feasible changes work together?

The [sparse repair argument](proofs/sparse-repair.md) studies the narrower interval from $\lceil M/3\rceil$ to $M$. Group denominators divisible by a high power of the same prime into a **row**. To delete a site without creating a gap of three, both neighbors must stay. A lower prime-power level is **deficient** if too few candidate sites have both neighbors present.

- Under the [modular repair hypotheses](proofs/sparse-repair.md#6-removing-the-size-condition-for-modular-families), a positive proportion of candidates at each deficient level must admit both neighbors together. With the stated bounds on local changes, repairs can then be made simultaneously, regardless of the number of deficient levels.
- The [propagation theorem](proofs/sparse-repair.md#7-a-failure-propagates-through-many-high-rows) considers fixed row residues with no extra forced inclusions. If a target on the translated grid of sums is unreachable, at least $F^{2-\varepsilon}$ distinct high rows participate in the obstruction, where $F=(\log M)^a$, $0<\varepsilon<1$, $a$ is sufficiently large in terms of $\varepsilon$, and $M$ is sufficiently large. Such configurations have yet to be ruled out.

### What the actual residues can force

The [residue test](proofs/residue-components.md) passes carries between powers of a prime and solves coupled rows exactly when each clause belongs to at most one cycle. A [13-prime example](proofs/residue-components.md#4-a-zero-residue-obstruction-with-two-cycles) passes every individual inclusion test after propagation and admits fractional coverage. Two cycles together make it impossible. The certificate uses 14 indispensable clauses and concerns a range of starting denominators inside the previously checked finite range.

The [weighted lifting theorem](proofs/residue-components.md#5-leaving-the-shorter-strata-to-the-exact-test) combines different assignments that do well against different weightings of the lower levels. It requires a bound on how many candidates a component touches. Neither this bound nor the required weighted scores are known uniformly.

### How far do changes of cutoff spread?

Write $D(x)$ for the lcm through $x$. Given a rational target $z$ with $D(M)z$ integral, the [cutoff procedure](proofs/cutoffs.md) decides whether some allowed sum differs from $z$ by a multiple of $1/B$, where $D(\sqrt M)\mid B\mid D(M)$. It tests prime powers when too few sites remain clear for a guaranteed correction. For $m\le M/2$ each path tests at most $(1+o(1))(M-m)\log\log M/\log M$ sites. This leading constant is sharp for certificates covering every remaining residue at the square-root cutoff. The bound leaves open whether every span fails for target one at the square-root cutoff.

At $M=9715$, moving the worst of three levels makes both other clearance scores worse. The four selected rows still have 37,944 joint solutions. Two other primes force consecutive omissions.

### When does the high congruence give an exact sum?

The [single-progression argument](proofs/progressions.md) gives a necessary and sufficient test for sufficiently large $M$ in the interior of the mass range. Let $S$ be the sum of all reciprocals from $m$ to $M$, and fix $\delta>0$. Assume $\delta M\le m\le0.37M$ and $S/2+\delta\le z\le S-\delta$. An allowed set attains $z$ exactly if and only if some allowed set has sum $\sigma$ with
$$
 D(M^{11/20})(\sigma-z)\in\mathbb Z.
$$
The two sets may differ. The [short-row version](proofs/progressions.md#9-keeping-the-short-rows-and-approaching-the-endpoint-sums) preserves prescribed choices and measures the margins from their actual minimum and maximum sums.

For $m=\lceil M/3\rceil$ this applies to $z=1$. The argument supplies no passing assignment at one and no numerical threshold closing the finite gap.

### Which rows must be tested together?

The [fixed-row reduction](proofs/closure.md) selects rows before reading any inclusion bits or target residues. For fixed $a>1$, keep all proper-power rows and prime rows with $M/p<(\log M)^a$. The extra prime rows needed contain at most $O_a(M\exp(-c_a\sqrt{\log M}))$ sites. Every passing assignment on the retained rows extends unchanged to the high congruence, uniformly for $2\le m\le M/2$.

For target one, a further reduction leaves at most $O(M/\log^2 M)$ binary clauses alongside independent row tests. The [finite examples](proofs/closure.md#10-finite-tests) include five successive rounds of indispensable additions and a feasible subsystem where fixing all targets to zero destroys the existence of a least retained set. The bounds still allow an exponential search.

### How many inclusions must a row support at once?

After forced inclusions, orient each remaining gap clause toward a site that will cover it. The [simultaneous request bound](proofs/forbidden.md) shows that in a connected component with $r$ independent cycles, testing sets of up to $r$ requests per row suffices. Trees pass automatically. The bound is sharp for $r=2,3,4,5$ in selected zero-target systems.

At prime 1439 every pair works, yet the three cycles require a forbidden triple. Even restoring every adjacency among the 65 selected rows leaves the pair test unable to force a single remaining direction. These examples explain a limitation of pair tests within the checked range. They do not prove that an obstruction occurs in every interval.

### Where can short cycles force a contradiction?

The [reciprocal cycle identities](proofs/cycle-identities.md) restrict how a prime row can join two other rows on a path. Write $L=\log M$ and use all prime rows of height at most $L(\log L)^2$. For any fixed $0<\eta<1$, one can mark $O_\eta(M/L^{4-\eta})$ gap clauses before reading the residues. After propagation, every minimal contradiction of graph diameter at most $c_\eta\log L/\log\log L$ uses only marked clauses.

A [two-cycle example](proofs/cycle-identities.md#7-two-independent-requests-from-quadrilaterals) shows that two quadrilaterals can force incompatible choices at prime 1511. The count gives an upper bound on the region to check. Whether each remaining span contains any contradiction is unresolved.

### What must change when a request propagates?

The [long-path argument](proofs/propagation.md) studies contacts that can be included separately but cannot occur together. If the two choices differ at five or fewer sites, large row primes force an exact signed reciprocal identity. A counting argument bounds how often these changes can occur in a small neighborhood, even after extra sites have been pinned.

In a [55-row example](proofs/propagation.md#6-a-zero-target-path-with-55-rows), two triangles force incompatible requests from opposite ends. Every transition requires at least six changes. All 430 pairs of opposing choices on the path have different rational sums. This leaves an obstacle to applying the identity count to arbitrary paths.

### When do two numerator lists share a prime?

The [competing sums argument](proofs/competing.md) compares the rational sums that include just one requested site with those that include both. For rows of height at most a fixed multiple of the entropy scale, outside at most $M^\epsilon$ primes, opposing witnesses with different rational values differ at $\gg\log M$ sites. Allowing arbitrary pins can produce many incompatible pairs even in rows that accept every actual contact together.

Write $s(J)$ for the log number of distinct rational sums on the cofactor interval. In the same height range with $m\le M/2$, [full modular coverage](proofs/competing.md#8-full-coverage-below-twice-the-counting-threshold) holds above $(2-\sigma)\log M$ for some absolute $\sigma>0$ even after prescribing $(\log\log M)^5$ bits, outside $o_N(M/\log^N M)$ primes for each fixed $N$. The remaining difficulty is to test the particular required residue when almost every residue is attainable.

### Can correlations detect the missing joint residue?

The [correlation argument](proofs/offsets.md) recovers each contact choice from the parity of a two-point count at an offset determined by the row sum and the pins. It bounds how often distinct choices at actual contacts can give the same residue and gives a sufficient condition for orienting the gap clauses.

The [examples at primes 131 and 449](proofs/offsets.md#6-sharp-examples-and-a-change-of-one-pin) show why the pin contribution matters. The missing set and all its correlations at fixed offsets stay the same when one pin changes. The joint request switches from impossible to possible. At 449 there is only one missing residue after releasing the other contacts.

### How much does consistency across deletions determine?

The [deletion test](proofs/deletions.md) propagates missing residues in both directions across all orders of removing free sites. With the bound of one residue per available subset, at most two deletion levels determine the private sumsets of all 47 sampled rows. This works because the signed sums in those small pools are sufficiently distinct.

In a range of larger rows where every pair actually works, the stated test needs depth $\Theta(\log M)$ to force joint inclusion. The [example at prime 1409](proofs/deletions.md#an-explicit-false-conflict-with-full-coverage) gives two different answers consistent through three levels, even though the true sets cover every residue.

### Do integer counts determine which pairs work?

The [count identities](proofs/counts.md) rule out the proposed holes at 1409. A chain of four deletions forces eight additional zeros. One of them contradicts a known three-term sum. If only sums through two terms are required, an [exact rational certificate](code/counts.txt) realizes the enlarged list.

Even with integral counts and three-term occupancy, the test can reject a feasible pair at prime 331 or accept an impossible one at 23. Both examples include a mandatory site. At 331 two [optimal integer alternatives](proofs/counts.md#3-integer-errors-in-both-directions) survive even when every short representation is counted with its multiplicity. Recording [subset sizes modulo seven](proofs/counts.md#6-recording-subset-sizes) forces the correct table at 331. In much larger rows, the [ambiguity theorem](proofs/counts.md#5-ambiguity-of-multiplicities-in-large-rows) gives many different integer tables with identical prescription counts through the tested levels.

### What changes when we count even and odd subsets separately?

At 331 both alternative tables admit [rational parity splits](proofs/size-classes.md#4-a-sharp-rational-threshold-for-the-joint-request). The rational test for the specified pair first forces the correct answer at modulus seven. [Integral splits](proofs/size-classes.md#3-two-alternatives-at-331) work on every node with mandatory counts through size two. With the stronger size-three bounds they work on the restricted system of every triple sharing a site with the target. A full integral split under those stronger bounds would require signed kernel norm greater than 13.

For [rows near the entropy scale](proofs/size-classes.md#6-exact-sizes-near-the-entropy-scale), after the allowed deletions an asymptotically uniform fraction of subsets of each central size attains each residue, outside a small set of exceptional primes. In that band and in [full rows](proofs/size-classes.md#5-sharpness-for-integer-table-recovery), the note gives ranges where the integer recovery threshold is sharp. The different tables in these constructions agree on feasibility.

### Do power moments recover feasibility?

**No, in general.** The [two constructions](proofs/requests.md) give wrong answers in both directions on intervals of reciprocal weights, even with integer even and odd counts, short-subset lower bounds and every deletion equation through the stated depth. On short rows, all moments modulo a growing power of the row prime can still admit every request when no nonempty zero subset exists. On longer rows the proposed counts can reject exactly one feasible prescription while matching moments through degree $p-2$ modulo $p$ in both classes. These examples test the row conditions in isolation.

At [331](proofs/moments.md#2-distribution-at-a-single-node) the six signed moments permit both false conflicts on the target and all single exchanges. The ordinary second moment rules out those two tables. In a separate [counting theorem](proofs/moments.md#4-counting-tables-with-all-moments-prescribed), ambiguity of multiplicities persists even when the exact counts at every request are given.

### How many Fourier magnitudes are enough?

A [frequency selection theorem](proofs/fourier.md) shows that testing only a few frequencies cannot certify which inclusions work in general. In the short rows of §4, even checking a fixed fraction arbitrarily close to one can leave every nonempty inclusion undecided. The proof gives the leading threshold for the unchecked fraction when the precision exponent grows in the stated range.

In [longer rows](proofs/fourier.md#5-longer-rows-and-a-linear-number-of-necessary-checks) at any fixed deletion depth, checking any fixed fraction below one third can miss a single false conflict. [The stronger result](proofs/fourier.md#6-requiring-the-right-phase-and-high-relative-accuracy) allows correct phase and relative errors at most $2^{-m/2}$ in both checked transforms, with $m$ sites remaining at the deepest nodes. One exact nonzero ordinary magnitude would determine the ordinary counts by algebraic conjugacy.

### Do rational collision counts resolve the ambiguity?

[Collision energy](proofs/energy.md) is the probability that two independent subset sums agree. Reduction modulo a prime can only increase it. This lower bound detects the earlier uniform mixtures in the stated range. Yet another integer table can accept every inclusion when none is possible, even with slightly more energy than the true modular table at every node. The proof gives a common upper bound for both tables as well.

At fixed deletion depth the result also covers [simultaneous comparisons at nonzero offsets](proofs/energy.md#6-simultaneous-comparisons-at-nonzero-offsets). In the opposite direction, the false rejection at 449 survives the energy lower bound at all 742 nodes.

### How the earlier results fit together

| Approach | What it establishes | Remaining limitation |
| --- | --- | --- |
| [Small-prime completion](proofs/completion.md) and [square pairs](proofs/squares.md) | Compatible high powers allow small primes to be cleared under the stated tests. Adjacent high powers can obstruct completion. | Larger primes can survive in the reduced denominator. |
| [Switches](proofs/switches.md) and [pruning](proofs/pruning.md) | For large composite $M$, sums with gaps at most two approach one from both sides within $\exp(-cM^{2/3})$. | Prescribed omissions can leave prime factors that prevent equality. |
| [Mandatory omissions](proofs/mandatory.md) | For large $M$, multiples of primes above $2M/\log M$ must be absent. Compatible omissions permit approximation within $\exp(-M/(2\log^{12} M))$ on the prescribed interval. | The constructed grid misses one. [Section 1](proofs/mandatory.md#1-a-common-dilation-for-the-initial-levels) clarifies the candidate lists. |
| [Prime rows](proofs/rows.md) and [dilations](proofs/dilations.md) | Row tests control the reduced denominator. Compatible choices yield a translated grid of sums near one. | Even one missing prime can prevent exact completion. |
| [Simultaneous repairs](proofs/repairs.md) and [mixed parity](proofs/parity.md) | Allowing odd and even deletions resolves some conflicts. With only polylogarithmically many deficient levels, a further polylogarithmic set of sites suffices for the residual tests. | The number of deficient levels is uncontrolled. |

The [repair theorem](proofs/repairs.md) allows up to $M^{1/5}$ lower levels to be corrected together under its compatibility and feasibility assumptions. The [mixed-parity argument](proofs/parity.md) shows that failure after passing the high tests requires a lower level where almost all eligible sites are blocked. For odd levels the obstruction must occur on both parities. The same note gives an asymptotically sharp [density threshold for incomplete modular reciprocal sums](proofs/parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums).

## Reproduction

Run these checks from the repository root with Python 3.10 or later.

```sh
python3 -B problems/287/code/mandatory.py
python3 -B problems/287/code/sparse_repair.py
python3 -B problems/287/code/residue_components.py
python3 -B problems/287/code/cutoffs.py
python3 -B problems/287/code/progressions.py
python3 -B problems/287/code/closure.py
python3 -B problems/287/code/forbidden.py
python3 -B problems/287/code/cycle_identities.py
python3 -B problems/287/code/propagation.py
python3 -B problems/287/code/competing.py
python3 -B problems/287/code/offsets.py
python3 -B problems/287/code/deletions.py
python3 -B problems/287/code/counts.py
python3 -B problems/287/code/weight_bound.py
python3 -B problems/287/code/size_classes.py
python3 -B problems/287/code/exchange.py
python3 -B problems/287/code/moments.py
python3 -B problems/287/code/moment_holes.py
python3 -B problems/287/code/fourier.py
python3 -B problems/287/code/energy.py
```

The [certificate checker](code/mandatory.py) reads [216 rows](code/mandatory.txt) and should finish with `All maxima through 2^256 - 1 checked`. The [repair checker](code/sparse_repair.py) compares local tests against exhaustive combinations of row solutions. At $M=42259$, eight contacts are feasible individually but at most five can be cleared together. See [the four examples](proofs/sparse-repair.md#8-what-the-finite-feasibility-tests-distinguish).

The [residue checker](code/residue_components.py) tests 70,830 target vectors and 417 rational comparisons. It verifies the 13-row contradiction and the exact joint feasibility counts.

The [cutoff checker](code/cutoffs.py) tests all 24 orders on the four selected rows and compares a pruned tree with 3,342 direct rational path tests.

The [progression checker](code/progressions.py) verifies the exponent arithmetic, three centred moments, a small example at $M=8$ and joint divisor counts on 80,980 indices.

The [closure checker](code/closure.py) verifies the four examples, including the 537 rows added after the initial selection at $M=26195$, and checks 12,908 extensions.

The [request checker](code/forbidden.py) reconstructs the earlier two-cycle example, reads the [three further certificates](code/forbidden.txt) and checks the local graph bound at 5,105 vertices. At rank five, 7,200 orientations pass through order four and none passes order five.

The [cycle checker](code/cycle_identities.py) verifies the minimal 38-clause example, tests the reciprocal identities on 14,516 triangles and quadrilaterals across two graphs, and counts the edges marked at a five-vertex limit.

The [propagation checker](code/propagation.py) reads the [path and pin list](code/propagation.txt), verifies the local conditions for all 319 selected clauses and enumerates signed identities through cofactor 60.

The [competing sums checker](code/competing.py) tests common prime divisors across 22 cofactor intervals, enumerates local conflicts and verifies the four-value Fourier inequality with exact integer arithmetic.

The [correlation checker](code/offsets.py) tests all 7,908 live unforced pairs in those intervals, compares the actual target to the average over translates and verifies five local examples.

The [deletion checker](code/deletions.py) tests all 2,772 deletion edges at prime 1409, measures forced holes and false conflicts in 47 rows, and verifies the signed sums used to determine their private sumsets.

The [count checker](code/counts.py) verifies the integer examples, the rational certificate and binary rank for each of the 153 pairs at 1409. The [norm checker](code/weight_bound.py) tests 1,426,939 candidates against [83 necessary inequalities](code/weight_bound.txt) and verifies both survivors in full. Both programs use only Python's standard library.

The [size-class checker](code/size_classes.py) verifies the [six rational certificates](code/size_classes.txt) and exhausts small signed kernels. The [exchange checker](code/exchange.py) propagates the [four integer vectors](code/exchange.txt) and tests the inequalities at all 697 nodes.

The [signed moment checker](code/moments.py) reads [two integer kernels](code/moments.txt) and proves the finite Fourier bounds by integer comparisons. The [449 checker](code/moment_holes.py) verifies the single false conflict among 2,889 prescriptions and checks both classes at every node.

The [Fourier checker](code/fourier.py) verifies a [second certificate at 449](code/fourier.txt) with ten selected ordinary magnitudes below half their true values. It needs only the Python standard library. The [optional search](code/fourier_search.py) and its numerical dependencies are described in [§7](proofs/fourier.md#7-a-finite-ordinary-test-at-449).

The [energy checker](code/energy.py) compares collision counts over 1,033 primes, checks a signed convolution after all 40,920 four-site deletions in a block and verifies the energy comparison at 449.

### Earlier experiments

```sh
python3 problems/287/code/check.py
python3 problems/287/code/complete.py
python3 problems/287/code/squares.py
python3 -B problems/287/code/switches.py
python3 -B problems/287/code/rows.py
python3 -B problems/287/code/row_sweep.py
python3 -B problems/287/code/dilations.py
python3 -B problems/287/code/repairs.py
python3 -B problems/287/code/parity.py
```

The [packing checks](code/check.py) include a finite tradeoff on 518,732 sets. The [switch experiment](code/switches.py) checks six sums with rational arithmetic. The [row solver](code/rows.py) includes an example where the modular test passes but equality fails. The [dilation tests](code/dilations.py) explore which lower levels can be corrected. The [repair search](code/repairs.py) finds three rows where two corrections conflict if only even deletions are allowed. Freeing one odd site resolves the conflict. The [parity checker](code/parity.py) includes a case requiring two parity changes. These experiments leave the asymptotic estimates to the proofs.

## Submissions and review

The [tracker](https://erdosproblemaday.com/problem/287) acknowledged these partial submissions in December 2026. The log records receipts, with external review pending for the latest submission.

| Topic | Submitted revision | Receipt |
| --- | --- | --- |
| Disjoint pairs | [d99c9fd](https://github.com/davidautentico/erdos_problems_from_jaen/tree/d99c9fdd107eba2b83c7e0e07a92a4e8a4e4acf5/problems/287) | `3xf8tz` |
| Small primes and squares | [6a2c6c0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/6a2c6c008877bbf4d84810daf5349983e1d201c9/problems/287) | `dfgw77` |
| Switches and pruning | [1464d01](https://github.com/davidautentico/erdos_problems_from_jaen/tree/1464d0114fcc4165dc6e775ff979b7288b8d0ec2/problems/287) | `subdqu` |
| Mandatory omissions | [e236c99](https://github.com/davidautentico/erdos_problems_from_jaen/tree/e236c9992753f496bf0f59224e5abdd227da878b/problems/287) | `gvuukt` |
| Prime rows | [9165635](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9165635e8c7fefa70f0f6bc66913c3f20f9ba4eb/problems/287) | `3m5wn5` |
| Dilations | [dcfecd5](https://github.com/davidautentico/erdos_problems_from_jaen/tree/dcfecd50d4be66b640be0e6b8dd0843fe20cae5c/problems/287) | `mq5wph` |
| Simultaneous repairs | [bb87ec2](https://github.com/davidautentico/erdos_problems_from_jaen/tree/bb87ec27647aecf912617259eed375a12e554d77/problems/287) | `ses2v3` |
| Mixed parity | [84849ec](https://github.com/davidautentico/erdos_problems_from_jaen/tree/84849eccae61b3443ff7a8eb2100bd348d193eb8/problems/287) | `ushd5s` |
| Sparse repairs | [443ffe0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/443ffe0a80501f6af2ca00649e20460d43f05aa6/problems/287) | `wcphz3` |
| Actual residues and cycles | [db892d4](https://github.com/davidautentico/erdos_problems_from_jaen/tree/db892d4a9cef6ed1104f7d120db5d4d7ae3c0c4b/problems/287) | `ge4tvh` |
| Variable prime-power cutoffs | [f31e04a](https://github.com/davidautentico/erdos_problems_from_jaen/tree/f31e04ab4762ad48f49106d136711054563746cd/problems/287) | `4hsky7` |
| Single progressions and exact lifting | [7615254](https://github.com/davidautentico/erdos_problems_from_jaen/tree/7615254482d1c8b0cee9dd0fe261da6320fccee1/problems/287) | `7urxzk` |
| Assignment-independent rows | [2f7a842](https://github.com/davidautentico/erdos_problems_from_jaen/tree/2f7a842e6d495d2dbb6ba097f39c830ca757d055/problems/287) | `rdfgpa` |
| Minimal forbidden requests | [f9aa56e](https://github.com/davidautentico/erdos_problems_from_jaen/tree/f9aa56e81fe35723f3181f829b09d41d911071d8/problems/287) | `q464jm` |
| Reciprocal cycle identities | [c323473](https://github.com/davidautentico/erdos_problems_from_jaen/tree/c323473cea8a2f7c8d2c4aa150decb7d0d7e68bc/problems/287) | `4hzyfd` |
| Competing sums and interval coverage | [d9904bf](https://github.com/davidautentico/erdos_problems_from_jaen/tree/d9904bf454e8cca63314311645e3a9a296569d45/problems/287) | `5w6md5` |
| Long paths | [7564d01](https://github.com/davidautentico/erdos_problems_from_jaen/tree/7564d01c1edbb74979b722c56a8dee79bd0a9d6b/problems/287) | `wpp87f` |
| Reciprocal offsets | [ff6bcd0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/ff6bcd03cef4705e406bad71a21394c713d996d0/problems/287) | `yp3paj` |
| Consistency across deletions | [aab3ce3](https://github.com/davidautentico/erdos_problems_from_jaen/tree/aab3ce389590f817a3373779f74b11da1acc9252/problems/287) | `nnfv62` |
| Integer representation counts | [c9248a8](https://github.com/davidautentico/erdos_problems_from_jaen/tree/c9248a890e5e717a52c5dff445e269aa29c58321/problems/287) | `kafugn` |
| Parity and exact sizes | [a4472a7](https://github.com/davidautentico/erdos_problems_from_jaen/tree/a4472a72f9d66ab86d80b37ae2998ae4329e4225/problems/287) | `pngegp` |

## Contribute

Start with the [collision bounds](proofs/energy.md) and the [research log](RESEARCH.md).
