# Disjoint obstructions for sparse gaps in Egyptian fractions

David Rosa · 21 December 2026 · Partial result for Erdős #287

## Claim and dependence

Write $K=26\cdot 2^{16000000}$. There exist $c,C>0$ such that for every
sufficiently large integer $M$ there are at least $CM/(\log M)^K$
pairwise disjoint pairs $(z,z+1)$ in $[M/e+1,M]$. Each of their entries
has an assigned prime divisor larger than $cM$, **all assigned primes
distinct**.

Consequently, for any set $A\subseteq[2,M]$ of integers with
$\max A=M$, $\min A\le M/e+1$, let $b$ be the reduced denominator of
$\sum_{a\in A}1/a$. Then

$$
\sum_{a<a'\ \mathrm{successive\ in}\ A}
\left\lfloor\frac{a'-a-1}{2}\right\rfloor
+\#\{p>cM:p\text{ prime},\ p\mid b\}
\ \ge\ C M/(\log M)^K. \tag{A}
$$

With gaps at most two this implies $\log b\gg M/(\log M)^{K-1}$.
With sum one the minimum condition follows by integrating $1/t$
from $\min A-1$ to $M$, and the second term vanishes. The first term
counts capacity for disjoint missed pairs, **not** distinct gaps.

We use the weighted estimates proved in Sections 3–6 of Xuyang Peng's
[finite reduction, v1](https://hexagonmath.org/pdf/2612.00039v1)
as a black box. This dependence goes beyond the statement of his
Theorem 1.1. We do not independently certify the preprint's prime
distribution estimates. Our contribution is the quantitative packing
and tradeoff (A), via the fourth moment below. All constants may depend
on the fixed template. We obtain no smaller starting threshold.

## Retaining the weighted margin

Use Peng's 26-group data, writing $K$ for his $k$, $N=SM/D$,
$v=\log N$, $T_i(n)=A_i n+1$, $A_i=D/a_i$, and
$\mathcal I=(6.997N,6.999N]$. The template, slopes and squarefree
pre-sieving modulus $W$ are fixed. Outside $W$ the forms have distinct
roots modulo every prime. Write $X_g$ for the number of primes among
the values in group $g$, $Y$ for the number of occupied groups, and
$\omega$ for Peng's nonnegative weight.

Precisely, we use his (2)–(3) with $u=10^{-5}$, $\eta=10^{-7}$,
$C_s=2/0.5399+0.0003$, $T>3100$. For mass $Z=\sum_{\mathcal I}\omega$,
single prime masses $P_i$ and same-group distinct pair masses $P_{ij}$,
these give

$$
0<Z\le(1+u)HI,\quad P_i\ge(1-u)HJ,\quad P_{ij}\le(C_s+u)HL,
\quad KJ/I\ge(1-\eta)T,\quad L/I\le(1+\eta)(T/K)^2.
$$

Here $I,J,L$ are fixed positive kernel integrals and $H\asymp N/v^K$
by the product in Section 4. In particular $Z\ge P_1\gg N/v^K$.
Under probability $\omega/Z$, Cauchy–Schwarz over groups and samples
gives $\mathbb E Y\ge (\sum_g\mathbb E X_g)^2/\sum_g\mathbb E X_g^2$.
The diagonal contributes $\sum_i P_i/Z$ to the denominator. The remaining
ordered pairs number at most $K^2/26$, so

$$
\mathbb E Y\ge26/R,\qquad
R=\frac{26(1+u)}{3100(1-u)(1-\eta)}
+\frac{(C_s+u)(1+u)(1+\eta)}{(1-u)^2(1-\eta)^2}<26/7.
$$

Thus $\Pr(Y\ge8)\ge (26/R-7)/19>0$, uniformly in $M$.

## Fourth moment of the divisor sum

We show $\sum_{\mathcal I}\omega^2\ll N/v^K$. In Peng's Section 4
write $\omega=1_{W\mid n}U(n)^2$ with

$$
U(n)=\sum_{d_i\mid T_i(n)\ (1\le i\le K)}
\left(\prod_i\mu(d_i)\right)G((\log d_i/v)_i).
$$

By (4) and the coordinate primitives defining the weight, $G$ is a fixed
finite sum of products of smooth functions on the nonnegative orthant,
supported there on $\sum t_i\le\delta=1/3200$. Use a smooth compactly
supported extension to real space as in Peng §4.3. Only squarefree
divisors coprime to $W$ matter on $W\mid n$.

Model $n$ by independent uniform residues at each prime $p\le N^\delta$
outside $W$, imposing $n=0$ at the primes of $W$. Write $U_*$ for the
same divisor sum in this model. Expansion into four tuples gives

$$
\sum_{n\in\mathcal I}\omega(n)^2
=\frac{|\mathcal I|_{\mathbb R}}W\mathbb E U_*^4
+O(N^{4\delta}(1+v)^{4K}).
$$

Indeed each compatible term specifies one class modulo $W$ times the
lcm of all divisors, by CRT. Its count differs from the model prediction
by at most one. Incompatible terms vanish in both. The coefficients
are bounded, and the number of tuples of product at most $N^\delta$
is at most $N^\delta(1+v)^K$ by summing reciprocal products.
The error is $o(N/v^K)$.

Fourier inversion with phase $e^{i\xi\cdot t}$ expresses $U_*$ as an
integral against the rapidly decreasing transform of $G$ (absorbing
normalization) of

$$
V_\xi=\prod_{p\le N^\delta,\ p\nmid W}
\left(1-\sum_i 1_{p\mid T_i}e^{i\xi_i\log p/v}\right).
$$

The expansion is finite. Products exceeding the support disappear
after inversion. Distinct roots and independence give exactly

$$
\mathbb E|V_\xi|^4=
\prod_p\left(1-\frac Kp+\frac1p\sum_i
|1-e^{i\xi_i\log p/v}|^4\right)
$$

over the same primes. The negative term in the exponential upper
bound $1+x\le e^x$ gives $O(v^{-K})$ by Mertens' prime reciprocal
estimate. For $r=1+|\xi_i|$, primes up to $y=\exp(v/r)$ contribute
$O(1)$ to the positive sum for this coordinate, since
$\sum_{p\le y}(\log p)^4/p\ll(\log y)^4$ by partial summation from
Chebyshev's bound. Above $y$ use $|1-e^{it}|^4\le16$ and Mertens
to obtain at most $16\log r+O(1)$, also if $y<2$ (then $r>v/\log 2$)
or the range is empty. Hence

$$
\|V_\xi\|_4\ll v^{-K/4}\prod_i(1+|\xi_i|)^4.
$$

Minkowski's integral inequality now gives $\|U_*\|_4\ll v^{-K/4}$,
proving the estimate. Cauchy–Schwarz on the event $Y\ge8$ gives
at least $\gg (N/v^K)^2/(N/v^K)=N/v^K$ distinct successful integers.

## Packing and cancellation

For each success choose two hit groups whose ordinary distance lies
in $[7,19]$, as in Peng Lemma 2.3. Otherwise relative to one hit all
lie in $[-6,6]$ modulo 26, with span at most six, allowing only seven.
For indices $i<j$ giving prime values in these groups put $d=a_j-a_i$. Peng's
Lemmas 2.2–2.3 give consecutive integers

$$
z=(Dn+a_i)/d=(a_i/d)T_i(n),\qquad
z+1=(Dn+a_j)/d=(a_j/d)T_j(n)
$$

in the required interval. Both primes exceed $cM$ for a fixed
$0<c<1$, since $N=SM/D$ and the slopes are positive. Each prime
occurs at most $K$ times among assignments because each form is
injective. For $M>c^{-2}$ a single entry cannot contain two distinct
such primes. Greedily keeping one pair and removing all pairs sharing
either prime discards at most $2K$ pairs per step and ensures entry
disjointness too. This proves the packing since $N\asymp M$.

If a packed pair meets $A$, take an included entry and its prime $p$.
All included multiples of $p$ are $jp$ with $1\le j\le B=\lceil1/c\rceil$.
For $M$ sufficiently large, $p>B!B$. Multiply the sum by $p$ and
reduce modulo $p$ in rationals with denominator prime to $p$. After
multiplying by $B!$ the result is a nonempty sum of $B!/j$ between
one and $B!B$, hence nonzero. Thus $p\mid b$. These primes are distinct.
Every remaining pair fits strictly between successive members of $A$,
giving the first term of (A). This proves the claim.
