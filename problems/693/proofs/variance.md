# How far can reweighting the divisors go?

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

Instead of cutting the frequencies, keep the full count for each divisor. Allow any probability vector $a=(a_d)_{n<d<2n}$, chosen for $n,H$ but fixed across starts. Define

$$
S_a(x)=\sum_{n<d<2n} a_d d\sum_{h=1}^H \mathbf1_{d\mid x+h}.
$$

Over a full common period its mean is $H$. If $x+1,\ldots,x+H$ has no hit, then $S_a(x)=0$. Write $V_H(a)$ for the mean of $(S_a-H)^2$ over the period.

**Result.** Uniformly for integers $1\le H\le (\log n)^C$ with $C$ fixed,

$$
\min_a V_H(a)= H(\log n)^{\eta+o(1)},\qquad \eta=0.16656\ldots. \tag{1}
$$

The same order up to the $o(1)$ in the exponent holds for the minimum mean square about $H$ on **any** $M\ge 40n^2$ consecutive integer starts. The upper bound with an absolute constant factor works for $M\ge n^2/4$. Thus in any such block the proportion of empty intervals is at most

$$
\frac{(\log n)^{\eta+o(1)}}{H}. \tag{2}
$$

In particular for each fixed $\epsilon>0$ almost every start has a hit within $\lceil(\log n)^{\eta+\epsilon}\rceil$, including in the upper half of the quadratic range. This controls the exceptional fraction. On the full period or on blocks of at least $40n^2$ starts, the best bound obtained just by dividing this mean square by $H^2$ still allows many exceptions at every fixed polylogarithmic length.

The exponent and the underlying optimization come from [de la Bretèche, Munsch and Tenenbaum, *Small Gál sums and applications*, Theorem 1.1 and §2.2](https://arxiv.org/pdf/1906.12203#page=2). Our steps transfer their weights to the open interval and show that the lower exponent survives the loss of small common divisors in short-interval variance. The lower argument adapts their divisor test using only distinct large primes. [Koch, Theorem 1](https://doi.org/10.5281/zenodo.25129874) gives the smaller typical exponent $\delta=0.08607\ldots$ for starts up to $n^k$. Our optimality statement applies only to the raw variance of these reweighted counts.

## 1. The covariance and upper bound

For $g=(d,e)$ put $r_g=H\bmod g$ in $[0,g)$. The exact identity is

$$
V_H(a)=\sum_{d,e}a_da_e r_g(g-r_g). \tag{3}
$$

Indeed for a pair of shifts the weighted joint expectation after multiplication by $de$ is $g$ if the shifts agree modulo $g$ and zero otherwise, by the Chinese remainder theorem. The $g$ residue counts of the $H$ shifts are $\lfloor H/g\rfloor$ or one larger, with $r_g$ larger ones. Multiplying their sum of squares by $g$ and subtracting $H^2$ gives (3). In particular the kernel is at most $Hg$ everywhere and at least $Hg/2$ if $g>2H$.

Write $R=\log\log n$. The cited upper bound for $T_n$ gives nonnegative weights $c_i$ on $1\le i\le n$, of sum one, with

$$
n\sum_{i,j}c_ic_j\frac{(i,j)}{\sqrt{ij}}\ll(\log n)^\eta R^3.
$$

By the diagonal and Cauchy–Schwarz, the mass on $i\le n/(\log n)^2$ is $o(1)$. Discard also integers $i=n/2^j$ with $j\ge0$, of total mass $o(1)$ by the same estimate since there are $O(\log n)$ such integers. Some bin $n/2^{j+1}<i<n/2^j$ carries mass $\gg 1/R$ by pigeonholing the remaining $O(R)$ bins. Map the bin by $d=2^{j+1}i$ and renormalize its weights. This preserves the normalized gcd kernel and $\sqrt{de}\le 2n$. Hence $\sum a_da_e(d,e)\ll (\log n)^\eta R^5$, proving the upper half of (1). The same vector works for all $H$.

## 2. A lower bound after removing small common divisors

Put $Q(b)=1-b+b\log b$. Use the constants $\beta=0.481545\ldots$ and $y=0.35530\ldots$ defined by

$$
\beta=y+y^2,\qquad Q(\beta)=2\beta\log(1+y)-y^2=\eta,
\qquad 0<\beta<1.
$$

The two expressions for $\eta$ are respectively decreasing and increasing in $\beta$ with opposite ordering at the endpoints. Let $w(d)$ count distinct prime factors $2H<p\le n^{1/R^2}$. The sum of their reciprocals over the allowed primes is $R+o(R)$ by Mertens' estimate, uniformly in $H$.

There are at most $n(\log n)^{-\eta+o(1)}$ integers $n<d<2n$ with $w(d)\le\beta R$. Indeed their indicators are bounded by $\beta^{w(d)-\beta R}$. Summing $\beta^{w(d)}$ gives at most $n\exp((\beta-1+o(1))R)$ by the even inclusion-exclusion argument in [§3 of the empty interval note](empty.md). Explicitly expand the product of $1-(1-\beta)\mathbf1_{p\mid d}$ through degree $2\lceil50R\rceil$. This is an upper bound, all moduli and their number are $n^{o(1)}$, and the errors in counting multiples total $n^{o(1)}$. In the main term the omitted absolute tail is at most $\sum_{j>100R}(2R)^j/j!\le e^{-100R}$ for large $n$. The product of the local means has the asserted order.

If these integers carry mass at least $1/2$, the diagonal in (3) and Cauchy–Schwarz give $V_H(a)\gg H(\log n)^{\eta+o(1)}$. Otherwise consider the squarefree numbers $q>1$ made from the allowed primes and put $A_q=\sum_{q\mid d}a_d$ over the strict divisor window. Since each such $q$ exceeds $2H$, the identity $g=\sum_{q\mid g}\varphi(q)$ and nonnegativity give

$$
2V_H(a)/H\ge\sum_q\varphi(q) A_q^2.
$$

Now $\sum_q y^{\omega(q)} A_q=\sum_d a_d((1+y)^{w(d)}-1)\ge ((1+y)^{\beta R}-1)/2$, where $\omega$ counts distinct prime factors. By Cauchy–Schwarz the square of this sum is at most

$$
\left(\sum_q\varphi(q) A_q^2\right)
\prod_{2H<p\le n^{1/R^2}}\left(1+\frac{y^2}{p-1}\right).
$$

The product is $\exp((y^2+o(1))R)$. This gives the other half of (1). In particular dropping the terms with small $g$ does not change the optimal exponent. The argument uses nonnegative weights.

## 3. Transfer to consecutive starts

Expand $S_a(x)-H$ as a finite sum $\sum_\alpha b_\alpha e^{2\pi i\alpha x}$ and combine identical frequencies. The remaining reduced fractions have denominators below $2n$, so their circular spacing is at least $\Delta=1/(4n^2)$. Period orthogonality gives $\sum|b_\alpha|^2=V_H(a)$.

For an integer center $c$ average with weights $(T-|x-c|)_+/T^2$ for a positive integer $T$. At a nonzero frequency difference $u$ the absolute Fourier multiplier is at most $1/(4T^2\|u\|^2)$ by the geometric series, where the norm denotes distance to the nearest integer. In either direction around the circle the $j$th neighbor up to distance $1/2$ is at least $j\Delta$ away. The sum of off-diagonal absolute multipliers in any row is at most $\pi^2/(12T^2\Delta^2)$. Using $2|b_\alpha b_\gamma|\le |b_\alpha|^2+|b_\gamma|^2$, the weighted mean square differs from $V_H(a)$ by at most this factor times $V_H(a)$.

For the upper bound take $T=2M$ and center at a middle start. The weight is at least $1/(4M)$ throughout the block and the row bound is absolute for $M\ge n^2/4$. For the lower bound take $T=\lfloor M/2\rfloor$ at the same center. Its support is contained in the block, each weight is at most $1/T$, and the row bound is below $1/2$ for $M\ge40n^2$. Thus the unweighted mean square there is comparable to $V_H(a)$, uniformly in the vector. This proves the transfer and (2).

The obstruction concerns the **raw second-moment bound** on the count of missed starts, which charges $H^2$ per miss. Even using the $O(H)$ nearby shorter windows implied by one long gap gains only another polylogarithmic factor. The calculation does not give a lower bound on the number of misses. In particular it leaves open a one-sided argument suppressing unusually large positive counts.

## 4. Checking finite instances

[The checker](../code/variance.py) compares (3) with direct enumeration for small full periods. For larger $n$ it encloses the finite minimum. Let $K$ be the matrix in (3). It is positive semidefinite because it is a covariance matrix. If $b$ is a vector of nonnegative integer counts of sum $m>0$, put $v=Kb$ and $q=b^TKb$. The tangent plane at $b/m$ gives, for every probability vector $a$,

$$
a^TKa\ge 2a^Tv/m-q/m^2\ge (2m\min_i v_i-q)/m^2.
$$

The feasible vector $b/m$ gives upper bound $q/m^2$. Starting from zero counts, the program increments a coordinate minimizing $v_i$ at each step. The enclosures hold at every positive step independently of convergence. It keeps the best bounds with outward rounding. These finite checks supply no estimate of the asymptotic error.

## 5. A one-sided test and the cost of truncating it

Let $N(x)$ count distinct hits among $x+1,\ldots,x+H$. For fixed $k\ge2$ consider $F=\sum_{x=n}^{n^k} e^{-N(x)}$. A bound $F<1$ excludes every empty window. Conversely, if the original polylogarithmic assertion holds with exponent $A$, take $H=\lceil(\log n)^{A+2}\rceil$. By using the gap bound at $k+1$ and the first hit $n+1$, every subinterval of length $\lceil (\log n)^A\rceil+1$ in the windows contains a hit for large $n$. Indeed there is a multiple of $n+1$ beyond all these windows below $n^{k+1}$. Partitioning into disjoint subintervals gives $N(x)\gg(\log n)^2$ and $F=o(1)$.

Can low-order correlations handle this one-sided test directly? Put $p=1-e^{-1}$ and truncate the product of $1-p\mathbf1_{D_n(x+h)>0}$ at an even degree $m$. The resulting upper bound at a start with $r=N(x)$ is

$$
P_m(r)=\sum_{j=0}^m(-p)^j\binom rj.
$$

For $m<r$, Taylor's formula gives
$$
P_m(r)-e^{-r}=(m+1)\binom r{m+1}\int_0^p (p-t)^m(1-t)^{r-m-1}\,dt.
$$

The error is at most $\binom r{m+1}p^{m+1}$ and at least $e^{-1}(m+1)\binom r{m+1}p^{m+1}/r$, by restricting to $[0,p/r]$ and using $(1-1/r)^{r-1}\ge e^{-1}$ for $r>1$. The case $r=1$ follows directly. For $r\le m$ the error is zero.

Write $L(a)=-a\log a-(1-a)\log(1-a)+a\log p$ and let $a_*\approx0.86458008$ be its unique zero in $(0,1)$, by strict concavity and the endpoint limits. Suppose $H/\log n\to\infty$ with $H$ polylogarithmic and $m/H\to a\in(0,1)$. Then

* If $a<a_*$, the summed upper bound exceeds one for all large $n$, regardless of the conjecture. At $x=n$ we have $r=H$, and the error alone is $\exp(H(L(a)+o(1)))$ by Stirling's formula.
* If $a>a_*$, the summed upper bound differs from $F$ by $o(1)$. Replace each binomial in the upper error by $\binom H{m+1}$ and sum over at most $n^k$ starts. The negative exponent dominates $k\log n$.

The dense initial range can be removed by hand. For polylogarithmic $H$, even restricting to windows inside $[n^2/2,n^2]$, the same even truncation fails for $m=o(H/(\log n)^{\delta+\epsilon})$ whenever $H/(\log n)^{\delta+\epsilon}\to\infty$ for fixed $\epsilon>0$. Indeed [Koch, Theorem 1](https://doi.org/10.5281/zenodo.25129874) with $k=2$ and $h=\lceil(\log n)^{\delta+\epsilon}\rceil$ implies all but $o(n^2)$ starts in $[5n^2/8,7n^2/8]$ have a hit within $h$. Each hit accounts for at most $h$ such starts, and each of these hits belongs to $H$ windows inside the upper half. Thus some such window has $r\gg H/h$. If $m=o(r)$ and $m\ge2$, the lower error above is at least $e^{-1}p(pr/(m+1))^m$, which diverges, by $\binom r{m+1}\ge(r/(m+1))^{m+1}$. For $m=0$ the bound is identically one per start. This obstruction applies to direct Bonferroni truncation. It leaves open different polynomial majorants and estimates restricted to low counts.

## 6. A shorter polynomial and its error budget

The direct truncation in §5 is avoidable. The approximation scale is classical, see [Aggarwal and Alman](https://arxiv.org/abs/2205.06249). We give a short construction to make the error budget explicit. Assume $H/\log n\to\infty$ with $H$ polylogarithmic. Fix $A>k$ and $\varepsilon=n^{-A}$. There is an explicit polynomial $P$ of degree $O_A(\sqrt{H\log n})=o(H)$ satisfying

$$
0\le P(r)-e^{-r}\le\varepsilon\qquad(0\le r\le H).
$$

To see this, take a Poisson random variable of mean $H/2$ and let $Z$ be the sum of that many independent uniform signs. Then $\mathbb E e^{itZ}=\exp((H/2)(\cos t-1))$. At $\cos t=1-2r/H$ this is $e^{-r}$. Put $D=\lceil\sqrt{2(A+2)H\log n}\rceil$. For $s=D/H<1$ the moment generating function is $\exp((H/2)(\cosh s-1))\le\exp(Hs^2/2)$. Thus $\Pr(|Z|>D)\le2\exp(-D^2/(2H))\le\varepsilon/2$ for large $n$. Keep the terms with $|Z|\le D$ in the expectation of $\cos(tZ)$ and add $\varepsilon/2$. This gives the polynomial because $\cos(jt)$ is the Chebyshev polynomial of degree $|j|$ in $\cos t$. The summed excess over $F$ is $o(1)$.

There is still an obstacle to estimating the terms separately. For **any** polynomial of degree $d\le H$ with this accuracy on the integers, expand

$$
P(r)=\sum_{j=0}^d b_j\binom rj.
$$

Put $b_j=0$ for $d<j\le H$. Forward differences at zero give $|b_j-(-p)^j|\le 2^j\varepsilon$ for $0\le j\le H$. In particular, with $J=\lfloor A\log n/(2\log(2/p))\rfloor$, we have $|b_J|\ge p^J/2$ for all large $n$. Thus

$$
\sum_{j=0}^d |b_j|\binom Hj\ge \tfrac12(pH/J)^J=n^{\omega(1)},
$$

where the last notation means growth faster than any fixed power of $n$.

Indeed $\binom{N(x)}j$ counts the $j$-subsets of shifts all of which are hits. If for every subset one uses just a common absolute error bound $n^{-B}$ on the fraction of starts realizing its hits, with fixed $B$, the triangle-inequality error budget on the average already diverges. This conclusion concerns that specific error budget. It does not force the true errors to be large. Even this shorter polynomial requires much more accurate aggregate control, cancellations between errors or a different approximation criterion.
