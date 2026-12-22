# Weighted trace tests at the original step threshold

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Let $F$ be the number of free subsets of $[n]$, those containing no increasing $k$-term arithmetic progression. Write $H=\log_2 F$, $r$ for the maximum free size, and $X$ for a uniform free set. Fix any integer $t\ge0$. A support has at most $t$ progressions of each step. A test $(S,Y)$ prescribes a free trace $Y\subseteq S$ on such a support. A free row $W$ realizes it when $W\cap S=Y$. The least size of a family of rows realizing all tests is $C_t$.

For $O(X)=\{i\in[n]:X\cup\{i\}\text{ is free}\}$ put
$$
 \tau=\tau_t(X)=\min\{|R|:R\subseteq O(X),\ O(X)\setminus R\text{ is a support}\}.
$$
Crucially $R$ may contain occupied sites. Write $P_s=\Pr(\tau\le s)$, $N_s=\#\{A\text{ free}:|A|\le s\}$, $B_s=\sum_{j=0}^{\min(r,s)}\binom rj$, $q=k-1$, and $b=\ln q/\ln(1+1/q)$. For every integer $s\ge0$,
$$
 \boxed{\displaystyle
 \frac{P_s^{1+b}}{N_s^{1+b}B_s}\le \frac{C_t}{F}
 \le (2+n\ln 3)\,\mathbb E 2^{-\tau}.}
 \tag{1}
$$
The lower bound comes from explicit nonnegative test weights. The upper bound uses fractional row weights. The proof of (1) works for arbitrary finite systems of nonempty forbidden sets of size at most $k$ with any downward-closed class of supports containing the empty set.

## 1. The row weights

Fix a test $(S,Y)$. Its fiber consists of $Y\cup Z$ where $Z$ ranges over a nonempty downward-closed family of subsets outside $S$. For a uniform row $W$ in this fiber,
$$
 \tau_t(W)\le |O(W)\setminus S|,\qquad
 \mathbb E_{\rm fiber}|O(W)\setminus S|=2\mathbb E_{\rm fiber}|Z|
 \le\log_2 |\text{fiber}|.
$$
The equality pairs present and available absent sites outside $S$. For the inequality reveal the sites of $Z$ in any order. Given the past, deletion gives a probability $p\le1/2$ of presence. Binary entropy is at least $2p$ by concavity, so the chain rule gives the bound.

Jensen now gives $\sum_{W\text{ in fiber}}2^{-\tau_t(W)}\ge1$. With $T=\sum_W2^{-\tau_t(W)}\ge1$, draw $\lceil(1+n\ln 3)T\rceil$ independent rows with probabilities proportional to these weights. The chance of missing any of the at most $3^n$ tests is at most $e^{-1}$. This proves the upper bound. In particular $\tau_t\ge J_t$ for [the simultaneous disjoint count](trace-compression.md), since deletions have to hit all but $t|D|$ members of any disjoint family of steps in $D$.

## 2. A deletion decoder

Consider any free $X$, any $A\subseteq X$, and $U=X\setminus A$. Suppose $Z\subseteq[n]\setminus O(X)$ and $V=U\cup Z$ is free. Given $V,A$, add back $A$. Repeatedly take the first forbidden set still present in a fixed order, keeping $A$ intact and branching on which of its sites outside $A$ to erase. Every violation meets $A$ because $V$ is free. There are at most $q=k-1$ choices. Stop when free.

There is a branch of exactly $|Z|$ erasures ending at $X$. Indeed every violation contains an outstanding site of $Z$ since $X$ is free. Each outstanding site $z$ retains a violation contained in $X\cup\{z\}$, so stopping early on this branch is impossible. The endpoint determines $X$ and then $Z=V\setminus X$. Thus for fixed $A,V$,
$$
 \sum_{(X,Z)} q^{-|Z|}\le1,
 \tag{2}
$$
over all pairs satisfying these conditions with those data. Choose one successful branch per pair. They are distinct terminal paths, and splitting mass equally into $q$ possible choices at each node gives (2). This uses the reconstruction principle of [the disjoint-step argument, Section 1](disjoint-steps.md) with no requirement of a unique violation at a new site.

## 3. Paying for the occupied sites omitted from a test

For each $X$ with $\tau_t(X)\le s$ choose a minimizing $R$ deterministically. Write
$$
 S=O(X)\setminus R,\qquad A=X\cap R,\qquad U=X\setminus A.
$$
Use the test $(S,U)$. Let $L_X$ be the largest size of a set $Z\subseteq[n]\setminus O(X)$ with $U\cup Z$ free. In particular $Z=\varnothing$ is allowed.

Choose one maximizing set for each such $X$ and use **all its subsets** as $Z$ in (2). For each $A$ there are at most $F$ choices for $V$. Summing first over $V$ and then over the at most $N_s$ possible $A$ yields
$$
 \sum_{X:\tau_t(X)\le s}(1+1/q)^{L_X}\le N_s F.
 \tag{3}
$$

Now assign weight $q^{-L_X}/(N_s B_s)$ to the test for $X$, adding weights of repeated tests. Fix any free row $W$ and consider those $X$ whose test it realizes. After specifying $A$ and $B=W\cap R$, the set $V=W\setminus B$ equals $U\cup Z$ with $Z=W\setminus O(X)$. This follows from the prescribed trace on $S$. There are at most $B_s$ ways to specify $B$ as a subset of $W$, even though $R$ itself need not be free. For fixed $A,B,W$ apply (2) to this $V$. Since $|Z|\le L_X$, the total $q^{-L_X}$ is at most one for those data. Summing shows that each row realizes tests of total weight at most one.

Every cover must therefore have size at least the sum of all assigned weights. If $P_s>0$, condition on $\tau_t(X)\le s$. By (3) and Jensen applied to $x\mapsto x^{-b}$,
$$
 \mathbb E[q^{-L_X}\mid\tau_t\le s]\ge (N_s/P_s)^{-b}.
$$
This gives the lower bound in (1). When $P_s=0$ it is automatic.

## 4. Consequences for full intervals

Define $D_t=H-\log_2 C_t$ and $I_t=-\log_2\mathbb E 2^{-\tau_t}$. For every $t$,
$$
 I_t-\log_2(2+n\ln 3)\le D_t
 \le O_k\left((I_t+1)\log_2\left(2+\frac{H}{I_t+1}\right)\right).
 \tag{4}
$$
Indeed, a maximum free set has $\tau_t=0$, so $0\le I_t\le H$. Take $s=\lceil I_t+1\rceil$, giving $P_s\ge2^{-I_t-1}$ by splitting the expectation at $s$. For $1\le s\le r$, $\log_2 B_s\le\log_2 N_s=O_k(s\log_2(2r/s))$ by [sparse coding, Section 2](extension-cubes.md). For $s>r$ use $\log_2 N_s=H=O_k(r)$ by the [decision tree, Section 2](one-progression.md). This proves (4).

Consequently for any sequence of thresholds, including growing thresholds, the following are equivalent **at the same threshold**.

* $\log_2 C_t\sim H$.
* $I_t=o(H)$.
* For some $s=o(H)$, $P_s\ge2^{-o(H)}$.

Here $\log n=o(H)$ by the [digit bound](counting-addendum.md). For the last implication use $\mathbb E2^{-\tau_t}\ge 2^{-s}P_s$. For the converse use the choice of $s$ above. The loss of a logarithm in (4) matters for polynomial ratios. In particular the following are equivalent when each is required for every fixed $\delta>0$, with $t=\lfloor n^\delta\rfloor$.

* $C_t\ge F/n^{O_{k,\delta}(1)}$.
* $I_t=O_{k,\delta}(\log n)$.
* $\Pr(\tau_t\le O_{k,\delta}(\log n))\ge n^{-O_{k,\delta}(1)}$.

Here the first implies the second by (4) and the second implies the third by the expectation split. To return to the first, apply the third at exponent $\delta/2$. Each removed site lies on at most $k$ progressions of a specified step. Restoring those $O(\log n)$ sites therefore leaves $O(X)$ itself within the larger threshold for large $n$. The trace $X$ on $O(X)$ forces that very row, since every free superset of $X$ is contained in $O(X)$. This last argument changes the exponent and does not remove the logarithm in (4) at a prescribed threshold.

The example in [the induced obstruction](small-maximum-obstruction.md) shows why the polynomial assertion cannot hold for general induced sets. We have no proof of it on full intervals. By [the simultaneous estimate](trace-compression.md), any of the three equivalent conditions in the first list at exponent $0<\delta<\beta$ would exclude an exceptional plateau of parameter $\beta$. Other exceptional scales and the growth law of Erdős #142 remain unresolved.
