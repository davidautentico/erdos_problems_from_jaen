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
 a=-\log_2(1-2^{1-k}),\qquad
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

## 1. Conditional entropy available on the intersection

For a nonempty downwards closed family $\mathcal A$, let $Z_{\mathcal A}(z)=\sum_{A\in\mathcal A}z^{|A|}$. For $z\ge1$,
$$
 Z_{\mathcal A}(z)\le |\mathcal A|^{\log_2(1+z)}.
$$
To see this, split on a coordinate with absence and presence branch sizes $m\ge l$. For $c=\log_2(1+z)\ge1$, induction on the number of coordinates gives at most $m^c+z l^c\le(m+l)^c$. For $l>0$ the difference $(m+l)^c-m^c$ increases weakly with $m$ and equals $z l^c$ at $m=l$. Empty branches contribute zero and the claim is immediate on zero coordinates.

Condition now on $X$ and on $B=Y\setminus X$. The union $W=X\cup B$ is fixed. The intersection is uniform on the family $\mathcal A$ of subsets of $X$ avoiding all residual edges $E\cap X$ for edges $E$ in $W$. Every such constraint is nonempty because $B$ is independent, and has size at most $k-1$ because $X$ is independent. A cover of the residual edges covers all the original edges of $W$. Thus by the [elementary avoidance estimate](union-components.md), applied to a fair random subset of $X$,
$$
 |\mathcal A|\le 2^{|X|}(1-2^{1-k})^T=2^{|X|-aT}.
$$
Put $z=(1+e^\theta)/2$. The downwards closed family bound at $e^\theta$ gives
$$
 \mathbb E[e^{\theta D}\mid X,B]\le z^{|X|-aT}.
$$
Since $\ln z\ge\theta/2$, we obtain
$$
 \mathbb E e^{\theta(D+aT/2)}\le\mathbb E z^{|X|}=Z(z)/F,
 \tag{4}
$$
where $Z$ is the polynomial of all independent sets. The weaker version of (1) omitting $b\Delta$ already follows by applying the downwards closed family bound again at $z$.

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
Here $x-\ln 2=\ln((3+e^\theta)/4)\ge\theta/4$ by convexity. This and (4) yield (1). The last logarithm is at most $\theta/4+\theta^2/8$, since its second derivative is at most $1/4$. Apply Markov's inequality at $\theta=4u/H$ to prove (2).

## 3. A stronger bound using two disjoint covers

Write $T_X$ and $T_Y$ for the minimum sizes of covers of the edges in $W$ using only sites in $X\setminus Y$ and only sites in $Y\setminus X$, respectively. Both exist because neither sample contains an edge. In (1) and (2) we may replace $T$ by any one of
$$
 T_X,\qquad T_Y,\qquad (T_X+T_Y)/2.
 \tag{5}
$$
In particular, for progressions the last expression is at least
$$
 \sum_{C\text{ nontrivial}}\sqrt{\frac{|C|}{k\binom{k}{2}}}.
 \tag{6}
$$
Indeed, the two minimum covers restrict to disjoint covers on every component. If their sizes on $C$ are $u,v$, every edge contains one of the $uv$ pairs. A given pair occurs in at most $\binom{k}{2}$ progressions by specifying its positions. Every vertex of $C$ lies in an edge, so $|C|\le k\binom{k}{2}uv$. Sum the arithmetic-geometric mean inequality. This gives a degree-independent penalty even when large components have small ordinary covers.

**Proof of (5).** It suffices to strengthen (4) conditionally on $X,B$. Use the residual constraints on $X$ from Section 1. Put $h=k-1$, $p=e^\theta/(1+e^\theta)$, $d=-\ln(1-p^h)$ and $g=|X|-\log_2|\mathcal A|$. For each valid intersection $U$ reveal a deterministic uncovered residual edge up to its first absent point, discard edges containing that point and erase the revealed positive points from other edges. Repeat until there are no constraints. An empty edge signifies failure for an invalid input. The number $M$ of absences recorded on a valid input is at least $T_X$, since these points lie in $X\setminus Y$ and hit all the edges.

Under independent Bernoulli-$p$ bits the expectation of $e^{dM}$ on successful inputs, giving failed inputs weight zero, is at most one. Indeed each step finds an absent point with conditional probability at most $1-p^h=e^{-d}$. Induct on the number of unqueried points, using the bound one at termination. Conversion from Bernoulli weights to the uniform law on $\mathcal A$ now gives
$$
 \mathbb E[e^{\theta D+dM}\mid X,B]
 \le (1+e^\theta)^{|X|}/|\mathcal A|=z^{|X|}2^g.
$$
On the other hand Section 1 gives $\mathbb E[e^{\theta D}\mid X,B]\le z^{|X|-g}$. Interpolate by Hölder with weight $\alpha=\ln z/\ln(2z)$ on the first estimate and $1-\alpha$ on the second. The factors containing $g$ cancel and
$$
 \mathbb E[e^{\theta D+\alpha dM}\mid X,B]\le z^{|X|}.
$$
At $\theta=0$ the conclusion is immediate. For $\theta>0$ we have $\alpha d\ge a\ln z\ge a\theta/2$. In fact $\ln(2z)=-\ln(1-p)$ and $d/\ln(2z)$ is nondecreasing in $p$, with value $a$ at $p=1/2$. This follows from the concavity calculation of Section 2 with $h$ in place of $k$, since the ratio is one minus $f(x)/x$ at $x=-\ln(1-p)$. For $h=1$ the ratio is identically one. This proves (4) with $T_X$, hence (1). Symmetry gives $T_Y$, and Cauchy–Schwarz gives their average. The tail bound follows as before.

## 4. From overlap to compatibility and back

When $b\Delta>v$, (2) with $u=b\Delta-v$ gives $p_v\le e^{-2(b\Delta-v)^2/H}$. The resulting bound $b\Delta\le v+\sqrt{(H/2)\ln(1/p_v)}$ also holds if $b\Delta\le v$. Both samples may lie inside one fixed maximum set, so $P_0\ge 2^{-2\Delta}$, giving (3), interpreted as vacuous if $p_v=0$.

For the converse, the [union inequality, Section 3](union.md) gives $-\log_2 P_0\ge c_k\Delta$ with $c_k>0$. If $\Delta=o(H)$, both samples lie inside a fixed maximum set with probability $2^{-2\Delta}$. Conditional on this, $D$ is binomial with parameters $r,1/4$. The single value $\lceil H/4\rceil=r/4+o(r)$ has probability $2^{-o(r)}$ by Stirling's formula. This proves the equivalence including the exact real threshold.

For context, [Morris, Ortega and Rué](https://arxiv.org/abs/2607.17746) give the constant-factor counting exponent at all lengths. The [Pollard and OpenAI Codex preprint](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) reports the sharp exponent off a set of logarithmic density zero. The inequality here uses no assumption on neighboring lengths. Priority has not been established.
