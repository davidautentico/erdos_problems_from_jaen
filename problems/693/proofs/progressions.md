# Sparse starts on progressions and the precision needed under tilt

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

The [small-cofactor proof](sparse-sieve.md) reaches scaled tilts of order $\log n$ near the beginning of the range. The [congruence examples](lifts.md) show that it cannot work unchanged on the upper half of the quadratic range. We now handle that half on long arithmetic progressions, including starts divisible by any prescribed $Q=n^{o(1)}$. A reviewer suggested the transfer to progressions and the truncation estimate below.

## 1. Statement

Use $L=\log n$, $R=\log L$, $\rho=1/\log 2$, $\delta=1-\rho+\rho\log\rho$ and $H=\lceil L^C\rceil$, $C>1+\delta$. Let
$$
\mathcal X=\{b+A j:0\le j<M\}\subset[n,n^2],\quad A\ge1,\quad M\ge n^{2-1/400},
$$
where all progression parameters are integers. Sample uniformly on $\mathcal X$. Let $N$ count distinct hits among $x+1,\ldots,x+H$. There is an integer score $0\le Y_A\le2N$ with
$$
\lambda_A=\mathbb E Y_A=H L^{-\delta+o(1)},\qquad
\operatorname{Var}Y_A\asymp\lambda_A,\qquad
\Pr(N\le c\lambda_A/2)\ll_c1/\lambda_A \quad (0<c<1).
$$
All estimates are uniform. For $t\ge0$ with $m=\mathbb E N$, weights $e^{-tN}$ give the sparse event probability $O_c(e^{tm}/\lambda_A)$. For $t\ge0$ with weights $e^{-tY_A}$ the score variance is $o(\lambda_A^2/L)$ uniformly through $t\lambda_A\le\log\lambda_A-\log L-\omega_n$ for arbitrarily slowly diverging $\omega_n$. The proof uses [Koch's score](https://doi.org/10.5281/zenodo.25129874) and [Duke, Friedlander and Iwaniec, Theorem 2](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2).

In particular every residue class modulo $Q=n^{o(1)}$ on $[n^2/2,n^2]$ has at most a fraction $L^{\delta-C+o(1)}$ of empty windows. The estimates stop at a scaled tilt of order $R$. In §4 we show that even simultaneous superpolynomial precision in $1/L$ for local averages on all these progressions is insufficient by itself to take the variance estimate beyond that order. The comparison preserves overlapping windows.

## 2. Removing primes of the step

Take $F$ of [§2 of the fixed-moment proof](tilts.md), omitting all primes dividing $A$ from its small prime set $\mathcal B$ before forming any patterns. Call the result $F_A$, and set $Y_A=\sum_{i=1}^H F_A(x+i)$. The eligible large primes exceed $n^{1-o(1)}$, while $A\le 2n^{1/400}$, so they are retained. The bound by $2N$ follows by size. On a period the chance of any omitted small prime dividing the argument is $O(L/z)$ for $z=\exp(\exp(\sqrt R))$. The fixed moments of $F_A$ are bounded by those of the count of all candidate large primes, with bounded reciprocal sum. Thus the change in each fixed period moment is smaller than every inverse power of $L$ by Cauchy–Schwarz. The independent-shift comparison on the period in [§3](tilts.md) applies unchanged.

For truncation, let $w$ count surviving small primes in $x+i$. For every fixed $B_0>1$,
$$
B_0^w\le B_0\sum_{d\mid x+i,\ d\le\sqrt{n^2+H}} B_0^{2\omega(d)}
$$
where only squarefree products of surviving primes are summed, including 1. Indeed the smallest $\lfloor w/2\rfloor$ of the factors have product at most $\sqrt{x+i}$. Such $d$ are coprime to $A$, so each occurs with probability at most $1/d+1/M\le2/d$. The resulting Euler product gives $\mathbb E B_0^w\ll_{B_0} L^{B_0^2}$. The same bound holds on a period by independence. This suffices for the truncation in [§3](tilts.md) since one may increase the constant in $K\asymp R$ for each requested precision. The count of large factors is bounded by two here and has bounded moments independent of the small primes on a period.

Thus the same truncated expansion has moduli $d=n^{1+o(1)}$ coprime to $A$ with coefficients of size $n^{o(1)}$. Single shifts transfer with error $n^{1+o(1)}/M$ before undoing truncation. For the square of a single shift use $F_A\le F_A^2\le2F_A$ on the sample.

## 3. Distinct shifts on the progression

For $i\ne j$ let $a=i-j$, $w=x+i$ and $c=b+i$. For a pair of truncated moduli $d,e$ the requirements are
$$
d\mid w,\qquad w\equiv a\pmod e,\qquad w\equiv c\pmod A .
$$
Only coprime $d,e$ can occur since their prime factors exceed $H$. Choose $h\bmod A$ so that $a+he\equiv c\pmod A$. Then
$$
\frac{w}{Ade}\equiv \frac{a\bar d}{Ae}+\frac{h\bar d}{A}\pmod 1,
$$
where inverses are taken modulo the respective denominators, and the second term is zero for $A=1$. The relevant interval for the left side is $[c,c+AM)/(Ade)$ of length $M/(de)$. Freeze its endpoints on rectangles of side ratios at most $1+n^{-\eta}$, $\eta=1/250$, as in [the consecutive-start argument](tilts.md). The endpoints move by $O(n^{-\eta+o(1)})$ since $c+AM\le n^2+H+A$. Counting translates gives length plus an arc discrepancy. Bound the boundary arcs of the endpoint errors as well as that discrepancy by weighted Erdős–Turán with cutoff $\lfloor n^\eta\rfloor$, splitting signed weights into positive and negative parts.

Split $e$ by residue modulo $A$ to fix $h$. At frequency $1\le f\le n^\eta$ the second phase term can then be absorbed into the $d$ coefficients as a unit complex factor. Apply Theorem 2 above with numerator $|fa|$ and variables $d,Ae$, conjugating for a negative numerator. The second coefficient vector is supported only at the indicated multiples of $A$. On dyadic scales $D,E$ of $d,Ae$ the bound is
$$
\ll_\epsilon \|u\|_2\|v\|_2(|fa|+DE)^{3/8}(D+E)^{11/48+\epsilon}
\le n^{2-1/48+o(1)} A^{29/48}(n A)^\epsilon.
$$
Indeed the product of norms is at most $n^{1+o(1)}$ even without exploiting the residue restriction. The absolute weights sum to $n^{2+o(1)}$ across all pieces. After dividing by $M$, endpoint and frequency truncation costs are $O(n^{1/400-\eta+o(1)})$. The oscillatory cost, including at most $A n^{2\eta+o(1)}$ pieces and the harmonic frequency sum, is at most a constant times
$$
n^{-1/48+2\eta+(2+29/48)/400+2\epsilon+o(1)}.
$$
Both are power savings with $\epsilon=1/1000$. This gives the period prediction for distinct shifts up to errors smaller than every inverse power of $L$ after undoing the truncation.

Summing covariances now proves the variance bound. Each mean is $L^{-\delta+o(1)}$, its square is negligible compared with it, and every off-diagonal covariance is smaller than every inverse power of $L$. Chebyshev and Jensen give the two sparse estimates. Finally Jensen and $Y_A\ge0$ bound the tilted variance by $e^{t\lambda_A}\operatorname{Var}Y_A$ by centering at $\lambda_A$. This proves §1.

## 4. A limitation even with overlapping windows

Let $U/R\to\infty$ and $U=o(L)$. We give a single modification of the actual sequence on $[n,n^2+H]$ with the following properties simultaneously on every progression above.

* Every window statistic of absolute value at most one, evaluated by the same rule on the original and modified windows, has its average changed by at most $8H e^{-U}$. In particular this is smaller than every inverse power of $L$, even after multiplying by any fixed power of $H$.
* For the modified counts $W$ of distinct hits or of the score $Y_A$ for the progression’s own step $A$, writing $\mu=\mathbb E W$, the variance under weights $e^{-tW}$ reaches at least $\mu^2/(2\log M)$ somewhere before $t\mu=(1+o(1))U$.

The modification acts on the sequence of hit indicators and all score labels at once. It need not respect divisibility. This tests the precision of statistical information, without claiming an arithmetic counterexample.

Mark each possible start in $[n,n^2]$ independently with probability $p=e^{-U}$. For each progression and each $0\le j<H$ the number of marks on the progression shifted by $j$ or $-j$, intersected with $[n,n^2]$, is at most $2Mp$ with positive simultaneous probability. Also demand at least $Mp/2$ marks on every unshifted progression. Indeed the binomial tail bounds cost $O(\exp(-cMp))$ per test by the exponential moment method, and the number of tests is polynomial in $n$ while $Mp\ge n^{2-1/400-o(1)}$. Fix such a marking.

Erase all labels at the $H$ positions following each mark. Every marked start now has count zero. A changed window must have a mark at distance less than $H$, so at most $2(2H-1)Mp$ windows change per progression. Thus the absolute error for a statistic bounded by one is at most $8Hp$ (and at most $4Hp$ for statistics in $[0,1]$). The mean $\mu$ stays positive by §1.

Put $f(t)=\log\mathbb E e^{-tW}$. Then $f(0)=0$, $f'(0)=-\mu$ and $f''$ is the tilted variance. Also $f(t)\ge-U-\log 2$ for all $t\ge0$. If the variance stayed below the stated threshold through $t\mu=v=U+2+2U^2/\log M$, integration twice would give
$$
f(v/\mu)\le-v+v^2/(4\log M)<-U-\log 2
$$
for large $n$, since $v/U\to1$. This proves the claimed obstruction. Given any proposed extension to a scale growing faster than $R$, one can choose such a $U$ asymptotically smaller than that scale. Arithmetic input beyond these local averages or substantially sharper errors are needed.
