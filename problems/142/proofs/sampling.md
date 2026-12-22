# Numerical diagnostics for the single-progression test

These experiments concern triples. The [mathematical proof](one-progression.md) is independent of every number below.

## Exact enumeration

For $[n]$ let $F$ count subsets with no triples and $G$ those with exactly one. Translate a nonempty set to minimum zero. If its span is $s$, it has $n-s$ translations. Appending a new maximum can only introduce triples ending there. In [one_triple.cpp](../code/one_triple.cpp) two bit masks record which future distances would introduce at least one or at least two triples. If the set already contains one, only insertions creating none are legal. Otherwise a single new triple is allowed and its step is recorded. Summing the span histogram twice restores translations. The empty set contributes one to $F$.

The table contains the span-specific step frequencies. To compute the number with a given step d in the full interval, multiply the entry for span s by n−s and sum over s from 2d through n−1. This is different from reading just the final row.

## An independent numerical estimate

Let $Z(t)=\sum_X t^{|X|}$ over triple-free sets. For $t>0$ sample $X$ with probability $t^{|X|}/Z(t)$. A site is eligible if the other points contain no pair completing a triple with it. All occupied sites are eligible. Given the rest, the site is occupied with probability $t/(1+t)$ if eligible and zero otherwise. Uniform random single-site updates with this rule preserve the distribution. At positive $t$ one can reach the empty set by deletions and any permitted target by insertions. This gives no useful estimate on mixing time.

Writing $A$ for the number of eligible sites, the conditional probability identity yields
$$
\frac{d}{dt}\ln Z(t)=\frac{\mathbb E_t A}{1+t}.
$$
Integrating from 0 to 1 gives $\ln F$. At $t=1$ the mean count of sites with exactly one blocking pair equals $3G/F$ by deletion. Each sweep makes n random-site updates with replacement. Mode 0 starts empty and increases t. Mode 1 starts with ternary digits restricted to zero and one and decreases t. Reducing a putative progression modulo three forces identical final digits. Dividing them out and repeating proves this start is triple-free. Each grid point inherits the preceding state and discards a further 100 sweeps plus one quarter of the measurement sweeps.

**Linear grid.** The first estimator uses composite Simpson quadrature. With fixed grid size h, the endpoint at zero alone contributes $n/(3h\ln 2)$ to the estimate in bits if sampled at equilibrium. Thus this cannot track $\log_2 F=o(n)$ asymptotically (by the counting bound and Szemerédi's theorem).

**Logarithmic grid.** Set $m(s)=\mathbb E_{e^{-s}}|X|$. Differentiation gives $m'(s)=-\operatorname{Var}_{e^{-s}}(|X|)$. Then $\ln F=\int_0^\infty m(s)\,ds$. For $J=\lceil h\ln(100n)\rceil$, since $m(s)\le n e^{-s}$,
$$
\frac1h\sum_{i=1}^{J}m(i/h)\le\ln F\le
\frac1h\sum_{i=0}^{J-1}m(i/h)+n e^{-J/h}.
$$
With exact means the gap is at most $r_3(n)/h+0.01$ in natural units. The [comparison script](../code/compare.py) checks this using all available size histograms. When the means come from simulation the two outputs are estimates only. They are **not confidence bounds**.

## Observations

| n | Estimated log₂ F | Estimated G/F | Estimated G/(F log₂ F) |
| ---: | ---: | ---: | ---: |
| 64 | 35.38 | 5.86 | 0.166 |
| 256 | 98.10 | 19.77 | 0.202 |
| 1024 | 259.61 | 57.93 | 0.223 |
| 4096 | 662.84 | 157.04 | 0.237 |
| 8192 | 1048.39 | 254.23 | 0.2425 |

The table averages the two log-grid midpoint estimates and the two insertion estimates before dividing. At n=64, enumeration gives $F=45\,125\,832\,219$ and $G=264\,982\,682\,840$. Their ratio is about 5.87. Agreement at 64 gives no guarantee at larger n. Burn-in, autocorrelation, numerical integration and dividing two estimates can all affect these figures. Initial state and direction vary together. There is no mixing-time certificate. The observed rise gives no numerical support on this range for the sufficient condition tending to zero. A positive limiting ratio would also leave the counting conjecture undecided, since the implication in the proof is one-way.
