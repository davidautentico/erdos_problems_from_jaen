# Samples with a unique maximal extension

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Call a subset of $[n]$ free if it contains no nonconstant $k$-term arithmetic progression. Write $F$ for their number, $H=\log_2 F$, $r$ for their maximum size, and $\Delta=H-r$. For a uniform free set $X$ put
$$
 O(X)=\{i\in[n]:X\cup\{i\}\text{ is free}\},\qquad
 \Phi(X)=\max_{d\ge1}M_{d,0}(X),
$$
where $M_{d,0}$ counts increasing progressions of length $k$ and step $d$ contained in $O(X)$. This includes occupied sites among the available sites. The union of the inclusion-maximal free extensions of $X$ equals $O(X)$, by extending each one-point addition. Thus $\Phi=0$ means exactly that the maximal extension is unique.

We prove the following two lower bounds, writing all logs in bits. For any positive integer $s$,
$$
 \Pr(\Phi<ks)\ \ge\ 2^{-\Delta}\left(1-\frac{2^\Delta-1}{2^s-1}\right).
 \tag{1}
$$
In addition, with the exponent interpreted continuously at zero,
$$
 \Pr(\Phi=0)\ \ge\ 2^{-C_k\Delta\log(2H/\Delta)}.
 \tag{2}
$$
In particular (1) gives a polynomial fraction with $\Phi<n^\delta$ for every fixed $\delta>0$ if $\Delta=O(\log n)$, by taking $s=\lfloor n^\delta/k\rfloor$. We do not know that hypothesis for intervals. Bound (2) gives probability $2^{-o(H)}$ whenever $\Delta=o(H)$. The [converse](exponential-plateau.md) also holds.

## 1. Adding sites outside a maximum set

Fix a free $A$ of size $r$. For each $Y\subseteq A$ greedily add sites of $[n]\setminus A$ in increasing order while preserving freeness. Write $Z(Y)$ for the added set. Every site outside $A\cup Z(Y)$ is blocked by $Y\cup Z(Y)$, since a progression witnessing a rejection persists. The sets $Y\cup Z'$ with $Z'\subseteq Z(Y)$ are free. Intersection with $A$ recovers $Y$, and set difference from $A$ recovers $Z'$. For uniform $Y\subseteq A$ this gives
$$
 \mathbb E 2^{|Z(Y)|}\le 2^\Delta .
$$
Apply Markov's inequality to $2^{|Z(Y)|}-1$. The map $Y\mapsto Y\cup Z(Y)$ is injective. Every available progression there must meet $Z(Y)$ since $A$ is free, and a site lies on at most $k$ progressions of any fixed step. This proves (1). The same lower bound holds with the joint requirement that there be fewer than $s$ disjoint available progressions, since each must use a different point of $Z(Y)$.

If $0\le\Delta\le1/2$, taking just the sets with $Z(Y)=\varnothing$ gives $\Pr(\Phi=0)\ge 2^{1-\Delta}-1$. Its negative log is $O(\Delta)$ on this range. Henceforth take $\Delta>1/2$.

## 2. Selecting one outside set

Let $s=\lceil\Delta+1\rceil$. At least half the $Y$ have $|Z(Y)|\le s$. For $s\ge r$ the one sample $X=A$ proves (2), since then $H\le 2\Delta+2$. Otherwise there are at most
$$
 2^{C_k s\log(2r/s)}
$$
possible free outside sets of size at most $s$. Indeed run the [interval decision tree, Sections 1–2](one-progression.md) on such a set at $L=(2r/s)^2$. Uniformly for large $n$, the leaf index costs $O_k(r\log(2L)/\sqrt L)$ bits. Within a leaf there are $O_k(r\sqrt L)$ free coordinates. Each sparse candidate uses at most $s$ of them. Bounding the binomial sum up to $s$ on $\lceil C_k r^2/s\rceil$ coordinates with $C_k\ge2$ gives the stated cost. Enlarging constants covers the finitely many smaller intervals.

Fix a single $Z$ such that
$$
 \mathcal G=\{Y\subseteq A: Z(Y)=Z\},\qquad
 |\mathcal G|\ge 2^{r-b},\qquad b=O_k(\Delta\log(2H/\Delta)).
$$
We can take $b\ge1$ by the preceding count and $s\le 5\Delta$. The next step uses all of $\mathcal G$ to find many sets with a common maximal extension.

## 3. Fixing a small number of coordinates

On the coordinates of $A$ forbid every set $P\setminus Z$ for a progression $P\subseteq A\cup Z$. These constraints are nonempty and of size at most $k-1$, since $Z$ and $A$ are each free. All members of $\mathcal G$ avoid them.

Suppose $u$ coordinates remain unfixed with at least $2^{u-b}$ retained assignments. In the current constraints drop any edge touching a fixed zero and erase all fixed ones. There is no empty constraint. A maximal disjoint collection of $h$ residual constraints gives
$$
 2^{-b}\le(1-2^{-(k-1)})^h
$$
by sampling fair independent bits on the remaining coordinates. Fix the union of this collection, of size $v=O_k(b)$, to a most frequent pattern among the retained assignments. There are still at least $2^{u-v-b}$ assignments, and every surviving constraint has lost at least one site by maximality. After at most $k-1$ rounds no constraint remains.

Write $C$ for all fixed coordinates, $I\subseteq C$ for the ones, $U=A\setminus C$. Then $|C|=O_k(b)$, $I\cup U\cup Z$ is free, and at least $2^{r-|C|-b}$ members of $\mathcal G$ match this pattern.

## 4. Forcing uniqueness

Extend $I\cup U\cup Z$ to any maximal free set $B$. Each retained $Y\cup Z$ is contained in $B$ and blocks every site outside $A\cup Z$. Hence $B\subseteq A\cup Z$. For each $c\in C\setminus B$ select a progression in $B\cup\{c\}$ and collect its other sites into a common set $R\subseteq B$. We have $|R|\le(k-1)|C|$.

For each retained $Y$ take $X=Y\cup Z\cup R$. All sites of $B$ are available, all sites outside $A\cup Z$ are still blocked, and $R$ blocks the remaining sites of $C\setminus B$. Thus $O(X)=B$. Each image loses at most $|R|$ bits of $Y$, giving at least $2^{r-|C|-b-|R|}$ distinct samples. Division by $F$ proves (2).

The proof uses the full interval only for counting sparse sets in Section 2. The elementary count on arbitrary ground sets would introduce $n$ in place of $H$ inside the logarithm. This distinction matters when the deficit tends to zero as a fraction of $H$ arbitrarily slowly.

## 5. Using many supports instead of a single maximum

For an integer $t\ge0$, let $C_t$ be the smallest number of free sets needed to reproduce **every trace** on every $S\subseteq[n]$ with at most $t$ progressions of each step. That is, for each such $S$ and each free $Y\subseteq S$, some member $W$ of the chosen family must satisfy $W\cap S=Y$. The same family serves all supports. This definition involves no available-site statistic.

For any positive integer $s$ we have
$$
 \Pr(\Phi\le t)\ \le\ C_t/F\ \le\
 \Pr(\Phi\le t+k(s-1))+(1+n\ln 3)2^{-s}.
 \tag{3}
$$
Indeed, a sample with $\Phi\le t$ is the only way to reproduce the trace $X$ on $S=O(X)$. Any free superset of $X$ is contained in $S$. This proves the first inequality.

For the other direction include all samples with $\Phi\le t+k(s-1)$. Fix a test $(S,Y)$ and call the free sets realizing its trace its fiber. If this fiber has fewer than $2^s$ members, extend $Y$ greedily outside $S$ to $W=Y\cup Z$. Then $|Z|<s$ since all subsets of $Z$ work. As in Section 1, $O(W)\subseteq S\cup Z$ and $\Phi(W)\le t+k|Z|$. Thus the chosen family already handles all small fibers.

If there are larger fibers, take $\lceil n\ln(3)F/2^s\rceil$ further independent uniform samples. Each large fiber is missed with probability strictly below $3^{-n}$ since its mass is at least $2^s/F$. There are at most $3^n$ tests, by labeling sites outside $S$, inside $Y$, or in $S\setminus Y$. Hence a successful choice exists. Rounding costs at most $F/2^s$ since a large fiber exists. This proves (3).

Consequently the following two all-length assertions are equivalent.

* For each fixed $\delta>0$, $\Pr(\Phi<n^\delta)\ge n^{-O_{k,\delta}(1)}$.
* For each fixed $\delta>0$, $C_{\lfloor n^\delta\rfloor}\ge F/n^{O_{k,\delta}(1)}$.

Use the left inequality directly. In reverse apply the second assertion at exponent $\delta/2$, and use $s=\lceil(\log_2 n)^2\rceil$ in the right inequality. The error is smaller than every inverse polynomial and the enlarged threshold is below $n^\delta$ for large $n$. We have no proof of the required lower bound on $C_t$. One support gives $C_t\ge F(S)$ where $F(S)$ counts the free subsets of $S$, since their traces are distinct. Taking a maximum free set yields only $2^r$, the loss seen in Section 1.
