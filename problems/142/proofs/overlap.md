# Overlap and the cost of large connected components

David Rosa · 22 December 2026 · AI-assisted research with Codex

Let $X,Y$ be independent uniform independent sets of a finite hypergraph with no empty edge and with edge sizes at most $k$, where $k\ge 2$. For the application the edges are all nonconstant $k$-term arithmetic progressions in $[n]$, with $k\ge3$ fixed. Write $F$ for the number of independent sets, $H=\log_2 F$, $r$ for the largest size, and $\Delta=H-r$. Assume $H>0$. Put
$$
 D=|X\cap Y|,\qquad W=X\cup Y,\qquad
 T=\sum_{C}\tau(C),
$$
where $C$ ranges over the connected components formed by original edges wholly contained in $W$ and $\tau(C)$ is the minimum number of sites meeting all its edges. Thus $T$ is the minimum number of deletions making $W$ independent and $P_0=\Pr(T=0)$ is the compatibility probability.

**Theorem.** Define
$$
 a=\frac{k-1}{2^{k-1}-1},\qquad
 b=\tfrac14\left(1-\frac{(1-k/(2^k-1))\ln 2}{\ln(2(1-2^{-k}))}\right)>0.
$$
For every $\theta\ge0$,
$$
 \mathbb E\exp\{\theta(D+aT/2+b\Delta)\}
 \le \left(\frac{3+e^\theta}{4}\right)^H.
 \tag{1}
$$
In particular, for $u\ge0$,
$$
 \Pr(D+aT/2+b\Delta\ge H/4+u)\le e^{-2u^2/H}.
 \tag{2}
$$

The component term in (1) is additive even for arbitrarily large components. For instance, for any selected nontrivial components with sizes $s_C$ and maximum degrees $d_C$, we may replace $T$ on the left by
$$
 \sum_{C\text{ selected}}\frac{s_C-1}{(k-1)d_C}.
$$
Each component can be explored from one vertex by adding incident edges, each adding at most $k-1$ sites, and one site hits at most $d_C$ edges. The selection may depend on the pair. The coefficient $a/2$ of the actual cover number has no dependence on the degree.

**Compatibility bound.** For $v\ge0$ let $p_v=\Pr(D\ge H/4-v)$. Then
$$
 -\log_2 P_0\le \frac{2}{b}\left(v+\sqrt{\tfrac H2\ln(1/p_v)}\right).
 \tag{3}
$$
In particular, along any sequence with fixed $k$ and $H\to\infty$, the three conditions
$$
 H\sim r,\qquad -\log_2 P_0=o(H),\qquad
 \Pr(D\ge H/4)\ge2^{-o(H)}
$$
are equivalent. The last condition is an upper tail test on the intersection alone. The bound also controls large components within this tail. For instance, for $s\ge0$,
$$
 \Pr(D\ge H/4,\ T\ge s)\le e^{-a^2s^2/(2H)}.
$$
We have no proof of the required lower bound on the intersection tail at every interval length. This leaves the all-scale Cameron–Erdős counting question and the explicit asymptotic in Erdős #142 open.

## 1. A weighted inequality for covers inside the absent sites

For a hypergraph on $v$ vertices with edge sizes in $[1,h]$, let $U$ be uniform among its independent sets. Let $M(U)$ be the minimum size of a cover **contained in the complement of $U$**. For $\theta\ge0$ put
$$
 z=(1+e^\theta)/2,\qquad p=e^\theta/(1+e^\theta),\qquad
 g_h(\theta)=\ln\frac{1-2^{-h}}{1-p^h}.
$$
Then
$$
 \mathbb E\exp\{\theta|U|+g_h(\theta)M(U)\}\le z^v.
 \tag{4}
$$
This has equality for disjoint edges of size $h$ and isolated vertices. Indeed each edge contributes one to $M$, and the weighted sum on its proper subsets is $(1+e^\theta)^h(1-p^h)$ before dividing by $2^h-1$.

Induct on $v$. With no edge the assertion is immediate. Otherwise take an inclusion-minimal edge of size $m$. Query its sites until the first absence, always choosing a remaining site of smallest inclusion probability under the **uniform** law conditional on the previous positive answers. Use deterministic ties. Every proper subset of the edge is independent. Let $w_i$ be the probability of the first absence after $i$ positive answers, $0\le i<m$.

As in the [union inequality](union.md), $w_{i+1}\le w_i/2$. Indeed, given the first $i$ positive answers, write $P_{ab}$ for the probabilities of the next site and the site that would be queried after a positive answer to it. Minimality of the first marginal gives $P_{10}\le P_{01}$, and deletion of that site gives $P_{10}\le P_{00}$. Thus $2P_{10}\le P_{00}+P_{01}$. This proves the ratio bound.

Consequently $w$ is a mixture of the prefix laws $2^{-i}/S_j(1/2)$ on $0\le i<j$ for $1\le j\le m$, where $S_j(x)=1+x+\cdots+x^{j-1}$. The coefficients $S_j(1/2)(2^{j-1}w_{j-1}-2^j w_j)$ with $w_m=0$ are nonnegative and telescope. They sum to one since they reconstruct a probability law.

In branch $i$, remove edges hit by the absent site and erase the $i$ included sites from all others. Conditional on the branch, the unqueried sites form a uniform independent set in this residual hypergraph. The absent site together with a residual cover in the remaining absent sites covers all original edges. Thus $M$ costs at most one plus the residual minimum. Since $g_h\ge0$, applying induction and dividing by $z^v$ gives at most
$$
 \frac{e^{g_h(\theta)}}{z}\sum_i w_i(e^\theta/z)^i.
$$
For a prefix law of length $j$ this is
$$
 e^{g_h(\theta)}\frac{S_j(p)}{z S_j(1/2)}
 = e^{g_h(\theta)}\frac{1-p^j}{1-2^{-j}}\le1.
$$
Indeed $S_j(p)/S_j(1/2)$ is a weighted average of $(2p)^i$ over the prefix, so it increases weakly up to $j=h$. This proves (4).

Moreover $g_h'(\theta)=h p^h/S_h(p)$ is nondecreasing by division by $p^h$, so $g_h(\theta)\ge h\theta/(2(2^h-1))$. Equality in (4) on a single edge shows that this linear slope cannot be improved in that auxiliary inequality near zero.

Now condition on $X$ and on $B=Y\setminus X$. The union $W=X\cup B$ is fixed. The intersection is a uniform independent set on $X$ subject to the constraints $E\cap X$ for edges $E$ in $W$. Every such constraint is nonempty since $B$ is independent and has size at most $k-1$ since $X$ is independent. In (4) the cover number $M$ is now $T_X$, the minimum number of sites of $X\setminus Y$ needed to hit the edges of $W$. Applying (4) with $h=k-1$ and averaging gives
$$
 \mathbb E e^{\theta(D+aT_X/2)}\le\mathbb E z^{|X|}=Z(z)/F,
 \tag{5}
$$
where $Z$ is the polynomial of all independent sets. Since $T_X\ge T$, this also applies to the ordinary cover number.

## 2. A strict correction from bounded edge sizes

We use the interpolation inequality of [the union note, Sections 1–2](union.md). Write $p=z/(1+z)$, $x=\ln(1+z)$ and
$$
 f(x)=\ln(1+p+\cdots+p^{k-1}),\qquad p=1-e^{-x}.
$$
Comparing $1/2$ with $p\ge1/2$ in that inequality gives
$$
 \ln Z(z)\le rx+\Delta\ln 2\,\frac{f(x)}{f(\ln 2)}.
$$
Since $f(x)=x+\ln(1-p^k)$,
$$
 f'(x)=1-\frac{k p^{k-1}}{1+p+\cdots+p^{k-1}}.
$$
The fraction is strictly increasing with $p$ by division by $p^{k-1}$. Thus $f$ is strictly concave with $f(0)=0$, so $f'(\ln 2)< f(\ln 2)/\ln 2$. This gives the claimed positivity of $b$. The tangent at $\ln 2$ now gives
$$
 \ln(Z(z)/F)\le (H-4b\Delta)(x-\ln 2).
$$
Here $x-\ln 2=\ln((3+e^\theta)/4)\ge\theta/4$ by convexity. This and (5) yield (1). The last logarithm is at most $\theta/4+\theta^2/8$, since its second derivative is at most $1/4$. Apply Markov's inequality at $\theta=4u/H$ to prove (2).

## 3. A stronger bound using two disjoint covers

Write $T_X$ and $T_Y$ for the minimum sizes of covers of the edges in $W$ using only sites in $X\setminus Y$ and only sites in $Y\setminus X$, respectively. Both exist because neither sample contains an edge. In (1) and (2) we may replace $T$ by any one of
$$
 T_X,\qquad T_Y,\qquad (T_X+T_Y)/2.
 \tag{6}
$$
In particular, for progressions the last expression is at least
$$
 \sum_{C\text{ nontrivial}}\sqrt{\frac{|C|}{k\binom{k}{2}}}.
 \tag{7}
$$
Indeed, the two minimum covers restrict to disjoint covers on every component. If their sizes on $C$ are $u,v$, every edge contains one of the $uv$ pairs. A given pair occurs in at most $\binom{k}{2}$ progressions by specifying its positions. Every vertex of $C$ lies in an edge, so $|C|\le k\binom{k}{2}uv$. Sum the arithmetic-geometric mean inequality. This gives a degree-independent penalty even when large components have small ordinary covers.

For (6), inequality (5) already gives the result for $T_X$, and symmetry gives it for $T_Y$. Cauchy–Schwarz applied to the two exponential moments gives the assertion for their average.

## 4. From overlap to compatibility and back

When $b\Delta>v$, (2) with $u=b\Delta-v$ gives $p_v\le e^{-2(b\Delta-v)^2/H}$. The resulting bound $b\Delta\le v+\sqrt{(H/2)\ln(1/p_v)}$ also holds if $b\Delta\le v$. Both samples may lie inside one fixed maximum set, so $P_0\ge 2^{-2\Delta}$, giving (3), interpreted as vacuous if $p_v=0$.

For the converse, the [union inequality, Section 3](union.md) gives $-\log_2 P_0\ge c_k\Delta$ with $c_k>0$. If $\Delta=o(H)$, both samples lie inside a fixed maximum set with probability $2^{-2\Delta}$. Conditional on this, $D$ is binomial with parameters $r,1/4$. The single value $\lceil H/4\rceil=r/4+o(r)$ has probability $2^{-o(r)}$ by Stirling's formula. This proves the equivalence including the exact real threshold.

For context, [Morris, Ortega and Rué](https://arxiv.org/abs/2607.17746) give the constant-factor counting exponent at all lengths. The [Pollard and OpenAI Codex preprint](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) reports the sharp exponent off a set of logarithmic density zero. The inequality here uses no assumption on neighboring lengths. Priority has not been established.
