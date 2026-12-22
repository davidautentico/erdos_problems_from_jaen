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

**Open.** The notes give bounds for growing $k$, a computer-assisted lower bound at $k=4$ and a theorem on prescribed differences at $k=5$. The order of magnitude of $\delta_k$ as $k$ grows remains unknown.

## What the results tell us

| Question | Result | Evidence |
| --- | --- | --- |
| Can we force five terms at restricted steps? | Yes, using differences of any 255 integers and eight possible multipliers | [Overlap proof](proofs/overlap.md) and [exact verifiers](#reproduction) |
| What must every two-coloring contain? | $\delta_4>1/300$ | [Chain argument](proofs/chains.md) and [two verifiers](#reproduction) |
| How few progressions can a coloring have? | A periodic construction for every sufficiently large $k$ | [Upper bound](proofs/bound.md) |
| What follows from finite counts? | A lower bound in terms of $A(m;k)$ and a limit on the gain from weighting intervals | [Window averaging](proofs/windows.md) |

### Overlapping progressions of length five

Take any set of 255 distinct integers. In every two-coloring of the
integers, some monochromatic five-term progression has step equal to
a positive difference from the set times one of $1,2,3,4,5,6,8,10$.
The [proof](proofs/overlap.md) compares two windows of 21 colors at
steps $d$ and $2d$. Requiring agreement of fourth moments on their
intersection rules out examples that survive every test through degree
three. The threshold is 315 for the fourth-moment conditions. Matching
the entire joint law on the 11 shared positions lowers it to 255.
Both thresholds are exact within their respective models.
Whether fewer integers suffice for actual colorings remains open here.
The resulting interval estimate falls short of elementary averaging,
even after reweighting the ten tests with the same boundary estimate.

### Color-sensitive bound for length four

The [chain argument](proofs/chains.md) proves $\delta_4>1/300$ by counting overlapping color
patterns at steps $d,2d,4d$ and controlling their pair correlations.
It also exhibits three-wise independent colorings that avoid monochromatic
five-term progressions at every power-of-two step. Consequently, quadratic
lower bounds on these chains alone cannot give a positive guarantee at
length five. The note extends this obstruction to higher moments and
many more steps. The general growth problem remains open.

### Upper bound for growing lengths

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
magnitude remains unresolved. The draft passed a separate AI review
after correction and awaits external assessment.

### Lower bound and a limit of the method

[Window averaging proof](proofs/windows.md) · [Finite tests](code/windows.py)

For $J=\lfloor(m-1)/(k-1)\rfloor\to\infty$, the window argument gives

$$
\delta_k\ge (C e^{-\gamma}-o(1))\frac{A(m;k)}
{2(m-1)(m-k+1)\log J},\qquad C e^{-\gamma}\approx1.22377.
$$

This improves the previous lower bound by a factor tending to $C\approx
2.17963$. We also determine the order of the best multiplier of $A(m;k)$
under nonnegative weighting of whole hosts subject to unit capacity
through each short progression. Closing the original gap requires a
stronger finite input or an argument using more coloring information.

## Reproduction

From the repository root with Python 3.12 and no third-party packages, run

```sh
python3 problems/1186/code/check.py
python3 problems/1186/code/windows.py
```

These two programs test finite examples. The upper bound and the window argument are independent of these examples.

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

For length five the first two commands verify both directions of the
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

## Submissions and review

The site queued the [length-five result](proofs/overlap.md) at
[revision 4ba1f86](https://github.com/davidautentico/erdos_problems_from_jaen/tree/4ba1f8660f3e9bf45c285bc1e4da765e6c4288aa/problems/1186)
as a partial result on 22 December 2026 under
[mrf4dr](https://erdosproblemaday.com/submission/mrf4dr).
Two internal AI reviews are documented in the [research log](RESEARCH.md).
The receipt confirms delivery. External assessment and priority remain
open. The review link becomes active if the site publishes a verdict.

The [length-four proof](proofs/chains.md) has undergone internal AI review. External assessment and priority remain open. The site queued [revision 0ccb902](https://github.com/davidautentico/erdos_problems_from_jaen/tree/0ccb902d4d9f06bb5eb80495120f15017ec2bf21/problems/1186)
as a partial result on 22 December 2026 under [pna9ce](https://erdosproblemaday.com/submission/pna9ce).
The receipt confirms delivery. The link becomes active if the site publishes a verdict.

[Revision 9f4d599](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9f4d5992c67ce6f57ae28348aeed94adf60706a1/problems/1186)
on the upper bound was submitted as a partial result on 22 December 2026. The site confirmed
receipt under [yjakrp](https://erdosproblemaday.com/submission/yjakrp).
That link becomes available if the site publishes its review.

The lower-bound follow-up at [revision e4b061d](https://github.com/davidautentico/erdos_problems_from_jaen/tree/e4b061dd4db249792997479fb55db9302db7507e/problems/1186)
was queued on 22 December 2026 as [aee7cs](https://erdosproblemaday.com/submission/aee7cs).
The receipt confirms delivery. The review link will work if the site publishes a verdict.

## Contribute

At length five, the interval calculation loses too much at the endpoints
even with the full overlap distribution. A next test is to keep track of
the endpoint on each finite chain and combine the potential differences
before estimating their cost. See the [research log](RESEARCH.md).
