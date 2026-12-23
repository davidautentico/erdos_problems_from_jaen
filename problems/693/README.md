# Erdős 693 · Gaps between integers with a divisor in (n, 2n)

[Index](../../README.md) · [Catalogue](https://www.erdosproblems.com/693) · [Research log](RESEARCH.md) · [Proof](proofs/gaps.md)

## Statement

For integers $k\ge2$ and $n$ sufficiently large depending on $k$, list in increasing order all integers in $[n,n^k]$ divisible by at least one integer $d$ with $n<d<2n$. Estimate the largest consecutive difference $G_k(n)$ in this list. Is there an absolute $C$ such that $G_k(n)\le(\log n)^C$ for every fixed $k$ and all sufficiently large $n$ depending on $k$?

[Erdős, 1979, p. 78](https://www.renyi.hu/~p_erdos/1979-21.pdf#page=6) also asks how far forward one must go from each integer $n<m<n^k$ to find a strictly later multiple. This can involve one more gap than the [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/693.lean).

## Results and submissions

**Partial result on long gaps.** For each fixed $\epsilon>0$, outside an exceptional set of logarithmic density zero, at least $n^{1-o(1)}$ indices already give gaps up to $n^2$ of length at least

$$
\frac{\log n\,\log_2 n}{\log_4 n\,(\log_5 n)^{1+\epsilon}},
$$

where subscripts denote iterated natural logarithms. The [proof](proofs/abundance.md) counts gaps at different positions. Their lengths can repeat. The [label-cost bound](proofs/label-cost.md) explains a limitation of this construction.

**Uniform upper bounds.** For $n\ge256$, $G_2(n)\le3\sqrt n$. The proof rounds a point on a line parallel to a tangent to the hyperbola $bd=x$. For $k=3$ we obtain $G_3(n)\ll n^{6/7}$. For fixed $k\ge4$ and every $\epsilon>0$ we obtain

$$
G_k(n)\ll_{k,\epsilon} n^{1-1/(k(k-1)+1)+\epsilon}.
$$

The same estimates cover forward waits. The [proof](proofs/gaps.md) also shows that the chosen line alone can incur a square-root error. The polylogarithmic question is unresolved even for $k=2$. These are analytic results. The computations below test examples.

The [follow-up on rational slopes](proofs/slopes.md) shows that a search near tangent lines with numerator and denominator at most $n^{1/3-\eta}$ misses almost all targets in the top half of the quadratic range for any fixed $0<\eta<1/3$, even with polylogarithmic errors. It distinguishes reaching most factor pairs from reaching every pair.

Two further notes examine [the divisor moment and dependency graph](proofs/moments.md) and [absolute Fourier estimates](proofs/frequencies.md). They identify obstacles to uniform upper bounds. The [research log](RESEARCH.md) records the source comparisons, objections and remaining problem.

The [public proof revision](https://github.com/davidautentico/erdos_problems_from_jaen/tree/798ee8cf8287bc0605858287a31445c036457fc3/problems/693) passed an adversarial AI review. On 23 December 2026 the submission form rejected the request because the daily intake cap had been reached. No external verdict is available. See the [submission record](RESEARCH.md#publication-and-review-request--23-december-2026).

## Reproduction

Run from the repository root with Python 3.9 or later and the standard library.

```sh
python3 problems/693/code/check.py
```

Each row reports $k$, the inclusive upper limit for $n$ starting at 3, the largest internal gap across that range and the largest gap allowing the last hit to cross the cutoff.

```text
2 320 20 20
3 60 18 18
4 25 15 15
All checks passed
```

The [script](code/check.py) cross-checks the sieve by trial division when the search endpoint is at most 10,000. It also checks the published $G_2(811)=30$, tests gap midpoints for the quadratic range with $n\ge256$, tests every half-integer grid point from $n$ through $n^2+(n+1)/2$ for four specified sizes, and checks the obstruction for $3\le r\le10000$.

For the tangent-line experiment run `python3 problems/693/code/slopes.py`. The two enumerations agree in 717 small cases. Columns in the second part give the size parameter, slope bound, intercept tolerance, product tolerance, covered target count and total target count. The final row is `4096 4 1 1 1764837 8388609`.

### Long gaps and moment checks

```sh
python3 problems/693/code/abundance.py
python3 problems/693/code/moments.py
```

The first script tests the residue labels, a finite CRT packing, both branches of the scale argument and gap witnesses. Its final line gives 709581600 as the first qualifying integer at or above 204800 for level 32. The second reconstructs 65,735 divisor tuples, computes the weighted moment through 512 (280.265489 rounded) and checks 12,450 graph and length combinations. The proofs do not depend on these examples.

Run `python3 problems/693/code/blocks.py` for the floating-point Fourier diagnostic. Each row gives the endpoints, target type, normalized direct tent sum, signed and absolute nonconstant contributions, a tail bound and signed blocks ending at successive powers of two. This is an experiment only.
