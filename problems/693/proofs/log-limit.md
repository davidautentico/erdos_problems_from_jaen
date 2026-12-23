# How far do the growing moments of the cofactor count reach?

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

Use the notation of the [prime-cofactor note](log-tilt.md). In particular $C>1$, $2H-2\le q\le2L^B$, $d=\lfloor(1-R^{-1/2})L/(2\log q)\rfloor$, $Y$ counts prime witnesses, and $\mu=\mathbb E_*Y$. Set
$$
G=d\log(\mu/d),\qquad
g_q=\frac{(C-1)R}{2\log q}.
$$
Then $G=(g_q+o(1))L$, with $g_q$ bounded away from zero and $1/2$ for fixed $B,C$. All assertions below are uniform in these blocks. The proof of (1) in that note works unchanged up to $t\mu\le G-\epsilon L$ for any fixed $\epsilon>0$.

## 1. Result and scope

Take the actual $n$ values $Y(x)$ in the block. Among **nonnegative integer histograms** of mass $n$ on $0,\ldots,|\mathcal P|$ sharing their exact moments through degree $2d$,

* the largest possible fraction at zero is $\exp(-G+o(L))$,
* one compatible histogram has all its mass in $|Y-\mu|\le K\sqrt{\mu d}$ for a fixed constant $K$, and
* one has the same support restriction except for a fraction $\exp(-G+o(L))$ at zero.

Under exponential weighting the first of these two constructed histograms has variance $O(\mu)$ throughout $0\le t\mu\le A L$ for any fixed $A>0$. The second reaches the [variance threshold](orders.md) $\bar Y^2/(2\log n)$ for the first time at $t\mu=G+o(L)$, where $\bar Y$ is the common finite-sample mean.

These are histograms consistent with the arithmetic moments. They need not arise from overlapping windows or have any prime representation. A zero of the count $Y$ need not be an empty divisor window. This theorem concerns information lost in the statistic and does not give a lower bound for gaps. Related moment problems for identical Bernoulli marginals are studied by [Peled, Yadin and Yehudayoff](https://arxiv.org/abs/0801.0059). Here we have nonidentical period parameters, the prescribed moments of the finite arithmetic sample and integer multiplicities with a fixed total.

## 2. Central sites with adequate probability

Write $P_*$ for the period probability mass function. For each fixed $K_0>0$ there is $K_1$ such that
$$
P_*(j)\ge e^{-K_1 d}\quad\text{for all integers }|j-\mu|\le K_0\sqrt{\mu d}. \tag{1}
$$
To justify this, tilt the independent Bernoulli variables by $e^{sY}$. For $|s|\le1$ their parameters are $u_p e^s/(1-u_p+u_pe^s)$. Since $u_p\le 3/4$ eventually, the variance is comparable to $\mu$ throughout that range. The derivative of the tilted mean is this variance. Thus there is $s=O_{K_0}(\sqrt{d/\mu})$ making the mean exactly $j$. Reversing the tilt at that site costs at most $\exp(O_{K_0}(d))$ since $|s(j-\mu)|=O_{K_0}(d)$ and $\mathbb E_*e^{s(Y-\mu)}\ge1$.

For clarity, the mass at the integral mean of the tilted sum is asymptotic to $1/\sqrt{2\pi V}$, with $V\asymp\mu$ its variance. Fourier inversion of its centered characteristic function proves this directly. For a Bernoulli parameter $v$, the squared modulus is $1-4v(1-v)\sin^2(\theta/2)$. The product modulus is at most $e^{-c V\theta^2}$ for $|\theta|\le\pi$. Near zero the centered log characteristic function is $-V\theta^2/2+O(\mu|\theta|^3)$ by Taylor expansion of $\log(1+v(e^{i\theta}-1))$ with third derivative $O(v)$ on a fixed neighborhood. Rescale $\theta$ by $1/\sqrt V$ and use dominated convergence. This proves (1) since $\log\mu=o(d)$.

## 3. Interpolation and arithmetic errors

Put $D=2d$, $S=\sqrt{\mu d}$ and $b=\lfloor\mu\rfloor$. Use the $D+1$ integer nodes
$$
b_i=b+(i-d)h,\qquad h=\lfloor\sqrt{\mu/d}\rfloor,\qquad 0\le i\le D.
$$
They lie within $2S$ of $\mu$. All central intervals $|j-\mu|\le KS$ for fixed $K$ lie in $[1,|\mathcal P|]$ eventually since $S=o(\mu)$ and $\mu\le(3/4)|\mathcal P|$. Let $l_i$ be the cardinal polynomials on these nodes. The absolute denominator in their product formula is
$$
h^{2d}i!(2d-i)!\ge h^{2d}(d!)^2\ge (c S)^{2d}
$$
for an absolute $c>0$. Consequently
$$
|l_i(0)|\le e^{G+O(d)},\qquad
|l_i(j)|\le (K_2(1+|j-\mu|/S))^{2d}.
\tag{2}
$$

There are two error estimates, both simultaneous for every node.

1. The block and period means of $l_i$ differ by at most $\eta e^{O(d)}$, with $\eta$ as in (4) of the cofactor note. Split its numerator into two products of degree $d$. Each has period $L^2$ norm at most $(K_3 S)^d$, by bounding its magnitude by $(|Y-\mu|+2S)^d$ and using (6) of that note. Apply the bilinear estimate (4) and divide by the denominator.
2. Given any fixed $A_0$, take $K$ sufficiently large. Then $\mathbb E_*[|l_i(Y)|\mathbf1_{|Y-\mu|>KS}]\le e^{-A_0 d}$. Indeed (6) on a period with $2d$ in place of $d$ gives $\mathbb E_*|Y-\mu|^{4d}\le(K_4S)^{4d}$. Combine (2) with the extra $2d$ powers on the tail.

These estimates require no local limit theorem on the actual block. In particular $\eta e^{O(d)}$ is smaller than $e^{-A_0d}$ for every fixed $A_0$, because $L/\sqrt R\gg d\sqrt R$ up to constants.

## 4. Two measures and exact integer rounding

For the first construction put $p=0$. For the second set $p=\lfloor n e^{-G-K_5d}\rfloor/n$ with $K_5$ a large fixed constant. The rounding is negligible since $G/L$ stays below $1/2$. Start from the period probabilities restricted to $|j-\mu|\le KS$, keeping their original masses. Add probability $p$ at zero. At each $b_i$ make the signed correction
$$
\mathbb E l_i(Y)-\mathbb E_*[l_i(Y)\mathbf1_{|Y-\mu|\le KS}]-p l_i(0).
$$
By interpolation the corrected measure has the actual moments through $D$, including mass one. By (1) with $K_0=2$, choose $A_0$ and $K_5$ large enough in terms of that fixed central lower bound and (2), and then choose $K$. Each correction is smaller than half the original node probability. Thus the measure is nonnegative.

Multiply by $n$ and round the central multiplicities down. The missing moments in the coordinates $\binom Yj$, $0\le j\le D$, are integers because the target histogram and the chosen mass at zero are integral. Restore them by adjusting counts at the consecutive integers $b,b+1,\ldots,b+D$, which lie within $2S$ of $\mu$ for large $n$. The corresponding binomial matrix has determinant one by the Vandermonde formula. This proves integrality, but for growing degree we also need the size of the correction.

For each of those sites the adjustment is the sum, over rounded central sites, of the discarded fractions times its cardinal polynomial for the **consecutive** grid. On $|j-\mu|\le KS$ the latter is bounded by
$$
\frac{(K_6S)^{2d}}{(d!)^2}\le e^{G+O_K(d)}.
$$
There are only $L^{O(1)}$ sites. Each adjusted site originally has at least $n e^{-O(d)}$ copies, up to rounding, by (1) and the preceding positivity margin. This absorbs the entire correction, which is at most $e^{G+o(L)}$. This proves both integer constructions.

For every compatible histogram, (6) of the cofactor note holds by moment equality. Applying that bound at zero gives probability at most $e^{-G+O(d)}$. The second construction attains the claimed exponent. This proves the extremal assertion in §1.

## 5. Behavior under tilt

For either histogram, all polynomial transfers up to order $2d$ used in the cofactor note are identical to the ones for the actual sample. In particular the common mean is $\bar Y=\mu+o(1)$ and the variance approximation holds through $t\mu\le G-\epsilon L$.

For the histogram without a zero, its support gives a stronger Taylor remainder bound. On $|Y-\mu|\le KS$ and $t\mu\le AL$, the exponential factor in that remainder is at most $\exp(O_A(L\sqrt{d/\mu}))=\exp(o(L))$ in place of $e^{t\mu}$. The factorial and moment bounds then give error $\exp(-G+o(L))$. For the reference law on the whole period use $\mathbb E_*e^{2t|Y-\mu|}\le2\exp(O(\mu t^2))=\exp(o(L))$ and Cauchy–Schwarz with the $4d$ moment in §3. The same remainder bound follows. Thus the normalized second moment calculation in §3 of the cofactor note yields variance $v_t+o(1)=O(\mu)$ on the longer interval.

For the histogram with mass $p$ at zero, the ratio of zero to nonzero weight has logarithm
$$
\log(p/(1-p))+t\mu+O(tKS)=-G+t\mu+o(L)
$$
uniformly when $t\mu=O(L)$. At $t\mu=G+\epsilon L$ the zero mass therefore dominates, whereas at zero tilt it is negligible. At some intermediate point the tilted mass at zero equals $1/2$. There the variance is at least $(\mu-KS)^2/4$ by conditioning. The [real variance threshold](orders.md) is $\bar Y^2/(2\log n)$, much smaller than this and much larger than $O(\mu)$ since $\mu/L\to\infty$. Continuity, and the variance estimate through $G-\epsilon L$ for every fixed sufficiently small $\epsilon>0$, locate the first crossing at $G+o(L)$ in scaled units.
