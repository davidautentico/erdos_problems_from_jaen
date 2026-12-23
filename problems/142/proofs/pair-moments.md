# The leading coefficient of a repeated-step count

David Rosa · 23 December 2026 · AI-assisted research with Codex

Use [the full interval sampling experiment](pair-partitions.md) with $p=n^{-a}$ for fixed $0<a<1/2$. Let $T_{d,j}$ count subsets of $[n]$ having exactly $j$ progressions, all disjoint and of step $d$. Let $K=\binom k2$. For a fixed integer $j\ge1$ we compare $T_{d,j}$ to the factorial moments of the number $J_d$ of isolated pairs tagged by step $d$.

## 1. A coefficient involving no masks

Let $W_{d,j}$ count configurations consisting of $Z\subseteq[n]$ and an unordered matching of $j$ pairs of its sites. Count a configuration once regardless of label multiplicity. Require that

* every progression in $Z$ contains a whole marked pair and no other marked sites,
* each marked pair belongs to some progression of step $d$ in $Z$.

Uniformly in $d$, for every $B>0$ and $0<\epsilon<a$,
$$
 0\le \frac{W_{d,j}}F-
 \frac{\mathbb E\binom{J_d}j}{(3p^2)^j}
 \le O_{k,j,a,B,\epsilon}(n^{-a+\epsilon})\frac{W_{d,j}}F+n^{-B}
 \tag{1}
$$
for large $n$. There are constants $b_k,C_k$ depending only on $k$ such that
$$
 K^j T_{d,j}\le W_{d,j}
 \le C_k^j\sum_{i=\lceil j/b_k\rceil}^j T_{d,i}.
 \tag{2}
$$
The second display holds also for growing $j$. For any modulus $q$ of [the arithmetic partition bound](pair-partitions.md) we have the simultaneous constraint
$$
 \sum_{d:q\nmid d}\sum_{j\ge1}K^{-j}W_{d,j}
 \le (k-1)F(2^{A_q}-1).
 \tag{3}
$$
This compares indices of all orders to one product of counts on shorter intervals. No individual term is asserted to be asymptotically small at arbitrary lengths.

In fact $3^j W_{d,j}/F$ is exactly the coefficient of $p^{2j}$ in the factorial moment written with the binomial normalization above. Only masks of size $2j$ can contribute to this coefficient. With precisely the marked endpoints hidden every configuration counted by $W_{d,j}$ gives $3^j$ inputs whose surviving constraints are the indicated pairs, as each violated progression in $Z$ uses exactly one pair and no other marked sites.

**Proof of (1).** The filling operation in [the partition proof, Section 1](pair-partitions.md) takes any $j$ marked components counted on the left of the moment calculation to a configuration counted by $W_{d,j}$. Conversely each such configuration yields exactly $3^j$ free input rows by giving each pair any proper word. Specifying the input and the marking recovers $Z$ by filling. The probability of hiding all marked sites is $p^{2j}$, proving the upper bound on the moment.

For the other direction, use the graph $L$ on $O_h(X)$ in [Section 4 of the repetition proof](pair-repetition.md), taking $h\ge K$ sufficiently large. Every marked site is in $O_K(X)$ since every witness on inserting it contains its partner. Every marked pair is an edge of $L$, because a labeling progression uses only the pair and occupied sites. Except on a fraction smaller than every inverse polynomial of inputs, $L$ has maximum degree at most $n^{\epsilon/2}$. The normalized contribution lost by discarding these inputs is smaller than every inverse polynomial since an input has at most $n^{2j}$ possible markings.

Given a remaining input and marking require all marked sites hidden. Conditional on this, the probability of hiding any unmarked neighbor of a marked site in $L$ is at most $2jpn^{\epsilon/2}$. The additional probability of failure of $O_0(X\setminus S)\subseteq O_h(X)$ is at most $p^{-2j}n^{-B'}$ for any desired fixed $B'$ by increasing $h$ before the argument. This is the uniform mask bound of that same section. Outside both errors, each labeling progression still has all terms outside its marked pair visible and present. Each marked endpoint separately is insertable into the visible set, since a violation using just that endpoint and visible ones would contradict the marking rule for $Z$. Any surviving constraint meeting a marked site uses only marked hidden sites, by the neighborhood condition. It therefore comes from a progression contained in $Z$, so uses just the one pair as hidden sites. This proves isolation, including when there are extra progressions on the same pair. Summing and taking $B'$ sufficiently large proves (1).

## 2. Comparing with disjoint defects

The lower bound of (2) follows by choosing any two sites of each of the $j$ disjoint progressions. For the other direction select one step-$d$ labeling progression $P$ per marked pair by a fixed rule. These representatives are distinct. With each possible step-$d$ progression $P$ associate the region $C(P)$ consisting of all sites on progressions through any two sites of $P$. It includes $P$ and has bounded size in terms of $k$.

Join two possible step-$d$ representatives if their regions intersect. This graph has degree bounded solely in terms of $k$, **uniformly in $d$**. In fact for a representative starting at $x$ every site in its region has the form $x+ud$ with $u$ from a fixed finite set of rational numbers. Two positions in each of two progressions determine these offsets. Thus a common site allows only boundedly many relative translations. Write $b_k$ for a bound on the closed neighborhood size.

Take a deterministic maximal independent subcollection of the $j$ representatives, of size $i\ge\lceil j/b_k\rceil$. For the discarded pairs erase both marked sites. For each retained pair erase every site outside its representative lying in any other progression of $Z$ through that pair. These latter sites lie in its region. No retained representative is damaged, by the marking rule and disjointness of retained regions. No other progression survives, so the resulting set is counted by $T_{d,i}$.

This output gives the retained representatives. All original representatives belong to the union of their closed graph neighborhoods, of size at most $b_k i$. Listing the selected subset costs at most $2^{b_k i}$ choices and identifying their marked pairs costs at most $K^j$. The bits on the union of the original regions cost at most $2^{O_k(j)}$ further choices and restore $Z$. This proves (2).

For (3), each marking counted for $q\nmid d$ has every marked pair crossing the partition into residues modulo $q$. Thus $Z$ is internally free in every class but is not free globally. For each $Z$ the sum of $K^{-j}$ over possible distinct markings is at most one by the branching argument of [the partition proof](pair-partitions.md). A given marking is counted for at most $k-1$ different steps, using the distance of any one pair. This proves (3).

## 3. A conditional test for exceptions

For any fixed $a$, if at one fixed order $j$ one could show
$$
 \sum_d\sum_{i=\lceil j/b_k\rceil}^j T_{d,i}=o(n^{2aj}F),
$$
then by (1)–(2) the probability of any $J_d\ge j$ would tend to zero. This uses only $\mathbb E\binom{J_d}j\le (3p^2)^jW_{d,j}/F$, which holds for every $n$ and $0<p<1$. A test of this form for every $a$ would give the polynomial deletion bound by [the sparse restriction theorem](hidden-pairs.md). Controlling these counts directly or using (3) at sufficiently many moduli remains open. Moment upper bounds are sufficient here and can be more demanding than the lower-tail criterion of [the repetition proof](pair-repetition.md).
