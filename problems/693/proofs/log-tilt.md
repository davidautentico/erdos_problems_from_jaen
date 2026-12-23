# Exponential weights on the logarithmic scale in short cofactor ranges

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

## 1. Statement

For positive integers $n$ tending to infinity put $L=\log n$, $R=\log L$ and $H=\lceil L^C\rceil$, where $1<C\le B$ are fixed. A hit in $x+1,\ldots,x+H$ is an integer having a divisor strictly between $n$ and $2n$. Let $N(x)$ count distinct hits. We study blocks of starts
$$
S_q=\{qn,\ldots,(q+1)n-1\},\qquad 2H-2\le q\le 2L^B
$$
for integer $q$, with uniform probability on each block. Let $\mathcal P$ consist of primes $3q/4<p\le q$. Define
$$
Y(x)=\sum_{p\in\mathcal P}\mathbf1_{p\mid x+i\ \text{for some }1\le i\le H},\qquad
\mu=\sum_{p\in\mathcal P}H/p,\qquad \gamma=\frac{C-1}{2B}.
$$
Each such prime exceeds $H$ and can witness just one position. If $p\mid x+i$ then $n<(x+i)/p<2n$, since $qn<x+i<(q+2)n$ and $p>(q+2)/2$ for large $n$. Thus $Y>0$ suffices for a hit. Several primes can witness the same position. By the prime number theorem and partial summation,
$$
\mu\sim \log(4/3) H/\log q\asymp L^C/R.
$$

Write $\mathbb E$ for the block mean, $\mathbb E_*$ for the mean over a full common period and $\operatorname{Var}_{t}$ for variance on the block after weighting by $e^{-tY}$ and normalizing. On a period, $Y$ is a sum of independent Bernoulli variables of parameters $u_p=H/p$, by the Chinese remainder theorem. Set
$$
u_p(t)=\frac{u_p e^{-t}}{1-u_p+u_pe^{-t}},\quad
m_t=\sum_p u_p(t),\quad v_t=\sum_p u_p(t)(1-u_p(t)).
$$

**Theorem.** For any fixed $0<\epsilon<\gamma$, uniformly in the indicated blocks and throughout $0\le t\mu\le(\gamma-\epsilon)L$,
$$
\frac{\mathbb E e^{-tY}}{\mathbb E_* e^{-tY}}=1+o(1),\qquad
\mathbb E_tY=m_t+o(1),\qquad
\operatorname{Var}_tY=v_t+o(1).
\tag{1}
$$
In fact these errors are smaller than every inverse power of $L$. The variance is $O(\mu)=o(\mu^2/L)$ in this range. Also for every fixed $0<c<1$,
$$
\Pr(Y\le c\mu)\le n^{-\gamma+o(1)}. \tag{2}
$$
Consequently at most $n^{1-\gamma+o(1)}$ starts in $[n,nL^B]$ have no hit. A stronger distinct-hit version is given below. All estimates are asymptotic. For $q\le 2H-3$ in the starting range there is always a hit for large $n$. For $q\ge3$ in this smaller range take the cofactor $\lfloor q/2\rfloor+2\le\min(q,H)$, which exceeds $(q+1+H/n)/2$. For $q=2$ take 2, and for $q=1$ the only starts requiring attention are at the end of the block, where $2(n+1)$ is within three steps.

The previous [fixed-order estimates](tilts.md) reached a scaled tilt of order $\log\log n$ in blocks of polynomial size in the main quadratic and higher ranges. Here the scaled tilt reaches order $\log n$ in the stated initial range. There are two separate limitations. The constant $\gamma<1/2$ does not give a sub-unit count of exceptions. The range does not reach $x\asymp n^2$. The [companion note](log-limit.md) investigates how much of this loss is inherent in the information used.

The empty-window exponent alone also follows from [Montgomery’s arithmetic large sieve, as stated by Harper, Theorem 6.11](https://warwick.ac.uk/fac/sci/maths/people/staff/harper/elementarymethodsnotes2.pdf#page=10). Each prime omits $H$ residue classes on the set of starts with no hit. At sieve cutoff $\sqrt n$, keeping products of $d$ distinct primes in the denominator of the bound gives a contribution at least $\binom{|\mathcal P|}{d}(H/q)^d\ge \exp(d\log(\mu/d)-O(d))$ with $d$ as below. The arguments here address the tilted moments, sparse distinct hits and information lost at a growing order. For the sharper and extended-range result see [the Hermite calculation](hermite.md).

## 2. Transfer for polynomials of growing degree

Put
$$
d=\left\lfloor\frac{(1-R^{-1/2})L}{2\log q}\right\rfloor,\qquad
\eta=K q^{2d}\log(2q^d)/n
$$
with a sufficiently large absolute $K$. Thus $d\asymp L/R$, $\eta\le\exp(-L/(2\sqrt R))$, and
$$
d\log(\mu/d)=\left(\frac{C-1}{2}\frac R{\log q}+o(1)\right)L\ge(\gamma-o(1))L.
\tag{3}
$$
For real polynomials $P,Q$ of degree at most $d$,
$$
|\mathbb E P(Y)Q(Y)-\mathbb E_*P(Y)Q(Y)|
\le\eta\sqrt{\mathbb E_*P(Y)^2\ \mathbb E_*Q(Y)^2}. \tag{4}
$$
Indeed expand each local indicator on $\mathbb Z/p\mathbb Z$ in additive characters. Since the indicator is idempotent, each monomial involves at most $d$ distinct primes. Upon collecting equal frequencies in $P(Y)$ and $Q(Y)$, all reduced denominators are at most $q^d$. Their circular spacing is at least $q^{-2d}$. The diagonal of the frequency Gram matrix equals the period inner product, and each off-diagonal entry is bounded by $1/(2n\|\theta\|)$ at frequency difference $\theta$, by a geometric sum. In either direction up to distance $1/2$, the $j$th neighbor is at distance at least $j q^{-2d}$. Hence the off-diagonal absolute row and column sums are at most $\eta$. Cauchy–Schwarz and period Parseval give (4). This is an elementary large sieve estimate, with a logarithmic loss that the choice of $d$ absorbs.

In particular any polynomial $U$ of degree at most $2d$ nonnegative on the whole real axis satisfies
$$
|\mathbb E U(Y)-\mathbb E_* U(Y)|\le\eta\mathbb E_*U(Y). \tag{5}
$$
Factor into conjugate roots and even powers at real roots to express $U$ as a sum of two real squares of degree at most $d$ in each base. The zero polynomial is immediate.

## 3. The lower tail and a tilted Taylor estimate

Write $X=Y-\mu$. On a period $\mathbb E_* e^{sX}\le\exp(\mu(e^s-1-s))\le\exp(\mu s^2)$ for $|s|\le1$. Taking $s=\sqrt{d/\mu}<1$ and using $|sX|^{2d}/(2d)!\le e^{sX}+e^{-sX}$ yields
$$
\max(\mathbb E|X|^{2d},\mathbb E_*|X|^{2d})\le (K_1\mu d)^d
\tag{6}
$$
by (5), with an absolute constant $K_1$. Markov's inequality and (3) prove (2). The number of blocks is polylogarithmic, proving the empty-window assertion.

For (1) use the even Taylor polynomial $U(X)$ of $e^{-tX}$ of degree $2d-2$ at zero. It is positive on the real axis. For $X\le0$ every term is nonnegative, and for $X>0$ the next-order Lagrange remainder is nonpositive. Throughout the possible range $X\ge-\mu$ we have
$$
|U(X)-e^{-tX}|\le e^{t\mu}\frac{(t|X|)^{2d-1}}{(2d-1)!}.
$$
Its mean on either sample is at most
$$
e^{t\mu}\left(K_2 t\sqrt{\mu/d}\right)^{2d-1}
\le \exp\big(t\mu-d\log(\mu/d)+o(L)\big).
$$
The first bound uses (6), the power mean inequality and the factorial lower bound. For the second use $t\mu=O(L)$, $L/d=O(R)$ and $d\log R=o(L)$. The right side is at most $n^{-\epsilon/2}$ eventually. Multiplication by $Y$ or $Y^2$ costs at most $q^2$, still a power saving.

Apply (5) to $U(X)$ and $Y^2U(X)$, and (4) or polarization of (5) to the first moment. Explicitly one can use $(Y+1)^2U(X)-Y^2U(X)-U(X)=2YU(X)$. All three nonnegative polynomials have degree at most $2d$. Their period means are at most $(q+1)^2(\mathbb E_* e^{-tX}+n^{-\epsilon/2})$. The denominator $\mathbb E_*e^{-tX}\ge1$ by Jensen. Dividing and using $q=L^{O(1)}$ gives errors smaller than any inverse power of $L$ for the normalized moments and the relative Laplace transform. Subtracting squares of the first moments preserves this precision. On the period the tilt keeps the Bernoulli variables independent with the stated parameters. This proves (1).

## 4. Distinct positions

Let $a_0>(C-1)/2$ be fixed. Then
$$
\Pr\left(N\le H L^{-a_0}\right)\le n^{-\gamma+o(1)}.
\tag{7}
$$
Thus the same exception exponent holds across the blocks $2H-2\le q\le 2L^B$ for sparse windows, even counting distinct positions. If $a_0>C$ this is just emptiness. The argument for smaller $a_0$ must handle collisions between prime witnesses.

Choose a fixed integer $l\ge2$ with $(1-1/l)a_0>(C-1)/2$ and let $s=\lfloor2d/l\rfloor$. On the event $Y\ge\mu/2$, $N\le D=H L^{-a_0}$, assume $D\ge1$ since otherwise the event is impossible. Count ordered lists of $s$ groups of $l$ primes each, all primes distinct, the primes of each group witnessing a common position. After removing any earlier groups there remain at least $\mu/3$ witnesses for large $n$ since $sl=o(\mu)$. They meet at most $D$ positions, and $D=o(\mu)$. If $u_i$ witnesses remain at each occupied position, the number of ordered choices for the next group is
$$
\sum_i (u_i)_l\ge\sum_i (u_i-l+1)_+^l\ge (\mu/4)^l/D^{l-1},
$$
where $(u)_l$ is the falling factorial. The last bound is convexity after losing at most $(l-1)D$ witnesses.

For a prescribed list of $sl$ distinct primes and $s$ assigned positions the block probability is at most twice the reciprocal of the product of those primes. This follows by the Chinese remainder theorem since the product is at most $q^{2d}\le n$. Therefore the expectation of the list count is at most $2H^s(\mu/H)^{ls}$, by dropping distinctness after summing reciprocal weights. Comparing gives probability at most
$$
2\left(4^l(D/H)^{l-1}\right)^s\le n^{-\gamma+o(1)}
$$
by the choice of $l$ and (3). Add (2) to get (7).

Under weights $e^{-tN}$ on the original distinct counts, writing $m=\mathbb E N$, Jensen gives tilted probability at most $e^{tm}n^{-\gamma+o(1)}$ for the event in (7). For $tm\le(\gamma-\epsilon)L$ this is at most $n^{-\epsilon+o(1)}$. Hence even the pairs with at least one such member contribute $o(m^2/L)$ to half the expected squared difference under independent tilted draws: the squared difference is at most $H^2$, and $m$ is bounded below by the probability of a hit, which tends to one. This is a sparse-set estimate for $N$. The full tilted variance in (1) concerns $Y$.
