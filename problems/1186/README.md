# Erdős 1186 · Monochromatic arithmetic progressions

[Problem index](../../README.md) · [Original statement](https://www.erdosproblems.com/1186) · [Research log](RESEARCH.md) · [Proofs](proofs/) · [Code](code/)

[Results](#what-the-results-tell-us) · [Reproduction](#reproduction) · [Submissions and review](#submissions-and-review) · [Contribute](#contribute)

## Statement

For a fixed integer $k\ge 2$, let $A(n;k)$ be the minimum number of monochromatic
$k$-term arithmetic progressions over all two-colorings of $\{1,\ldots,n\}$.
Count each pair of integers $a,d\ge1$ with $a+(k-1)d\le n$ once if all
its terms have the same color. Give reasonable bounds or an asymptotic
formula for $\delta_k=\liminf_{n\to\infty} A(n;k)/n^2$ as $k\to\infty$.
This uses the [catalog's formal interpretation](https://erdosproblemaday.com/problem/1186)
of the guaranteed coefficient, without assuming convergence.

**Open.** The notes give bounds for growing $k$, computer-assisted lower bounds at $k=4,5$ and a theorem on prescribed differences at $k=5$. The order of magnitude of $\delta_k$ as $k$ grows remains unknown.

## What the results tell us

| Question | Result | Evidence |
| --- | --- | --- |
| How many monochromatic five-term progressions must occur? | $\delta_5>4.57145\cdot10^{-5}$ | [Parity and sliding windows](proofs/residue_packing.md) and [exact verifier](code/residue_packing.py) |
| How long can two labels contain all hits? | 199 terms, or 179 if all hits must have step prime to 11 | [Proof](proofs/label_pairs.md) and [all 1,485 pairs](code/label-pair-ranges.csv) |
| Can a pair carry positive independent hit probabilities? | Every pair fails on 91 positions | [Joint-hit obstruction](proofs/label_conflicts.md) and [certificate](code/label-conflicts.txt) |
| Which label patterns can a coloring realize? | 618 primary patterns from length 45, only all or no hits from 110 with all steps | [Classification](proofs/labels.md) and [counts](code/label-patterns.txt) |
| Can two labels work locally? | 110 pairs give a conditioned method ceiling below $0.000108238$ | [Coloring laws on eleven tests](proofs/mixed.md) |
| Can correlated hits lower the three-window threshold? | The minimum falls to $3/32$ for both configurations | [Exact distributions and separation proofs](proofs/three_windows.md) |
| Can all hits of an actual coloring have one label? | At least $(2/2696595)n^2-O(n)$ hits lie outside any prescribed label | [Counting argument](proofs/off_label.md) and [independent search](code/off_label_check.cpp) |
| What survives conditioning and global positivity? | Each window, and even any two windows, admit common second moments at the costs below | [Proof](proofs/conditioned.md) and [coupling certificates](code/couplings.txt) |
| Can overlapping windows agree on simultaneous hits? | Yes, through triples, with a ceiling below $1.17003\cdot10^{-4}$ on the local method | [Proof](proofs/pair.md) and [exact verifier](code/pair.py) |
| What is the minimum in 185 terms? | Exactly six | [Overlapping windows](proofs/joint.md#1-three-overlapping-windows) and [search log](code/joint.txt) |
| Which tests can be the sole hit in 178 terms? | Exactly twelve, in six reflection pairs | [Classification](proofs/rare.md#1-singletons) and [witnesses](code/rare-178.txt) |
| Can we force five terms at restricted steps? | Yes, using differences of any 147 integers and eleven possible multipliers | [Three chains](proofs/endpoints.md#3-three-overlapping-color-distributions) and [exact verifier](code/triple.py) |
| What must every two-coloring contain? | $\delta_4>1/300$ | [Chain argument](proofs/chains.md) and [two verifiers](#reproduction) |
| Can testing affine parametrizations jointly help? | Yes on a seven-line subsystem. The growing-length parameter ceiling survives the groupings studied here. | [Proof](proofs/orbits.md) and [enumeration](code/orbits.py) |
| Can relative colors remove the dependency obstruction? | The directed minimum on affine lines is $h^D-h$. The cyclic method retains the same second term under the stated lopsided criterion. | [Proof](proofs/intersections.md) and [checks](code/intersections.py) |
| How few nearly monochromatic progressions can a coloring have? | Explicit bound for $\log k\ge48$ and a matching limit on the second term for the method | [Proof](proofs/robust.md) and [checks](code/robust.py) |
| How few progressions can a coloring have? | A periodic construction for every sufficiently large $k$ | [Upper bound](proofs/bound.md) |
| What follows from finite counts? | A lower bound in terms of $A(m;k)$ and a limit on the gain from weighting intervals | [Window averaging](proofs/windows.md) |

### Parity and sliding windows

In a length-186 window either both parity classes have at least
three internal hits of steps at most 44, or there are at least
eight hits through step 45. This lets us count odd-step hits
with weight $3/4$ and still guarantee a total weight of six.
A hit of large step is also available to fewer window starts.
The [new packing](proofs/residue_packing.md) combines both savings.
It improves the earlier $3.733\cdot10^{-5}$ lower bound by about
22%. Its finite inputs use the previous searches through 186.

### Which labels occur together?

For a test of step $t$, divide each position by the largest
power of 11 dividing $t$, take floors and record the residue set
modulo 11. These sets are the 55 labels. At length 178 exactly
176 pairs occur as the full set of hit labels. Allowing just one
member of a pair to occur gives 275 feasible pairs. Only 49 of
these 275 also pass the [three-test probability criterion](proofs/labels.md).
By length 189 the only feasible pair is $(42,43)$, and it dies
out at 200. The [counting proof](proofs/label_pairs.md) forces
at least $2.51609\cdot10^{-7}n^2-O(n)$ hits outside any given
pair. Its hits can be among those already counted above.

The [two-label construction](proofs/mixed.md) gives actual coloring
laws on every family of at most eleven tests for one orbit of
110 pairs. Yet in the first 91 positions [two selected hits](proofs/label_conflicts.md)
force a hit off the pair. Thus one law on all tests cannot have
those same moments. With arbitrary correlations and only primary
hits permitted, [180 positions suffice](proofs/label_pairs.md#3-a-shorter-obstruction-when-secondary-hits-are-forbidden)
to rule out all pairs.

### Conditional minima and global second moments

The [conditioned construction](proofs/conditioned.md) satisfies each window
minimum conditioned on any hit or miss and has a positive semidefinite
moment matrix. It gives a ceiling below $1.12533\cdot10^{-4}$ on
this second-order method. Each family of eleven tests still admits
a genuine coloring law. Agreement on triples remains a separate
condition.

For 64 pairwise independent indicators with the same marginal,
requiring six hits in one block needs probability at least $2/21$.
The [pair thresholds](proofs/conditioned.md#6-sharp-pair-thresholds-and-three-window-obstructions)
use a separate law per pair. The [three-window thresholds](proofs/three_windows.md)
are for one joint law on each of two specific triples. All columns
use the same rule for which tests may be hits.

| Count requirement | Pairwise independence, pairs of windows | Pairwise independence, specified triple | Correlated, specified triple |
| --- | ---: | ---: | ---: |
| Six at 185 terms, five at 178 through 184 | $0.097844979\ldots$ | $0.0984522156\ldots$ | $3/32$ |
| Six throughout, including the shorter hosts | $0.098991302\ldots$ | $0.1002188807\ldots$ | $3/32$ |

The first triple consists of intervals of length 185 starting at
1, 12 and 23. Its law covers all 212 windows of lengths 178 through
185 in $[207]$. The second uses length 178, step two and starts
2, 12 and 24. Requiring six at this shorter length is hypothetical.
At $3/32$ the smallest possible maximum conditional probability of
another hit is $1/8$ and $1/4$ respectively. Each family of up to
eleven tests admits a coloring law with the same pair probabilities.

For five length-185 windows shifted by eleven, pairwise independence
requires $p>0.098454622947$. With correlations, $3/32$ suffices for
the Boolean counts on arbitrarily many windows at a fixed host step.
The [flow proof](proofs/three_windows.md#longer-intervals-at-one-fixed-step)
leaves the small-family coloring conditions open in that generality.
Even unrestricted correlations cannot make the full collection
come from a coloring using just one residue label, by the
[separate obstruction](proofs/off_label.md).

The first pair result gives a ceiling below $1.15613\cdot10^{-4}$
on the method. These are constraints on possible proofs. The
lower bound on $\delta_5$ remains unchanged.

### Simultaneous hits in overlapping windows

The [earlier local laws](proofs/pair.md) agree on every set of up to
three tests. Every family of at most eleven tests gets a distribution
from real colorings. Each modeled window gets at least six hits,
even at length 178, where such a requirement would be false for
actual colorings. The resulting ceiling concerns this proof method
only. Whether it can improve on the earlier linear ceiling is open.

The [obstruction](proofs/pair.md#5-small-laws-and-a-missing-global-constraint)
is explicit. Two windows with steps 1 and 121 force a product of
hit counts of at least 36, while the constructed probabilities give
zero. Any extension must allow simultaneous hits across different
powers of 11 dividing the steps.

### Six hits in 185 terms

Each of the three overlapping 183-term windows needs five hits.
If there were only five in the whole word, all would have to avoid
the first two and last two positions. The [exhaustive search](code/joint.cpp)
excludes that possibility. The [proof](proofs/joint.md) gives a
six-hit word and combines windows of different lengths to prove
$\delta_5>3.733\cdot10^{-5}$.

The [same proof](proofs/joint.md#3-a-model-using-joint-colorings)
shows why the earlier ceiling remains out of reach for one approach.
Even with the new minimum and every linear constraint valid on any
eleven tests colored jointly, the model in §3 gives less than
$5.707\cdot10^{-5}$. The ceiling applies to that model only.
The exact coefficient remains open.

### Finite minima

The [exhaustive search](code/rare.cpp) gives 437,992 labelled colorings
of $[178]$ with a unique monochromatic five-term progression. Every
one forces another hit when extended at either end. Testing extensions
at lengths 180 and 182, together with [explicit colorings](code/plateau.py),
settles lengths through 184. The new search settles 185. The
following values hold even if we count only steps up to 44.

| $m$ | 177 | 178 | 179 | 180 | 181 | 182 | 183 | 184 | 185 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $A(m;5)$ | 0 | 1 | 2 | 3 | 4 | 4 | 5 | 5 | 6 |

At length 186 we have $6\le A(186;5)\le8$. Any coloring with
at most seven hits needs at least three inside each parity class.
See [the supplementary computation](code/joint186.txt).

Using only length 183 yields $\delta_5>3.065\cdot10^{-5}$.

The [same proof](proofs/rare.md) shows why the extension step matters.
Using only the twelve singleton locations, linear inequalities on
individual 178-term blocks cannot give $2.22\cdot10^{-5}$. Including
the finite minima through 181 still leaves this method below
$4.54\cdot10^{-5}$. With the minima through 184 the ceiling is
$5.73\cdot10^{-5}$. These limits concern the stated local rules.

### Endpoint counts at length five

The [earlier interval bound](proofs/endpoints.md) uses the known forcing
length 178. For each host step, choose starts in blocks along the
residue chains. The exact count includes the last incomplete block.
Weights then control how often the same five-term progression is
counted across steps. This gives $\delta_5>6.50\cdot10^{-6}$.
Even arbitrary nonnegative host weights with unit capacity through
each test give less than $1.10\cdot10^{-5}$ when using one guaranteed
hit per host. This ceiling applies only to that method.

### Overlapping progressions at length five

Take any set of 147 distinct integers. In every two-coloring of the
integers, some monochromatic five-term progression has step equal to a
positive difference from the set times one of $1,2,3,4,5,6,8,9,10,12,15$.
The [proof](proofs/endpoints.md) retains the endpoint colors on three
chains. The thresholds below are exact under the stated local conditions
on 21 signs. Sharpness for actual colorings remains open here.

| Steps | Matching products through degree four | Matching each entire pairwise overlap |
| --- | ---: | ---: |
| [$d,2d$](proofs/overlap.md) | 315 | 255 |
| [$d,2d,3d$](proofs/endpoints.md) | 167 | 147 |

### Color-sensitive bound for length four

The [chain argument](proofs/chains.md) proves $\delta_4>1/300$ by counting overlapping color
patterns at steps $d,2d,4d$ and controlling their pair correlations.
It also exhibits three-wise independent colorings that avoid monochromatic
five-term progressions at every power-of-two step. Consequently, quadratic
lower bounds on these chains alone cannot give a positive guarantee at
length five. The note extends this obstruction to higher moments and
many more steps. The general growth problem remains open.

### Joint tests on affine lines

On the nine-point affine plane, seven individual line tests cannot
meet the lopsided local lemma product criterion. [Two groups of
those lines](proofs/orbits.md#7-a-finite-example-where-grouping-succeeds)
can. The sign of the conditional probability shift changes.

For the growing-length construction, combining all affine orderings
of each prime return cycle still leaves the same two leading terms
in the bound on $(1/2-\eta)\log(1/p)$. Here $\eta$ controls outer
color imbalance and $p$ is the flip probability. The [new proof](proofs/orbits.md)
also covers arbitrary partitions into groups of restricted size
and joint tests on affine subspaces, under separate hypotheses.
An exact [finite reduction](proofs/orbits.md#8-when-is-a-single-orbits-coefficient-positive)
proves positivity of the pair coefficient for every length exceeding
the prime cycle size, for odd primes through 29.

### Upper bound for growing lengths

[Nearly monochromatic progressions](proofs/robust.md) · [Finite diagnostics](code/robust.py)

For $L=\log k\ge48$, a periodic two-coloring makes the limiting fraction
of progressions with at most $24\sqrt k\,L^{7/2}$ exceptions to one color
at most $5e^{-bk}$, with

$$
b=\tfrac14L-\tfrac74\log L-1-\tfrac12\log96+o(1).
$$

The [finite formula](proofs/robust.md#1-statement) gives $b$ without
the error term. A second coloring avoids every such progression on
an interval of length $\exp(bk/2-o(k))$. The new proof gives a
sufficient threshold, keeps the earlier leading coefficients, and
improves the error term. [Section 7](proofs/robust.md#7-lower-bounds-from-actual-words)
shows why optimizing the same local probability bounds cannot
improve the coefficient $7/4$ of $\log L$.

The [dependency analysis](proofs/intersections.md) extends this
obstruction beyond counting every shared variable. Relative colors
make a pencil of lines independent, but a triangle can violate the
lopsided condition. In the actual construction, the same parameter
ceiling holds for arbitrary directed lopsided neighborhoods with
the usual product criterion and the specified input laws, including
certain dependent blocks. With independence on all sets allowed
by the input graph, [§7](proofs/intersections.md#7-allowing-increases-in-the-conditional-probabilities)
also treats increased conditional probabilities. The
[sampling argument](proofs/intersections.md#8-sampling-without-replacement)
extends this to uniform fixed totals. The density itself remains open.

[Proof and comparison lower bound](proofs/bound.md) · [Exact arithmetic checks](code/check.py)

For every $c<1/4$ and all sufficiently large $k$, one periodic coloring
per $k$ makes the limiting fraction of monochromatic progressions at
most $k^{-ck}$. In particular,

$$
\delta_k\le \frac{k^{-ck}}{2(k-1)}.
$$

For the two-color van der Waerden number, the same argument gives $W_2(k)>\lfloor k^{bk}\rfloor$ for every fixed
$0<b<1/8$ and sufficiently large $k$. The proof builds on
[OpenAI's cyclic construction](https://github.com/openai/math/blob/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf).
The lower bound in §6 depends on finite forcing lengths. The order of
magnitude remains unresolved. The [site review](https://erdosproblemaday.com/submission/yjakrp)
found no gap. A specialist reading is still desirable. The original choice of parameters in the
[effective range](proofs/bound.md#5-flipping-and-counting-survivors)
requires $\log k>256$ even for a positive flip count. This alone
does not suffice for the estimates.

### Lower bound and a limit of the method

[Window averaging proof](proofs/windows.md) · [Finite tests](code/windows.py)

For $J=\lfloor(m-1)/(k-1)\rfloor\to\infty$, applying the
[endpoint count](proofs/endpoints.md) to the window weights gives

$$
\delta_k\ge (\zeta(2) C e^{-\gamma}-o(1))\frac{A(m;k)}
{2(m-1)(m-k+1)\log J},\qquad C e^{-\gamma}\approx1.22377.
$$

The choice of starts gains a factor tending to $\zeta(2)$ over the
earlier uniform weighting. We also determine the order of the best multiplier of $A(m;k)$
under nonnegative weighting of whole hosts subject to unit capacity
through each short progression. Closing the original gap requires a
stronger finite input or an argument using more coloring information.

## Reproduction

From the repository root with Python 3.12 and no third-party packages, run

```sh
python3 problems/1186/code/check.py
python3 problems/1186/code/robust.py
python3 problems/1186/code/intersections.py
python3 problems/1186/code/windows.py
```

These programs test finite examples. The upper bound and the window argument are independent of these examples.

The joint affine tests use Python 3.10+ and a C++20 compiler.
Run the [reproduction commands](proofs/orbits.md#9-reproduction)
to check the seven-line example, all the two-group comparisons
on nine points and the [coefficient table](code/orbit_sweep.txt).

For the length-four proof run both verifiers below. They require NumPy
(tested with Python 3.12 and NumPy 2.5.5). The third command runs optional
small exhaustive checks. The integer margins in the matrix check may
vary by platform. They must all be positive.

```sh
python3 problems/1186/code/dyadic.py
python3 problems/1186/code/spectrum.py
python3 -B problems/1186/code/test_chains.py
```

The [chain verifier](code/dyadic.py) must give a residual lower bound above $0.01715$. The [matrix verifier](code/spectrum.py) checks four reflection blocks. Together the estimates give $\delta_4>108761/32400000>1/300$.

For the earlier two-chain proof at length five the first two commands verify both directions of the
thresholds using the [integer data](code/five/). The third independently
evaluates sampled words and checks the numerical comparisons. All need
only Python 3.10 or later. To repeat the optional linear programs on the
supplied periods, add the flag `--fit` to the third command with
NumPy and SciPy installed.

```sh
python3 problems/1186/code/overlap.py
python3 -B problems/1186/code/more_overlap.py
python3 -B problems/1186/code/test_overlap.py
```

For the endpoint proof run the first two programs below. They use the
[six data files](code/endpoints/) and only the Python standard library.
The third program tests finite instances and compares direct products
with the transformed scores. The last program optionally refits the
host weights numerically using NumPy and SciPy.

```sh
python3 -B problems/1186/code/hosts.py
python3 -B problems/1186/code/triple.py
python3 -B problems/1186/code/test_endpoints.py
python3 -B problems/1186/code/refit_hosts.py
```

For the [singleton and extension proof](proofs/rare.md) use a C++17
compiler with unsigned 128-bit integers and Python 3.10 or later.
All three searches are required to verify exhaustiveness. The last
can take tens of minutes. The worker count is adjustable. The Python
commands check the witnesses and rational bounds, then run optional
finite diagnostics.

```sh
cd problems/1186/code
c++ -O3 -std=c++17 -pthread rare.cpp -o /tmp/rare1186
/tmp/rare1186 178 4 > /tmp/rare178.txt
diff rare-178.txt /tmp/rare178.txt
/tmp/rare1186 180 4 > /tmp/rare180.txt
diff rare-180.txt /tmp/rare180.txt
/tmp/rare1186 182 7 > /tmp/rare182.txt
diff rare-182.txt /tmp/rare182.txt
python3 -B rare.py
python3 -B plateau.py
python3 -B test_rare.py
```

For [three overlapping windows](proofs/joint.md), first verify the input
through 183 above. Continue from `problems/1186/code` with the same
compiler requirements. The binary seed file occupies about 64 MB and
may take tens of minutes to generate. Run both programs on the same
machine. The last Python command performs optional exhaustive checks on
short words with a C++17 compiler.

```sh
c++ -O3 -std=c++17 -pthread seeds.cpp -o /tmp/seeds185
c++ -O3 -std=c++17 -pthread joint.cpp -o /tmp/joint185
/tmp/seeds185 7 > /tmp/185seeds.bin
/tmp/joint185 7 < /tmp/185seeds.bin > /tmp/joint185.txt
diff joint.txt /tmp/joint185.txt
c++ -O3 -std=c++17 -pthread -DNEXT_LENGTH joint.cpp -o /tmp/joint186
/tmp/joint186 7 < /tmp/185seeds.bin > /tmp/joint186.txt
diff joint186.txt /tmp/joint186.txt
python3 -B joint_packing.py
python3 -B joint.py
python3 -B test_joint.py
```

The [price certificate](code/joint-cover.txt.gz) uses only rational
checks. See the [research log](RESEARCH.md) for optional numerical
reconstruction with SciPy.

For [simultaneous pairs and triples](proofs/pair.md), run from
the repository root with Python 3.10 or later. The second program
checks sample endpoint counts and probabilities independently of
the ceiling calculation.

```sh
python3 -B problems/1186/code/pair.py
python3 -B problems/1186/code/test_pair.py
```

For the [conditioned model](proofs/conditioned.md) run the two
earlier isolation checks and the three new exact programs from
the repository root. No third-party packages are required.

```sh
python3 -B problems/1186/code/joint.py
python3 -B problems/1186/code/pair.py
python3 -B problems/1186/code/conditioned.py
python3 -B problems/1186/code/threshold.py
python3 -B problems/1186/code/couplings.py
```

For the [triple thresholds](proofs/three_windows.md) run both
exact checks below, plus the first two isolation checks above.
For the [coloring obstruction](proofs/off_label.md) use the
two C++17 commands in its §1 for each implementation.

```sh
python3 -B problems/1186/code/three_windows.py
python3 -B problems/1186/code/correlated.py
```

The [timed reruns](code/runs/2026-12-23.txt) address the two
partial reviews. To repeat the expensive searches with just one
generation of 90-bit words, first verify lengths 178 and 180
above, then run the following from the repository root.
See [the log](RESEARCH.md#2026-12-23--responding-to-the-eight-site-reviews)
for the shared inputs and their validation.

```sh
python3 -B problems/1186/code/replay.py --workers 7
```

For the new lower bound and label results, run the following
checks from the repository root. See the [91-term check](proofs/label_conflicts.md),
[pattern enumeration](proofs/labels.md#5-verification) and
[paired search](proofs/label_pairs.md#6-reproduction) for the
C++ commands. The Python audit of the witnesses alone cannot
establish that no other pair survives. The [additional timed log](code/runs/2026-12-23-labels.txt)
includes the 186-term rerun and the full two-label enumeration.

```sh
python3 -B problems/1186/code/residue_packing.py
python3 -B problems/1186/code/residue_independent.py
python3 -B problems/1186/code/labels.py
python3 -B problems/1186/code/mixed.py
python3 -B problems/1186/code/label_pairs.py
python3 -B problems/1186/code/label_extensions.py
```

## Submissions and review

The new lower bound, label results and run records are public at
[revision 307bc1d](https://github.com/davidautentico/erdos_problems_from_jaen/tree/307bc1dc53022034eecd593eb10d824ba3b844e1/problems/1186).
Two partial-result drafts for the [form](https://erdosproblemaday.com/submit)
are ready for 24 December 2026 alongside the earlier capped request.
No new submission or email has been sent.

The [triple thresholds, residue proof and timed reruns](https://github.com/davidautentico/erdos_problems_from_jaen/tree/4dc6b3dec0e142cf759e15866cbf664acabdaa5d/problems/1186)
are public at revision `4dc6b3d`. On 23 December 2026 the site's
[submission form](https://erdosproblemaday.com/submit) declined
this follow-up because it had reached its daily intake cap.
No receipt was issued.

The [conditioned minima and window thresholds](proofs/conditioned.md)
at [revision 1a14ddd](https://github.com/davidautentico/erdos_problems_from_jaen/tree/1a14dddc68559f5c2327f2e79f3d49e8cda7ffbb/problems/1186)
were queued as a partial contribution on 23 December 2026 under
[hpcc5b](https://erdosproblemaday.com/submission/hpcc5b).
External assessment is pending. The receipt link becomes public
if the site publishes a verdict.

The [research log](RESEARCH.md) records the internal adversarial
reviews. On 23 December 2026 Erdős Problem a Day published the
following assessments. Its AI-assisted reviews have the scope
described on each page. The [featured article](https://erdosproblemaday.com/day/1186-superexponentially-few-monochromatic-progressions-checked)
covers the growing-length result and mentions the length-four bound.
The local reruns above do not change the site's verdicts.

| Submission | Site verdict | Scope | Revision |
| --- | --- | --- | --- |
| Relative colors and intersections | QUEUED | Receipt `jjchwa` for the affine minimum and the cyclic method obstruction. | [34ebb45](https://github.com/davidautentico/erdos_problems_from_jaen/tree/34ebb45ca9570fb1001c5fb0c0cb7df7d0f5c60d/problems/1186) |
| Nearly monochromatic progressions | QUEUED | Receipt `xjqjyc` for the effective cutoff and the previous local estimates. | [fbbbbd8](https://github.com/davidautentico/erdos_problems_from_jaen/tree/fbbbbd8a8b630f8cc82e6c5f8e9a89403ca0484b/problems/1186) |
| [Consistent pairs and triples](https://erdosproblemaday.com/submission/p8gz2c) | VERIFIED | Method ceiling and local laws. The $UV\ge36$ application uses the earlier 185-term search. | [5076bc6](https://github.com/davidautentico/erdos_problems_from_jaen/tree/5076bc631e7bf04021634ee82779a9aa1d68015b/problems/1186) |
| [185-term search and joint constraints](https://erdosproblemaday.com/submission/3qa62p) | PARTIAL | Packing and ceiling checked. Searches giving $A(183;5)\ge5$ and $A(185;5)\ge6$ were not rerun by the site. | [842ca49](https://github.com/davidautentico/erdos_problems_from_jaen/tree/842ca49a83cf5b35b2ca2b1a6e404268a065127d/problems/1186) |
| [Singleton classification](https://erdosproblemaday.com/submission/qfxk3c) | PARTIAL | Confirmed through 181 and $\delta_5>2.51\cdot10^{-5}$. The 182 run was unfinished at the site. | [4ef7e32](https://github.com/davidautentico/erdos_problems_from_jaen/tree/4ef7e327bb97d6c52800f33f3a680ee367844cfb/problems/1186) |
| [Endpoint and three-chain results](https://erdosproblemaday.com/submission/2frqkk) | VERIFIED | Both scripts and large finite counts for $6.50\cdot10^{-6}$ checked. | [5f3ae58](https://github.com/davidautentico/erdos_problems_from_jaen/tree/5f3ae58a48be751fad9ce24aaf968a70a0c77d2b/problems/1186) |
| [Length-five overlap](https://erdosproblemaday.com/submission/mrf4dr) | VERIFIED | Both certificates and perturbation controls checked. The later 147 improves on 255. | [4ba1f86](https://github.com/davidautentico/erdos_problems_from_jaen/tree/4ba1f8660f3e9bf45c285bc1e4da765e6c4288aa/problems/1186) |
| [Length four](https://erdosproblemaday.com/submission/pna9ce) | VERIFIED | Both verifiers, normalizations and a coarser spectral check support $\delta_4>1/300$. | [0ccb902](https://github.com/davidautentico/erdos_problems_from_jaen/tree/0ccb902d4d9f06bb5eb80495120f15017ec2bf21/problems/1186) |
| [Growing-length upper bound](https://erdosproblemaday.com/submission/yjakrp) | VERIFIED | Written proof and geometry checks passed. The review recommends a human reading. | [9f4d599](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9f4d5992c67ce6f57ae28348aeed94adf60706a1/problems/1186) |
| [Window lower bound](https://erdosproblemaday.com/submission/aee7cs) | VERIFIED | Both theorems, the multiplier 2.17963 and small packing tests checked. | [e4b061d](https://github.com/davidautentico/erdos_problems_from_jaen/tree/e4b061dd4db249792997479fb55db9302db7507e/problems/1186) |

## Contribute

At 186 terms a six-hit word would have exactly three hits in each
parity class and none crossing the two classes. Try exploiting the
mixed tests to exclude partial words before generating every
three-hit class. For simultaneous hits, try to force a fourth
label on a short interval. The [extension check](proofs/label_pairs.md#5-when-the-third-label-first-appears-at-200)
reaches 207 when the third label first appears at 200. Try
attacking the cases where all three occur earlier.
See the [research log](RESEARCH.md).
