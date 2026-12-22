# What a prescribed-step peak forces on the full interval

David Rosa · 22 December 2026 · AI-assisted research with Codex

Use $F,H,r,X,T_{d,j}$ from the [disjoint-step note](disjoint-steps.md). Set $g_d=G_d/F$, and let $K=\binom k2$. Here there are **no** deficit or plateau hypotheses. We give an inverse count for interactions between nearly complete parallel progressions. A finite check is in [run_conflicts.py](../code/run_conflicts.py).

## 1. Conditional counts and an exact identity

Write $P_a=\{a,a+d,\ldots,a+(k-1)d\}\subseteq[n]$ at a fixed positive step $d$. For any one such progression, its contribution to $g_d$ is $1/(2^k-1)$ times the probability that the exterior $X\setminus P_a$ permits every proper subset of $P_a$. Indeed, an exterior with this property admits exactly $2^k-1$ free fillings, and the full filling has exactly one progression. The latter follows since any other progression uses a proper subset of $P_a$. Conversely a full filling with just this progression admits all those free fillings. This counts exteriors with their actual probabilities.

For free $X$, let $V_d(X)$ consist of absent starts $a$ where insertion creates just $P_a$. The $P_a$ for $a\in V_d$ are pairwise disjoint, since otherwise the later start is already present. Write $v_d=|V_d|$. A conflict is a minimal subset $B\subseteq V_d$ for which $X\cup B$ contains a progression other than the $P_a$ for $a\in B$. Let $m_d$ count these conflicts. Every extra progression for such a minimal $B$ contains all of $B$. Thus $2\le |B|\le k-1$, since a progression entirely of starts would translate by $d$ into $X$.

For every $j$, the expected number of $j$-subsets of $V_d$ containing no conflict is exactly $T_{d,j}/F$. Insert the selected starts. The inverse deletes the first term of each of the $j$ disjoint progressions. In particular $\mathbb E v_d=g_d$. Let $s$ be the maximum size of a subset containing no conflict, for this $X,d$, and $b_d=\mathbb E s$. Then
$$
 T_{d,j}/F\ge\binom{\lfloor b_d\rfloor}j,\qquad
 \sum_{j\ge0}T_{d,j}z^j/F\ge(1+z)^{b_d}\qquad(z\ge0)
 \tag{1}
$$
by counting subsets of one maximum choice and using convexity as in the companion note.

## 2. A bound for the cost of conflicts

Let $R_d(X)$ count absent starts $a$ for which insertion produces $P_a$ and between one and $K$ **other** progressions. Put $D_d=g_d+c_k\mathbb E R_d$ with
$$
 c_3=1,\qquad c_k=2^{k-1}-2\quad(k\ge4).
$$
We claim
$$
 2\mathbb E m_d\le c_k\mathbb E R_d,\qquad
 g_d^2\le b_d D_d,\qquad
 D_d\le c_k\min(r,n-(k-1)d),\qquad
 \sum_d D_d\le c_k(K+1)n.
 \tag{2}
$$
Sum only over feasible steps. Thus a family of steps cannot each use the entire error allowance. In particular with $L_d=\log_2(\sum_j T_{d,j}/F)$,
$$
 \sum_d g_d^2/L_d\le c_k(K+1)n.
$$
Here $L_d>0$ since a single progression by itself contributes to $T_{d,1}$. For every $k$ we have the two-progression test
$$
 g_d^2\le 2T_{d,2}/F+D_d.
 \tag{3}
$$

**Reconstruction.** Mark a conflict $B$ and one root $a\in B$. In $X\cup B$ choose the first extra progression in a fixed total order $Q$. For each $b\in B\setminus\{a\}$ delete the first point of $P_b$ outside $Q$, and fill all these starts $b$, leaving $a$ absent. Call the result $Y$. The deletions exist since $Q\ne P_b$, and are of occupied sites since $b\in Q$. The set $Y$ is free by minimality and disjointness. Inserting $a$ now makes $P_a$ and $Q$. Every other progression besides $P_a$ made by that insertion contains all of $B$, hence the number besides $P_a$ is at most $K$ by fixing two points. Thus $a$ contributes to $R_d(Y)$.

Given $Y,a,d$, we recover $Q$ as the first progression besides $P_a$ on inserting $a$. Indeed no new extra progression was introduced by the deletions and $Q$ survived. There are at most $2^{k-1}-2$ possible nonempty proper subsets $B\setminus\{a\}$ of $Q\setminus\{a\}$. Each determines the deleted points and the input.

For triples $B=\{a,b\}$ and the only possible extra progression has $a,b$ as its extremes. Indeed if the third point were $2b-a$, then $a+2d,b+d,2b-a$ would form a triple already in $X$. These are distinct since $b-a=d$ would contradict disjointness. The case $2a-b$ is symmetric. Thus $Q$ determines $b$ uniquely. Counting marked roots proves the first inequality in (2).

Choose one pair in each conflict and form a simple graph from the chosen pairs. An independent set avoids all conflicts. Taking vertices preceding all their neighbors in a uniform random ordering and using Cauchy–Schwarz gives
$s\ge v_d^2/(v_d+2m_d)$, with zero used for an empty graph on no vertices. A second Cauchy–Schwarz after expectation gives the second inequality in (2). For all $k$, $T_{d,2}/F\ge\mathbb E[\binom{v_d}2-m_d]$ since only conflicts of size two matter here. This proves (3).

Finally $v_d+R_d\le\min(|X|,n-(k-1)d)$ by mapping the start to its second term. Across all steps a site counted at least once has at most $K+1$ insertion witnesses in total and each determines just one step. This proves the last two bounds. Equation (1) gives $L_d\ge b_d$.

## 3. Geometry specific to triples

For triples the conflict graph has an edge precisely when the two starts have an integer midpoint in $X$. Every clique is a Sidon set, meaning unordered pairs including repetitions have different sums. A repeated summand on one side of an equality between different pairs would put a start at a midpoint in $X$. Otherwise four distinct starts satisfy $a+b=c+e$. The midpoints of $(a,c),(a,b),(b,e)$ lie in $X$ and form a nonconstant triple, impossible. In particular a clique of size $h$ has $\binom h2$ distinct positive differences at most $n-2d-1$. Any two distinct vertices in it have the same parity, so even the bound $\binom h2\le\lfloor(n-2d-1)/2\rfloor$ holds.

## 4. Every large set of holes has many compatible pairs

Here we replace the error of order $r$ in (3) by a polylogarithmic error, at the price of a constant on the main term. More generally, there is $C=C(k)>1$ such that at every sufficiently large $n$, for all feasible steps and every integer $j\ge2$,
$$
 \boxed{\displaystyle
 g_d\le C^j\left((\ln n)^2+(T_{d,j}/F)^{1/j}\right).}
 \tag{4}
$$
In particular a peak at least $n^\delta$, for fixed $\delta>0$, forces $T_{d,j}/F\ge n^{\delta j/2}$ at the **same step** for all $2\le j\le c_{k,\delta}\ln n$, even without a plateau. It would suffice for the desired subpolynomial peak estimate to find, for each step, one order $2\le j=o(\ln n)$ with $T_{d,j}/F\le n^{o(j)}$, uniformly.

For any pair $x<y$ of sites let $W(x,y)$ be the union of the other points of all progressions through the pair. Call it a good pair if $W(x,y)\cap X=\varnothing$. This sufficient rule can discard some compatible pairs. It has a uniform density advantage on every sufficiently large vertex set, even ones chosen after seeing $X$.

**Density lemma.** With probability at least $1-n^{-3}$, every $S\subseteq[n]$ of size at least $C_0(\ln n)^2$ contains at least $p\binom{|S|}2/4$ good pairs, where $p=2^{-K(k-2)}$ and $C_0$ depends only on $k$.

For each $h$-set $U$ fix deterministically a largest subfamily of its pairs whose $W$ sets are mutually disjoint. Call the family size $l$. The uniform free law is stochastically dominated by independent fair bits. Indeed in any fixed exposure order each conditional inclusion probability is at most $1/2$ by deletion, so one can couple using common independent uniforms. For the fair bits the good-pair indicators on the fixed family are independent and have means at least $p$ since $|W|\le K(k-2)$. The event of too few good pairs is increasing in occupancy. Hence the chance of fewer than $pl/2$ good pairs in this family under the free law is at most $\exp(-pl/8)$ by the binomial lower-tail bound. With $h=\lceil C_1\ln n\rceil$, $C_1$ sufficiently large in terms of $k$, the union bound over all $U$ with $l\ge 3\binom h2/4$ costs at most $n^h\exp(-3p\binom h2/32)\le n^{-3}$. Only one family per $U$ is tested.

To pass to an arbitrary $S$ of size $s$, sample $h$ different sites uniformly without replacement, in order. Points of $W(x,y)$ have the form $(1-u)x+uy$ for $u$ from a fixed finite set of rational numbers different from zero and one, by specifying the three positions. Allow both orders of the pair. For distinct pairs, equality of two such expressions is a nontrivial linear equation on three or four sampled sites since a variable belonging to just one pair has nonzero coefficient. Conditioning on just the other two or three sites in that equation, the probability is at most $1/(s-3)$. The expected number of pairs of pairs with intersecting $W$ sets is therefore $O_k(h^4/s)$.

Deleting one **pair** per collision leaves a family with disjoint $W$ sets. When $s\ge C_0(\ln n)^2$ the expected number of collisions is at most $\binom h2/16$ for large enough $C_0$. With probability at least $3/4$ the maximum family has size at least $3\binom h2/4$, by Markov's inequality. Once $X$ satisfies the simultaneous bound, the expected proportion of good pairs in the sample is therefore at least $(3/4)(3/4)(p/2)\ge p/4$. This expectation equals the proportion in $S$. This last argument is deterministic given such an $X$, proving the lemma.

## 5. Selecting several starts

Work on the event in the density lemma and start with $S=V_d$, $v=|S|$. Among $s\ge C_0(\ln n)^2$ available vertices, at least $\rho s$ have at least $2\rho s$ good neighbors there, for a sufficiently small fixed $\rho>0$ depending only on $p$. Indeed the average degree is at least $p(s-1)/4$, and otherwise it is at most $3\rho s$.

Select any such vertex. Restrict to its good neighbors and discard all sites in $W(x,y)$ for any two already selected starts, including the latest. This costs at most $K(k-2)j^2$ sites at each of the first $j$ stages. Consequently if
$$
 v\ge v_0=\rho^{-j}\big(C_0(\ln n)^2+K(k-2)j^2/\rho\big),
$$
at each stage at least a $\rho$ fraction of the available set remains and there are at least $\rho$ times the current size choices for the next vertex. Any resulting $j$-set avoids all conflicts. An extra progression containing exactly two starts needs an occupied site of their $W$ set, impossible by goodness. One containing at least three has its third selected start discarded by its first two. Single insertions are clean by definition.

There are at least $\rho^{j(j+1)/2}v^j/j!$ such unordered choices. By Section 1 and Jensen,
$$
 (T_{d,j}/F)^{1/j}\ge
 \rho^{(j+1)/2}(j!)^{-1/j}\left(g_d-v_0-n^{-2}\right).
$$
Indeed, the contribution to $\mathbb E v_d$ from the bad event is at most $n\cdot n^{-3}$, and one can set the variable to zero there and below threshold before applying Jensen. Absorb the polynomial factors in $j$ into $C^j$ to obtain (4).

**Limit.** The density lemma controls interactions among potential insertions. It gives no upper estimate of the required size on $T_{d,j}$. Also, excluding the plateaux in the companion note would still allow simultaneous sharp drops at shorter ratios. Both the all-length counting question and the original asymptotic in Erdős #142 remain unresolved.
