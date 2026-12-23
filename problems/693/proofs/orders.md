# What exact consecutive orders can detect in Erdős #693

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

A hit is a positive integer with a divisor strictly between $n$ and $2n$. Let $N(x)$ count **distinct** hits in $x+1,\ldots,x+H$. Write

$$
h_r=\#\{n\le x\le n^k:N(x)=r\},\qquad
M_j=\sum_x\binom{N(x)}j=\sum_{r=0}^H h_r\binom rj .
$$

Here $M_j$ counts all choices of a start and $j$ distinct hit positions, without ordering the positions. In particular $M_0$ counts starts. For $p=1-e^{-1}$ the [one-sided test](variance.md) is $\sum_{j=0}^H(-p)^j M_j=\sum_r h_r e^{-r}$. At $p=1$ the same expansion equals $h_0$. The question here is how much information survives if consecutive orders are combined **before** any estimates are made.

## Result

Let $L=\log n$, $R=\log L$ and $\delta=1-(1+\log\log 2)/\log 2=0.08607\ldots$. Fix $k\ge2$ an integer and $C>1$, and take $H=\lceil L^C\rceil$. Put

$$
a=\left\lceil\frac{H}{L^\delta R}\right\rceil,\qquad
b=\left\lfloor\frac{H}{\sqrt R}\right\rfloor,\qquad
J=\left\lfloor\min\left(\frac{\sqrt{bL}}R,\ L^{1+\delta/2}\right)\right\rfloor.
$$

For every sufficiently large $n$ the **actual** histogram satisfies $h_r\ge n^{1-o(1)}$ for every integer $a\le r\le b$. There is another nonnegative integer histogram $h'$ of the same size, supported in $0,\ldots,H$, with

$$
h'_0=h_0+1,\quad h'_r=h_r\quad(r\notin\{0\}\cup[a,b]),\qquad
\sum_r h'_r\binom rj=M_j\quad(0\le j\le J).
$$

In fact one can add any integer number of empty windows up to $n^{1-o(1)}$ by scaling the same perturbation. Consequently no upper bound valid for **all nonnegative integer histograms** with these exact moments can certify $h_0=0$. This covers arbitrary combinations of the consecutive moments, including nonlinear processing. Here $J/\log n\to\infty$. The data used in this obstruction already occur at starts between $n\lceil L^{C+2}\rceil$ and $n^{1+o(1)}$. They do not prove a similar obstruction for the upper half of the quadratic range.

The second histogram is a witness for a moment problem. We do not claim that it arises from sliding a window on a binary sequence or from a divisor set. This distinction matters. The result is a limitation on how the arithmetic information is compressed, and does not settle the maximum gap.

## 1. Local means on cofactor ranges

For an integer $q$ from $q_0=\lceil L^{C+2}\rceil$ to $q_1=\lfloor\exp(L/R^3)\rfloor$, restrict $x$ to $qn+n/4\le x\le qn+n/2$. For every $m=x+h$ with $1\le h\le H$ a hit is equivalent to having some cofactor $d\mid m$ with

$$
q/2<d\le q.
$$

Indeed $qn<m<(q+1)n$ and the strict inequalities on $m/d$ give this exact integer range, for either parity of $q$. Write $f_q(m)$ for its indicator and $D(q)$ for the density over a common period. By [Ford, equation (1.1)](https://www.ford126.web.illinois.edu/wwwpapers/hxy2y_2012.pdf#page=1) applied with $y=q/2$ and the upper counting limit tending to infinity,

$$
D(q)\asymp(\log q)^{-\delta}(\log\log q)^{-3/2}.
$$

Also $|D(q+1)-D(q)|\le 4/q$, since at most an entering and a leaving divisor change. In particular $H D(q_0)>2b$ and $H D(q_1)<a/2$ eventually. At the latter endpoint the ratio of $D(q_1)$ to $1/(L^\delta R)$ is $O(R^{3\delta-1/2})=o(1)$.

We need the period mean to high precision on much shorter blocks. Set $B=\lceil n^{1/\sqrt R}\rceil$, $T=B^{1/10}$. Uniformly for **every** block of $B$ consecutive positive integers and for all the indicated $q$, the mean of $f_q$ differs from $D(q)$ by $O_A(L^{-A})$ for each fixed $A>0$.

To prove this, let $s_q(m)$ be the largest divisor of $m$ with all prime factors at most $q$. If $s_q(m)>T$ it has a divisor $u$ with $T<u\le Tq$ of the same type, by multiplying prime factors until crossing $T$. In the block or in natural density, the exceptional fraction is at most

$$
Tq/B+T^{-1/\log q}\prod_{\ell\le q,\ \ell\ {\rm prime}}
(1-\ell^{-1+1/\log q})^{-1}\le \exp(-cR^{5/2})
$$

for some $c>0$. Indeed each modulus costs at most $1/u+1/B$, and the product has log $O(\log\log q)$ by $\ell^{1/\log q}\le e$, Mertens' estimate and the bounded contribution of higher powers for large $q$. Also $\log T/\log q\ge R^{5/2}/10$.

By Möbius inversion write $c_q(d)=\sum_{v\mid d}\mu(d/v) f_q(v)$. The coefficients vanish when $d$ has a prime factor exceeding $q$, since removing such a prime from the argument of $f_q$ does not change it. Thus $U(m)=\sum_{d\mid m,\ d\le T}c_q(d)$ agrees with $f_q(m)$ off the exceptional set. As $|c_q(d)|\le\tau(d)$, its mean square in either averaging scheme is bounded by

$$
\sum_{d,e\le T}\tau(d)\tau(e)\left(\frac{1}{[d,e]}+\frac1B\right)
\ll (1+\log T)^{O(1)}.
$$

Here $[d,e]$ denotes the lcm. For the first term use the Euler product over primes $\ell\le T$ with local sum $\sum_{i,j\ge0}(i+1)(j+1)\ell^{-\max(i,j)}=1+O(1/\ell)$. For the second use $\sum_{d\le T}\tau(d)\ll T(1+\log T)$. Cauchy–Schwarz now makes the replacement error smaller than any fixed negative power of $L$. The two means of $U$ differ by $O(T(1+\log T)/B)$ by counting multiples. This proves the asserted local estimate.

For each $r\in[a,b]$ take a $q$ with $|HD(q)-r|<1/4$ by the endpoint bounds and $4H/q_0=o(1)$. Partition its start range into disjoint blocks of length $B$, discarding the remainder. By averaging the $H$ shifts separately, each block has mean $N(x)$ within $1/2$ of $r$ for large $n$. An integer sequence with steps at most one in absolute value and this mean must attain $r$. There are $\gg n/B=n^{1-o(1)}$ blocks. This proves the multiplicity claim uniformly.

## 2. A small integer perturbation with a prescribed initial gap

We construct an integer polynomial
$$
Q(z)=1+\sum_{r=a}^b u_r z^r,\qquad (1-z)^{J+1}\mid Q(z),\qquad
\|Q\|_1=\sum_r |[z^r]Q|=n^{o(1)}.
$$

The construction uses small products of factors $1-z^i$, a classical problem of Erdős and Szekeres. See [Borwein, Dobrowolski and Mossinghoff, §4.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p02.pdf#page=10) for background. What we also need is an initial gap of length $a-1$ with constant coefficient exactly one. We give all bounds directly.

Put $m=J+1$, $t=\lfloor\min(\sqrt m,b/(16m))\rfloor$, $s=\lfloor b/(8mt)\rfloor$. Here $t\to\infty$ and $s\ge2$. For $1\le i\le t$ set

$$
w_i=\left\lceil\frac{2m}{t}\left(1-\frac{i}{t+1}\right)\right\rceil,
\qquad P(z)=\prod_{i=1}^t(1-z^i)^{w_i}.
$$

The unrounded exponents sum to $m$, so $P$ has order at least $m$ at 1 and degree at most $(m+t)t$. We claim

$$
\log\|P\|_1\ll (m/t+t)\log(2m).
$$

For $|z|=1$ and $v=1-1/m$, use $|1-z^i|\le v^{-1/2}|1-vz^i|$ by squaring. For every integer $j\ge1$ we have

$$
\sum_{i=1}^t w_i\Re(z^{ij})\ge -m/t-t,
$$

since $1+2\sum_{i=1}^t(1-i/(t+1))\Re(z^{ij})=|\sum_{h=0}^t z^{hj}|^2/(t+1)\ge0$ and the rounding costs at most $t$. Expanding $\log|1-vz^i|$ gives the desired bound on $\log|P(z)|$ using $\sum_{j\ge1} v^j/j=\log m$. Each coefficient is bounded by the maximum modulus on the circle, and the degree costs only $O(\log m)$ more in the logarithm.

Let $u=\lfloor(a-1)/s\rfloor$ and let $V$ be the polynomial through degree $u$ of the formal reciprocal $1/P$. It has nonnegative integer coefficients. Then $Q(z)=P(z^s)V(z^s)$ has the claimed constant, initial gap and vanishing order. Its degree is at most $s(m+t)t+su\le b/4+a\le b$ eventually.

For $u>0$ and any $\lambda>0$, summing the reciprocal series at $e^{-\lambda}$ gives
$$
\log\|V\|_1\le \lambda u + \frac{3m}{t}\sum_{j\ge1}\frac{1}{j(e^{\lambda j}-1)}
\le \lambda u+\frac{\pi^2m}{2t\lambda}.
$$
Here $w_i\le3m/t$. Taking $\lambda=\sqrt{m/(tu)}$ gives $\log\|V\|_1\ll\sqrt{mu/t}\ll m\sqrt{a/b}$ since $s\ge b/(16mt)$. For $u=0$ the log is zero. In total

$$
\log\|Q\|_1\ll (\sqrt m + m^2/b)\log(2m)+m\sqrt{a/b}=o(L).
$$

Indeed $m^2/b\ll L/R^2$, $m\ll L^{1+\delta/2}$ and $m\sqrt{a/b}\ll L/R^{1/4}$. This proves the polynomial claim.

## 3. Exact agreement and what is missing

The generating polynomial $G(z)=\sum h_r z^r$ has $[w^j]G(1+w)=M_j$. Replace it by $G+Q$. The abundance in §1 absorbs all negative coefficients of $Q$, with room for any integer multiplier up to $\lfloor c n/(B\|Q\|_1)\rfloor$ for sufficiently small absolute $c>0$. At zero the polynomial increases by that multiplier, whereas the first $J+1$ Taylor coefficients at one are unchanged. This proves the theorem.

In particular, for any signed polynomial $W(r)$ of degree at most $J$ with $W(0)\ge1$ and $W(r)\ge0$ on $1,\ldots,H$, the sum $\sum_x W(N(x))$ is at least $n^{1-o(1)}$. This applies even to a polynomial adapted to the exact moment data. For $p=1$ the tail after order $J$ changes by the full multiplier. For $p=1-e^{-1}$ it changes by the multiplier times $Q(e^{-1})$. This is still $n^{1-o(1)}$ for the largest multiplier because $V(e^{-s})\ge1$ and
$$
\log P(e^{-s})\ge (3m/t)\sum_{i\ge1}\log(1-e^{-i})=-O(m/t)=-o(L).
$$
Thus the signed tail for either test cannot be determined to within one from these orders and histogram constraints alone.

## 4. Direct cancellation and a different expansion

Consider any nonempty finite set of starts $S$. Use $G,M_j$ with the sums restricted to $S$, write $M=|S|$, and put $\mu=M_1/M$. For $M_j>0$ the exact adjacent ratio satisfies
$$
\frac{p M_{j+1}}{M_j}
=\frac p{j+1}\left(\frac{\sum_{x\in S}N(x)\binom{N(x)}j}{M_j}-j\right)
\ge\frac{p(\mu-j)}{j+1}.
$$
The inequality follows by nonnegative covariance of two increasing functions of the count, or by pairing two independent starts and multiplying their differences. In particular with fixed $0<p\le1$, up to order $d=o(\mu)$ for $\mu\to\infty$, every contiguous signed block ending at $d$ equals its last term times $1+O_p(d/\mu)$ for $d\ge1$. Sum the geometric bound on preceding terms by using the inverse ratio. It says nothing about cancellation after subtracting an accurate model at every order.

For example, restrict to $S$ of starts whose windows are in $[n^2/2,n^2]$. Here $\mu\asymp H L^{-\delta}R^{-3/2}$. For the upper bound apply Ford (1.1) with counting limit $n^2$ and $y=n$. For the lower bound apply [Ford, Theorem 2](https://arxiv.org/pdf/math/0401223#page=6) and (1.1) with $y=n/2$ and upper divisor endpoint $n$ to integers in $(0.3n^2,0.45n^2]$. Discard the $O(n)$ multiples of $n$ and double each remaining qualifying integer. This gives $\gg n^2 L^{-\delta}R^{-3/2}$ distinct hits in $(0.6n^2,0.9n^2]$, each counted in $H$ windows. Thus for $C>1+\delta$ cancellation of unmodified consecutive terms up to any fixed multiple of $L$ is negligible even in this restricted range.

### Subtracting a model

On the full set of starts subtract the independent Bernoulli model with the **observed** mean rate $\rho=\mu/H$. Its moments are $B_j=M\binom Hj\rho^j$. We claim that for any fixed $c>0$, uniformly for $cL\le j\le H$,
$$
0\le B_j/M_j\le n^{-\omega(1)}
$$
where this notation denotes decay faster than every fixed negative power of $n$. Indeed $\rho=o(1)$ by Ford (1.1) with upper limit $n^k+H$ and $y=n$. At least $n-H$ starts have all $H$ hits, so $B_j/M_j\le M\rho^j/(n-H)$. These dense windows dominate the model prediction at high orders. In fact the errors $E_j=M_j-B_j$ also grow too fast for local cancellation throughout $cL\le j\le d=o(H)$. For any fixed $0<\theta<1$, the fraction of $M_j$ from $N(x)\le\theta H$ is at most $M\theta^j/(n-H)$. Choose $\theta$ with $c\log(1/\theta)>k+1$. The adjacent ratio then gives $pE_{j+1}/E_j\gg_{p,c,k} H/(j+1)$ there. Thus every contiguous block of signed errors in this range equals its last term times $1+O_{p,c,k}(d/H)$.

This comparison is for one global model. For the upper half alone we have proved the ratio bound for the raw moments. The global Bernoulli comparison need not hold there.

## 5. Summing through the logarithm

A nonlinear way to combine consecutive orders is to expand
$$
f(u)=\log\big(G(e^u)/M\big),\qquad f(0)=0.
$$
The coefficient through order $j$ uses only $M_0,\ldots,M_j$ by formal substitution and taking a logarithm. The distance to the nearest complex zero of $G(e^u)$ determines the Taylor radius, with infinite radius if there are no zeros.

For $M>1$, $\mu>0$, if $G(e^u)$ has no zero for
$$
|u|<T=32H\log M/\mu^2,
$$
then **every start in $S$ has a hit**. Indeed inside any such zero-free disk the analytic logarithm has real part at most $HT$ because $0\le N\le H$. Its Taylor coefficients of positive degree $j$ have absolute value at most $2HT/T^j$. To verify this on radius $v<T$, take the $j$th Fourier coefficient of the nonnegative function $HT-\Re f(ve^{it})$. Its modulus is bounded by the mean $HT$, and equals $v^j|[u^j]f|/2$. Let $v$ increase to $T$. Since $f'(0)=\mu$, for real $|u|<T$ we get
$$
|f(u)-\mu u|\le 2H|u|^2/(T-|u|).
$$
At $u=-2\log M/\mu$ the error is at most $8\log M/30$. Hence $G(e^u)<1$, which excludes a zero count.

There is an unconditional obstruction to using this disk **globally**. On the full set of starts, $\mu=o(H)$ and at least one start has $N=H$. Take $v=2\log M/H$. Then $f(v)\ge Hv-\log M=\log M$. If the disk of radius $32\log M/H$ were zero-free, the preceding coefficient argument on that disk would give $f(v)\le o(\log M)+8\log M/30$, a contradiction. Thus the global logarithm has a singularity at distance $O_k(L/H)=o(1)$ from zero. This does not preclude analytic continuation around the zeros or a proof using a one-sided domain.

For the upper half the sufficient zero-free radius is instead $O(L^{1+2\delta}R^3/H)$ by §4. When $C>1+2\delta$ this tends to zero. We have no zero-free estimate at that radius. In particular the elementary argument that all phases lie in a semicircle for $|\Im u|<\pi/H$ falls short. The global histogram perturbation and global zero argument both use starts outside this upper half.

## 6. Reducing the required radius

Assume $M>1$ and $\mu>0$. The preceding coefficient argument charges $H$ even on the negative real axis. There is a smaller sufficient disk for sparse hit sets. Let $D\ge1$ be the least integer with $2^D\ge128(H/\mu)D^2$, so $D=O(1+\log(H/\mu))$. If there is even **one** empty start in $S$, then $G(e^u)$ has a complex zero with
$$
|u|<T_* = 16D^2\log M/\mu.
$$

Suppose otherwise. Let $P_D$ be the Taylor polynomial of $f$ through degree $D$. By the coefficient estimate on radius $T_*$, the uniform error on $[-T_*/2,0]$ is at most $2HT_*2^{-D}$. An empty start gives $1\le G(e^u)\le M$ all along this segment. The real branch of the logarithm therefore satisfies $|f(u)|\le\log M$. Applying the endpoint derivative inequality for polynomials on that segment gives
$$
\mu=|P_D'(0)|\le\frac{4D^2}{T_*}\left(\log M+2HT_*2^{-D}\right)
\le \mu/4+\mu/16,
$$
a contradiction. For completeness, on $[-1,1]$ interpolate at the nodes $x_i=\cos(\pi i/D)$ for $0\le i\le D$. The Lagrange basis polynomial for $i>0$ has derivative of sign $(-1)^i$ at 1 by the product formula, and the derivative for $i=0$ is positive. Thus the sum of absolute derivatives equals the derivative of the interpolant with values $(-1)^i$, namely the Chebyshev polynomial $T_D$ with $T_D'(1)=D^2$. Scaling proves the stated inequality.

In the upper half this reduces the sufficient radius to $O(L^{1+\delta}R^{7/2}/H)$, tending to zero already for $C>1+\delta$. For arbitrary histograms the scale $\log M/\mu$ cannot be reduced by a factor tending to zero uniformly. For $G(z)=(1+z^b)^m$ with positive integers $b,m$, $H=bm$, $M=2^m$, $\mu=bm/2$ and $h_0=1$, the closest zero of $G(e^u)$ has modulus $\pi/b$. This example has $H/\mu=2$ and does not address the extra logarithmic factor in the sparse case.

The smaller disk still demands a new estimate on complex zeros. There is a test directly in terms of consecutive orders. At a proposed zero $u=-t+iv$, the distribution on starts with weights proportional to $e^{-tN(x)}$ must have variance at least $2/v^2$. Indeed its characteristic function vanishes at $v$. Center the count and use $\cos y\ge1-y^2/2$.

There is a less demanding target if we bypass complex zeros. For real tilt $-t$ denote this variance by $V(t)$. It is the exact combination of three consecutive tilted sums
$$
V(t)=\frac{S_2(t)}{S_0(t)}-\left(\frac{S_1(t)}{S_0(t)}\right)^2,\qquad
S_j(t)=\sum_{x\in S}N(x)^j e^{-tN(x)}.
$$
Since $f''(-t)=V(t)$, integrate twice on the real axis. At $U=2\log M/\mu$ we obtain
$$
\log G(e^{-U})=-\log M+\int_0^U (U-t)V(t)\,dt .
$$
Thus any empty start forces $V(t)\ge\mu^2/(2\log M)$ somewhere on $[0,U]$. A strict uniform upper bound below this threshold suffices. It uses only nonpositive tilts of the count and does not require the stronger variance estimate for excluding every complex zero. The integral identity alone supplies no such upper estimate. Near the end of the interval the factor $e^{-tN(x)}$ can give a single exceptional start substantial mass compared with all typical starts combined.

## 7. Why changing the center still needs new data

In the full range $\mu\ll H L^{-\delta}R^{-3/2}$ by Ford (1.1). Consequently the tilt $U=2\log M/\mu$ in §6 satisfies $Ua\gg L\sqrt R$. For the perturbation from §2,
$$
|Q(e^{-U})-1|\le \|Q\|_1e^{-Ua}=o(1).
$$
Thus the first $J+1$ exact moments, even with nonnegative integral frequencies, permit changes of size $n^{1-o(1)}$ in the sum at the new center. The real variance test is sensitive to precisely this precision loss.

Here is an explicit separation for that test itself. Choose a subset of actual starts by taking $\lfloor n^{3/4}\rfloor$ with count $a$ and $\lfloor n^{1/3}\rfloor$ with each count $a<r\le b$, possible by §1. For all $t\ge0$ the mass outside $a$ under tilt $-t$ is $O(bn^{-5/12})$. Thus $V(t)\ll H^2 b n^{-5/12}=o(1)$ by taking the mean square about $a$. It lies strictly below the threshold $\mu^2/(2\log M)$ since $\mu\ge a$ and $M\le n$ eventually. Add $Q$ to this histogram. The new nonnegative integer histogram has the same moments through $J$ and the same threshold, but it has an empty start. By §6 it must reach or exceed the threshold somewhere on the test interval. The second histogram need not occur arithmetically. The first uses deliberate selection by count, so this is not an estimate for a consecutive block.

### A converse with the other counts known

Suppose two nonnegative integer histograms of mass $M\le n^k$ already agree outside $\{0\}\cup[a,b]$. Exact equality of moments through degree
$$
d=\left\lceil(k+2)L\sqrt{b/a}\right\rceil
$$
forces their empty counts to agree. Indeed take
$$
W(r)=\frac{T_d((a+b-2r)/(b-a))}{T_d((a+b)/(b-a))}
$$
with $T_d$ the Chebyshev polynomial. It equals 1 at zero and is at most $2\exp(-2d\sqrt{a/b})$ in absolute value on $[a,b]$, since $\operatorname{arcosh}((a+b)/(b-a))=2\operatorname{artanh}\sqrt{a/b}\ge2\sqrt{a/b}$. Its weighted sums agree by the moments. Thus the integer difference at zero has magnitude at most $4M\exp(-2d\sqrt{a/b})<1$. This recovers only the empty count. For $C>1+\delta$, the lower order $J$ and this upper order have the same exponent $1+\delta/2$ of $\log n$, up to factors $(\log n)^{o(1)}$. Without the extra agreement assumption the converse does not apply.

### The shorter-window regime

For completeness one can also recover the empty count if the histograms agree above $b$ and match moments through degree $d=\lceil 4\sqrt{(k+1)bL}\rceil$. This second bound needs no prior agreement on $1,\ldots,a-1$. We give the discrete orthogonal polynomial calculation. Eventually $d<b$ because $b/L\to\infty$. Use polynomial binomial coefficients and the forward difference $\Delta$. Set
$$
F(r)=\binom{r-1}d\binom{r-1-b}d,\qquad P(r)=\Delta^d F(r).
$$
Then $F$ vanishes at $1,\ldots,d$ and $b+1,\ldots,b+d$. So $|P(0)|=\binom{b+d}d$. Shifting each term of the difference from $F$ onto $P$ in the sum of squares costs no boundary terms by these zeros. With $\nabla$ denoting the backward difference, this gives
$$
\sum_{r=1}^b P(r)^2
=(-1)^d\sum_{r=1}^b F(r)\nabla^dP(r)
=\binom{2d}d\binom{b+d}{2d+1}.
$$
Indeed $F$ has leading coefficient $1/(d!)^2$, so $\nabla^dP=\binom{2d}d$. The remaining sum uses $(-1)^dF(r)=\binom{r-1}d\binom{b+d-r}d$ on the range and Vandermonde's identity. Hence
$$
\sum_{r=1}^b\left(\frac{P(r)}{P(0)}\right)^2
=\frac{b-d}{2d+1}\prod_{i=1}^d\frac{b-i+1}{b+i}
\le b\exp(-d^2/(2b)).
$$
The inequality follows by summing $(2i-1)/(b+i)$. The square root bounds the maximum absolute value. Multiplying it by $2M$ gives $o(1)$, proving recovery by the same integrality argument.

Thus under agreement outside $\{0\}\cup[a,b]$, the least order sufficient to force equality at zero for the actual full-range histogram is
$$
(\log n)^{\min((C+1)/2,1+\delta/2)+o(1)}.
$$
Here the upper bounds use the better of the two polynomial tests. The lower bound is the integer perturbation of §§1–3. With no side information the same exponent follows for $1<C\le1+\delta$ by applying the discrete test with $H$ in place of $b$. For larger $C$ we have no matching unrestricted upper bound. These recovery statements assume exact access to the aggregate moments. They do not evaluate them arithmetically.

## 8. Testing the variance by pairs of windows

Write $N_i=A_i+B_i$ for the hit counts in two halves of window $i$. For real $z=e^{-t}>0$ weight starts proportionally to $z^{N_i}$. Group ordered pairs of starts by $r=N_i+N_j$, writing
$$
D_r=2\sum_{N_i+N_j=r}1,\quad
V_r=\sum_{N_i+N_j=r}(N_i-N_j)^2,\quad
C_r=\sum_{N_i+N_j=r}(A_i-A_j)(B_i-B_j).
$$
The weighted variance of $N$ and the weighted covariance of $A,B$ are respectively
$$
\frac{\sum_r V_r z^r}{\sum_r D_r z^r},\qquad
\frac{\sum_r C_r z^r}{\sum_r D_r z^r}.
$$
Indeed the denominator is $2G(z)^2$, and the identities follow by expanding the products for two independent draws. Thus $\max_{D_r>0} V_r/D_r$ bounds the entire variance curve, including unsampled values of $t$.

[The exact checker](../code/orders.py) loops over pairs of count types using their observed multiplicities. At $n=811$, $H=64$, restricting to windows in $[n^2/2,n^2]$, all $C_r\le0$ with at least one strict inequality. The maximum variance ratio is $222591935/18793326<12$. Since $M<2^{19}$ and $\mu>22$, the threshold $\mu^2/(2\log M)$ exceeds $22^2/38>12$. Hence §6 also certifies no empty windows in this finite sample. Direct enumeration independently checks the conclusion.

At the same $n$ and $H=32$ the covariance is negative at base 1 and positive at base $1/4$. Thus even its sign at zero tilt need not persist under reweighting. These computations give no uniform bound on $V_r/D_r$. The maximum over all coefficients is only sufficient, and can be costly because it gives rare pair totals the same status as typical ones.
