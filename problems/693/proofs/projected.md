# What part of the logarithmic tilt can be controlled near the square?

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

## 1. Statement

Use $L=\log n$, $R=\log L$, $H=\lceil L^C\rceil$, $C>1+\delta$, $\delta=0.086071\ldots$ as in [the binary certificate](overlap.md). Sample uniformly on an interval $I$ of at least $n^{2-1/1000}$ starts inside $[n^2/2,n^2-H]$. Let $B$ be the binary certificate there with $Q=1$, and put
$$
Y=\sum_{i=1}^H B(x+i),\qquad \lambda=\mathbb E Y=H L^{-\delta+o(1)}.
$$
Write $N$ for the original distinct hit count and $m=\mathbb E N$. Thus $Y\le N$. Put $z_0=\exp(\exp(\sqrt R))$, $y=n^{1/R^4}$. Let $\mathcal V$ be the complex span on $I$ of
$$
e(ax/q),\quad e(u)=\exp(2\pi i u),\quad
0\le a<q\le n^{1/1500},\quad (a,q)=1,\quad
p\mid q\implies p\notin(z_0,y]\ \text{for every prime }p.
$$
This includes constants and fractions with prime denominators near $n^{1/1500}$ for sufficiently large $n$. An alternate version uses **all** denominators up to this cutoff when $C>2$, with $B$ replaced by the indicator of a prime divisor in $(n,2n)$. Then $\lambda\sim H\log 2/L$. In either case $\lambda/L$ grows by a fixed power of $L$.

Use the norm $\|f\|_2^2=\mathbb E|f|^2$ and let $\Pi$ denote orthogonal projection onto $\mathcal V$. Put $G_t(Z)=e^{-tZ/2}/\sqrt{\mathbb E e^{-tZ}}$. The square of this function is the density of the **actual** tilted law of $Z$.

**Theorem.** Uniformly for every $t\ge0$, including the entire interval $0\le t\lambda\le2\log|I|$ and beyond,
$$
\left\|\Pi\left[\psi (Y-\lambda)G_t(Y)\right]\right\|_2^2\le(1+o(1))\lambda \tag{1}
$$
for every $|\psi|\le1$. For the original distinct count, every fixed $0<c<1$ and the sparse event $S=\{N\le c\lambda\}$,
$$
\left\|\Pi\left[\psi\mathbf1_S (N-m)G_t(N)\right]\right\|_2^2
\le\frac{(1+o(1))m^2}{(1-c)^2\lambda}
=o(m^2/L). \tag{2}
$$
In particular the bounds allow modulation by an arbitrary real frequency. They apply to one projected component at a time. Summing many copies without a new estimate would lose the saving.

A second form concerns changes of measure. For any nonnegative $W\in\mathcal V$ with $\mathbb E W=1$, and also for $W=|f|^2$ with $f\in\mathcal V$, $\|f\|_2=1$, one has for every fixed $A>0$
$$
\mathbb E WY=\lambda+O_A(L^{-A}),\qquad
\mathbb E W(Y-\lambda)^2=\operatorname{Var}Y+O_A(L^{-A})\sim\lambda. \tag{3}
$$
No coefficient bound on $W$ is assumed. The proof needs a power saving **before** removing a truncation. An error smaller than every inverse power of $L$ on each progression, summed over polynomially many frequencies, would be insufficient.

## 2. Transfer of the truncated moments

Take $q_*=n^{1/1500}$. The allowed weights in (3) have a Fourier expansion with reduced denominators at most $q_*^2$ and the same prime exclusion. Write $D_*$ for the number of such fractions, bounded by $O(q_*^4)$. If $W=\sum c_\theta e(\theta x)$, then
$$
\sum |c_\theta|\ll q_*^2.
$$
Indeed distinct frequencies have circular separation at least $q_*^{-4}$. The normalized finite Gram matrix has diagonal one and off-diagonal entries $O(q_*^4/|I|)$ by geometric summation. Its maximum absolute off-diagonal row sum is $o(1)$. Since $|\mathbb E W e(-\theta x)|\le1$ by positivity, the equation for the coefficient of largest modulus gives $\max |c_\theta|\le2$. For $W\in\mathcal V$ there are only $O(q_*^2)$ terms. For $W=|f|^2$ expand $f=\sum a_\theta e(\theta x)$. The same Gram bound gives $\sum|a_\theta|^2\le1+o(1)$, whence $\sum |c_\theta|\le(\sum|a_\theta|)^2\le (1+o(1))\dim\mathcal V\ll q_*^2$ by Cauchy–Schwarz.

Use [the truncation in §3 of the fixed-moment proof](tilts.md), with an even cutoff $K\asymp R$ and the restriction $d<\sqrt D$ on eligible divisors from [the binary certificate](overlap.md). Write $U_i$ for the upper truncation at $K$ on $x+i$, and $D_i$ for the lower truncation at $K-1$. The alternating binomial identities give $D_i\le B(x+i)\le U_i$ and $U_i\ge0$. If $w$ counts small primes dividing a position and $V$ counts the candidate large primes dividing it, then $U_i-D_i\le V 4^w\mathbf1_{w\ge K}$. On a common period the $L^2$ norm of the difference is smaller than any **prescribed** inverse power of $L$ by taking the implicit constant in $K$ sufficiently large. This follows from the fixed exponential moments of $w$ bounded by powers of $L$ and the bounded moments of $V$ independent of $w$, as in that proof. All three period counts have bounded second moments for this choice. On a period $B$ here means the unrestricted **count** defined by the same pattern rule, which may exceed one. For the prime-only version take $U_i=D_i$ equal to the sum of prime divisibility indicators, which equals the binary indicator on this interval.

For $i\ne j$ put
$$
P^+_{ij}=U_iU_j,\qquad
P^-_{ij}=U_iU_j-(U_i-D_i)U_j-U_i(U_j-D_j).
$$
The true product lies between these polynomials, by nonnegativity and telescoping. The period means of the two bounds differ by at most the prescribed error by Cauchy–Schwarz. This avoids multiplying two possibly negative lower bounds.

Let $P$ denote any of $U_i,D_i,P^+_{ij},P^-_{ij}$. For every allowed reduced denominator $b\le q_*^2$ and residue modulo $b$, its mean on that progression inside $I$ satisfies
$$
\mathbb E_{x\bmod b}P=\mathbb E_* P+O(n^{-7/5000}), \tag{4}
$$
where $*$ denotes its full period. The left side denotes averaging **in the chosen class**. Here are the uniformity details. All moduli in a single factor lie in $n^{1+o(1)}$, with coefficients $n^{o(1)}$, since $s+K=O(R)$ and $y^{s+K}=n^{o(1)}$. They are coprime to $b$ by the prime exclusion and the size of the large prime. For the prime-only version coprimality is automatic. Each class contains at least $n^{2-1/400}$ starts. The one-factor transfer costs $n^{1+o(1)}$ divided by this length. For distinct shifts, [the progression proof, §3](progressions.md) gives, **for the truncated expressions**, the two errors
$$
n^{1/400-1/250+o(1)},\qquad
n^{-1/48+2/250+(2+29/48)/400+2/1000+o(1)}.
$$
Both are $o(n^{-7/5000})$. The proof uses [Duke, Friedlander and Iwaniec, Theorem 2](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2) only for distinct shifts. Products using different truncation cutoffs have the same size, support and coefficient bounds. The period main term is unchanged by conditioning because $b$ is coprime to all moduli. This proves (4).

Multiplying by the class phases, averaging with actual class sizes and summing the coefficients now gives
$$
\mathbb E WP=(\mathbb E W)\mathbb E_*P+O(q_*^2 n^{-7/5000})
=\mathbb E_*P+O(n^{-1/15000}).
$$
Use $W\ge0$ to sandwich the single and pair averages and **only now** remove the truncations. The same argument applies to $W=1$. Thus every one-site and distinct-pair mean changes by less than any prescribed inverse power of $L$. For the diagonal use binarity on the finite interval. Since $H$ is polylogarithmic, summing proves (3). The unweighted variance asymptotic follows from [§2 of the overlap proof](overlap.md), or for primes directly from the independent period selections at distinct primes and the $O(\sum_{n<p<2n}p^{-2})$ error from a shared prime.

## 3. What remains after projection

For any unit $f\in\mathcal V$, Cauchy–Schwarz gives
$$
|\mathbb E\overline f\psi (Y-\lambda) G_t(Y)|^2
\le \mathbb E|f|^2(Y-\lambda)^2
$$
because $\|G_t(Y)\|_2=1$. Taking a supremum and applying (3) proves (1). On $S$ we have $|N-m|\le m$ and $|Y-\lambda|\ge(1-c)\lambda$ since $m\ge\lambda$. This proves (2) in the same way. In fact the two projected estimates hold with any unit vector in place of the square root density.

There is an exact remaining test for the certificate. Put
$$
A_t=(\lambda-Y)_+ G_t(Y).
$$
For $Y\ge\lambda$, Jensen gives $G_t(Y)^2\le1$, so the positive side of the tilted second moment about $\lambda$ is at most $\operatorname{Var}Y$. By (1) with a suitable mask, $\|\Pi A_t\|_2^2\le(1+o(1))\lambda$. Hence
$$
\operatorname{Var}_{t,Y}Y
\le (2+o(1))\lambda+\|(1-\Pi) A_t\|_2^2. \tag{5}
$$
In particular a uniform $o(\lambda^2/L)$ bound for the last term up to $t\lambda=2\log|I|$ would certify a hit at every start by the [integrated variance test](orders.md). The last term has not been bounded on this scale. This reduction is sufficient, with no assertion of necessity.

A useful check on the strategy is that the complementary space can contain almost all of the energy even at a single site. For a unit point mass $g=\sqrt{|I|}\mathbf1_{x=x_0}$ the same Gram matrix argument gives
$$
\|\Pi g\|_2^2\le (1+o(1))\dim(\mathcal V)/|I|.
$$
Indeed a unit vector in the span has Euclidean coefficient norm at most $1+o(1)$ and pointwise modulus at most $(1+o(1))\sqrt{\dim\mathcal V}$. The bound tends to zero. A localized contribution due to a single possible empty start cannot be dismissed by the projection estimate. The [exact overlap construction](overlap.md) independently shows the limitation of trying to deduce a whole variance estimate from unweighted pair data alone.

In fact sparsity itself explains the loss. For $0<v\le1$ and $D_v=\{Y\le(1-v)\lambda\}$, (3) implies
$$
\sup_{\|f\|_2=1,\ f\in\mathcal V}\mathbb E |f|^2\mathbf1_{D_v}\le\frac{1+o(1)}{v^2\lambda}.
$$
By duality, **every** $g$ supported on $D_v$ satisfies $\|\Pi g\|_2^2\le(1+o(1))\|g\|_2^2/(v^2\lambda)$. Take $v=(L\lambda)^{-1/4}$. Outside $D_v$ the squared norm of $A_t$ costs at most $v^2\lambda^2=o(\lambda^2/L)$, while on $D_v$ the proportion of energy captured by the projection is $O(\sqrt{L/\lambda})=o(1)$. This is a quantitative obstruction even for sets containing many starts.

## 4. A logarithmic change of measure that does transfer in full

Here is a concrete family of weights for (3). Let
$$
T(x)=\sum_{2H<p\le3H}\mathbf1_{p\mid x+i\ \text{for some }1\le i\le H},\qquad
\nu=\sum_{2H<p\le3H}H/p\sim \log(3/2)H/\log H,
$$
where $p$ ranges over primes. Write $\gamma=(1-1/2000)(C-1)/C$. For every fixed $0<\epsilon<\gamma$, (3) holds for
$$
W=e^{-tT}/\mathbb E e^{-tT},\qquad 0\le t\nu\le(\gamma-\epsilon)L .
$$
Thus the **full variance of the actual certificate** remains asymptotic to $\lambda$ at logarithmic tilts by this auxiliary small-prime count. This count cannot by itself certify a divisor near $n$. The distinction between laws is essential.

Two different degrees are useful. Take
$$
d=\left\lfloor\frac{L}{10000\log(3H)}\right\rfloor,\qquad
D=\left\lfloor\frac{(2-1/1000)L-R^2}{2\log(3H)}\right\rfloor .
$$
The even Taylor polynomial $U$ through degree $2d-2$ of $e^{-t(T-\nu)}$ is positive on the real axis. Its Fourier expansion belongs to $\mathcal V$ since each monomial uses at most $2d$ primes, with product at most $(3H)^{2d}\le n^{1/5000}$ and $3H<z_0$ eventually. On the period $T$ has independent Bernoulli summands. By [the elementary Gram and moment estimates, §§2–3](log-tilt.md), now with maximum prime $3H$ and interval length $|I|$,
$$
\mathbb E|T-\nu|^{2j}\le (K_0\nu j)^j\qquad(j=d,D)
$$
for an absolute $K_0$. The off-diagonal row sum in that transfer is $O((3H)^{2D}\log(2(3H)^D)/|I|)=o(1)$. Here $D\log(\nu/D)=(\gamma+o(1))L$, while $d\log(\nu/d)=((C-1)/(10000C)+o(1))L$.

Put $u=t\nu$. On $T\ge\nu-\nu/R$, the Taylor remainder and the smaller moment bound give
$$
\mathbb E[|U-e^{-t(T-\nu)}|\mathbf1_{T\ge\nu-\nu/R}]
\le e^{u/R}(K_1t\sqrt{\nu/d})^{2d-1}
\le\exp(-d\log(\nu/d)+o(L)),
$$
since $u=O(L)$, $L/d=O(R)$ and $d\log R=o(L)$. On the complementary set the remainder costs at most $e^u$ by positivity of the omitted terms. The **larger** moment gives probability at most $(K_0 D R^2/\nu)^D=\exp(-\gamma L+o(L))$ by Markov's inequality. We need no Fourier expansion of degree $2D$ in $\mathcal V$ here.

Also $\mathbb ET=\nu+O(H^2/|I|)$ by counting congruences, so the centered normalizing expectation is at least $1-o(1)$ by Jensen. The two remainder bounds give a power saving, even after multiplication by $H^2$. Apply (3) to $U/\mathbb E U$ and normalize to obtain the claim.

The same high moment and Markov's inequality give $\Pr(T\le c\nu)\le n^{-\gamma+o(1)}$ for fixed $0<c<1$. Under the **original** weights $e^{-tN}$ this part has mass at most $n^{-\epsilon+o(1)}$ through $tm\le(\gamma-\epsilon)L$ by Jensen. Its pairs contribute $o(m^2/L)$ to the true variance since the squared difference is at most $H^2$. What remains includes starts with a typical number of small-prime witnesses and abnormally few divisors in $(n,2n)$. Projecting their contribution by (2) leaves the complementary component unresolved.
