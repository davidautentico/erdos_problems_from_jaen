# How much of a trace cover can one support retain?

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. A free set contains no nonconstant increasing arithmetic progression of length $k$. Write $F(S)$ for the number of free subsets of $S\subseteq[n]$, $F=F([n])$, $H=\log_2 F$, and $r=r_k(n)$ for the largest free size. Put $e_d(S)$ equal to the number of such progressions in $S$ of step $d$. For integers $t\ge0$ define
$$
 \mathcal S_t=\{S:e_d(S)\le t\text{ for every }d\},\qquad
 A_t=\max_{S\in\mathcal S_t}\log_2 F(S).
$$
A test is a pair $(S,Y)$ with $S\in\mathcal S_t$ and $Y\subseteq S$ free. A free row $W$ realizes the test if $W\cap S=Y$. The minimum number of rows realizing all tests is $C_t$. Always
$$
 r=A_0\le A_t\le\log_2 C_t\le H.
$$
The middle inequality counts the traces on one support. This note gives a converse with a larger allowance per step and proves that a hypothetical exceptional plateau would force an exponential loss in the **entire** covering number.

## 1. A finite bound using multiple steps together

For a uniform free $X$, put $O(X)=\{i\in[n]:X\cup\{i\}\text{ is free}\}$. This includes $X$. For a set $D$ of feasible steps let $\nu_D(X)$ be the maximum size of a vertex-disjoint family of progressions in $O(X)$ with steps in $D$. Define
$$
 J_t(X)=\max_D\big(\nu_D(X)-t|D|\big).
$$
The empty choice contributes zero. The maximizing set of steps may vary with the sample. For every integer $h\ge1$,
$$
 \frac{C_t}{F}\le \Pr(J_t<h)+(1+n\ln 3)2^{-h}.
 \tag{1}
$$

To see this, group rows by trace on each tested support. Call a group a fiber. In any fiber of size below $2^h$, greedily extend its trace $Y$ by points outside $S$ to a free set $W=Y\cup Z$ maximal with respect to those additions. Then $|Z|<h$ since each subset of $Z$ gives a distinct row in the fiber. Moreover $O(W)\subseteq S\cup Z$. For **every** $D$, a disjoint family there has at most $t|D|$ progressions contained in $S$. Each other member uses a different point of $Z$. Thus $J_t(W)<h$. Include all such low-$J_t$ rows.

If any fibers of size at least $2^h$ remain, take $\lceil n\ln(3)F2^{-h}\rceil$ further independent uniform rows. Each such fiber is missed with probability strictly below $3^{-n}$ and there are at most $3^n$ tests. Rounding costs at most $F2^{-h}$ since a larger fiber exists. This proves (1).

This extends [the trace bound in Section 5](extension-cubes.md). The loss from an outside addition is paid just once across a disjoint family, even if the family uses many steps.

## 2. A converse to the single-support lower bound

For every $\varepsilon>0$ there exist $K=K(k,\varepsilon)\ge1$ and $c=c(k,\varepsilon)>0$ such that uniformly for all large $n$ and all integers $t\ge0$,
$$
 A_{\lceil Kt\rceil}\le(1-\varepsilon)H
 \quad\Longrightarrow\quad
 C_t\le 2^{(1-c)H}.
 \tag{2}
$$
In particular on any sequence of lengths
$$
 \log_2 C_0\sim H \quad\Longleftrightarrow\quad r\sim H.
 \tag{3}
$$
For each fixed $\delta>0$, if $\log_2 C_{\lfloor n^\delta\rfloor}\sim H$, then $A_{\lfloor n^{\delta'}\rfloor}\sim H$ for every $\delta'>\delta$. Thus requiring asymptotically full log size for every positive exponent is equivalent to requiring it on one deterministic support per length and exponent. The polynomial ratio $C_{\lfloor n^\delta\rfloor}\ge F/n^{O_{k,\delta}(1)}$ is stronger than asymptotically full log size.

**Proof.** Assume $0<\varepsilon<1$. Use the [interval decision tree, Sections 1–2](one-progression.md) with a fixed threshold $L$ so large that its number of leaves is at most $2^{\varepsilon H/4}$. It fixes coordinates to zero and one and leaves a set $V$ of undetermined coordinates. The remaining constraints are the original progressions avoiding fixed zeros, with fixed ones removed. They all have sizes between 2 and $k$ and degree at most $B=\sum_{j=2}^k L^{j-1}$, counting all original labels. Given the leaf, the completion is uniform among valid subsets of $V$.

The total probability of leaves with $\log_2 F(V)\le(1-\varepsilon/2)H$ is at most $2^{-\varepsilon H/4}$. This uses the upper bound $F(V)$ on the number of completions even in the presence of positive pins. Fix any other leaf. Let
$$
 D=\{d:e_d(V)>\lceil Kt\rceil\},\qquad m=\sum_{d\in D}e_d(V).
$$
Deleting one point from each of these $m$ progressions leaves a support in $\mathcal S_{\lceil Kt\rceil}$. The log count drops by at most $m$, since restriction to the remaining sites loses at most one bit per deleted site. Under the hypothesis of (2) we must have $m>\varepsilon H/2$.

For each of those $m$ progressions $P$ take $U_P$ to be the union of **all** residual constraints meeting $P$, including redundant ones. Since $P\subseteq V$, it is itself a constraint, and $P\subseteq U_P$, $|U_P|\le k^2 B$. At least $m/b$ neighborhoods can be taken pairwise disjoint, with $b=k^3B^3$. Indeed a neighborhood meeting $U_P$ can be specified by a site in $U_P$, a constraint through it, a site of that constraint and a progression through this last site. Select deterministically before sampling the completion.

As in [the disjoint availability argument](exponential-plateau.md), clearing $U_P$ is always allowed conditional on a feasible exterior. It makes every point of $P$ individually available because no residual constraint is a singleton. The probability of an empty neighborhood is at least $p=2^{-k^2B}$ even given the earlier outcomes, by disjointness. If $R$ counts successes, then $\nu_D\ge R$ and
$$
 \mathbb E[2^{-R}\mid\text{leaf}]\le(1-p/2)^{m/b}=2^{-\rho m},
 \qquad \rho=-\log_2(1-p/2)/b.
$$
Choose $K=4/\rho$. Then $t|D|\le m/K$, including when $t=0$. Except with conditional probability at most $2^{-\rho m/2}$, $R\ge\rho m/2$, so $J_t\ge\rho m/4$. Apply (1) with $h=\lfloor\rho\varepsilon H/8\rfloor$. The low-count leaves and the two error terms are exponentially small in $H$, since $H\ge r=n^{1-o(1)}$ by the [digit bound](counting-addendum.md). This proves (2). Taking $t=0$ gives (3) by subsequences. For positive exponents fix $\varepsilon$ first so that $K$ is constant, then take $n$ large enough to absorb it.

## 3. Exponential loss for a whole cover on a plateau

Fix $0<\delta<\beta<1$ and $\varepsilon>0$. Suppose $H-r\ge\varepsilon H$ and some integer $1\le l\le n$ satisfies
$$
 Q=n/l\ge\beta\ln n,\qquad \lceil Q\rceil\log_2 F([l])-H\le c_0 H.
$$
For sufficiently small fixed $c_0=c_0(k,\varepsilon,\beta,\delta)>0$ and all large $n$,
$$
 C_{\lfloor n^\delta\rfloor}\le 2^{(1-c)H}
 \tag{4}
$$
for some fixed $c>0$ depending only on those parameters. Indeed by [the exponential plateau theorem, (2)–(3)](exponential-plateau.md) there is a deterministic $D$ with $|D|\le n^{1-(\beta+\delta)/2}$ and $\nu_D\ge c_1 H$ except with probability at most $2^{-c_1H}$. Since $n^\delta |D|=o(H)$, (1) applies with $h=\lfloor c_1H/2\rfloor$. This proves (4). Using just the largest single step in the earlier trace inequality would lose the order $H$ in this exponent.

Consequently, if $\lceil Q\rceil\log_2 F([l])-H=o(H)$ and $\liminf Q/\ln n>\delta>0$ with $\delta<1$, the following are equivalent along the sequence.
$$
 r\sim H,\qquad \log_2 C_{\lfloor n^\delta\rfloor}\sim H,\qquad
 A_{\lfloor n^\delta\rfloor}\sim H .
$$
Use any $\beta$ strictly between $\delta$ and $\min(1,\liminf Q/\ln n)$ and take subsequences. We do not know the middle condition unconditionally on such sequences. Nor would (4) alone handle a simultaneous drop of entropy density on both sides without the displayed comparison. The asymptotic formula in Erdős #142 remains open.

## 4. No threshold increase for bounded allowances

In (2), when $0\le t\le T$ for fixed integer $T$, one can take $K=1$ with $c$ depending also on $T$. To see this use the same leaves. Under $A_t\le(1-\varepsilon)H$, the high-count leaves now have
$$
 \sum_d (e_d(V)-t)_+>\varepsilon H/2
$$
by deleting one site per surplus progression. At each step group the progressions arbitrarily into batches of $t+1$ without reusing any progression, discarding the remainder. There are at least $\varepsilon H/(2(T+1))$ batches altogether. Enlarge each batch to the union of its neighborhoods $U_P$. Each enlarged batch meets at most $(T+1)b$ enlarged batches including itself, by the intersection count in Section 2. Thus linearly many in $H$ can be selected disjointly. Each clears with conditional probability at least $2^{-(T+1)k^2B}$, so except with exponentially small probability at least $c_2H$ disjoint batches are available, by the same negative exponential moment argument.

Every admissible support must miss a vertex in each available batch, so $\tau_t\ge c_2H$ for [the deletion number](weighted-traces.md). Applying the row weights in Section 1 of that note gives (2) with $K=1$. The row-weight argument is independent of the present proof. Hence $\log_2 C_t\sim H$ if and only if $A_t\sim H$ for bounded allowances. The [parallel construction](parallel-traces.md) illustrates the difficulty with growing thresholds on induced ground sets.
