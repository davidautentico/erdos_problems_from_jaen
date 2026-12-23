# The moment threshold to second order

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

This sharpens [the cofactor moment obstruction](log-limit.md). An adversarial AI reviewer proposed using two different Hermite polynomials to control the moment upper bound and construct integer histograms attaining the exponent. The following proof gives the details. For background on the related extremal problem for identical Bernoulli biases see [Peled, Yadin and Yehudayoff](https://arxiv.org/abs/0801.0059) and [the 2026 paper on exact expressions](https://doi.org/10.1007/s10959-026-01487-4).

## 1. Parameters and result

Use $L=\log n$, $R=\log L$, $H=\lceil L^C\rceil$, $C>1$ fixed. Use the same length-$n$ block, prime set and count $Y$ as in [the prime-cofactor note](log-tilt.md), allowing the wider range
$$
2H-2\le q,\qquad \log q\le\min(L/R^3,L^{C-1}/R).
$$
Keep $d=\lfloor(1-R^{-1/2})L/(2\log q)\rfloor$. Put
$$
\mu=\mathbb E_* Y,\quad V=\operatorname{Var}_*Y,\quad
G=d\log(\mu/d),\qquad J=d\log\frac{\mu^2}{dV}+d .
$$
Here $*$ denotes the period law. Uniformly $V\asymp\mu\asymp H/\log q$, $\mu/L\to\infty$, $d\gg R^3$, $\mu/d\asymp L^{C-1}$, $G=(C-1)dR+O(d)$, $J=G+O(d)$, and $G/L\le(C-1)/(2C)+o(1)$. In particular $R=o(d)$.

Consider all nonnegative integer histograms on $0,\ldots,|\mathcal P|$ of mass $n$ matching the exact block moments through degree $2d$.

1. Their maximum fraction at zero is $\exp(-J+o(d))$.
2. Uniformly over these histograms and $0\le t\mu\le J-\epsilon d$ for any fixed $\epsilon>0$, all three estimates (1) of the prime-cofactor note hold, with errors smaller than every inverse power of $L$. This includes the actual finite sample.
3. There is a matching histogram whose tilted variance first reaches $\bar Y^2/(2L)$ at $t\mu=J+o(d)$, and another that stays below this threshold for every $0\le t\mu\le A J$ for each fixed $A>0$. Here $\bar Y$ denotes the block mean.

Thus for $\log q\sim BR$ with $B\ge C$ the leading threshold in scaled units is $(C-1)L/(2B)$, and for $\log q\sim L^\alpha$, $0<\alpha<\min(1,C-1)$, it is $(C-1)L^{1-\alpha}R/2$. This gives a continuous range of intermediate scales. For $q$ of order $n$ the degree parameter no longer grows, and the proof does not give logarithmic-scale control.

The polynomial transfer and moment bounds (4)–(6) of the prime-cofactor note use only the frequency spacing, $\mu/d\to\infty$ and $q^{2d}\le n^{1-1/\sqrt R}$. They still hold here. The ratio $\eta$ there satisfies $\eta\le\exp(-L/(2\sqrt R))=\exp(-\omega(d))$. We will avoid replacing $Y$ by its maximum $q$ in Taylor errors, since $q$ need not be polylogarithmic.

## 2. Upper bound with Hermite polynomials

Let $\operatorname{He}_j$ be the monic polynomials given by $\exp(uz-z^2/2)=\sum_j\operatorname{He}_j(u)z^j/j!$. Their recurrence is $\operatorname{He}_{j+1}=u\operatorname{He}_j-j\operatorname{He}_{j-1}$. Thus $\operatorname{He}_j$ is the characteristic polynomial of the symmetric tridiagonal matrix with zero diagonal and successive off-diagonal entries $\sqrt1,\ldots,\sqrt{j-1}$. This follows by determinant expansion. Its roots are real, simple and of modulus at most $2\sqrt j$: the first coordinate determines any eigenvector and the absolute row sums bound the norm.

Set $X=Y-\mu$ and $P_d(X)=V^{d/2}\operatorname{He}_d(X/\sqrt V)$. For small complex $s$, the centered Bernoulli product satisfies
$$
\log\mathbb E_*e^{sX}=Vs^2/2+O(\mu |s|^3)
$$
by Taylor expansion on a fixed disk around zero, with each third derivative bounded by a constant times its success probability. Hence
$$
\frac{\mathbb E_*P_d(X)^2}{(d!)^2}
=[z^dw^d]\ e^{-V(z^2+w^2)/2}\mathbb E_*e^{(z+w)X}.
$$
On $|z|=|w|=\sqrt{d/V}$ the function on the right has modulus at most $\exp(d+O(\mu(d/V)^{3/2}))=\exp(d+o(d))$ since its quadratic exponent is $Vzw$. Cauchy's coefficient estimate and Stirling's formula give
$$
\mathbb E_*P_d(X)^2\le\exp(d\log(dV)-d+o(d)).
$$
The same upper bound holds on every matching histogram by (4). For $v\in[1/R,1]$ all roots of $P_d$ have modulus $O(\sqrt{dV})=o(\mu v)$, so
$$
|P_d(-\mu v)|=(\mu v)^d\exp(o(d))
$$
uniformly. Taking $v=1$ gives the upper bound at zero.

## 3. Uniform control of the tilted moments

In this section expectations may be taken over the period or any matching histogram. Put $u=t\mu\le J-\epsilon d$ and use the even polynomial $U$ through order $2d-2$ of the exponential $e^{-tX}$. For $X\ge-\mu/R$, its error is bounded by $e^{u/R}(t|X|)^{2d-1}/(2d-1)!$. In a matching histogram $Y$ is formally allowed up to $q$. To control the error multiplied by $Y^2$, on $|X|\le2\mu$ use $Y\le3\mu$ and (6). The resulting mean error is at most
$$
(1+3\mu)^2\exp(O(d))\left(Kt\sqrt{\mu/d}\right)^{2d-1}
=O(\exp(-G+o(G))),
$$
using $u=O(dR)$. For $X>2\mu$ use the Taylor integral remainder on the negative exponential argument. For $s\ge0$, the even partial sum through order $j=2d-2$ of $e^{-s}$ exceeds the function by at most $s^j/j!$ since the partial sum through $j-1$ is a lower bound. Now $(1+Y)^2\ll X^2$, so (6) bounds this part by
$$
O\left(\frac{t^{2d-2}}{(2d-2)!}(K_1\mu d)^d\right)
\le\exp(-G+o(G)).
$$
These bounds apply also to weights $1$ and $Y$.

For $X< -\mu/R$ put $v=-X/\mu$. The error is at most $e^{uv}$ by positivity of the omitted terms. Use the lower estimate on $|P_d(-\mu v)|$ and the mean-square bound of §2. The mean error with any of the three weights is bounded by
$$
(1+\mu)^2\exp(-J+o(d))\max_{1/R\le v\le1} e^{uv}v^{-2d}.
$$
Log-convexity puts the maximum at an endpoint. At $1/R$ its logarithm is $O(d\log R)=o(J)$. At 1 it is $u\le J-\epsilon d$. As $d\gg R^3$, the errors are smaller than every inverse power of $L$. Finally apply (5) to $U,Y^2U,(1+Y)^2U$. The period expectations are bounded by $O((1+\mu)^2\mathbb E_*e^{-tX})$ plus the errors just established, by the explicit tilted Bernoulli moments. The centered normalizing expectation is at least one by Jensen. Thus the Laplace, mean and variance estimates follow as in the prime-cofactor note.

## 4. A matching lower construction with integer multiplicities

Use the construction in §§2–4 of [the cofactor moment obstruction](log-limit.md), now taking $D=2d$, $S=\sqrt{\mu d}$ and interpolation sites obtained by rounding
$$
\mu+\sqrt{V/2}\,x_i,\qquad \operatorname{He}_{2d+1}(x_i)=0 .
$$
We record the details needed at the finer scale. Put $m=2d+1$, $f(x)=e^{-x^2/4}\operatorname{He}_m(x)$ and $a(x)=m+1/2-x^2/4$. The generating function gives $\operatorname{He}_m''-x\operatorname{He}_m'+m\operatorname{He}_m=0$, so $f''+af=0$. On the interval between outer roots, $1/2\le a\le m+1/2$. Successive zeros have spacing at least $1/\sqrt{m+1/2}$: between them, on an interval of length $l$, integration by parts gives $\int f'^2=\int af^2$, while $\int f^2\le l^2\int f'^2$ by Cauchy–Schwarz. Thus the unrounded sites are separated by $\gg\sqrt{V/d}\to\infty$.

For $x\ge0$ up to the largest root,
$$
(f'^2/a+f^2)'=-a'f'^2/a^2\ge0.
$$
Since $f(0)=0$ and $|f'(0)|=m!/(2^d d!)$, this and symmetry give
$$
|\operatorname{He}_m'(x_i)|\ge e^{x_i^2/4}\frac{m!}{2^d d!\sqrt{2m+1}}.
$$
The absolute interpolation denominator before rounding is $(V/2)^d|\operatorname{He}_m'(x_i)|$. Rounding changes it by a factor $\exp(o(d))$ because each of $2d$ distances changes by relative error $o(1)$ uniformly. Thus the rounded denominator is at least
$$
\exp\left(d\log(dV)-d+x_i^2/4-o(d)\right).
$$
The numerator at zero is $\mu^{2d}\exp(o(d))$ by $S=o(\mu)$. Consequently each cardinal polynomial satisfies $|l_i(0)|\le\exp(J-x_i^2/4+o(d))$.

At the rounded node $b_i$ the period mass has logarithm $-x_i^2/4+o(d)$ uniformly. Indeed the centering tilt from §2 of the companion calculation is
$$
s=(b_i-\mu)/V+O(d/\mu)
$$
by expansion of the tilted mean with second derivative $O(\mu)$ for small real $s$. Reversing the tilt gives log cost $(b_i-\mu)^2/(2V)+O(\mu|s|^3+d^2/\mu)=x_i^2/4+o(d)$ by the centered expansion. The local central probability in that argument costs $O(\log\mu)=o(d)$ in the logarithm.

Choose $p=\lfloor n\exp(-J-\xi_n d)\rfloor/n$ where $\xi_n\to0$ slowly enough to absorb these two uniform $o(d)$ terms and give a factor at most $1/4$ of the period mass at each node in the correction $p|l_i(0)|$. This is possible, for example by taking $\xi_n d$ larger than the combined absolute errors plus $\sqrt d$. Use (1) there with $K_0=3$ to cover the rounded sites. The spacing and size of the new sites still give the coarse denominator bound $(c S)^{2d}$ needed in the companion calculation. The transfer error for each cardinal polynomial is still $\eta e^{O(d)}$, and the discarded period tail has cardinal expectation at most $e^{-A_0 d}$ for arbitrarily large fixed $A_0$ by choosing the central interval sufficiently wide. Thus the real corrections and subsequent integer rounding go through. The final rounding grid near $\lfloor\mu\rfloor$ absorbs at most $\exp(G+O(d)+O(\log\mu))=o(n e^{-O(d)})$ per site. This constructs both histograms as before, one with $p=0$, the other with $p=\exp(-J+o(d))$.

## 5. First variance crossing

For the two constructed histograms the nonzero part is supported in $|Y-\mu|\le KS$ for a fixed $K$. For every fixed $A$, $t\mu\le AJ$ gives $tKS=O_A(d R\sqrt{d/\mu})=o(d)$. Taylor approximation on the central part therefore works with error $\exp(-G+o(G))$ by the same moment bound as in §3. For the period law one obtains that error throughout this larger range too: use the Lagrange remainder, Cauchy–Schwarz with $\mathbb E_*e^{2t|X|}\le 2\exp(O(\mu t^2))=\exp(o(d))$, and the period moment bound through order $4d+2$ on the unweighted factors. This higher moment bound follows by the same exponential inequality as (6), without transfer. The factors $1,Y,Y^2$ cost at most polynomial factors in $\mu,d$ by $Y\le\mu+|X|$.

Removing the atom at zero from the histogram alters the unnormalized polynomial mean by at most
$$
p U(-\mu)\le p\sum_{j=0}^{2d-2}\frac{(AJ)^j}{j!}=\exp(-J+o(J))
$$
for the positive-$p$ construction, since the partial sum is at most $\exp(O_A(d\log R))$ by Stirling. The means weighted by $Y$ and $Y^2$ do not change. By transfer the central component thus has tilted variance $v_t+o(1)=O(\mu)$ and tilted mean $m_t+o(1)$, conditional on being nonzero. This proves the claimed all-central estimate. In the other histogram the log ratio of tilted zero mass to central mass is $-J+t\mu+o(d)$. At $t\mu=J+\epsilon d$ it is positive for large $n$. At zero tilt it is negative. At some intermediate point half the tilted mass is at zero, making the variance at least $(\mu-KS)^2/4$. By §3 it is below $\bar Y^2/(2L)$ through $J-\epsilon d$. Letting $\epsilon$ tend to zero locates the first crossing at $J+o(d)$.

## 6. Extra arithmetic information beyond the histogram

We can improve the range for the **actual** tilted $Y$ by using one more statistic. Keep the notation of §1, but now take any integer $r$ with
$$
d\le r\le\left\lfloor\frac{L-R^2}{2\log q}\right\rfloor.
$$
Write $I_p$ for the individual indicators, $u_p=H/p$, and put
$$
Z=\sum_p\frac{I_p}{1-u_p},\qquad
W=\sum_p\frac{u_p}{1-u_p}=\mathbb E_*Z=\operatorname{Var}_*Z,
\qquad J_W=r\log(W/r)+r.
$$
For each fixed $\epsilon>0$, all the estimates (1) of [the prime-cofactor note](log-tilt.md) for the actual block with weights $e^{-tY}$ hold for $0\le t\mu\le J_W-\epsilon r$, to the same precision. Also $\Pr(Y=0)\le\exp(-J_W+o(r))$. This does not claim optimality for the arithmetic sample.

Indeed $Y\le Z\le4Y$, $\mu\le W\le4\mu$, and (4) in that note applies to either statistic at degree $r$ with $\eta\le\exp(-R^2+O(R))$. This beats every inverse power of $L$, sufficient for upper estimates. We do not use the histogram construction at the enlarged degree. The proof in §2 works for $Z-W$ with variance $W$ since the summand weights are bounded by four, so the log expansion still has remainder $O(\mu |s|^3)$ on a fixed disk. The resulting bound at zero proves the probability assertion, since $Y=0$ exactly when $Z=0$.

For the tilted claim rerun §3 with $r$ in place of $d$. For $v\le1/R$ its Taylor bounds still apply since $u=t\mu=O(rR)$. For $1/R\le v\le7/8$ use the same polynomial in $Y$ as before. At the endpoint $7/8$ the exponent $7u/8$ still leaves a saving of order $rR$ since $J_W=r\log(\mu^2/(rV))+r+O(r)$. At the other endpoint the cost is $O(r\log R)$.

For the remaining range put $s=Y/\mu\in[0,1/8]$. Then $1-Z/W\ge1-4s\ge1/2$. Apply the lower bound on the magnitude of the Hermite polynomial from §2 to $Z-W$ at that deviation. The mean Taylor error, including any of the three weights from §3, is at most
$$
(1+\mu)^2\exp(-J_W+o(r))\max_{0\le s\le1/8}
e^{u(1-s)}(1-4s)^{-2r}.
$$
Log-convexity again gives the endpoints. Their logarithms are $u$ and $7u/8+2r\log2$, each at most $J_W-\epsilon r$ for large $n$. This proves the claimed extension after normalizing as in §3.

At the original degree $r=d$ the gain in the endpoint is $d\log(WV/\mu^2)\ge0$ by Cauchy–Schwarz. If $q/H$ tends to a finite constant $\rho\ge2$, the gain is a strictly positive constant times $d$ up to $o(d)$. Indeed $V/\mu$ and $W/\mu$ converge to the averages of $1-1/(\rho z)$ and its reciprocal with probability density $1/(z\log(4/3))$ on $[3/4,1]$ by the prime number theorem. The limiting function is nonconstant. Thus the additional statistic can overcome the second-order obstruction for histograms of $Y$ alone. The leading constant remains unchanged.
