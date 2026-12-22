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

## Partial result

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

## Reproduction

From the repository root with Python 3.12 and no third-party packages, run

```sh
python3 problems/1186/code/check.py
```

The program tests finite examples. The asymptotic proof is independent of it.

## Submission

[Revision 9f4d599](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9f4d5992c67ce6f57ae28348aeed94adf60706a1/problems/1186)
was submitted as a partial result on 22 December 2026. The site confirmed
receipt under [yjakrp](https://erdosproblemaday.com/submission/yjakrp).
That link becomes available if the site publishes its review.
