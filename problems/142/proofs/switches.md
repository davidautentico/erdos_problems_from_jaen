# A one-set test for compatibility and a bound for large components

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Call a subset of $[n]$ free if it contains no nonconstant arithmetic progression of length $k$. Count each progression once in increasing order. Write $F$ for the number of free sets, $H=\log_2 F$, $r$ for the maximum size, and $\Delta=H-r$. Let $X,Y$ be independent uniform free sets. Write $P_0=\Pr(X\cup Y\text{ is free})$. All logs below are binary except $\ln$.

For a free set $X$, let $\sigma(X)$ be the largest size of a set $B\subseteq[n]\setminus X$ with the following properties.

* For each $v\in B$, adding $v$ to $X$ creates at least one progression. Some $f(v)\in X$ belongs to **every** progression created by that insertion.
* No progression in $X\cup B$ uses two or more points of $B$.

Call such a $B$ a family of simultaneous switches. The blockers $f(v)$ may repeat. The empty family is allowed and $B$ itself is free, so $0\le\sigma\le r$. Define
$$
J=-\log\mathbb E\,2^{-\sigma(X)}.
$$
This statistic involves just one sample. Neither a maximum set nor the tree used in the proof is needed to define it.

**Theorem.** For every fixed $L\ge2$ and all sufficiently large $n$,
$$
-\log P_0\le O_k(r\log(2L)/\sqrt L)+C_{k,L}J,\qquad
J\le\Delta+2\sqrt{r\Delta}.
\tag{1}
$$
In the first inequality an explicit choice of $C_{k,L}$ is given below. The same first bound applies if both samples must reach the same leaf and the compatibility test is restricted to any collection of components of each leaf, with $J$ computed using only switches on the selected vertices as specified in Section 2.

Thus along any sequence tending to infinity the following are equivalent.

1. $H\sim r$.
2. $-\log P_0=o(H)$.
3. $J=o(H)$.
4. For some integers $s=o(H)$, the probability of $\sigma(X)\le s$ is at least $2^{-o(H)}$.

This concerns the Cameron–Erdős counting question, a step toward Erdős #142. We have no all-scale proof of condition 4 or an explicit growth law for $r$. The constants in the component bound deteriorate as $L$ grows. The order of limits matters.

## 1. Thinning a maximum set

Fix any maximum free set $A$. Take $U$ uniform on its power set and delete each element of $U$ independently with probability $d$ to obtain $W$. Write $m=\mathbb E\sigma(U)$. For every $0\le d\le1$,
$$
H\ge r h_2((1-d)/2)+dm,
\tag{2}
$$
where $h_2$ is binary entropy in bits.

Indeed choose a maximizing $B$ and blockers for each $U$. Every point of $B$ is outside $A$, since inserting it creates a progression. Let $B'$ consist of the points whose blocker is deleted. Then $W\cup B'$ is free, since every progression in $U\cup B$ would require its unique inserted point and that point's blocker. Also $\mathbb E|B'|=dm$ by linearity. Add a uniform subset of $B'$ to $W$, using fresh randomness. From the resulting free set one can read off $W$ by intersecting with $A$. The remaining conditional entropy given $W$ is at least the conditional entropy given both $U$ and $W$, which is $\mathbb E|B'|$. The coordinates of $W$ in $A$ are independent with probability $(1-d)/2$. This proves (2).

The optimum in (2) gives $\Delta/r\ge\log((2^{m/r}+2^{-m/r})/2)$ by taking $d=(2^{2m/r}-1)/(2^{2m/r}+1)$. For a simpler estimate, $1-h_2((1-d)/2)\le d^2$ on $[0,1]$. Indeed its power series is $\sum_{j\ge1}d^{2j}/((2j)(2j-1)\ln 2)$, with positive coefficients summing to one by continuity. Set $d=m/(2r)$ to get $m\le2\sqrt{r\Delta}$. Since $\Pr(X\subseteq A)=2^{-\Delta}$, Jensen's inequality gives $\mathbb E2^{-\sigma(X)}\ge2^{-\Delta-m}$. This proves the second bound of (1). This direction holds for any finite hypergraph without empty edges, using the same definition for its forbidden edges. When $r=0$ the only independent set is empty and the bound on $J$ is trivial.

## 2. A bound inside arbitrary collections of components

Use the [decision tree, Sections 1–2](one-progression.md). It partitions the free sets into $N$ leaves with $\log N=O_k(r\log(2L)/\sqrt L)$. A leaf $T$ fixes some points present and some absent. Its remaining constraints are the original progressions avoiding fixed absences, with fixed presences removed. They all have sizes between 2 and $k$, and the degree counting every label is at most $D=\sum_{j=2}^k L^{j-1}$. Conditional on $T$, the free coordinates of $X$ are uniform among all valid completions.

For connectivity only, remove repeated constraints and strict supersets of other constraints. Connect two free coordinates if they appear in a common remaining constraint. In each leaf choose any collection of nontrivial components, for instance all those with more than $b$ vertices. Make the choice deterministically from the leaf. Write $V_T$ for the union of their vertices and $w_T=|V_T|$. Define $\sigma_*(X)$ by requiring $B$ and its blockers to lie in $V_T$ while still checking **all original progressions** in $X\cup B$. Put $J_*=-\log\mathbb E2^{-\sigma_*(X)}\le J$.

Let $P_*$ be the probability that $X,Y$ reach the same leaf and their union violates no minimal constraint of the selected components. If all nontrivial components are selected this event implies compatibility. We prove
$$
-\log P_*\le \log N+J_*/\gamma,
\qquad
\gamma=\frac{-\log(1-2^{-k^2D-1})}{k^4D^3}.
\tag{3}
$$

**Local patterns.** In one leaf, for every inclusion-minimal constraint $E$ on the selected vertices let $U_E$ be the union of all residual constraints meeting $E$, including redundant ones. It contains $E$ and has size at most $k^2D$. Take a maximal family of such $E$ with pairwise disjoint $U_E$. Each selected vertex belongs to a minimal constraint $E'$ whose $U_{E'}$ intersects a chosen $U_E$. Thus the vertex is within distance at most one of $U_E$ in the graph connecting sites in any raw residual constraint, or is another member of $E'$ at distance at most two. To count the vertices explicitly, $U_{E'}\cap U_E\ne\varnothing$ implies that some member of $E'$ lies among the at most $kD|U_E|$ sites in constraints meeting $U_E$. All of $E'$ then lies in one further such expansion. Consequently the family has at least $w_T/(k^4D^3)$ members.

For each chosen $E$ prescribe one $v_E\in E$. Fix the family and the prescriptions deterministically from the leaf before sampling the completion. Call the pattern successful if the free part of $X$ on $U_E$ is exactly $E\setminus\{v_E\}$. This pattern is valid given **any** outside configuration admitting a completion. Constraints meeting $E$ lie entirely inside $U_E$ and none is contained in the prescribed proper subset, by minimality. All other sites in $U_E$ are cleared. Its conditional probability is at least $p=2^{-k^2D}$. Disjoint neighborhoods mean this lower bound still holds conditional on the successes or failures of previous patterns.

All successful $v_E$ can be used simultaneously. A progression created by adding any of them has a residual constraint meeting its $E$, so lies on free sites within $U_E$. There the selected sites after insertion are exactly $E$. By minimality its residual constraint equals $E$, and at least one original label realizes it. No second inserted site occurs. Any other member of $E$ supplies the required blocker.

If $M$ patterns succeed in $a$ trials, then $\sigma_*\ge M$. Successive conditioning gives $\mathbb E[2^{-M}\mid T]\le(1-p/2)^a$, with no independence assumption. Therefore
$$
\mathbb E[2^{-\sigma_*}\mid T]\le 2^{-\gamma w_T}.
$$

**Summing the leaf probabilities.** Write $q_T=\Pr(X\text{ reaches }T)$. In each selected component on $t$ sites, a uniform completion leaves all $t$ sites empty with probability at least $2^{-t}$. The valid completions factor over the simplified components. It suffices that the first sample leave all selected sites empty. Thus
$$
P_*\ge\sum_T q_T^2 2^{-w_T}
\ge N^{-1}\left(\sum_T q_T 2^{-w_T/2}\right)^2
\ge N^{-1}\left(\sum_T q_T 2^{-\gamma w_T}\right)^{1/\gamma}
\ge N^{-1}2^{-J_*/\gamma}.
$$
Here we used Cauchy–Schwarz and then Jensen with exponent $1/(2\gamma)\ge1$. This proves (3). For all nontrivial components $P_0\ge P_*$, giving the first inequality of (1).

## 3. Limits and a consequence for exact progression counts

The [union inequality, Section 3](union.md) gives $c_k\Delta\le-\log P_0\le2\Delta$ for $c_k>0$, so conditions 1 and 2 are equivalent. Section 1 gives 1 implies 3. For 3 implies 2, divide (1) by $H\ge r$, first take a limsup at fixed $L$, and only then let $L$ tend to infinity. Finally
$$
2^{-s}\Pr(\sigma\le s)\le2^{-J}\le\Pr(\sigma\le s)+2^{-s-1}.
$$
Use $s=\lceil J\rceil$ for 3 implies 4. The reverse implication is immediate.

Suppose $H\ge(1+\varepsilon)r$ for a fixed $\varepsilon>0$. By (1) and the union inequality, choosing a sufficiently large fixed $L$ gives $J\ge c r$ with $c=c(k,\varepsilon)>0$. Thus $\Pr(\sigma\le cr/2)\le2^{-cr/2}$. The obstruction must occur for almost every free set.

Write $F_j$ for the number of sets with exactly $j$ progressions. There is a constant $a=a(k,\varepsilon)>0$ such that at every sufficiently large such $n$, simultaneously for $0\le j\le t=\lfloor ar\rfloor$,
$$
F_j\ge \tfrac12 F\binom tj 2^{-(k+kK^2)j},\qquad K=\binom k2.
\tag{4}
$$
For this assertion use the local patterns of Section 2 with all components selected. As above, the inequality $-\log P_0\le\log N+J_*/\gamma$ still holds with $J_*$ replaced by $-\log\mathbb E2^{-M}$, by the very same conditional bound. Thus for at least half the free sets there are at least $c'r$ successes for a constant $c'>0$.

For each successful $E$ choose one original progression $P_E$ having that residual constraint. Mark each fixed present point independently keep or discard with equal probabilities. Retain the success if all fixed points of $P_E$ are marked keep and all fixed points of other labels on $E$ outside $P_E$ are marked discard. Every label contains a specified pair from $E$, so there are at most $K$ labels, by the positions the pair can occupy. Each retention probability is at least $2^{-kK}$. Fix a marking retaining at least the expectation and keep a deterministic list of $t$ retained successes, with $a$ small enough.

Choose any $j$ of this list. Add the corresponding missing sites to $X$ and delete just the fixed points marked discard occurring in their labels. Before deletion all progressions are precisely the selected groups of labels, by the neighborhood argument. Every competing label differs from $P_E$ on the fixed points and loses at least one. None of the designated progressions loses a point, even when different groups use common fixed points. Thus exactly $j$ progressions survive.

The output reveals those $j$ progressions. For each, the inserted point is one of its $k$ points. Every deleted point belongs to an original progression sharing at least two points with a surviving one. There are at most $K^2$ such progressions per survivor, hence at most $kK^2j$ candidate points in total. Specifying insertions and deletions recovers $X$, and the insertions identify the choice from its deterministic list. This gives multiplicity at most $k^j 2^{kK^2j}$, sufficient for (4).

## 4. Scope

[Morris, Ortega and Rué](https://arxiv.org/abs/2607.17746) proved the constant-factor estimate for the exponent at all lengths. [Pollard and OpenAI Codex](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) stated the logarithmic-density-one result in November 2026. Our earlier [single-progression test](one-progression.md) gave a sufficient condition involving $F_1$ alone. The simultaneous test above is an equivalence, and (4) concerns a whole range of exact counts. Priority has not been established.
