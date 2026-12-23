# A choice of tangent slopes for Erdős #693

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

Write $G_k(n)$ for the largest consecutive gap in the [set in the question](../README.md). For $n\ge256$,

$$
G_2(n)\le 3\sqrt n.
$$

This bound is elementary. For every fixed integer $k\ge3$ and every $\epsilon>0$ we also obtain

$$
G_k(n)\ll_{k,\epsilon}n^{1-1/(k(k-1)+1)+\epsilon}.
$$

For $k=3$ we can omit $\epsilon$. The polylogarithmic question remains open.

We approximate every real $x\in[n,n^k]$ by $bd$ with positive integers $b,d$ and $n<d<2n$. At the midpoint of any internal gap, **every** such product is at least half the gap away, including products outside the truncated interval. Thus symmetric errors suffice.

## 1. Rounding a tangent

For $n\le x\le n^2$ put $Q=n^2/x$. Choose any integer $q\in[3Q/2,3Q]$, and put

$$
s=\lceil 2\sqrt{qx}\rceil,\quad \delta=s-2\sqrt{qx},\quad D=s^2-4qx.
$$

On the integer line $d+qb=s$ the real upper root of $b(s-qb)=x$ is $u=(s+\sqrt D)/(2q)$. Round $u$ to the nearest integer $b$ and set $d=s-qb$. Since $D\ll n\delta$,

$$
|bd-x|\le \sqrt D/2+q/4\ll\sqrt{n\delta}+Q,
\qquad d=\sqrt{qx}+O(1+\sqrt n+Q).
$$

Suppose $Q\le\sqrt n/2$. Choose $q=\lceil 3Q/2\rceil$, so $3Q/2\le q\le5Q/2$ and $q\le 3\sqrt n/4+1$. Then $u\ge\sqrt{qx}/q>1$, and

$$
D\le4\sqrt{5/2}\,n+1< (2.52)^2 n,
\qquad |bd-x|\le 1.26\sqrt n+q/4<1.5\sqrt n.
$$

Indeed $d=(s-\sqrt D)/2+q(u-b)$ is between
$\sqrt{3/2}\,n-1.26\sqrt n-q/2$ and
$\sqrt{5/2}\,n+1/2+q/2$.
These are strictly inside $(n,2n)$ for $n\ge256$.

For $Q>\sqrt n/2$ write $y=x/n<2\sqrt n$, and take $b=\lceil y/2\rceil$. Then $y/2\le b\le y$ (check $1\le y\le2$ separately), so $x/b\in[n,2n]$. Some integer strictly inside the interval is at distance at most one. Taking this integer for $d$ gives error at most $b\le\sqrt n+1$. This completes the proof for $k=2$.

## 2. Higher ranges

Let $j\ge3$ be an integer and $n^{j-1}\le x\le n^j$. Put $B=j(j-1)$ and $J=\lfloor n^{1/(B+1)}\rfloor$. For $1\le h\le J$ let $S_h$ sum $e^{2\pi i hx/d}$ over integers $n<d<2n$. On translating $d=n+t$, the absolute $j$th derivative of $hx/(n+t)$ on $[0,n-1]$ is comparable, with constants depending only on $j$, to

$$
\lambda=hx/n^{j+1},\qquad n^{-2}\le\lambda\le J/n.
$$

Negate the phase if necessary to make the derivative positive. For $j\ge4$, [Heath-Brown, Theorem 1](https://arxiv.org/pdf/1601.04493v3#page=3), with length $n-1$, gives

$$
|S_h|/n\ll_{j,\epsilon} n^\epsilon
(\lambda^{1/B}+n^{-1/B}+n^{-2/B}\lambda^{-2/(jB)})
\ll_{j,\epsilon} n^{-1/(B+1)+\epsilon}.
$$

Indeed $2-4/j\ge1$. For $j=3$, use the classical estimate (1) on page 1 of the same paper,

$$
|S_h|/n\ll\lambda^{1/6}+n^{-1/2}\lambda^{-1/6}\ll n^{-1/7}.
$$

By the Erdős–Turán discrepancy inequality the discrepancy (normalized maximum absolute counting error over intervals in $[0,1)$) of the fractional parts $\{x/d\}$ is

$$
\ll J^{-1}+\sum_{h\le J}\frac{|S_h|}{(n-1)h}
\ll_{j,\epsilon} n^{-1/(B+1)+\epsilon},
$$

absorbing the logarithm by starting with a smaller $\epsilon$. For $j=3$ retain $h$ in the first term, bounding the sum by $O((J/n)^{1/6}+n^{-1/6}\log(2J))=O(n^{-1/7})$.

An interval starting at zero of length twice the discrepancy must contain a fractional part for large $n$ (take $\epsilon<1/(B+1)$). Using $b=\lfloor x/d\rfloor$ yields the asserted product error since $d<2n$. Taking the weakest exponent over the finitely many ranges up to $j=k$ proves the claim.

## 3. The last gap and forward waiting times

The same estimates cover the [original question, p. 78](https://www.renyi.hu/~p_erdos/1979-21.pdf#page=6) with only the left endpoint required to be below $n^k$. In the untruncated sequence, multiples of $n+1$ put the next hit at distance at most $n+1$. Thus the midpoint is at most $n^k+(n+1)/2$. For $k=2$ and $n^2<x\le5n^2/4$, we have $4/5\le Q<1$, and $q=2$ still satisfies both bounds used in section 1, including $q\le5Q/2$. For $k\ge3$ extend the last range to $2n^k$, replacing $J/n$ by $2J/n$ in the derivative bound, which only changes implicit constants. Each integer $n<m<n^k$ lies on or after some hit (the first is $n+1$). The wait to a strictly later hit is at most the length of the gap starting at the last hit at or before $m$.

## 4. A limitation of this algorithm

For an integer $r\ge3$ put $n=6r^2$, $s=16r^2+2$ and

$$
x=(s^2-16r^2)/8=32r^4+6r^2+1/2.
$$

Then $3n^2/4<x<n^2$, so $1<Q<4/3\le\sqrt n/2$, and the prescribed slope is 2. Since $16r^2<2s-1$, the prescribed intercept is exactly $s$. Both roots of $b(s-2b)=x$ are half-integers $s/4\pm r$. For any integer $b$, the distance $|b-s/4|$ is a half-integer, so

$$
|b(s-2b)-x|=2\big|r^2-(b-s/4)^2\big|\ge 2r-1/2.
$$

Thus even optimizing over this entire line can cost order $\sqrt n$. This is an obstruction only for the chosen line. A different product could be much closer. No lower bound on $G_2(n)$ follows.
