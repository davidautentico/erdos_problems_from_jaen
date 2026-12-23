# How many tangent lines could cover the quadratic range?

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

This note extends the single-line obstruction in [section 4](gaps.md). The obstruction concerns a class of algorithms only. The actual gaps in Erdős #693 may be much smaller.

## A finite bound

Let $n\ge 2$ be an integer, let $R,L$ be positive integers, and let $E\ge0$ be real. Call an integer $x\in[n^2/2,n^2]$ covered if there are positive integers $b,d,p,q$ such that

$$
n<d<2n,\qquad p,q\le R,\qquad |bd-x|\le E,\qquad
|pd+qb-2\sqrt{pqx}|\le L.
$$

The last condition permits every line with integer intercept within $L$ of the tangent intercept. The algorithm may choose all four integers after seeing $x$. Assume $1\le L\le n$, $R\le n$ and $RE\le nL$. Even allowing non-coprime slopes, the number of covered targets is at most

$$
25(2E+1)n^{3/2}\sqrt L\,R^{3/2}. \tag{1}
$$

To prove this, use the identity

$$
(pd-qb)^2=(pd+qb)^2-4pqbd
\le4nL\sqrt{pq}+L^2+4pqE\le9nL\sqrt{pq}.
$$

The last step uses $L\le n$ and $\sqrt{pq}E\le nL$. For fixed $p,q,d$ all admissible integers $b$ therefore lie in one interval centered at $pd/q$ of radius at most

$$
3\sqrt{nL}\,p^{1/4}q^{-3/4}.
$$

This interval is independent of $x$. An interval of radius $r$ contains at most $1+2r$ integers. The sum of $q^{-3/4}$ through $R$ is at most $4R^{1/4}$ by integration, and the sum of $p^{1/4}$ is at most $R^{5/4}$. Summing first over slopes and then over the fewer than $n$ choices of $d$ bounds the number of possible quadruples by

$$
n\big(R^2+24\sqrt{nL}\,R^{3/2}\big)\le25n^{3/2}\sqrt L\,R^{3/2}.
$$

Each quadruple covers at most $2E+1$ integers since its product is fixed. This proves (1).

## Consequences

If $(E+1)^2LR^3=o(n)$, the hypotheses hold for all sufficiently large $n$, and (1) covers a vanishing fraction of the interval. In particular for every fixed $0<\eta<1/3$, setting $R=\lfloor n^{1/3-\eta}\rfloor$ and allowing both $L$ and $E$ to be any fixed powers of $\log n$ with nonnegative exponents still misses almost all targets (round $L$ up).

For a quantitative version, suppose $LR^3=o(n)$ and take $E=\sqrt{n/(LR^3)}/400$. Then the fraction covered is at most $1/4+o(1)$ since there are at least $n^2/2$ targets. Thus with any fixed finite range of slopes and bounded intercept offsets a square-root error is unavoidable on a positive proportion of inputs. This includes taking the best lattice point on each line, even with no prescribed rounding rule.

The proof counts only products accessible under the tangent restriction. A close product might always be available outside it. One direction left open is to investigate slopes with $R$ near $n^{1/3}$, where (1) stops excluding uniform coverage even at constant accuracy.

## A converse for factor pairs

The exponent $1/3$ is sharp for access to typical **factor pairs**. This changes the sampling space. Many pairs can give the same target.

Consider all positive integer pairs $(b,d)$ with $n<d<2n$ and $n^2/2\le bd\le n^2$. There are $\asymp n^2$ such pairs, since each $d$ leaves an interval of length at least $n/4$ for $b$. Call a pair accessible if at $x=bd$ some $1\le p,q\le R$ gives tangent offset at most one. For $R=o(n^{1/3})$ only $o(n^2)$ pairs are accessible, by the quadruple count above with $L=1$ and $E=0$.

Conversely, for integer $16\le R\le n$ at most $80n^3/R^3$ pairs are inaccessible. Indeed, apply the pigeonhole principle to the $R+1$ fractional parts of $jb/d$ for $0\le j\le R$ in $R$ equal bins. Taking a difference gives

$$
1\le q\le R,\qquad |qb/d-p|\le 1/R.
$$

Since $1/8<b/d<1$, this forces $1\le p\le q$. Consequently

$$
pd+qb-2\sqrt{pqbd}
=\frac{(pd-qb)^2}{pd+qb+2\sqrt{pqbd}}
\le\frac{4n^2}{R^2qb}\le\frac{16n}{R^2 q}.
$$

An inaccessible pair must thus admit such an approximation with $q<16n/R^2$. For fixed $d,q$ there are at most $q$ choices of $p$, each leaving at most $1+4n/(Rq)$ possible integers $b$. When $R\ge16$, every such $q$ satisfies $q<16n/R^2\le n/R$. Hence the number of possible pairs is at most

$$
n\cdot (16n/R^2)\cdot (5n/R)=80n^3/R^3.
$$

In particular $R/n^{1/3}\to\infty$ suffices for accessibility of a proportion tending to one. And if $R\ge4\sqrt n$, the exceptional denominator range is empty. The proof gives no uniform control of the spacing between successive accessible products.

## The worst pair needs a larger range

For all sufficiently large $n$ and $16\le R\le\sqrt n/32$, choose $d=\lfloor 6n/5\rfloor$ and $b=\lceil d(1/2+1/(8R))\rceil$. Then

$$
1/(8R)\le b/d-1/2\le1/(4R)
$$

since $d\ge8R$. In particular $n^2/2<bd<n^2$. For any $1\le p,q\le R$ with $p\le q$, if $p=q/2$ then $|p-qb/d|\ge q/(8R)$. Otherwise the half-integer grid gives $|p-q/2|\ge1/2$, so $|p-qb/d|\ge1/4\ge q/(8R)$. The tangent offset is therefore

$$
\frac{(pd-qb)^2}{(\sqrt{pd}+\sqrt{qb})^2}
\ge \frac{d^2q^2}{64R^2\cdot4qd}
=\frac{dq}{256R^2}>1.
$$

For $p>q$ the offset $(\sqrt{pd}-\sqrt{qb})^2$ only increases from its value at $p=q$. Thus this pair is inaccessible. Together with the preceding upper bound, the range needed to access every pair has order $\sqrt n$. The same product could still have another, accessible factorization.
