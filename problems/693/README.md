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

**Signed cancellation and reweighting.** [Splitting by reduced denominator](proofs/denominators.md) can create opposing contributions larger than any fixed power of $\log n$ even after summing each part with its sign. The [oscillation proof](proofs/oscillation.md) treats both signs and finite families. On a shorter scale the examples occur inside [actual gaps](proofs/empty.md). A separate [variance calculation](proofs/variance.md) keeps the frequencies together and gives the optimal exponent $0.16656\ldots$ for the raw variance divided by interval length over a full period, allowing arbitrary fixed nonnegative divisor weights of normalized mean. Neither method settles the maximum.

**What consecutive orders determine.** The [moment recovery note](proofs/orders.md) starts with the actual histogram of hits in windows of length $H=\lceil(\log n)^C\rceil$. For every fixed $C>1$, even exact aggregate moments through more than any constant times $\log n$ can be shared by an integer histogram with additional empty windows. The alternative histogram is not known to be realizable by divisors. For $1<C\le1+\delta$, $\delta=0.08607\ldots$, the least order determining the empty count among nonnegative integer histograms is $(\log n)^{(C+1)/2+o(1)}$. The proof also gives a recovery threshold with additional data for larger $C$.

**Sparse windows under exponential weights.** The [tilted estimates](proofs/tilts.md) control the contribution of very sparse starts to the variance of the distinct hit count for an initial range of weights. A related count of selected divisors admits a bound for its whole variance in that range. The [integer moment obstruction](proofs/tilt-limit.md) shows that the available fixed moments alone cannot extend this control to the scale required by the maximum-gap test.

**Reaching logarithmic tilts on an initial segment.** Put $L=\log n$ and $H=\lceil L^C\rceil$. For $C>2$ and $C\le B<2C-1$, a [sieve on positions and starts](proofs/sparse-sieve.md) leaves at most $\exp(O((\log L)^A))=n^{o(1)}$ starts without a hit throughout $[n,nL^B]$, for a fixed $A$. Within the length-$n$ blocks specified there, the sparse part of the variance of the actual hit count remains negligible up to $t\mathbb E N\le(1-\epsilon)L$. The estimate permits exceptional starts and does not reach $x\asymp n^2$.

For a [prime-cofactor count](proofs/log-tilt.md) the **whole** tilted variance transfers on a logarithmic scale in short cofactor ranges. The [integer histogram construction](proofs/log-limit.md) and [Hermite bounds](proofs/hermite.md) locate the limit of that moment argument to second order. An additional weighted count pushes the actual estimate past the histogram threshold.

**Quadratic range.** A [congruence criterion](proofs/lifts.md) gives the exact smallest modulus on which all positive representatives can succeed without a common divisor witness at a fixed position. Its unrestricted quantifier matters. In the actual finite range the [progression estimate](proofs/progressions.md) controls sparse windows even after restricting starts to a long arithmetic progression. Its last section proves a precision limitation using overlapping comparison windows.

**Near the square under exponential weights.** The [projection estimate](proofs/projected.md) bounds one component of the tilted fluctuations uniformly at all nonnegative tilts. It also transfers the full variance of a binary hit certificate through a logarithmic tilt by an auxiliary small-prime count. For the actual tilted lower tail, the orthogonal complement can carry almost all the energy. The [overlap theorem](proofs/overlap.md) shows that even exact one- and two-position data for the certificate on long ranges of shifts, recorded by residue class, allow radically different tilted variances.

For the **full divisor count of distinct positions** $N$ on the upper half, the [endpoint argument](proofs/edge-spectrum.md) proves that the square root of the normalized tilted density has at least $n^{2-a-o(1)}$ nonzero Fourier coefficients at $t\mathbb E N=a\log n$ for fixed $0<a<2$ and $C>1+\delta$. This constrains frequency approximations. The required full variance bound remains open.

**The missing frequencies.** The [middle-band reduction](proofs/middle.md) bounds low frequencies and controls the high-frequency contribution after averaging squared tilted fluctuations. At a single tilt, a comparison of two Fourier energies of the original exponential weights suffices to exclude empty windows. The [shorter-interval estimate](proofs/short-transfer.md) excludes additional neighborhoods of rationals using a trilinear estimate of Pascadi. Two overlapping binary strings match the exact certificate pair counts block by block and give opposite outcomes of the test. This leaves an arithmetic estimate for joint exponential weights open.

After an initial intake limit, Erdős Problem a Day accepted [revision a8c943a](https://github.com/davidautentico/erdos_problems_from_jaen/tree/a8c943a682a66d550d77d932193f5bd3c0741219/problems/693) as a partial submission on 23 December 2026. Receipt `c566s4` confirms queue entry. The [consolidated follow-up at 4111ee0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/4111ee06f50f41a8e8a431ee6c3cf888fd4b0298/problems/693) entered the review queue on 23 December at 20:39 UTC with receipt `894gum`. External verdicts are pending. See the [submission record](RESEARCH.md).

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

### Denominator sums and divisor weights

```sh
python3 problems/693/code/denominators.py
python3 problems/693/code/variance.py
```

The first script tests local sieve factors and enumerates intervals in the upper half of the quadratic range. For each length with empty intervals it reports the minimum and maximum contribution from $q\le n$ among them, with the corresponding starts. It compares exact rationals and rounds for display. The second script checks 55 full-period variances by enumeration and bounds the optimal variance at 15 finite parameter pairs using supporting planes. The lower and upper endpoints are rounded outwards. The final column uses equal probability weights and is rounded to nearest.

### Consecutive moments

Run `python3 problems/693/code/orders.py`. The two samples use all starts from $n$ through $n^2$, and starts whose windows lie wholly in $[n^2/2,n^2]$. At order $j$ the script displays the next-to-current ratio for the aggregate moments and for the errors after subtracting the independent model with the observed hit rate. These ratios use $p=1$. After the vertical bar are the last matched order, number of added empty windows, product exponents, stride and reciprocal truncation degree. The finite search provides witnesses without claiming optimality. The script also checks the discrete polynomial identities and a separate example with exponentially weighted counts. Its final tables compare the two halves of each window and compute an upper bound valid for all positive weights of the form $z^{N(x)}$.

### Exponential weights

Run `python3 problems/693/code/tilts.py`. The first calculation compares full-period enumeration with independent choices of residues at each prime. The next nine examples match integer moments exactly and locate a variance threshold numerically. The last calculation compares distinct hits and a restricted divisor count in a finite block. Its cutoffs illustrate the construction. The asymptotic proof uses different cutoffs.

### Logarithmic tilts and arithmetic progressions

Run `python3 problems/693/code/logarithmic.py`. The [checker](code/logarithmic.py) compares a full period with a product law, constructs two integer histograms from a finite block, and verifies their binomial moments through degree four. It also checks prime certificates, two sieve counting identities, parity constructions, CRT phases and the overlap accounting for modified windows. Only the displayed variances use floating point. The examples do not test asymptotic constants.

### Overlapping windows and the spectrum near the square

```sh
python3 problems/693/code/overlap.py
python3 problems/693/code/edge_spectrum.py
```

The [overlap checker](code/overlap.py) uses exact arithmetic. It compares all one- and two-position counts for two actual divisor samples and two explicit comparison strings. It verifies the variance separation, 77 local corrections, nine tile laws and a finite matrix bound for a 14-dimensional frequency space. The [endpoint script](code/edge_spectrum.py) checks the signed identities exactly, then uses a floating-point Fourier transform for diagnostics at three tilts. These checks do not prove the asymptotic statements.

To repeat the optional heuristic search for the comparison words, compile the [C++17 program](code/search_overlap.cpp). The Python checker already contains the witnesses, so it is independent of the search and any floating-point differences between platforms.

```sh
c++ -O3 -std=c++17 problems/693/code/search_overlap.cpp -o /tmp/search_overlap_693
/tmp/search_overlap_693
```

### The complementary fluctuations

Run `python3 -B problems/693/code/middle.py`. The [checker](code/middle.py) tests triangular averaging with integer weights, two exchangeable count laws and the progression phase. Its floating-point table uses the observed mean of the full hit count, $s=4H$ and central cutoff $4/M$. It reports the minimum count, squared norm of the lower fluctuation, fraction of its transformed energy above $2/s$ and the raw weight energy ratio with the central arc removed. The finite cutoffs are illustrative.
