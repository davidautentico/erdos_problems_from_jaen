# Cutting large residual components by residue classes

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. A free set contains no nonconstant arithmetic progression of length $k$. Write $r(n)=r_k(n)$ and
$$
 Z_n(t)=\sum_{I\subseteq[n]\text{ free}}t^{|I|},\qquad H_t(n)=\log_2 Z_n(t).
$$
Here $Z_0(t)=1$ and $t$ is 1 or 3. Write $r=r(n)$. Let $P_0=Z_n(3)/Z_n(1)^2$, the probability that two independent uniform free sets have free union. These estimates concern the counting approach to Erdős #142.

Run the [decision tree, Sections 1–2](one-progression.md) at threshold $L\ge2$. Each leaf $T$ has $b_T$ sites fixed present and some fixed absent. Its remaining constraints are progressions avoiding all fixed absences, with the fixed presences removed. Keep distinct inclusion-minimal constraints. Their sizes lie between 2 and $k$, their maximum degree is at most $D=\sum_{j=2}^kL^{j-1}$, and their connected components include isolated free sites. Write $Z_T(t)$ for the polynomial on the free sites, counting valid completions without the fixed sites. Then
$$
 Z_n(t)=\sum_T t^{b_T}Z_T(t).
$$
A crucial feature is that the full subcubes described by the leaves are disjoint, even on invalid completions. No assumption on connectivity of the original arithmetic hypergraph is made.

## 1. Finite cutting inequality

For $2\le q\le n$, split the interval into residue classes modulo $q$, of lengths $n_1,\ldots,n_q$. Let
$$
 G_t(q,n)=\sum_{i=1}^q H_t(n_i)-H_t(n)\ge0.
$$
This is the log increase from ignoring progressions across classes. Within each leaf drop just those minimal constraints whose **free** sites meet at least two classes. Let $m_T$ count the dropped constraints and $R_T(t)$ be the resulting polynomial. Do not reinstate discarded supersets. Under the leaf law $\mu_t(T)=t^{b_T}Z_T(t)/Z_n(t)$,
$$
 \mathbb E_{\mu_t}2^{\gamma m_T}
 \le \mathbb E_{\mu_t}\frac{R_T(t)}{Z_T(t)}
 \le 2^{G_t(q,n)},
 \qquad
 \gamma=\frac{\log_2(1+4^{-k^2D})}{k^3D^3}.
 \tag{1}
$$

For the second inequality, any completion counted by $R_T$ avoids every original progression entirely in one class. If such a progression survived, its residual constraint would contain a minimal constraint, which would also be entirely in that class. By disjointness of the subcubes, summing the relaxed counts with the pin weights counts each set at most once. The full count ignoring crossings factors into $\prod_i Z_{n_i}(t)$. This proves the upper bound without charging for the number of leaves.

For the first inequality, let $U_E$ be the union of minimal constraints meeting a dropped constraint $E$, so $|U_E|\le k^2D$. Greedily choose a maximal family with disjoint $U_E$. Each chosen neighborhood intersects at most $k^3D^3$ neighborhoods, counting itself. Indeed every such other edge meets a constraint meeting $U_E$, and one can choose a site in $U_E$, an incident constraint, a site of that constraint and an incident edge. Thus at least $m_T/(k^3D^3)$ edges are chosen.

From any valid completion and any subfamily of the chosen edges, replace the contents of each of their neighborhoods by the corresponding whole edge. The violated minimal constraints are exactly the edges in this subfamily, by minimality and disjointness of neighborhoods. Thus the image is allowed in the relaxed count, and identifies the subfamily. For a fixed output and subfamily of size $j$, the sum of input weights is at most $(1+t)^{jk^2D}$ times its weight, by summing over all possible contents of those neighborhoods and using $t\ge1$. Consequently the relaxed weight is at least $Z_T(t)$ times $(1+4^{-k^2D})$ to the number of chosen edges. This proves (1).

In particular, for $u\ge0$,
$$
 \Pr_{\mu_t}(\gamma m_T\ge G_t(q,n)+u)\le 2^{-u}.
$$
Every component left by the cut lies in one residue class. Its size, even counting all free sites of its class, is at most
$$
 (kD+1)\,r(\lceil n/q\rceil).
 \tag{2}
$$
Indeed, the graph joining pairs in the **uncut** minimal constraints has maximum degree at most $kD$. Greedy coloring on free sites within the class gives an independent color class of at least the indicated fraction. A full progression of free sites would contain a minimal constraint, so this color class is progression-free. Rescaling the residue class proves (2).

## 2. A lower bound for compatibility using the fragments

Let $N$ be the number of leaves and put
$$
 P_{L,q}=\frac{\sum_T R_T(3)}{\sum_T R_T(1)^2}.
$$
This experiment draws two independent relaxed completions in a common leaf, weighting the leaf by the square of its relaxed count at 1. In a leaf the probability of a valid union of the free coordinates is a product over the remaining components. The experiment relaxes both the individual sets and the union. One has
$$
 -\log_2 P_0\le -\log_2 P_{L,q}+G_3(q,n)+\log_2 N.
 \tag{3}
$$
In fact $\sum_T R_T(3)\le 2^{G_3(q,n)}Z_n(3)$ by (1), dropping pin weights. Also $\sum_T R_T(1)^2\ge Z_n(1)^2/N$ by Cauchy–Schwarz. This proves (3). In the reverse direction
$$
 -\log_2 P_{L,q}\le -\log_2 P_0+2G_1(q,n)+(\max_T b_T)\log_2 3,
$$
by $\sum_T R_T(1)^2\le(\sum_T R_T(1))^2$ and $\sum_T R_T(3)\ge 3^{-\max b_T} Z_n(3)$.

For any sequence on which $G_1(q,n)+G_3(q,n)=o(r)$ for each fixed $q$, one may choose $L,q\to\infty$ sufficiently slowly so that every remaining component has size $o(r)$,
$$
 |\log_2 P_{L,q}-\log_2 P_0|=o(r),\qquad
 \mathbb E_{\mu_t}m_T=o(r)\quad(t=1,3).
$$
Indeed, fix $L$ first. For each fixed $q\ge4$ and large $n$, the base-$2\lceil n/q\rceil$ digit product gives $r\ge r(\lceil n/q\rceil)r(\lfloor q/4\rfloor)$, as in the [tree proof](one-progression.md). So the ratio in (2) to $r$ can be made arbitrarily small by choosing $q$ sufficiently large depending on $L$. Next take $n$ sufficiently large for both $G_t/r$ to be smaller than $\gamma/L$. Apply (1) with Jensen. The tree bounds $\log_2 N=O_k(r\log(2L)/\sqrt L)$ and $\max b_T=O_k(r/\sqrt L)$ allow a diagonal choice with $L\to\infty$. The tree estimates are uniform in $L$. Convergence of $G_t(q,n)/r$ is required only for each fixed $q$, with no uniform rate in $q$ or lower bound on $\gamma$ independent of $L$.

## 3. Counting exceptional dyadic intervals at fixed precision

For every fixed $\varepsilon>0$ one can fix $L$ and $q$ such that, except on $O_{k,\varepsilon}(\sqrt J)$ of the dyadic intervals $[2^j,2^{j+1})$ with $1\le j\le J$, the following hold simultaneously for **every** $n$ in the interval.

* Every remaining component has size at most $\varepsilon r$.
* The absolute change in the negative log probability is at most $\varepsilon r$.
* Under either $\mu_t$ the probability of dropping more than $\varepsilon r$ constraints is at most $2^{-c_{k,\varepsilon} r}$ for some $c_{k,\varepsilon}>0$.

It suffices by Sections 1–2 to choose first $L$, then $q$, then a small positive $\delta$ so that $G_t(q,n)\le\delta r$ for both $t$ suffices for all three conclusions. For example take $\delta<\gamma\varepsilon/2$ for the last one.

To prove the required exception count, $H_t$ is nondecreasing and subadditive by interval restriction. It satisfies
$$
 r(n)\le H_t(n)\le C_k r(n)
$$
by the tree bound for $H_1$ and $Z_n(3)\le 3^r Z_n(1)$. Write $h(n)=H_t(n)/n$ and $b_j=-\ln h(2^j)$. The $b_j$ are nondecreasing and $O_k(\sqrt{j+1})$ in absolute value by the [digit bound](counting-addendum.md). For integers $a\le b$ one has $h(b)\le(1+a/b)h(a)$ by blocking. Choose a fixed integer $s$ with $2^s>4q$. For $2^j\le n<2^{j+1}$ and $j$ sufficiently large, $n_i\ge 2^{j-1}/q$ and
$$
 1+G_t(q,n)/H_t(n)\le
 (1+2q\,2^{-s})(1+2^{1-s})\exp(b_{j+s}-b_{j-s}).
$$
Here the two blocking comparisons use $2^{j-s}\le n_i$ and $n\le2^{j+s}$. Increase $s$ so that the product of the two prefactors is below $1+\delta/(2C_k)$. Any violation $G_t>\delta r$ then forces $b_{j+s}-b_{j-s}$ above a fixed positive threshold. These increments sum to $O_{s,k}(\sqrt J)$ by telescoping, so only the claimed number of intervals can fail. Take the union for $t=1,3$.

This estimate controls fragmentation at fixed precision. It does **not** give that exception count for the sharp counting conjecture. Even after all components have size $o(r)$, their total log cost can still be linear, as the [separated blocks](union.md) demonstrate on an induced subset. For arbitrary lengths there is also no proof that the two $G_t$ are small at the required moduli. These two obstructions remain distinct.
