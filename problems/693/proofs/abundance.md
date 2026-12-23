# Many long gaps at almost every logarithmic scale

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

Write $\log_j$ for $j$ iterations of the natural logarithm. Put

$$
F_\epsilon(n)=\frac{\log n\,\log_2 n}
{\log_4 n\,(\log_5 n)^{1+\epsilon}}.
$$

**Theorem.** For every fixed $\epsilon>0$, outside a set $B_\epsilon$ satisfying
$\sum_{n\le X,\ n\in B_\epsilon}1/n=o(\log X)$, every sufficiently large integer $n$ has at least $n^{1-o(1)}$ indices $i$ with $a_{i+1}-a_i\ge F_\epsilon(n)$ in the ordered [strict divisor set](../README.md) up to $n^2$. The indices need not be consecutive and lengths may repeat. The same gaps persist up to $n^k$ for every $k\ge2$. All these gaps occur below $O(n F_\epsilon(n))$.

This concerns logarithmic density. It gives neither natural density one nor an exception-free result. It remains consistent with a bound by a fixed power of $\log n$.

## 1. Input from Koch

[B. L. Koch, Theorem 2 and the section “A recursive construction of long gaps”](https://doi.org/10.5281/zenodo.25129874) gives a subsequence lower bound with denominator $(\log_4 n)^{1+\epsilon}$. We use his labels and recurrence, then count collisions at many scales simultaneously. Koch credits [MikhailLevit1987](https://we-solve.github.io/contributions/erdos-problem-693-713b93d3/attempt-3/r1/) for the earlier cofactor construction.

Call a positive integer $x$ good at level $a$ if it lies within $a/16$ of a multiple of each $1\le q\le a$. Koch labels all nonnegative integers with at most $P(a)=\exp H(a)$ labels so that positive differences within a label are good. To recall the construction, for $a<16$ use one modulus $\mathrm{lcm}(1,\ldots,a)$. Otherwise put $l=\lfloor\log a/\log 2\rfloor$, $Y=\lfloor a/l\rfloor$. Use the product of the highest powers $\le a$ of primes $\le Y$, together with the moduli at level $\lfloor a/p\rfloor$ multiplied by $p$ for each prime $Y<p\le a$. Each $q\le a$ divides some modulus by induction. For each modulus $V$ record the bin of the residue in $\lceil16V/a\rceil$ equal half-open bins. Taking $P$ to be the product of bin counts proves the difference property.

As in Koch, the logarithmic cost satisfies

$$
H(a)\le C_0 a/\log a+\sum_{Y<p\le a}H(\lfloor a/p\rfloor).
$$

Indeed the first modulus costs $O(Y+\sqrt a\log a)$ by Chebyshev's estimate and the child bin counts cannot increase. We use a slightly finer majorant. For fixed $\rho>0$ put $\Phi(t)=\log_3 t\,(\log_4 t)^{1+\rho}$ for large $t$, extended positively and nondecreasingly. Then

$$
H(a)\le C_\rho a\Phi(a)/\log(2a).
$$

To see this, insert the inductive bound and group by $2^h\le a/p<2^{h+1}$. There are $O(a/(2^h\log a))$ primes per group since $2^h\le l$. The sum is at most a constant times

$$
C_\rho\frac a{\log a}\Phi(2l)\sum_{0\le h\le\log l/\log 2}\frac1{h+1}
\ll C_\rho\frac a{\log a}\Phi(2l)\log_3 a.
$$

The ratio $\Phi(2l)\log_3 a/\Phi(a)$ tends to zero, being asymptotic to $(\log_5 a)^{1+\rho}/(\log_4 a)^\rho$. Thus the child sum takes at most half the budget beyond a threshold independent of $C_\rho$. Increasing the constant covers the root and initial cases.

## 2. A collision count across scales

Fix an integer $a\ge32$ divisible by 32. Write $N_j=(5/4)^j$ for nonnegative integers $j$, and let $D_j$ count good integers in

$$
I_j=[0.7aN_j,0.8aN_j].
$$

For any finite collection of scales with $N_j\ge U$, and any integer $1\le K\le aU/100$, the number of indices with $D_j<K$ is at most

$$
16\log(2P(a))/\log 2. \tag{2}
$$

Take the deficient indices in a single residue class modulo 16, numbering them in increasing order. Suppose there are $m$ such indices. Form the integers

$$
z=t+\sum_j e_j\lfloor 3aN_j/4\rfloor,\qquad 0\le t<K,\qquad e_j\in\{0,1\},
$$

where $t$ is integral. When the bits differ, take the largest differing index $j$. Their absolute difference lies in $I_j$. Indeed, the preceding weights total at most $0.75aN_j/((5/4)^{16}-1)<0.023aN_j$, while rounding and the two offsets together change the leading term by at most $K\le0.01aN_j$. Thus there are $K2^m$ distinct integers.

One label contains at least $K2^m/P(a)$ of them by pigeonholing. Consider the highest bit that varies on this label, if any. Fixing an element on each side bounds the size of the opposite side for that bit $j$ by $D_j<K$ since all differences have the same sign across that split. If all bits are constant on the label its size is at most $K$. Thus $2^m\le2P(a)$, proving (2).

## 3. From good differences to distinct gaps

Let $N=N_j\ge100a$, and take any integer $N\le n<5N/4$. For each good $x\in I_j$, every integer

$$
x+s,\qquad a/16<s\le3a/16,
$$

misses the divisor set. Indeed if $x+s=qd$ with $n<d<2n$, then $a/4<q\le a$ by the bounds on $x,n$. Write $x=qu+e$ with $|e|\le a/16$. Now $0<s+e\le a/4<q$, a contradiction.

Every multiple of $a/2$ in $[x-a,x+a]$ is a hit since dividing it by $a/2$ gives an integer strictly between $n$ and $2n$. Such multiples bracket the missed block inside $[n,n^2]$. Thus the gap has length at least $a/8$ and lies in $[x-a,x+a]$. A fixed gap can come from at most $2a+1$ integers $x$ by considering its left endpoint. This gives at least $D_j/(2a+1)$ distinct gaps simultaneously for each $n$ in that scale.

## 4. Choosing parameters

Partition the large indices into blocks $T\le j<2T$ with $T$ a power of two. Put $\rho=\epsilon/2$. Choose $a$ by rounding $16\max F_\epsilon(n)$ up to a multiple of 32, the maximum taken over integers in $[N_T,N_{2T}]$. Uniformly throughout the block,

$$
a\asymp_\epsilon F_\epsilon(n)\asymp_\epsilon
\frac{T\log T}{\log_3 T\,(\log_4 T)^{1+\epsilon}},
\qquad H(a)\ll_\epsilon T/(\log_4 T)^{\epsilon/2}=o(T).
$$

In particular $N_T\ge100a$ eventually. Split the block into consecutive subblocks of length at most $w=\lceil\sqrt{T(1+H(a))}\rceil$, using length $w$ except possibly at the end. At the first index $i$ of each subblock use $U=N_i$ and $K=\lfloor U\rfloor$. This meets the size condition in (2) since $a\to\infty$. By (2) at most $O((1+T/w)(1+H(a)))=o(T)$ indices in the block fail $D_j\ge K$. For all others, $\log K\ge\log n-O(w+1)$ and $\log(2a+1)=O(\log T)$. Section 3 now gives $n^{1-o(1)}$ distinct gaps of the required length, below $0.8aN_j+a$.

The sum of $1/n$ in each scale is bounded. Summing the exceptional $o(T)$ counts over the powers of two up to the block containing $X$ gives $o(\log X)$, including a partial final block. This proves the theorem.

## 5. Arbitrarily deep fixed refinements

For every fixed integer $m\ge4$ the same conclusion holds with the following function, equal to $F_\epsilon$ for $m=4$ and eventually larger for $m>4$,

$$
F_{m,\epsilon}(n)=\frac{\log n\,\log_2 n}
{\left(\prod_{i=4}^{m}\log_i n\right)(\log_{m+1} n)^{1+\epsilon}}.
$$

Indeed use $\Phi(t)=(\prod_{i=3}^{m-1}\log_i t)(\log_m t)^{1+\rho}$ instead. In section 1 the contraction ratio is now asymptotic to $(\log_{m+1} a)^{1+\rho}/(\log_m a)^\rho$. In section 4 the scale of $a$ becomes

$$
\frac{T\log T}{(\prod_{i=3}^{m-1}\log_i T)(\log_m T)^{1+\epsilon}},
$$

so $H(a)\ll_{m,\epsilon} T/(\log_m T)^{\epsilon/2}$. All other steps are unchanged. The exceptional set can depend on both parameters. No uniformity in $m$ is asserted.
