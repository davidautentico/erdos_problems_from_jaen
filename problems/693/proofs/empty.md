# Signed contributions inside actual empty intervals

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

This strengthens the [denominator construction](denominators.md) on a shorter scale. Write

$$
\rho=1/\log 2,\quad \delta=1-\rho+\rho\log\rho=0.08607\ldots,
\quad R=\log\log n.
$$

Fix $0<\epsilon<\delta$ and $1\le H\le(\log n)^{\delta-\epsilon}$. For every sufficiently large $n$, conclusion (1) of the denominator note holds with **$D_n(I)=0$**. Both signs in the [oscillation theorem](oscillation.md) also occur under this restriction, and its convex hull statement holds using only empty intervals. The intervals are in $[n^2/2,n^2]$. In each single-direction construction there are $\gg n^{29/16+o(1)}$ different starts. Intervals may overlap. The exponent $\delta$ is the multiplication-table exponent. This is a joint statement about gaps and large signed contributions. It gives no improvement to the maximum-gap lower bound by itself.

## 1. Conditional hit estimate

Use the construction there, so $A$ is a product of $2j$ primes in $[P,2P]$ with $P=(\log n)^3$, $A=n^{3/16+o(1)}$, $Y=n^2/A$ and $X=\sqrt Y=n^{29/32+o(1)}$. Choose $u,v$ independently and uniformly from primes in the two fixed disjoint intervals $X J'_1,X J'_2$. There are $\asymp Y/(\log n)^2$ possible pairs. The center $z=Auv$ has no divisor in $(n,2n)$. For each integer $1\le s<H$ put $m=Auv+s$. We claim uniformly in $s$ that

$$
\Pr(D_n(m)>0)\le (\log n)^{-\delta+o(1)}. \tag{1}
$$

The proof uses the split by number of prime factors that leads to the multiplication-table exponent. Here it must work on a thin family of shifts with two prime variables. For comparison see [Ford](https://arxiv.org/abs/math/0607473) and [Koch](https://doi.org/10.5281/zenodo.25129874) for other sampling settings. The input for long moduli is a count of points on modular hyperbolas.

Let $y=n^{1/R^2}$ and let $\mathcal P$ be the primes $\ell\le y$ not dividing $As$. Write $w(b)$ for the number of distinct primes in $\mathcal P$ dividing $b$. We use

$$
\sum_{\ell\in\mathcal P,\ \ell\nmid d}1/\ell=R+o(R)
\qquad (1\le d\le 2n).
$$

Indeed $\log\log y=R-2\log R$, and the primes of $Asd$ contribute $O(\log R)$ by splitting at $(\log n)^2$, applying Mertens' estimate below the split and counting $O(\log n)$ primes above it.

## 2. Upper tail of the prime count

Set $b=\lfloor\rho R\rfloor$. On $w(m)\ge b$ the sum of $(\rho-1)^{\omega(e)}$ over squarefree $e\mid m$ composed of at most $b$ primes in $\mathcal P$ is at least $\rho^b$ by retaining all subsets of any $b$ of the primes. Here $\omega$ counts distinct prime factors. All these moduli are $n^{o(1)}$. For fixed $u$, the condition $e\mid m$ places $v$ in one reduced residue class modulo $e$. The Brun–Titchmarsh inequality gives probability $O(1/\varphi(e))$, uniformly since $X$ is a fixed positive power of $n$ up to $n^{o(1)}$ and the intervals are fixed multiples of $X$. For $e=1$ the bound is immediate. Thus

$$
\Pr(w(m)\ge b)\ll\rho^{-b}
\prod_{\ell\in\mathcal P}\left(1+\frac{\rho-1}{\ell-1}\right)
=\exp((-\delta+o(1))R).
$$

## 3. Weighted count on a divisor

Set $t=\rho/2\in(0,1)$. Fix $n<d<2n$. If $d\mid m$ for our prime pair, then $(d,As)=1$ since $(A,s)=1$ and $u,v>s$ are primes. Assume this coprimality from now on.

We will use the even truncation of inclusion-exclusion for factors $1-b_\ell$ with $0\le b_\ell\le1$. This upper bound follows from Bonferroni applied to independent events of probabilities $b_\ell$. Set $K=2\lceil50R\rceil$. For local averages $0\le g_\ell\le1$ with $\sum g_\ell\le4R$ the absolute tail beyond degree $K$ in the product of $1-g_\ell$ is at most

$$
\sum_{i>K}(4R)^i/i!\le e^{-100R}
$$

for large $n$, by $i!\ge(i/e)^i$. The squarefree products of at most $K$ of the primes are $\le y^K=n^{o(1)}$, so both their number and any fixed power of their size are $n^{o(1)}$.

Extend the two prime variables to all integers in the same intervals and impose only $d\mid Auv+s$. For $\ell\in\mathcal P$ with $\ell\nmid d$, define

$$
b_\ell(u,v)=\mathbf1_{\ell\mid uv}+(1-t)\mathbf1_{\ell\mid Auv+s}.
$$

The indicators have disjoint support since $\ell\nmid s$. On our prime pairs the product of $1-b_\ell$ equals $t^{w(m)-w(d)}$. Thus summing the product over all integer pairs satisfying the congruence, then multiplying by $t^{w(d)}$, gives an upper bound on the weighted prime count. The mean of $b_\ell$ over residue pairs modulo $\ell$ is

$$
g_\ell=\frac{2\ell-1+(1-t)(\ell-1)}{\ell^2}.
$$

We justify averaging the even truncation. For a product $e$ of the selected primes and fixed residues $u_0,v_0$ modulo $e$, write $u=eU+u_0$, $v=eV+v_0$. The congruence becomes

$$
(U+\bar e u_0)(V+\bar e v_0)\equiv -s\overline{Ae^2}\pmod d,
$$

where bars denote inverses modulo $d$. The new intervals each have length $O(X)<d$, and the right side is a unit. By [Shparlinski, Modular hyperbolas, equation (10)](https://arxiv.org/pdf/1103.2879#page=14), applied to this rectangle after integer translations, the count is

$$
\frac{\varphi(d)}{d^2}\frac{V_0}{e^2}+O(n^{1/2+o(1)}),
$$

where $V_0=|J'_1||J'_2|X^2$ is the original area, with bars on intervals indicating lengths. The rounding error in the main term is $O((X+1)/d)$ and is absorbed. Only fixed rectangles are used.

Here is a direct check of the fixed-rectangle input. Expand each interval indicator on $\mathbb Z/d\mathbb Z$ in normalized Fourier coefficients. Its coefficient at centered frequency $h$ is $O(1/(1+|h|))$ by the geometric series. The zero pair gives the rectangle area in lattice units times $\varphi(d)/d^2$. For the other pairs $(h,k)$ the completed sum over units against the inverse map is a Kloosterman sum. The classical bound in equation (1) of the same survey gives $d^{1/2+o(1)}\gcd(h,k,d)^{1/2}$ since the target residue is a unit. Majorize the gcd factor by the sum of $\sqrt g$ over common divisors $g\mid d$ of $h,k$. For each $g$, the sum of the coefficient products in absolute value over its frequency multiples except $(0,0)$ is
$O(\log(2d)/g+\log^2(2d)/g^2)$ including the axes. Summing over $g\mid d$ gives error $d^{1/2+o(1)}$ using $\tau(d)=d^{o(1)}$.

Summing with weights $\prod_{\ell\mid e} b_\ell$ over the $e^2$ residue pairs gives main term $\varphi(d)V_0/d^2$ times $\prod_{\ell\mid e}g_\ell$ by the Chinese remainder theorem. The total error over all residues and all truncated terms stays $n^{1/2+o(1)}$.

Since $\sum g_\ell=(3-t)R+o(R)$, the even truncation of the averaged main term is bounded by the full product plus the tail above. We obtain

$$
\sum_{u,v\ \mathrm{prime},\ d\mid m}t^{w(m)}
\le t^{w(d)}\left[
O\left(\frac Yd\right)\exp((t-3+o(1))R)+n^{1/2+o(1)}
\right].
$$

For the sum over $d$ use the same even truncation on
$t^{w(d)}=\prod_{\ell\in\mathcal P}(1-(1-t)\mathbf1_{\ell\mid d})$.
Counting multiples of each $e$ costs error $O(1)$, for a total $n^{o(1)}$. The local means are $(1-t)/\ell$. This gives

$$
\sum_{n<d<2n}t^{w(d)}/d\le\exp((t-1+o(1))R),
$$

using $1/d\le1/n$.

## 4. Combining the estimates

If $w(m)<b$, then $1\le t^{-b}t^{w(m)}$. Sum over $d$ and divide by the number of prime pairs. The total rectangle error before normalization is $n^{3/2+o(1)}$, negligible compared to $Y=n^{29/16+o(1)}$ even after logarithmic losses. Thus

$$
\Pr(D_n(m)>0,\ w(m)<b)
\le\exp((2t-2-\rho\log t+o(1))R)
=\exp((-\delta+o(1))R)
$$

since $2t=\rho$ and $\rho\log 2=1$. Together with section 2 this proves (1).

A union bound over $1\le s<H$ now loses a proportion at most $(\log n)^{-\epsilon+o(1)}$ of the centers. For control of the signed parts we also need the neighbors' divisor counts. The averaging calculation in section 4 of the [denominator note](denominators.md) gives mean $O(H(\log n)^3)$ for $\sum_{1\le s<H}\tau(z+s)$. Markov's inequality at $H(\log n)^4$ loses $o(1)$ more. All remaining centers have the required empty interval and off-center error $O_f(H(\log n)^5)=o(Z)$ in that note's notation. Distinct prime pairs give different centers. Since the centers stay a fixed fraction of $n^2$ from the endpoints of the upper half, multiples of $n+1$ bracket each missed interval strictly inside that half. It lies in a genuine consecutive gap of length at least $H+1$. The finite family of boxes for the convex hull argument may be handled separately. No independence between different shifts was assumed.
