# Erdős 1186 · Monochromatic arithmetic progressions

[Index](../../README.md) · [Original statement](https://www.erdosproblems.com/1186) · [Research log](RESEARCH.md)

## Statement

For a fixed integer $k\ge 2$, minimize the number $A(n;k)$ of monochromatic
$k$-term arithmetic progressions over all two-colorings of $\{1,\ldots,n\}$.
Count each pair of integers $a,d\ge1$ with $a+(k-1)d\le n$ once if all
its terms have the same color. Give reasonable bounds or an asymptotic
formula for $\delta_k=\liminf_{n\to\infty} A(n;k)/n^2$ as $k\to\infty$.
This uses the [catalog's formal interpretation](https://erdosproblemaday.com/problem/1186)
of the guaranteed coefficient, without assuming convergence.

## Color-sensitive bound for length four

[Proof and method obstruction](proofs/chains.md) · [Chain verifier](code/dyadic.py) · [Matrix verifier](code/spectrum.py)

The third note proves $\delta_4>1/300$ by counting overlapping color
patterns at steps $d,2d,4d$ and controlling their pair correlations.
It also exhibits three-wise independent colorings that avoid monochromatic
five-term progressions at every power-of-two step. Consequently, quadratic
lower bounds on these chains alone cannot give a positive guarantee at
length five. The note extends this obstruction to higher moments and
many more steps. The general growth problem remains open.

## Upper bound for growing lengths

[Proof and comparison lower bound](proofs/bound.md) · [Exact arithmetic checks](code/check.py)

For every $c<1/4$ and all sufficiently large $k$, one periodic coloring
per $k$ makes the limiting fraction of monochromatic progressions at
most $k^{-ck}$. In particular,

$$
\delta_k\le \frac{k^{-ck}}{2(k-1)}.
$$

The same argument gives $W_2(k)>\lfloor k^{bk}\rfloor$ for every fixed
$0<b<1/8$ and sufficiently large $k$. The proof builds on
[OpenAI's cyclic construction](https://github.com/openai/math/blob/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf).
The lower bound in §6 depends on finite forcing lengths. The order of
magnitude remains unresolved. The draft passed a separate AI review
after correction and awaits external assessment.

## Lower bound and a limit of the method

[Window averaging proof](proofs/windows.md) · [Finite tests](code/windows.py)

For $J=\lfloor(m-1)/(k-1)\rfloor\to\infty$, the new note proves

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

These two programs test finite examples. The first two proofs are independent of them.

For the length-four proof run both verifiers below. They require NumPy
(tested with Python 3.12 and NumPy 2.5.5). The third command runs optional
small exhaustive checks. The integer margins in the matrix check may
vary by platform. They must all be positive.

```sh
python3 problems/1186/code/dyadic.py
python3 problems/1186/code/spectrum.py
python3 -B problems/1186/code/test_chains.py
```

## Submission

[Revision 9f4d599](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9f4d5992c67ce6f57ae28348aeed94adf60706a1/problems/1186)
was submitted as a partial result on 22 December 2026. The site confirmed
receipt under [yjakrp](https://erdosproblemaday.com/submission/yjakrp).
That link becomes available if the site publishes its review.

The lower-bound follow-up at [revision e4b061d](https://github.com/davidautentico/erdos_problems_from_jaen/tree/e4b061dd4db249792997479fb55db9302db7507e/problems/1186)
was queued on 22 December 2026 as [aee7cs](https://erdosproblemaday.com/submission/aee7cs).
The receipt confirms delivery. The review link will work if the site publishes a verdict.
