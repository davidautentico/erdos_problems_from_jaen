# A sample-wise bound for the deletion number

David Rosa · 23 December 2026 · AI-assisted research with Codex

Use the [restriction test notation](hidden-pairs.md) and $H=\log_2 F$. Logs except $\ln$ are binary. Take a random bipartition $U,V$ of $[n]$, independently of $X$, separating each term of each progression from all its other terms with probability at least $\sigma>0$. Write $P_U,P_V$ for the probabilities of the observed restrictions under the two marginal laws at a fixed cut. Put
$$
 K(X)=\mathbb E_{\rm cut}\log(1/(F P_U P_V)).
$$
This is the average pointwise mutual information, which can have either sign for a given sample.

**Theorem.** For any fixed $B>0$, with probability at least $1-n^{-B}$ for sufficiently large $n$,
$$
 \tau_0(X)\le \frac{C_k}{\sigma}\left(K(X)+\exp(C_{k,B}\sqrt{\ln n})\right).
 \tag{1}
$$
In particular for fixed $\sigma>0$, fixed $\delta>0$, $t=\lfloor n^\delta\rfloor$ and sufficiently small $c=c(k,\sigma)>0$,
$$
 \mathbb E2^{-\tau_t}\ge\Pr(\Phi\le t)\ge\Pr(K(X)\le ct)-n^{-B},
$$
since $\Phi\le k\tau_0$ and the additive term is $o(t)$. This allows favorable samples even when the global interval cost below is large. We have no polynomial lower bound for this event at every length.

## 1. Counting edits on an adaptive path

Use the [adaptive tree, Sections 1–2](adaptive-traces.md) with threshold zero. While the sites outside all observed zeros still contain a progression, choose such a progression by a fixed rule and query an unqueried site of it with least conditional probability $p_i$ of presence given the path so far, breaking ties deterministically. Then $p_i\le p_*=(2^{k-1}-1)/(2^k-1)<1/2$. Indeed after conditioning on the exterior of the $j$ unqueried sites of this progression, their feasible subsets form a downset missing the full set. The fraction retained at each size decreases weakly with size by counting adjacent containments. Their mean size is therefore at most the mean over all proper subsets, giving the bound by averaging and $j\le k$.

Write $P$ for the number of positive answers, $N$ for the number of queried zeros in $O(X)$ and $W$ for the sum of $\log(1/(1-p_i))$ at blocked queries, those outside $O(X)$. Then $\tau_0\le N$. For any fixed $0<\lambda<1$ we claim, except with probability $o(n^{-B})$,
$$
 N\le (1+\lambda)P+\exp(C_{k,B,\lambda}\sqrt{\ln n}).
 \tag{2}
$$
The moment bound in [Section 2 of the restriction test](hidden-pairs.md) gives $L_0(X)\le L=\exp(C_{k,B}\sqrt{\ln n})$ except with probability $o(n^{-B})$, by Markov at order $\lceil\sqrt{\ln n}\rceil$. Join sites occurring together in a progression in $O(X)$. The maximum degree is at most $kL$ on this event.

Fix $P=s$ and $j=\lceil C_{B,\lambda}\ln n\rceil$. Among the $N$ available queried zeros choose an independent $j$-set in that graph. Inserting them into $X$ gives a free row since any new progression would use at least two additions. Greedy ordered selection gives at least $(N-j(1+kL))_+^j/j!$ choices.

Given the edited row, simulate the original tree on it. Override exactly $j$ positive bits by zeros, recording their ranks among the $s+j$ positive bits read along the original path, counting every bit before overriding it. With the correct record this path is reproduced inductively, regardless of how differently the tree would run without the record. It reads all inserted sites because they were queried there. Removing those sites from the edited row recovers $X$. Thus there are at most $F\binom{s+j}j$ output records.

If $N>(1+\lambda)s+4j(1+kL)$ the lower count exceeds $((1+\lambda)(s+j))^j/j!$. Thus the joint probability satisfies
$$
 \Pr(P=s,\ L_0\le L,\ N>(1+\lambda)s+4j(1+kL))\le(1+\lambda)^{-j}.
$$
Summing over $s$ proves (2).

Choose $\lambda$ small enough that $1/(1+\lambda)>p_*(2+\lambda)$. With $T=\sum p_i$ over the queries we have $P\le(1+\lambda)T+O_{B,\lambda}(\ln n)$ except with probability $o(n^{-B})$. Indeed $\mathbb E\exp(uP-(e^u-1)T)\le1$ follows by conditioning one query at a time and padding with zeros after stopping. Take small fixed $u>0$ with $(e^u-1)/u\le1+\lambda$. Also $T\le p_*(P+N)+W$, since each blocked contribution to $W$ is at least $p_i$. Substitution of (2) and absorption give
$$
 \tau_0\le N\le C_k W+\exp(C_{k,B}\sqrt{\ln n})
 \tag{3}
$$
outside the stated errors, taking $\lambda$ depending only on $k$.

## 2. Likelihoods on a sample-dependent path

Continue after stopping by querying every remaining bit in increasing order for the likelihood calculation only. For a fixed cut let $l_i$ be the conditional probability of the bit actually observed given its past and $l_i^*$ the corresponding probability also given the entire opposite side. Write $R_U=\prod_{i\in U} l_i/l_i^*$, and similarly for $V$. Put $B_U$ equal to the sum of $\log(1/(1-p_i))$ at original queries on $U$ where the extra conditioning forces zero, and similarly for $B_V$.

As in [the fixed-order likelihood proof](run-moments.md), $\mathbb E[R_U2^{B_U}\mid X_V]\le1$. With $V$ fixed the queries on $U$ are selected by their past and that fixed string. At each such query the conditional mean of the likelihood ratio is the sum of the unstarred probabilities over outcomes with positive starred probability. This is at most one, and if a zero is forced at an original query, the sum is $1-p_i$, canceled by the charged factor. Queries on $V$ are deterministic given $V$ and the history. Exchange the sides for the other bound. By the chain rule on these adaptive paths,
$$
 R_U R_V=F P_U P_V,
$$
because the unstarred product is $1/F$ and each side's starred product is its conditional string probability given the other side. Cauchy–Schwarz and then Jensen over cuts yield
$$
 \mathbb E_X 2^{(\sigma W-K(X))/2}\le1 .
$$
Indeed the mean over cuts of $B_U+B_V$ is at least $\sigma W$ for each sample by choosing a witnessing progression for each blocked query before drawing the cut. When separated, all other members are known present on the opposite side. Markov's inequality and (3) prove (1).

## 3. Full intervals

For fixed $\eta>0$ and $n/m\ge(1+\eta)\ln n$ use [the prime grids, Section 3](adaptive-traces.md). Choose $k<q\le(1+\eta)\ln n$ prime with weights $\ln q$ and one end uniformly. Starting there split $\lfloor n/(qm)\rfloor$ strips of length $qm$ into residue classes modulo $q$, then partition the remainder consecutively into pieces of length $m$ and possibly one shorter. Color each part independently with two fair colors to give the cut. Every site is in a full strip for at least one orientation, and all other terms of a progression with step indivisible by $q$ then lie outside its part. The prime number theorem gives total prime weight $(1+\eta+o(1))\ln n$ and divisors of one step have weight at most $\ln n$. Thus $\sigma$ is bounded below in terms of $k,\eta$.

For a fixed cut $\mathbb E_X(1/P_U)$ is the support size of the marginal, bounded by the product of free counts of the parts on that side. The two support sizes have product at most $2^{\lceil n/m\rceil H(m)}$. By Jensen and Cauchy–Schwarz, $\mathbb E_X2^{K(X)/2}\le 2^{(\lceil n/m\rceil H(m)-H)/2}$. Markov and (1), with larger error constants, give
$$
 \Pr\big(\tau_0>C_{k,\eta}(\lceil n/m\rceil H(m)-H+\exp(C_{k,B}\sqrt{\ln n}))\big)\le n^{-B}.
$$
This improves the tail control from the expectation estimate. It does not show the cost is sufficiently small to exclude all exceptional lengths.
