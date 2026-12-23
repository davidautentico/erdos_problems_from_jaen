# A limitation of absolute Fourier estimates at the gap scale

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

A way to look for an integer with a divisor in $(n,2n)$ near $x$ is to seek $d$ in this range with $\|x/d\|\le H/n$, where the norm denotes distance to the nearest integer. This would give a product within $2H$ of $x$. We show why even localizing the Fourier test to a short arc leaves a difficulty if all frequencies are estimated separately in absolute value.

## Statement

Let $n$ be an integer and $H\ge1$ a real number. Fix $0<\eta<1$. In **every** interval of $M$ consecutive integers in $[n^2/2,n^2]$ with

$$
M\ge n^{1+\eta}H^3
$$

there is, for sufficiently large $n$ depending only on $\eta$, an integer $x$ with the following property. For every smooth nonnegative periodic function $f$ of period one, supported on an arc of radius $H/n$ with arbitrary center and normalized to have integral one, we have

$$
\sum_{h\ge1}|\widehat f(h)|\left|\sum_{n<d<2n}e(hx/d)\right|
\ge n^{1+\eta/4},\qquad e(t)=\exp(2\pi i t).
$$

Thus bounding all nonconstant terms by absolute values cannot prove positivity of $\sum_d f(x/d)$ uniformly. Its constant term is $n-1$. There is no assertion that the sum itself vanishes. The statement includes any fixed polylogarithmic $H$ and does not address estimates that retain cancellation across frequencies.

## Proof

Write $S_h(x)=\sum_{n<d<2n}e(hx/d)$, and average over the given interval, writing $\mathbb E$ for this average. Restrict to integers $n/(32H)\le h\le n/(16H)$. There are $\gg n/H$ of them since $M\le n^2$ implies $H\le n^{(1-\eta)/3}$. Rotating by the phase at the center of the arc gives $|\widehat f(h)|\ge\cos(\pi/8)$ by positivity.

The average of $e(ux)$ is bounded in absolute value by $\min(1,1/(2M\|u\|))$, interpreted as one at integers. Distinct divisors $d,d'$ give
$h|1/d-1/d'|\ge h|d-d'|/(4n^2)$ and this frequency is less than $1/2$. Consequently

$$
\mathbb E|S_h|^2=n-1+O\left(\frac{n^3\log n}{Mh}\right)\gg n,
$$

since the error is $O(n^2H\log n/M)=o(n)$.

For the fourth moment write $v=1/d_1+1/d_2-1/d_3-1/d_4$. We have $|hv|<1/2$. By [Robert and Sargos, Theorem 2, equations (1.4)–(1.5)](https://perso.univ-st-etienne.fr/rool6510/robert-2006-crelle.pdf), for every $\epsilon>0$ the number of such quadruples with $|v|\le u$ is

$$
\ll_\epsilon n^\epsilon(n^2+n^5u).
$$

Here the monomial exponent is $-1$, the length parameter is $n$ and the paper's $X$ is $1/(nu)$. For $u\ge 1/n$ use the trivial bound instead. Including $2n$ in the external count only enlarges it. Apply this estimate first to $|hv|\le1/M$, and then to $2^{j-1}/M<|hv|\le2^j/M$ with average weight $O(2^{-j})$ for $1\le j\le\lceil\log_2 M\rceil$, where the logarithm here is base two. Thus, absorbing a logarithm into $n^\epsilon$,

$$
\mathbb E|S_h|^4\ll_\epsilon n^\epsilon\left(n^2+\frac{n^5}{Mh}\right)
\ll_\epsilon n^\epsilon\frac{n^4H}{M}.
$$

Hölder's inequality now yields

$$
\mathbb E|S_h|\ge
\frac{(\mathbb E|S_h|^2)^{3/2}}{(\mathbb E|S_h|^4)^{1/2}}
\gg_\epsilon n^{-\epsilon}\sqrt{\frac M{nH}}.
$$

Summing over the indicated block gives an average at least a constant times $n^{-\epsilon}\sqrt{nM/H^3}$. Choose $\epsilon=\eta/8$. The average is then $\gg_\eta n^{1+3\eta/8}$. Take an $x$ attaining at least this average for the unweighted block. The uniform coefficient lower bound proves the assertion simultaneously for all the stated $f$.

## The signed threshold

Here is a precise remaining test using a continuous tent (its Fourier series is absolutely convergent). Take $H=(\log n)^C$, $C>0$, $r=H/n$, and $f(t)=\max(0,1-\|t\|/r)/r$ for $r<1/2$. This is the periodic convolution of the normalized indicator of $[-r/2,r/2]$ with itself, so $\widehat f(h)=(\sin(\pi rh)/(\pi rh))^2$ for nonzero $h$. Define

$$
T_B(x)=1+\frac{2}{n-1}\Re\sum_{h=1}^B\widehat f(h)S_h(x).
$$

Then the normalized sum of tent values differs from $T_B(x)$ by at most $2/(\pi^2 r^2 B)$, by summing $1/h^2$ over $h>B$ and using $|S_h|\le n-1$.

The original polylogarithmic assertion is equivalent to the existence of an absolute $C>0$ such that for every fixed integer $k\ge2$ and all sufficiently large $n$ depending on $k$,

$$
T_{\lceil 4n^2/H\rceil}(x)>1/(4H)\quad\text{for all integers }n\le x\le n^k.
$$

Indeed the tail is at most $1/(2\pi^2 H)$, so the normalized sum is positive. Hence some product is within $2H$ of each $x$. Applying this at the nearest integer to an internal gap midpoint gives gap length at most $4H+1$, which can be absorbed by raising the exponent. Conversely suppose the asserted gap bound holds with exponent $A$. Use it with $k+1$ to bracket every $x$ after the first hit and up to $n^k$, since a multiple of $n+1$ occurs above $n^k$ but below $n^{k+1}$ for large $n$. The integer $n$ itself is one unit from the first hit. Taking $C=A+1$ gives a product within $H/2$ of each target. Its divisor contributes at least $1/(2r)$ to the unnormalized tent sum. Subtracting the tail bound still leaves more than $1/(4H)$ after normalization. This is a reformulation, not an estimate of the signed sum.

The [finite diagnostic](../code/blocks.py) uses the same tent with $H$ one quarter of an observed gap and a separate truncation chosen for visualization of the signed blocks. It uses floating-point arithmetic and is independent of the proofs.

### A shorter equivalent test

The same equivalence holds with only $B=\lceil 2m/r\rceil$ frequencies if we change the kernel. Put $m=\lceil 2\log n\rceil$, convolve one centered normalized box of width $r$ with $m$ centered normalized boxes of width $r/m$, and use the Fourier coefficients of this convolution in $T_B$. The kernel has integral one and support in $[-r,r]$ modulo one. Its value for $|t|\le r/2$ is at least $1/(2r)$, because the small boxes together have symmetric convolution supported in $[-r/2,r/2]$. At least one half of that mass lies in $[t-r/2,t+r/2]$.

The small boxes give the coefficient bound $(m/(\pi r h))^m$ for $h>0$. The normalized tail is at most

$$
\frac{2B}{m-1}\left(\frac{m}{\pi r B}\right)^m
\ll \frac nH (2\pi)^{-m}=o(1/H).
$$

Thus the preceding two implications apply with the same threshold $1/(4H)$. Only the signed contribution up to order $n\log n/H$ remains. The lower bound on the absolute frequency block also applies to this kernel since its proof uses only positivity, support and normalization of the test there.
