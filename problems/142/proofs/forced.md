# Counting the conflicts left after individual exclusions

David Rosa · 22 December 2026 · AI-assisted research with Codex

Use the notation of the [overlap note](overlap.md). In particular $X,Y$ are independent uniform free sets for forbidden edges of sizes at most $k$, $D=|X\cap Y|$ and $W=X\cup Y$. Put $P=X\setminus Y$. For each edge $E$ in $W$ form the nonempty set $E\cap P$. Retain the distinct inclusion-minimal sets and let $m_j$ count those of size $j$. Their sizes are at most $k-1$ since $X$ is free.

The singleton constraints are the points $v\in P$ for which $Y\cup\{v\}$ is not free. Call their set $A_X$. For each $v\in A_X$, define
$$
 C_v=(X\cap Y)\cap
 \bigcap_{E\subseteq Y\cup\{v\},\ E\text{ forbidden}} E.
$$
This set has size at most $k-2$. Each edge in the intersection contains $v$ and a point outside $X$.

**Identity.** For integers $s\ge0$ and $1\le j\le k-1$,
$$
 j\,\mathbb E[m_j\mathbf1_{D\ge s}]
 =
 \mathbb E\left[\mathbf1_{D\ge s+j-1}
 \sum_{v\in A_X}\binom{|C_v|}{j-1}\right].
 \tag{1}
$$
This remains valid for each fixed $X$ and fixed $Y\setminus X$ of positive probability. In particular, if $T_X$ is the minimum number of points of $P$ needed to hit all edges in $W$, then for any nonempty overlap tail,
$$
 \mathbb E[|A_X|\mid D\ge s]\le
 \mathbb E[T_X\mid D\ge s]\le
 \frac{2^{k-1}-1}{k-1}\,\mathbb E[|A_X|\mid D\ge s].
 \tag{2}
$$

**Proof.** On the left of (1) mark one minimal constraint $J$ of size $j$ and one point $v\in J$. Add $S=J\setminus\{v\}$ to $Y$. This preserves freeness because any newly contained edge would have had a constraint strictly contained in $J$. Neither $X$, $W$ nor $Y\setminus X$ changes. Now $v$ is individually blocked. Every witness to this fact originally projected to a subset of $J$ and so projected to all of $J$ by minimality. Thus $S$ is a $(j-1)$-subset of the new $C_v$.

Conversely, from a pair on the right, a marked $v$ and a choice $S\subseteq C_v$ of size $j-1$, delete $S$ from $Y$. This yields a pair on the left with overlap at least $s$. Every original witness to blocking $v$ now projects to $S\cup\{v\}$. A constraint strictly inside this set would either miss $v$ and give a forbidden edge in $Y$ before deletion, or contain $v$ and come from a witness missing a member of $S$. Both are impossible. This is the inverse map. The pairs are uniform, including after conditioning as stated, so the identity follows.

Every singleton must be hit. One point per minimal constraint always suffices. Apply (1) and use
$$
 \sum_{j=1}^{k-1}\frac1j\binom{k-2}{j-1}=\frac{2^{k-1}-1}{k-1}
$$
to obtain (2). The upper bound is sharp for a fixed exterior when the residual hypergraph on $X$ consists of disjoint $(k-1)$-edges and $s=0$. Each such edge contributes one to $T_X$ for every valid choice on its sites. Exactly $k-1$ of its $2^{k-1}-1$ choices give an individual exclusion.

**Application to components.** For arithmetic progressions, after removing $A_X$ from $W$, every remaining progression contains some minimal projection of size at least two. A given such projection occurs inside at most $K=\binom{k}{2}$ progressions by specifying two of its points. Thus at most $K\sum_{j\ge2}m_j$ progressions remain. The expected total size of nontrivial components after this removal, conditional on $D\ge s$, is at most
$$
 kK\left(\frac{2^{k-1}-1}{k-1}-1\right)\mathbb E[|A_X|\mid D\ge s].
$$
In particular this controls large components without a maximum-degree assumption. A bound on the conditional number of individually excluded sites and the probability of the conditioning event are still needed.

For triples the extra cost $T_X-|A_X|$ is the minimum vertex cover size in the graph on $P\setminus A_X$ whose edges are pairs completing a triple with $Y$. At $n=28$, $s=5=\lceil(\log_2 F)/4\rceil$, there are 1,670,343,942 ordered pairs in the event. The [exact counts](../code/tail_covers.txt) give a mean of 1.890527 individual exclusions and 0.045484 extra deletions. The extra cost is positive on about 4.49% of the event. All decimal values are rounded. These data do not establish an asymptotic estimate.
