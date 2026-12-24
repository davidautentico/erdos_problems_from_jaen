# Erdős 142 · Sets without arithmetic progressions

[Problem index](../../README.md) · [Original statement](https://www.erdosproblems.com/142) · [Research log](RESEARCH.md) · [Proofs](proofs/) · [Code](code/)

[Results](#what-the-results-tell-us) · [Reproduction](#reproduction) · [Submissions and review](#submissions-and-review) · [Contribute](#contribute)

## Statement

For each fixed integer $k\ge 3$, let $r_k(N)$ be the largest size of a subset of $\{1,\ldots,N\}$ containing no nonconstant arithmetic progression of length $k$. Find an asymptotic formula $f_k$ such that $r_k(N)/f_k(N)\to1$ as $N\to\infty$.

**Open.** Two related questions guide the work here. One asks how many progression-free sets there are for a fixed length $k$. The other lets $k$ vary and asks when $k-1$ points can no longer hit every progression.

## What the results tell us

| Question | Result | Further reading |
| --- | --- | --- |
| Does counting recover the maximum size? | For fixed $k$, the base-two logarithm of the count is asymptotic to the maximum size outside an exceptional set of logarithmic density zero. | [Direct proof and prior work](proofs/counting-addendum.md) |
| Could one step account for too many sets with a single progression? | A sharp entropy bound holds on intervals. Connected subsets show why a small entropy deficit alone is insufficient. | [Run argument](proofs/run-charge.md) · [Induced examples](proofs/step-obstruction.md) |
| When do $k-1$ points cease to suffice? | The first such interval has 122,502 points for $k=352$. | [Exact threshold](proofs/exact-diagonal.md) |

### Exact thresholds for varying lengths

Write $W(k)=\min\{N:r_k(N)\le N-k\}$. For composite $k\ge100$, let $p$ be the preceding prime and $s=\lfloor\sqrt k\rfloor$. Our [exact diagonal result](proofs/exact-diagonal.md) gives $W(k)=(k-1)p+3$ if $k\ge (6s+6)(k-p)$. The [review of the exact theorem](https://erdosproblemaday.com/submission/28b2n2) identifies the first case beyond the two previously known gaps as **$k=352$**, with $p=349$ and $W(352)=122502$. The formula also gives $W(1002)=998000$.

| Gap $g=k-p$ | First $k$ meeting the exact theorem's hypotheses | $W(k)$ | Prior work |
| --- | ---: | ---: | --- |
| $1$ | 102 | 10204 | [Maran et al., Theorem 2.9](https://doi.org/10.1216/RMJ-2018-48-3-885) |
| $2$ | 159 | 24809 | Maran et al., Conjecture 4.1, proved in [Huilgolkar's November 2026 release](https://github.com/hrishikeshio/mixed-van-der-waerden-proofs) |
| $\ge3$ | 352 | 122502 | No earlier statement identified by the reviewers. Priority remains open. |

The [diagonal bound](proofs/diagonal.md) concerns the first $N$ for which $r_k(N)\le N-k$. For composite $k\ge9$, let $p$ be the preceding prime and $s=\lfloor\sqrt k\rfloor$. If $(3s+1)(k-p)\le k$, then $N=(k-1)p+3s(k-p)$ suffices.

### Counting for fixed lengths

Let $F_k(n)$ count all progression-free subsets of $\{1,\ldots,n\}$, including the empty set. Write $H(n)=\log_2 F_k(n)$. Extending $H(n)\sim r_k(n)$ to **every** sufficiently large interval is an intermediate goal. An explicit asymptotic formula would still require an estimate for one of these quantities.

The [direct proof](proofs/counting-addendum.md) uses the decision tree to replace the external container theorem in the earlier argument. The [counting note](proofs/counting.md) relates $r_k(n)$ to the logarithm of the number of progression-free sets for each fixed $k\ge3$ outside an exceptional set of logarithmic density zero. The [research log](RESEARCH.md) explains the remaining obstacles.

The [single-progression note](proofs/one-progression.md) gives a sufficient condition for removing the exceptional scales in the counting comparison. Let $F$ count subsets with no progression and $G$ those with exactly one. If $G=o(F\log F)$, then $r_k(n)\sim\log_2 F$. The note also gives an unconditional estimate for $\log_2 F$ using inclusion-exclusion on subsets in which each point lies in few progressions. The smallness condition and an explicit growth rate remain open.

### How many sets have a single progression of a given step?

Write $G_d(n)$ for the number of sets with exactly one progression, of step $d$. For a uniform free set $X$, put $B=\log_2 F_k(n)-2\mathbb E|X|$. The [run argument](proofs/run-charge.md) gives the sharp uniform bound
$$
 \max_d G_d(n)/F_k(n)\le
 \frac{B}{(2^k-1)\log_2(2^k-1)-2k(2^{k-1}-1)}.
$$
It also bounds the peak by the blocking weight and by the local change of entropy density. This gives $o(\log F_k(n))$ outside a set of logarithmic density zero. The subpolynomial peak estimate for all intervals remains open.

Let $T_{d,j}$ count sets with exactly $j$ progressions, all disjoint and of step $d$. The [conflict count, Sections 4–5](proofs/run-conflicts.md) gives, for every $j\ge2$ and all sufficiently large $n$,
$$
 \frac{G_d}{F_k(n)}\le C_k^j\left((\ln n)^2+\left(\frac{T_{d,j}}{F_k(n)}\right)^{1/j}\right).
$$
A polynomial peak would force many sets with disjoint progressions at the same step. The [companion proof](proofs/disjoint-steps.md) gives a longer range of orders on a hypothetical exceptional plateau. The required subpolynomial upper bound remains open.

The [second-moment reduction](proofs/available-degrees.md) shows that finding any order $2\le j=o(\ln n)$ with $T_{d,j}/F_k(n)\le n^{o(j)}$ uniformly in $d$ is equivalent to proving it for **order two**. Section 6 gives a test using only counts of progressions completed by one extra site. The [separation example](proofs/moment-separation.md) explains why small counts at one order need not persist at the next order on induced subsets.

For a uniform free sample, let $M_{d,0}$ count the step-$d$ progressions all of whose sites can individually be added while remaining free. The [interval moment bound](proofs/run-moments.md) gives $\mathbb E M_{d,0}^2\le C_{k,\eta} A(1+A)$ at $A=\lceil n/m\rceil H(m)-H(n)$ for $n/m\ge(1+\eta)\ln n$, with $H=\log_2 F_k$. The [sample maximum](proofs/typical-runs.md) also has a bound when the step is chosen after seeing the sample. On any exceptional plateau as in the next section, even a polynomially small fraction of samples with $\max_d M_{d,0}<n^{\beta/2}$ would give a contradiction.

The [induced example](proofs/step-obstruction.md) shows why even a tiny counting deficit is insufficient on its own. For triples and **any** prescribed $1\le d\le N/400$, there exist connected subsets $S\subseteq[N]$ with $\log_2 F(S)-r(S)=o(1)$ but $G_d(S)/F(S)=N^{1-o(1)}$. Section 7 explains why the examples contribute exponentially little to the count on the full interval.

### How often is the maximum small?

Write $\Phi=\max_d M_{d,0}$ and $\Delta=H-r_k(n)$. A sample has $\Phi=0$ exactly when it lies in a unique inclusion-maximal free set. The [extension argument](proofs/extension-cubes.md) and [disjoint progression argument](proofs/exponential-plateau.md) give the equivalence
$$
 H\sim r_k(n)\quad\Longleftrightarrow\quad \Pr(\Phi=0)\ge 2^{-o(H)}.
$$
For each fixed $\delta>0$, the extension bound gives $\Pr(\Phi<n^\delta)\ge n^{-O(1)}$ if $\Delta=O(\log n)$. The all-length probability question is equivalent to a lower bound on the number of free sets needed to realize every trace on every support with few progressions per step. On an exceptional plateau of parameter $\beta>\delta$, the probability would be at most $2^{-cH}$.

A [connected induced example](proofs/small-maximum-obstruction.md) has $\Delta=(\log_2 N)^2+O(1)$ and $\Pr(\Phi<N^\delta)=(1+o(1))2^{-\Delta}$ for each fixed $0<\delta<1$. This shows why an argument using only the deficit can fail. The example is exponentially rare under the full interval law.

### How many rows reproduce all traces?

Let $C_t$ be the fewest free sets needed to realize every free intersection with every support having at most $t$ progressions of each step. Let $\tau_t(X)$ count the fewest deletions needed to make the available sites of $X$ such a support. For fixed $\eta>0$, whenever $n/m\ge (1+\eta)\ln n$ the [adaptive trace packing](proofs/adaptive-traces.md) gives
$$
 \log_2(F/C_t),\quad \mathbb E\tau_t(X),\quad \mathbb E\Phi
 \ \ll_{k,\eta}\ \lceil n/m\rceil H(m)-H(n).
$$
A logarithmic partition cost would give the desired polynomial ratio. The existence of such a comparison at every length is open.

The [weighted tests](proofs/weighted-traces.md) show that $\log_2 C_t\sim H$ exactly when $-\log_2\mathbb E 2^{-\tau_t}=o(H)$ at the same threshold. The [single-support argument](proofs/trace-compression.md) gives $\log_2 C_0\sim H$ exactly when $r_k(n)\sim H$. It also shows that a hypothetical exceptional plateau of parameter $\beta>\delta>0$ would force $C_{\lfloor n^\delta\rfloor}/F\le2^{-cH}$. The [disjoint-block construction](proofs/parallel-traces.md) shows why a single support or a tree choosing its support before seeing every bit can lose exponentially on induced systems.

### What can we see after hiding a sparse set of sites?

Hide each site independently with probability $n^{-a}$ for fixed $0<a<1/2$. Fix the visible bits of a uniform free sample. Remove hidden sites forced to zero and connect hidden sites that still occur in a common constraint. A component on two sites has three possible completions. Retain the step labels of the original progressions giving this constraint.

The [restriction theorem](proofs/hidden-pairs.md) shows that the polynomial lower bound for $\mathbb E 2^{-\tau_{\lfloor n^\delta\rfloor}}$ for every $\delta>0$ is equivalent to the following statement for every $a$. With at least inverse polynomial probability **each step occurs on at most a constant number of these isolated pairs**. A fixed fractional deficit would force $\Omega(n^{-2a}H)$ pairs in total with high probability even without a plateau. The distribution of their steps remains open.

The [sample-wise cut bound](proofs/sample-cuts.md) gives another sufficient condition using the log probabilities of the observed restrictions to opposite sides of a random cut. For the interval grids above it bounds $\tau_0$ by a constant times the partition cost plus $\exp(O(\sqrt{\ln n}))$ outside an arbitrarily small inverse polynomial fraction of the samples.

### How often can an isolated pair repeat a step?

Write $J_*$ for the largest number of isolated pairs carrying a common step, and let $p$ be the hiding probability. With $H=\log_2 F(n)$ and any fixed $\gamma>0$, the [full interval tail bound](proofs/pair-tail.md) gives $J_*=O_{k,\gamma}(1)$ with probability tending to one whenever
$$
 p^2H\le \exp\big(-\gamma\sqrt{\ln(2n/H)}\big).
$$
A small partition cost improves this range. The unconditional estimate allows rates above $n^{-1/2}$ by a growing factor. It leaves open every fixed $p=n^{-a}$ with $0<a<1/2$ at arbitrary lengths.

The [partition comparison](proofs/pair-partitions.md) bounds all pairs crossing a residue partition at once and counts completions in a single residue class. The [conditional criterion](proofs/pair-repetition.md) expresses the probability of bounded repetition using a graph computed before hiding sites. The [moment calculation](proofs/pair-moments.md) identifies the first possible coefficient in the masking probability and compares it with counts of disjoint progressions.

### What do the residue classes tell us under the actual exterior law?

For a prime $q>k$ and one class $V$, fix the sampled exterior $U=X\setminus V$. The sites $A_U$ of $V$ individually insertable into $U$ admit exactly $F(A_U)$ free completions. A second count restores certain blocked sites with a witness of step $d$. The [ratio comparison](proofs/residue-ratios.md) caps each ratio at two, sums its logarithm over classes and averages over primes near $n/\exp(\sqrt{\ln n})$. The resulting scores $S_d$ recover the test for bounded repetition at each fixed masking exponent and threshold in [Section 4](proofs/residue-ratios.md#4-a-fixed-repetition-threshold). Their joint distribution remains the obstacle.

The [entropy comparison](proofs/residue-entropy.md) uses smaller primes up to $2\ln n$. It compares the log count on the entire interval with the sum of log counts given each class's exterior. Keeping the decision-tree answers fixed gives an equivalent probability test for $H\sim r$ along any sequence. Removing those answers gives a sufficient test with a stronger probability requirement. No entropy plateau is assumed in either direction.

### How much can the steps contribute together?

The [joint degree estimate](proofs/joint-degrees.md) gives $\mathbb E\sum_d M_d=O_k(H)$ at every length. It also implies $G/F=O_k(H)$ for the number $G$ of sets with exactly one progression. The [joint score estimate](proofs/joint-scores.md) bounds the expected **sum** of the uncapped scores by $O_k(H)$, and both this sum in expectation and $G/F$ are $o(H)$ outside a set of logarithmic density zero.

Let $\Delta=H-r_k(n)$ and $u=\max(1,\Delta)$. On a common event of probability at least $2^{-\Delta-1}$, the sum of available progression counts and uncapped scores is at most
$$
 u\exp(C_k\sqrt{\ln(2H/u)})+\exp(O_k(\sqrt{\ln n})).
$$
The probability estimate comes from giving sites outside a maximum set half weight. The general bound in [Section 1](proofs/joint-scores.md#1-scores-over-all-steps) allows an arbitrary support and pays only for the excess over its counts at each step. An inverse polynomial lower bound for small scores at all lengths remains open.

With independent hiding of rate $p$, the chance of **no surviving constraint** is at least inverse polynomial when $p^2H=O(\ln n)$. The proof in [Section 5](proofs/joint-scores.md#5-what-follows-for-isolated-pairs) gives the exponential rate for a wider range. Bounded repetition permits many different steps to survive. The fixed-exponent problem still needs that distinction.

### How large would two entropy drops have to be?

The [blocking and entropy argument](proofs/blocking-entropy.md) compares entropy densities at $n$ and at shorter lengths down to $n/\ln n$. A fixed fractional deficit would force **both** drops to occur closer than that cutoff, with explicit dependence on the deficit in (9)–(10). The proof assigns a weight to every site where insertion creates a progression. If the shorter entropy density stays flat to a factor $\beta\ln n$ with $0<\beta<1$, a surviving deficit would require a positive fraction of that weight on sites whose every witness uses one of just $n^{1-\beta+o(1)}$ steps. Section 6 excludes the previous localized matching as an explanation in the full interval. Dispersed obstructions remain possible.

The [fixed-step consequence](proofs/single-steps.md) tests the concentration without conditional weights. If the counting exponent fails by a fixed fraction while the density stays flat down to the shorter scale above, then for some step $d$, the number of sets containing exactly one progression, of step $d$, divided by $F_k(n)$ is at least $n^{\beta-o(1)}$.

### Unions and intersections

The [union criterion](proofs/union.md) relates the counting question to the probability that two independent uniform progression-free sets have a progression-free union. It also bounds the number of maximum sets. The criterion works at each scale. Establishing its probability estimate for every sufficiently large interval remains open.

The following notes investigate the contribution of large components.

* [Residue cuts](proofs/cuts.md) bound the cost of splitting the tree into smaller components. At fixed precision the bound holds throughout all but $O(\sqrt J)$ of the first $J$ dyadic intervals. This controls the cost of the cut. The remaining components can still have a large total cost.
* [Overlap](proofs/overlap.md) bounds the probability that a pair has both a large intersection and many points needed to hit the progressions in its union. For $H=\log_2 F$, an intersection of size at least $H/4$ with probability $2^{-o(H)}$ is equivalent to the sharp counting exponent.
* [Actual union components](proofs/union-components.md) give an exact weighted sum. Section 4 proves that a natural estimate using only cover sizes loses too much on every sufficiently large interval.
* [Simultaneous switches](proofs/switches.md) give an equivalent test on one sample and a consequence for the numbers of sets with exactly $j$ progressions. A proof that the test succeeds at all lengths is still missing.

### Lower bounds for the overlap probability

Write $H(n)=\log_2 F_k(n)$ and let $D$ be the intersection size of two independent uniform progression-free sets. The [fixed logarithmic comparison](proofs/grid-threshold.md) shows that $\Pr(D\ge H(n)/4)\ge2^{-o(H(n))}$ and $H(n)\sim r_k(n)$ along a sequence if either of the following holds for some fixed $\eta>0$.

* At some $m\le n/((1+\eta)\ln n)$, the shorter entropy density $H(m)/m$ is at most $(1+o(1))H(n)/n$.
* At some $N$ with $N/((1+\eta)\ln N)\ge n$, the longer entropy density $H(N)/N$ is at least $(1-o(1))H(n)/n$.

The [quantitative estimates](proofs/lower-overlap.md) give a quadratic cost in the local density change with a separate error for the decision tree. At **every** length they give a subexponential probability cost for $D\ge x_nH(n)$ whenever $x_n\to0$. The fixed threshold $1/4$ at every length is still open. Section 7 explains why long grids can miss even a matching of forbidden progressions.

## Reproduction

Start each command block at the repository root unless it continues in the same directory. Use Python 3.9 or later and keep assertions enabled. Some longer enumerations require a C++17 compiler with 128-bit integer support.

```sh
python3 problems/142/code/check.py
```

The first three lines give $W(4)=12$, $W(6)=28$ and $W(8)=52$. The remaining lines compare bounds. Larger thresholds rely on the mathematical argument.

### Prescribed steps and induced examples

Run these checks with Python 3.9 or later from the repository root.

```sh
python3 problems/142/code/run_charge.py
python3 problems/142/code/step_obstruction.py
python3 problems/142/code/prescribed_geometry.py
python3 problems/142/code/step_instance.py
```

* The first program exhausts $k=3,4,5$ through length 14 at five activities. Prefix inequalities are checked by integer products. The Jensen and coefficient checks use floating point. Rational logarithm bounds check the first inequality for triples against the stored tables through 69.
* The second reconstructs all triples of four small cores and their enlargements. It computes the counts by a cyclic transfer and checks the smallest case by enumerating the choices in the triple layer. The finite models use $s=1,2,3$ and a small free filler to check geometry and counting. The asymptotic construction uses $s=D^3$.
* The third checks the replacement of the final digit for four prescribed steps, including the least common multiple through 41.
* The last verifies the inequalities for the $D=64$ core in $[2^{1060}]$. The deficit is less than $0.023$ bits while $G_1/F>2^{304}$. This is an integer check of the counting bounds without enumerating the core.

The last row of `run_charge.py` should read `69 0.4430426 8.1445574`. The second number is the observed maximum ratio and the third is its upper bound from $B$.

### Disjoint progressions at a prescribed step

Run `python3 problems/142/code/run_conflicts.py` for the two counts of the same disjoint families, the inverse maps and the finite sampling checks. Run `python3 problems/142/code/disjoint_steps.py` to test the weighted decoding and edits on every sublist of the selected families at three small lengths.

For the second-moment proof, run `python3 problems/142/code/available_degrees.py` and `python3 problems/142/code/light_runs.py`. They check the decoding, graph comparison and counts of pairs of runs on small intervals. Run `python3 problems/142/code/moment_separation.py` for the integer and rational bounds on the induced example.

Run `python3 problems/142/code/run_moments.py` for the cut likelihood identities, ordered repairs, changes under single deletions and the counting map for typical samples.

### Unique extensions and small maxima

Run `python3 problems/142/code/extension_cubes.py` with Python 3.10 or later. For $k=3,4,5$ through length 15 it checks the greedy map, reconstruction for each outside set, and availability after clearing a neighborhood. The columns count free sets, maximum size, unique extensions, outside groups, collisions within groups, trace tests, neighborhood trials and empty neighborhoods. Trace tests and independent maximal-extension counts run only through length 10. Run `python3 problems/142/code/tilted_maximum.py` for rational bounds on the $D=64$ induced example.

The [triple histograms](code/small_maxima.txt) list $n,F_3(n)$ and the counts with $\Phi=0,1,\ldots,\max(0,n-2)$ in that order. From the repository root, run the following without disabling assertions.

```sh
cd problems/142/code
clang++ -O3 -std=c++17 small_maxima.cpp -o /tmp/ep142maxima
/tmp/ep142maxima 50 > /tmp/ep142maxima.txt
diff small_maxima.txt /tmp/ep142maxima.txt
python3 check_small_maxima.py < small_maxima.txt
clang++ -O3 -std=c++17 check_maxima50.cpp -o /tmp/ep142check50
/tmp/ep142check50 > /tmp/ep142check50.txt
tail -1 small_maxima.txt | diff - /tmp/ep142check50.txt
```

The first enumeration tracks the available sites as it adds increasing sites and counts each set on every prefix containing it. Once $n-2d$ is at most the current maximum, later steps cannot improve it. The second enumeration adds decreasing sites and recomputes blocked sites directly from pairs. The Python checker compares totals with [the earlier counts](code/counts3.txt), recomputes every bin through length 15 and prints bounds on $C_t$ for $t=0,1,2$.

Only inclusion-maximal supports need testing. Every trace on a smaller support extends by zeros. Group the free sets by trace on each maximal support. A group of size one forces its sole member. After including all forced members, deduplicate the groups still needing representatives. A disjoint collection gives a lower bound on further representatives. Greedily choosing a member of the largest number of remaining groups gives an upper bound. At length 15 the two bounds agree for $C_0=862$ and $C_1=1291$. For $C_2$ they give $1648\le C_2\le1667$.

### Weighted trace certificates

Run from the root with Python 3.10 or later and assertions enabled.

```sh
python3 problems/142/code/adaptive_traces.py
python3 problems/142/code/weighted_traces.py
python3 problems/142/code/parallel_traces.py
```

The first checker tests the adaptive query paths, the weighted cuts and all common bit assignments through length 10 for triples and four-term progressions. Its last column optimizes the bit assignment for the specified tree only. The second tests deletion paths and both weights through length 10 for $k=3,4,5$. The third checks the certificates for disjoint blocks and the progression lists in ten digit constructions. The finite computations do not check asymptotic rates.

### Hidden pairs and sample-wise cuts

Run the following from the root with Python 3.10 or later and assertions enabled.

~~~sh
python3 problems/142/code/hidden_pairs.py
python3 problems/142/code/sample_cuts.py
~~~

For $k=3,4,5$ the first checker compares the surviving constraints with all completions through $n=10$. It counts each mask once per sample. Its last column counts sample-mask pairs having at least two isolated components carrying the same step. These raw counts give equal weight to all masks. The second checker tests the adaptive decoder and the conditional likelihood estimates for every oriented cut through $n=8$ using exact arithmetic. Neither tests asymptotic rates.

### Repeated steps

Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 problems/142/code/pair_partitions.py
python3 problems/142/code/pair_repetition.py
~~~

Both programs use $k=3,4,5$ through $n=10$. The first checks the partition and class bounds with integer weights at $p=1/3$. Its last two columns give the mass of $J_*\ge2$ and the total mass in the same units. At $k=3,n=10$ the probability is $120528/16415622$. The program also checks a separate tie at $k=3,n=14$. The second checks the three possible fillings, the product lower bound at $p=1/3$, the factorial moments by mask size and the leading coefficients. The fourth column counts sample-mask pairs without weights. These computations check finite steps of the proofs.

### Completion counts

~~~sh
python3 problems/142/code/residue_counts.py
~~~

Use Python 3.10 or later with assertions enabled. The checker enumerates all free rows for $k=3,4,5$ and $k+2\le n\le12$. It checks the conditional path weights, both edits, the class ratios and their cap, and the losses from removing a class. It also checks all simultaneous resamplings and the repair rule for the tested primes through $q=5$ and $n=9$. It uses primes $q>\max(k,\sqrt n)$ up to $n$ to exercise the finite inequalities at small sizes. The asymptotic prime range and probability estimates rely on the proofs.

### Joint degrees and masking

~~~sh
python3 problems/142/code/joint_scores.py
~~~

Run with Python 3.10 or later and assertions enabled. The checker enumerates free sets for $k=3,4,5$ through length 11, tests the simultaneous edits and their decoder, and checks the tilted occupancy identity and counts in the residue classes. The printed cube probabilities use the exact numerator and denominator at hiding rate $1/3$ through length 9. Two additional cases test two roots with two arms each on 14 sites and a blocked site with eight witnesses on 21 sites. The finite computations do not verify the asymptotic bounds.

### Blocking entropy and fixed steps

Run `python3 problems/142/code/blocking_entropy.py` to test (2)–(3) for $k=3,4$ through length 13. The program tests two reveal orders, every binary partition through length 9 and the two orientations of the strip partitions through 13. It exponentiates the entropy inequalities to compare integer products exactly. Only the displayed decimal summaries use floating point. Run `python3 problems/142/code/packing_check.py` to enumerate triples on the two interval packings through $l=100$.

* `python3 problems/142/code/single_steps.py` reconstructs each step total for triples from [the span data](code/triples.txt) through 73 and checks every step by direct enumeration through 16.
* `python3 problems/142/code/witness_steps.py` uses the full uniform law for triples at seven lengths through 24. It splits a blocked site's weight equally among its witnessing progressions, including multiplicity when several have the same step. The output gives the fraction of weight with one witness, the entropy of the normalized step weights, the log of the number of available steps and the largest step mass. The logarithms are numerical.

### Unions and overlap probabilities

Run `python3 problems/142/code/union_check.py` from the repository root. The program checks interpolation and equality on all 7,580 families of inclusion-minimal nonempty forbidden sets on five labelled points. It tests the interval formulas against the saved size counts, including direct pair enumeration through n=11 and a subset transform through n=16. The last two columns give the probabilities of no triple and of at most one disjoint triple in the union. A dash means the latter probability was not computed.

Run the exact checks from the repository root with Python 3.9 or later.

```sh
python3 problems/142/code/lower_overlap.py
python3 problems/142/code/grid_threshold.py
```

For triples through length 28, the first script compares lower bounds on the **number of ordered pairs** with the [joint histogram](code/overlap.txt). The finite bound sums (6) after optimizing $0\le h\le s$ separately in each leaf. The path bound takes the better of using the exact mass of short paths or counting only pairs on the same successful path, again per leaf. The script also checks prescribed-step matchings with a ternary seed. The second script tests both orientations of the partitions through length 96, stopping the primes at the first product above $n$. These checks do not test the asymptotic prime number theorem.

### Reproduce the counts

From the repository root, use a C++17 compiler supporting unsigned 128-bit integers and Python 3.9 or later.

```sh
cd problems/142/code
clang++ -O3 -std=c++17 count.cpp -o /tmp/count142
/tmp/count142 3 1 30 | python3 verify_counts.py
/tmp/count142 4 1 22 | python3 verify_counts.py
python3 verify_counts.py < counts3.txt
```

The arguments are k, first n and last n (inclusive, at most 127). Each line lists k, n and the counts for sizes zero through the maximum. The program visits every permitted subset, so runtime grows quickly. To regenerate the entire table, run `/tmp/count142 3 1 69 > /tmp/counts142.txt` and compare it with `counts3.txt` using `diff`. This can take hours. The Python script checks all coefficients by brute force through n=16, checks the coefficient of size k and tests reflection parity for triples. Its summary columns are k, n, maximum size, total count and the base-two logarithm of that count divided by the maximum size.

### Decision tree and exact checks

Run the following from the repository root.

```sh
cd problems/142/code
python3 tree.py 3 19 2
python3 tree.py 4 14 2
clang++ -O3 -std=c++17 one_triple.cpp -o /tmp/one142
/tmp/one142 30 | python3 check_one.py
python3 check_one.py < triples.txt
```

The tree arguments are k, maximum n and threshold L. The output shows the leaf count, maximum number of free coordinates, exact F, the lower estimate Q and the difference of their logarithms in bits. The implementation uses exact integer powers to select queries. It checks all subsets through n=14. The inclusion-exclusion tables can grow exponentially.

The [triple table](code/triples.txt) gives n, F, G, then the numbers of sets with minimum zero, maximum n−1 and one triple, grouped by step starting at 1. Run `/tmp/one142 73 > /tmp/one142.txt` and `diff triples.txt /tmp/one142.txt` to regenerate and compare the entire table. This search can take hours. The checker verifies all columns through n=16, checks the previous enumeration of F through n=69 and recomputes G from the step histograms.

### Simulations

The [sampling note](proofs/sampling.md) separates exact identities, integration error and unverified mixing. These experiments concern triples and supply no premise for the proof. In `problems/142/code`, run

```sh
clang++ -O3 -std=c++17 check_sample.cpp -o /tmp/check142
/tmp/check142
python3 compare.py
```

To repeat the longer runs, use `sh sample_runs.sh > /tmp/linear142.txt` and `sh log_runs.sh > /tmp/log142.txt`. The scripts fix the seeds. Random distribution implementations can differ between C++ libraries. The comparison script reads the committed files.

Both [linear](code/samples.txt) and [logarithmic](code/log_samples.txt) tables begin with n, grid resolution, measurement sweeps per grid point, seed and mode. Mode 0 increases the weight from an empty start and mode 1 decreases it from a ternary start. The linear table then reports estimated log₂ F, G/F, mean size and G/(F log₂ F). The logarithmic table reports the two estimated endpoint sums in bits, including the tail allowance in the second, and estimated G/F.

### Diagonal checks

Run the following from the repository root with assertions enabled.

```sh
cd problems/142/code
python3 check_diagonal.py
clang++ -O3 -std=c++17 small_diagonal.cpp -o /tmp/ep142small
/tmp/ep142small
```

The Python checks validate explicit hitting sets by scanning every residue class for every feasible step. The C++ search rules out an 11-point hitting set on 124 sites. Together the checks give $W(12)=124$, as confirmed in the [corrected review](https://erdosproblemaday.com/submission/j6nvfu). The Python script checks the first admissible case in each row above. At $k=352$ it checks the construction on 122501 sites and the theorem’s arithmetic hypotheses. The upper bound at 122502 rests on the proof.

### Pairs reaching a common leaf

The [conditional union calculation](proofs/leaf-pairs.md) separates the effect of conditioning on the same leaf from the probability of avoiding progressions inside that leaf. For a quick check run

```sh
cd problems/142/code
python3 leaf_pairs.py 16 2 3 4
python3 leaf_obstructions.py 8 12 16
```

For the full tables, use the commands below from the same directory. Allow roughly 40 minutes on the original machine.

```sh
python3 leaf_pairs.py 48 2 3 4 > /tmp/leaf_pairs.txt
diff leaf_pairs.txt /tmp/leaf_pairs.txt
python3 leaf_obstructions.py 8 12 16 20 24 28 32 36 40 44 48 52 54 56 > /tmp/leaf_obstructions.txt
diff leaf_obstructions.txt /tmp/leaf_obstructions.txt
```

In the first table, loss is the negative binary logarithm of the probability of a free union. Pin cost is the log ratio of all compatible pairs to compatible pairs reaching a common leaf. Collision cost is the negative log probability of reaching a common leaf. Conditional loss is the negative log probability of a free union given that event. In the second table, the first two statistics give the probability of any isolated minimal constraint and their mean number under the common-leaf conditioning. The last three give the full conditional loss, the relaxed loss and their difference.

For the connected-component extension, run `python3 components.py 8 12 16 20 24 28 32 36 40 44 48 50` in the same directory. Compare with [components.txt](code/components.txt). The cutoff columns report the conditional loss in bits after ignoring union constraints on components with at most that many vertices. The individual samples remain progression-free.

### Large components and intersections

Run the following from the repository root. Full enumeration is expensive. For a short run use 16 as the maximum in both C++ commands and only sizes 8, 12 and 16 for the leaf calculations. Each Python checker also accepts the corresponding stored table on standard input.

```sh
cd problems/142/code
clang++ -O3 -std=c++17 union_components.cpp -o /tmp/ep142uc
/tmp/ep142uc 31 22 > /tmp/ep142uc31.txt
diff union_components.txt /tmp/ep142uc31.txt
python3 check_union_components.py < union_components.txt
clang++ -O3 -std=c++17 overlap.cpp -o /tmp/ep142overlap
/tmp/ep142overlap 28 > /tmp/ep142overlap28.txt
diff overlap.txt /tmp/ep142overlap28.txt
python3 check_overlap.py < overlap.txt
python3 free_components.py 8 12 16 20 24 28 32 36 40 44 48 50 52 > /tmp/ep142-free.txt
diff free_components.txt /tmp/ep142-free.txt
python3 cuts.py 8 12 16 20 24 28 32 36 40 44 48 50 > /tmp/ep142cuts.txt
diff cuts.txt /tmp/ep142cuts.txt
```

* [Union components](code/union_components.txt) count ordered free pairs by the largest nontrivial component of the triples in their union. After n come bins 0 through n, using 0 for no triple. The remaining bins 0 through $\lfloor n/3\rfloor$ count unions with exactly that many triples, all disjoint. The program squares subset counts and uses Möbius inversion. The second argument is the number of low bits for the transform, at most the smaller of n and 23, with at most 15 high bits. Use `/tmp/ep142uc 16 12` for the short run.
* [Overlap](code/overlap.txt) gives n, r and joint counts for $D=0,\ldots,r$ in increasing order, then $T=0,\ldots,r-D$ within each row. Here D counts common points and T counts the fewest deletions needed in the union. Deleting the points of the first set outside the second proves $T\le r-D$. The program uses a byte per subset and visits every unordered pair including the diagonal, restoring ordered multiplicities. Both checkers use direct enumeration through 11.
* [Free sites without pins](code/free_components.txt) gives n, L, leaf count, distinct free masks, largest induced independence number, and the log gaps between the unrestricted counts and the largest free-mask counts at 1 and 3. The cutoff columns use the law in the last section of [the leaf note](proofs/leaf-pairs.md).
* [Parity cuts](code/cuts.txt) give n and L, then the log increase from relaxing the leaves and its upper bound $G_t(2,n)$ for $t=1,3$ in turn. Both increases include the pin weights in [equation (1)](proofs/cuts.md). The remaining columns are means under the original activity-three leaf law. They report the number of removed constraints and the largest **nontrivial** component size before and after the cut, with zero when only isolated sites remain. Isolated sites are included when calculating the polynomials.

### One-set insertions and exclusive covers

```sh
cd problems/142/code
clang++ -O3 -std=c++17 switches.cpp -o /tmp/ep142sw
/tmp/ep142sw 1 50 > /tmp/ep142sw.txt
diff switches.txt /tmp/ep142sw.txt
python3 check_switches.py < switches.txt
python3 exclusive.py
```

The [switch table](code/switches.txt) lists n, a maximum triple-free set encoded as a bit mask starting at bit zero, then two counts per value of $\sigma$ from zero through r. The first counts all free sets and the second counts subsets of that particular maximum. The checker verifies totals, the optimized thinning bound and both distributions by direct enumeration through 14. For a short run use `/tmp/ep142sw 1 16 | python3 check_switches.py`.

The [individual exclusions note](proofs/forced.md) gives an exact identity for the remaining conflicts. The exclusive-cover script enumerates all 7,580 antichains of nonempty forbidden subsets on five sites. It computes the exclusive cover numbers by branching on an uncovered edge. It tests the marked-projection identity in each group with fixed first set and union. It also checks the weighted cover and overlap inequalities at seven values of the parameter and checks the component size inequality for three small progression hypergraphs. These floating-point comparisons supplement the analytic proof.

For the [decomposition of the exclusive cover number](code/tail_covers.txt), use these commands.

```sh
cd problems/142/code
clang++ -O3 -std=c++17 tail_covers.cpp -o /tmp/ep142tc
/tmp/ep142tc 1 28 > /tmp/ep142tail.txt
diff tail_covers.txt /tmp/ep142tail.txt
python3 check_tail.py < tail_covers.txt
```

The arguments are the first and last n, inclusive, between 1 and 28. Each line starts with n and the least integer at least $H/4$. For ordered pairs with at least that many common sites the remaining entries are triples giving the number of individually excluded sites, the minimum additional deletions and the count of such pairs. The checker uses the overlap table and independently tries every deletion set through 12.

### A connected obstruction

The [connected induced example](proofs/connected-example.md) shows that the square-root dependence on the intersection loss is optimal in order even for connected induced progression hypergraphs of size comparable to the maximum free size in the ambient interval. One vertex has high degree. Run `python3 problems/142/code/connected.py` from the repository root to enumerate the induced progressions and compare the product formulas against exhaustive enumeration on examples of up to 19 sites.

## Submissions and review

On 22 December 2026 the tracker marked the [original diagonal bound](https://erdosproblemaday.com/submission/j6nvfu) VERIFIED and the [density-one counting result](https://erdosproblemaday.com/submission/dq5mu5) PARTIAL. The tracker subsequently marked the [exact diagonal theorem](https://erdosproblemaday.com/submission/28b2n2), the [single-progression test](https://erdosproblemaday.com/submission/8e2d2z) and the [union criterion](https://erdosproblemaday.com/submission/sf6wc7) VERIFIED. These are AI reviews of partial results. The fixed-length asymptotic remains open. See [Huilgolkar](https://github.com/hrishikeshio/mixed-van-der-waerden-proofs) for the earlier prime-gap-two theorem and [Pollard and OpenAI Codex](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) for the prior logarithmic-density-one result.

The tracker published nine more AI reviews on 23 December 2026. Each verdict covers the claims examined in the linked review. For example, the blocking entropy review excluded the fixed-step supplement. The three latest submissions are awaiting review.

| Topic | Submitted revision | Tracker review or receipt |
| --- | --- | --- |
| Overlap and fragmentation | [3e10b9f](https://github.com/davidautentico/erdos_problems_from_jaen/tree/3e10b9f4386aac6fc1e4e250486692c329418b3c/problems/142) | [VERIFIED · 5r89ga](https://erdosproblemaday.com/submission/5r89ga) |
| Connected example | [5fb6a39](https://github.com/davidautentico/erdos_problems_from_jaen/tree/5fb6a394536834057ae43afecd77442a0b7fbe82/problems/142) | [VERIFIED · k33pfn](https://erdosproblemaday.com/submission/k33pfn) |
| Lower bounds for overlap | [d39d484](https://github.com/davidautentico/erdos_problems_from_jaen/tree/d39d484ceab391fb36853123dddadfc8e5601099/problems/142) | [VERIFIED · 7gu5c5](https://erdosproblemaday.com/submission/7gu5c5) |
| Blocking entropy | [41fb3f6](https://github.com/davidautentico/erdos_problems_from_jaen/tree/41fb3f6d18b722ab2d9adfc527888b2b9cdc4199/problems/142) | [VERIFIED · qptbrh](https://erdosproblemaday.com/submission/qptbrh) |
| Prescribed steps and induced examples | [eedb78f](https://github.com/davidautentico/erdos_problems_from_jaen/tree/eedb78fcd609090ce1eac27500144c128fc4b7e8/problems/142) | [VERIFIED · dq399k](https://erdosproblemaday.com/submission/dq399k) |
| Conflicts and disjoint progressions | [2b7fd5e](https://github.com/davidautentico/erdos_problems_from_jaen/tree/2b7fd5e901642690befc204614664f483a95998f/problems/142) | [VERIFIED · t94hjs](https://erdosproblemaday.com/submission/t94hjs) |
| Available sites and moment comparison | [616eb33](https://github.com/davidautentico/erdos_problems_from_jaen/tree/616eb338a451354b10daf23eeb259e251a65f19d/problems/142) | [VERIFIED · mc76rw](https://erdosproblemaday.com/submission/mc76rw) |
| Interval moments and typical maxima | [95aaac6](https://github.com/davidautentico/erdos_problems_from_jaen/tree/95aaac64c66c050038a0abcbb47b022282cba9ca/problems/142) | [VERIFIED · mbxkqp](https://erdosproblemaday.com/submission/mbxkqp) |
| Small maxima and trace covers | [57998f5](https://github.com/davidautentico/erdos_problems_from_jaen/tree/57998f518029134918c00d28a47c4119ef0821fd/problems/142) | [VERIFIED · 6whtv7](https://erdosproblemaday.com/submission/6whtv7) |
| Adaptive and weighted trace covers | [9da978e](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9da978e57b94a01ba4ed02b71f77c844d96d5d8a/problems/142) | Pending · `42r6nf` |
| Sparse restrictions and sample-wise cuts | [ed99e28](https://github.com/davidautentico/erdos_problems_from_jaen/tree/ed99e2845363accd59fd9827ec468e2c38b71951/problems/142) | Pending · `5ca3cd` |
| Repeated steps on isolated pairs | [7bde747](https://github.com/davidautentico/erdos_problems_from_jaen/tree/7bde7472ee3665cfff4b383b5f767e9ab5495bb1/problems/142) | Pending · `3kghvu` |
| Residue completion entropy and capped ratios | [6197202](https://github.com/davidautentico/erdos_problems_from_jaen/tree/6197202b23183fb4dd7d96b8bf13625eaadff2d5/problems/142) | Pending · `hdcmqe` |

**Counting convention for [6whtv7](https://erdosproblemaday.com/submission/6whtv7).** The review describes $\Phi$ using disjoint progressions. The [definition](proofs/extension-cubes.md) and [histograms](code/small_maxima.txt) count all progressions of a fixed step, allowing overlaps, then maximize over steps. For $k=3$, $n=4$ and $X=\varnothing$, both $(1,2,3)$ and $(2,3,4)$ are available. Here $\Phi=2$ and the largest disjoint family has size one. The review reports independent histogram checks through $n=18$ and a rerun of the submitted program through $n=40$.

## Contribute

The [current question](proofs/residue-ratios.md#4-a-fixed-repetition-threshold) asks whether for each fixed $0<a<1/2$ some fixed $l>1/(2a)$ gives $\sum_d\min((n^{-2a} S_d)^l,n^{-2a}S_d)=O(\ln n)$ on at least an inverse polynomial fraction of the free samples on $[n]$. The [research log](RESEARCH.md) records the current estimates and the remaining gap.
