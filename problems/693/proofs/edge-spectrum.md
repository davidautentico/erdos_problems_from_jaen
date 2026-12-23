# A Fourier obstruction from the two ends of a moving window

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

This note uses the **full divisor indicator**. Write $L=\log n$, $H=\lceil L^C\rceil$ for fixed $C>0$ and take $I$ to be an interval of $M\asymp n^2$ integer starts in $[n^2/2,n^2-H]$. Let
$$
B(z)=\mathbf1_{\exists d\mid z,\ n<d<2n},\qquad
N(x)=\sum_{i=1}^H B(x+i),\qquad
m=\mathbb E N,\quad \sigma^2=\operatorname{Var}N.
$$
The mean is over $I$. Use the cyclic Fourier transform $\widehat f(k)=\mathbb E f(x)e(-kx/M)$ at $k\in\mathbb Z/M\mathbb Z$, $e(u)=\exp(2\pi i u)$. Norms of functions use the uniform probability measure. Norms of coefficient vectors use counting measure.

Put
$$
K(t)=\log\mathbb E e^{-t(N-m)},\qquad
G_t=e^{-t(N-m)/2-K(t)/2}.
$$
Thus $\|G_t\|_2=1$ and $G_t^2$ gives the normalized exponential weights. Let $V(t)$ be the variance of $N$ under these weights. We have $K(0)=K'(0)=0$ and $K''(t)=V(t)$.

## 1. Conclusions

* **Unconditionally** $\|\widehat N\|_1=n^{1+o(1)}$. Every $0<t\le1/H$ has $\|\widehat G_t\|_1\gg nt/L^2$. In particular $\|\widehat G_{1/H}\|_1=n^{1+o(1)}$.
* Suppose the desired small variance estimate $V(s)=o(m^2/L)$ holds uniformly up to a parameter $T$ with $1/H\le T\le 2\log M/m$. Then
  $$
  \|\widehat G_t\|_1=n^{1+o(1)}\qquad(1/H\le t\le T) . \tag{1}
  $$
  The upper bound is automatic by Parseval. The lower bound forces contributions from $n^{2-o(1)}$ frequencies. More precisely, for every fixed $\epsilon>0$ and every selection of at most $n^{2-\epsilon}$ frequencies, the $L^2$ error of approximation on those frequencies is at least $n^{-o(1)}$. In particular no fixed power saving in $n$ is possible.
* Without any variance hypothesis, every probability density $W$ on $I$ supported where $N\le c H\sum_{n<p<2n}1/p$, with fixed $0<c<1$ and primes $p$, satisfies $\|\widehat W\|_1\gg_c n/L^2$. This includes the restriction of any exponential tilt to that event, renormalized when nonempty.

The middle assertion is a **necessary condition for the stated small variance estimate**. A fixed constant bound in the maximum-gap criterion is weaker. We do not infer a gap or the failure of small variance from (1). The theorem quantifies what a frequency truncation would miss, even when frequencies can be selected after seeing the sample.

## 2. A flat test with a one-sided difference

Let $P(x)$ indicate divisibility by a prime $n<p<2n$. At most one such prime divides a positive integer at most $n^2$. Write $\alpha=\sum_{n<p<2n}1/p\sim(\log 2)/L$ by the prime number theorem. For every $0\le i\le H$,
$$
\mathbb E P(x+i)=\alpha+O(n/M),\qquad
\max_{k\ne0}|\widehat{P(\cdot+i)}(k)|\ll L/n. \tag{2}
$$
Indeed expand each prime divisibility indicator in its additive characters. The constant term makes no contribution at $k\ne0$. All remaining frequencies $a/p$, $1\le a<p$, are distinct with circular spacing at least $1/(4n^2)$ and coefficients of modulus $1/p$. The finite transform of each wave at $k$ is bounded by $\min(1,1/(2M\|a/p-k/M\|))$, taking the bound 1 at coincidence. Ordering distances in each direction and summing the harmonic series gives (2). Deleting the first point of the sample from $P$ changes each coefficient by at most $1/M$.

Set $P_0(x)=P(x)\mathbf1_{x>\min I}$ and
$$
E=\{x\in I:P_0(x)=1,\ B(x+H)=0\},\qquad p_E=\Pr(E).
$$
We claim
$$
p_E\ge (1-\log 2+o(1))\alpha. \tag{3}
$$
Use $B(x+H)\le\sum_{n<d<2n}\mathbf1_{d\mid x+H}$. The normalized sum of products with $P(x)$ is
$$
\sum_{n<p<2n}\frac1p\sum_{\substack{n<d<2n\\(d,p)=1}}\frac1d+O(n^{-1/1000})
\le(\log 2+o(1))\alpha .
$$
Here $p$ runs over primes. If $p\mid d$ then $d=p$, which cannot work since $0<H<p$. For the coprime pairs this is precisely the untruncated two-modulus calculation in [§3 of the progression note](progressions.md) with step 1, nonzero shift $-H$, first coefficient the prime indicator and second coefficient 1. Both scales are $\asymp n$. Its proof via [Duke, Friedlander and Iwaniec, Theorem 2](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2) needs only coprimality in the sum and the size and coefficient bounds. The endpoint $x$ itself is allowed since the argument uses the shift difference and the sample endpoints. Removing the first point from the binary event costs $O(1/M)$. This proves (3).

Use the cyclic backward difference $\nabla f(x)=f(x)-f(x-1)$, wrapping the first point to the last. The test $P_0$ discards that wrap. On its support
$$
\nabla N(x)=B(x+H)-1,
$$
which equals $-1$ on $E$ and zero otherwise. Consequently
$$
-\mathbb E P_0\nabla N=p_E,\qquad
\mathbb E P_0\nabla G_t=(1-e^{-t/2})\mathbb E[\mathbf1_E G_t]. \tag{4}
$$
There is no sign cancellation in either identity. On the other hand (2) gives for every $f$
$$
|\mathbb E P_0\nabla f|\le K_1(L/n)\sum_{k\ne0}|\widehat f(k)| \tag{5}
$$
since the constant frequency vanishes and the difference multiplier has modulus at most two.

## 3. Consequences and the unresolved estimate

For $N$, (3)–(5) give a lower bound $\gg n/L^2$, and the upper bound is $\sqrt M\,H$ by Cauchy–Schwarz. For $G_t$ at $0<t\le1/H$ the pointwise lower bound $G_t\ge e^{-1/2}$ follows directly from $0\le N\le H$ and $\mathbb E e^{-tN}\le1$. This proves the first assertion.

At arbitrary $t\ge0$, conditional Jensen and Cauchy–Schwarz give
$$
\mathbb E[\mathbf1_E G_t]\ge
p_E\exp\left(-\tfrac12 K(t)-\frac{t\sigma}{2\sqrt{p_E}}\right).
$$
If the hypothesis of (1) holds, integrating $K''$ twice gives $K(t)=o(L)$ uniformly. Also $\sigma=o(m/\sqrt L)$, so $t\sigma/\sqrt{p_E}=o(L)$ by (3). Since $1-e^{-t/2}\gg 1/H$ for $t\ge1/H$, the lower bound in (1) follows. Any $n^{2-\epsilon}$ coefficients account for at most $n^{1-\epsilon/2}$ of the absolute sum by Parseval. The rest have sum at least $n^{1-o(1)}$, hence Euclidean norm at least $n^{-o(1)}$ by Cauchy–Schwarz. Orthogonality proves the approximation claim even for arbitrary coefficients on the selected frequencies.

Finally put $Y=\sum_{i=1}^H P(x+i)\le N$. For the density in the third assertion,
$$
(1-c+o(1))H\alpha\le\mathbb E Y-\mathbb E WY
\le O(HL/n)\sum_{k\ne0}|\widehat W(k)|
$$
by (2). This proves the assertion. It controls the Fourier cost of isolating low counts without establishing whether the low-count set is present. To settle the logarithmic tilt one still needs cancellation in a signed sum on a very large collection of modes, or an arithmetic estimate independent of this Fourier approximation.

## 4. An unconditional bound at logarithmic scales

For this section assume $C>1+\delta$, with the multiplication-table exponent $\delta=1-\rho+\rho\log\rho$ and $\rho=1/\log 2$. We can remove the small variance assumption over a substantial range by combining two suggestions from adversarial reviewers. Uniformly for $1/H\le t\le2\log M/m$,
$$
\|\widehat G_t\|_1\ge n^{1-o(1)}\exp(-K(t)/2)
\ge n^{1-o(1)}\exp(-tm/2). \tag{6}
$$
In particular this norm is $n^{1+o(1)}$ unconditionally for $tm=o(L)$ in this range. At $tm=aL$ for fixed $0<a<2$ it is at least $n^{1-a/2-o(1)}$. At least $n^{2-a-o(1)}$ nonzero coefficients are then needed, by Cauchy–Schwarz. This is a lower bound on spectral complexity. It gives no upper estimate on the tilted lower tail.

### Almost all of the prime test survives

We first improve (3) to $p_E=(1+o(1))\alpha$. This uses the one-site version of [Koch's upper majorant, section “The upper bound for pairs”](https://doi.org/10.5281/zenodo.25129874). We give details because the second position now uses the full divisor indicator.

Let $w(u)$ count distinct prime factors of $u$ in $(z_0,y]$, $z_0=\exp(\exp(\sqrt R))$, $R=\log L$ and $y=n^{1/R^4}$. Set $r=\lfloor\rho R\rfloor$, $v=\rho/2$ and let $k_0$ be the least even integer at least $1000R$. With $Z(u)=\sum_{n<d<2n}\mathbf1_{d\mid u}$ define
$$
T_b(u)=\sum_{j=0}^{k_0}\binom{w(u)}j(b-1)^j,
\qquad Q(u)=\rho^{-r} T_\rho(u)+v^{-r} Z(u) T_v(u).
$$
Both terms are nonnegative. For $w\ge r$ the first term is at least one by retaining the subsets of $r$ marked factors. For $w<r$ the second is at least $Z$ since $T_v\ge v^w$ by the even Taylor remainder. Thus $Q\ge B$.

Over a common period the mean satisfies $\mathbb E_*Q\le L^{-\delta+o(1)}$. Here is a direct verification. For $b=\rho,v$, the mean of $b^w$ is $L^{b-1+o(1)}$ by the prime reciprocal sum $R-o(R)$ over the chosen range and the Euler product. Replacing $T_b$ by $b^w$ in either term of $Q$ costs $O(L^{-10})$. Indeed their difference is at most $2\cdot2^w\mathbf1_{w>k_0}$, $\mathbb E_*8^w\ll L^7$, and $\mathbb E_* Z^2\ll L^3$ by the Euler product for the square of the divisor count of $\gcd(u,\operatorname{lcm}(1,\ldots,2n))$, whose local factors are $1+3/p+O(1/p^2)$. Cauchy–Schwarz and $4^w\mathbf1_{w>k_0}\le 2^{-k_0}8^w$ suffice even after the powers of $L$ in the normalization.

Conditioning on $d\mid u$ gives
$$
\mathbb E_*[v^{w(u)}\mid d\mid u]=v^{w(d)} L^{v-1+o(1)}
$$
uniformly since the omitted prime reciprocal sum is $O(L/z_0)=o(1)$. Also $\sum_{n<d<2n} v^{w(d)}/d\le L^{v-1+o(1)}$, by majorizing by $T_v(d)$ and counting multiples on this interval. In detail the expansion uses squarefree products up to $y^{k_0}=n^{o(1)}$ with coefficients of modulus at most one, so the mean differs from its period mean by $n^{-1+o(1)}$. Hence the two exponents are $\rho-1-\rho\log\rho$ and $2(v-1)-\rho\log v$, both equal to $-\delta$.

To estimate $\mathbb E P(x)Q(x+H)$, expand $Q$ into small moduli at most $y^{k_0}$ and large moduli of the form $\operatorname{lcm}(d,b)$ for $n<d<2n$ and $b\le y^{k_0}$ from the truncation. Grouping by modulus gives coefficients of size $n^{o(1)}$, since both input factors divide the output modulus and the divisor function there is $n^{o(1)}$. The small-modulus mixed terms transfer with total error $n^{-1+o(1)}$ by direct counting. For the others the two-modulus calculation of §2 applies with scales $n^{1+o(1)}$. A common factor with the prime $p$ forces $d=p$, an impossible pair at shift $H$. Explicitly, define $P^+(x)=\sum_{n<p<2n}\mathbf1_{p\mid x}$. It agrees with the binary indicator $P$ on the finite sample, but can exceed one on the period. The transferred identity is
$$
\mathbb E[P(x)Q(x+H)]=\mathbb E_*[P^+(x)Q(x+H)]+O(n^{-1/1000}).
$$
On the period, for each fixed $p\mid x$, the contribution of the summand $d=p$ at $x+H$ is removed. All remaining individual terms are independent of this conditioning. The removed summand before expansion is nonnegative because $T_v\ge0$. This gives
$$
\mathbb E[P(x) B(x+H)]\le \alpha L^{-\delta+o(1)}+O(n^{-1/1000})=o(\alpha).
$$
This proves the claimed improvement of (3).

### The average window count at those edges

The [binary lower certificate](overlap.md) gives $m\ge H L^{-\delta+o(1)}$. Choose
$$
k=\lceil L^{(C+1+\delta)/2}\rceil=o(H),\quad
Z_k(x)=\sum_{j=1}^k P(x+j),\quad
N'(x)=\sum_{i=1}^{H+k} B(x+i).
$$
Average $Z_k,N'$ on $I'$ obtained by discarding the last $k$ starts. By the same two-modulus estimate for distinct primes and shifts as in [the projection note](projected.md), $\mathbb E_{I'} Z_k\sim k\alpha$ and $\operatorname{Var}_{I'} Z_k\sim k\alpha$. In this calculation one uses the prime selection only, so no hypothesis $C>2$ is needed for the unweighted moments. By translation of the summation interval each site average of $B$ differs from $m/H$ by $O((H+k)/M)$. Thus $\mathbb E_{I'}N'\sim m$ and $\mathbb E_{I'}(N')^2\ll Hm$ by size.

Translating the original average successively by $j=1,\ldots,k$ costs $O(k^2H/M)$ in total, and $N(x+j)\le N'(x)$ on $I'$. Hence
$$
k\mathbb E[P(x) N(x)]\le\mathbb E_{I'} Z_k N'+O(k^2H/M)
\le(1+o(1)) k\alpha m+O(\sqrt{k\alpha H m}).
$$
The last error is relatively $O(\sqrt{H/(k\alpha m)})=o(1)$ because $k$ exceeds $L^{1+\delta}$ by a fixed power. Since $\mathbf1_E\le P$ and $p_E\sim\alpha$, we have $\mathbb E[N\mid E]\le(1+o(1))m$.

Finally apply conditional Jensen to the first formula for $G_t$ and use $tm=O(L)$. We obtain $\mathbb E[\mathbf1_E G_t]\ge p_E\exp(-K(t)/2-o(L))$. Equations (4) and (5) prove (6), since $K(t)\le tm$ by nonnegativity. Even if only the constant variance bound $V(s)\le m^2/(2\log M)$ holds through $t$, integrating twice gives $K(t)\le (tm)^2/(4\log M)$. At $tm=b\log M$ for fixed $0<b<2$ this would force $\|\widehat G_t\|_1\ge n^{1-b^2/4-o(1)}$.
