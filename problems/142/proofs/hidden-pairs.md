# A sparse restriction test using isolated pairs

David Rosa · 23 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Let $X$ be uniform on the $F=F_k(n)$ subsets of $[n]$ avoiding all nonconstant $k$-term arithmetic progressions. Call these sets free. Put $O(X)=\{v:X\cup\{v\}\text{ is free}\}$, including occupied sites. Let $M_d(X)$ count progressions of step $d$ in $O(X)$ and $\Phi=\max_d M_d$. Let $\tau_t(X)$ be the minimum number of sites to delete from $O(X)$ to leave at most $t$ progressions of each step. Logs are binary except $\ln$.

## 1. The test and the result

Fix $0<a<1/2$. Hide each site independently with probability $p=n^{-a}$, independently of $X$. Write $S$ for the hidden sites and $Y=X\setminus S$ for the visible ones. **Only the mask and visible bits are used in the test.**

* Discard each progression meeting a visible zero. Erase the visible ones from the remaining progressions, retaining their original labels.
* A singleton forces its site to zero. Discard these sites and all constraints meeting them. On the other hidden sites retain **all** remaining constraints, including duplicates and supersets. Their site sets have sizes from 2 to $k$. Call their numbers by original step $R_d$.
* Connect two remaining sites if they occur together in a constraint. Write $J_d$ for the number of components on exactly two sites carrying a constraint of original step $d$, counting a component only once for that step.

A two-site component has exactly three equally likely completions conditional on the mask and visible bits. Distinct components are independent under this conditioning by the uniform law and factorization of the constraints.

**Theorem.** For any fixed $0<\epsilon<\min(2a,1-2a)$ and $B>0$, there is a constant $b=b(k,a,\epsilon,B)$ such that with probability at least $1-n^{-B}$ for all sufficiently large $n$, every component has at most $b$ sites and the following implications hold simultaneously for every step $d$.
$$
\begin{aligned}
 M_d(X)\le n^{2a-\epsilon}&\quad\Longrightarrow\quad R_d\le b,\\
 M_d(X)\ge n^{2a+\epsilon}&\quad\Longrightarrow\quad J_d\ge n^{\epsilon/2}.
\end{aligned} \tag{1}
$$
In the second line the step itself can be chosen after seeing $X$. The square in the sampling rate comes from exposing two missing terms, even for long progressions.

In particular the following assertions on full intervals are equivalent.

1. For each fixed $\delta>0$, $\mathbb E 2^{-\tau_{\lfloor n^\delta\rfloor}}\ge n^{-O_{k,\delta}(1)}$.
2. For each fixed $0<a<1/2$, there is a fixed $b$ such that with probability at least $n^{-O_{k,a}(1)}$ all components have size at most $b$ and $\max_d R_d\le b$.
3. For each fixed $0<a<1/2$, there is a fixed $b$ such that $\Pr(\max_d J_d\le b)\ge n^{-O_{k,a}(1)}$.

Thus it suffices to study repetitions of a step among **isolated pairs** in the conditional completion problem. We do not prove this last probability estimate. The transfer argument works also for an induced ground set in $[n]$, with hiding applied only to its sites. The full interval law matters for the remaining lower bound.

## 2. Weakly blocked sites and stability

Let $O_h(X)$ consist of sites whose insertion creates at most $h$ progressions, with $h$ a fixed nonnegative integer. Let $L_h(X)$ be the maximum number of progressions through any one site contained in $O_h(X)$, and $M_{d,h}(X)$ the number of step-$d$ progressions in this set. Use $O_0=O$, $M_{d,0}=M_d$. For any fixed $\rho>0$,
$$
 \Pr(L_h>n^\rho)\le \exp(-c_{k,h,\rho}(\ln n)^2).
 \tag{2}
$$

Here is the input and its extension. For $h=0$, [the available degree proof, Section 1, (3)](available-degrees.md) gives $\mathbb E(1+L_0)^j\le n\exp(C_k j^2)$ for integers $j\ge1$ by summing over roots. The proof uses bounded pair incidence and the fact that two positions on a progression through a specified root are affine functions of the same step. It applies without change to induced sets.

For general $h$, count ordered $j$-tuples of progressions in $O_h(X)$ through a fixed root, with repetitions. For every tuple site delete from $X$ one occupied point other than that site from each witness to its blocking, choosing deterministically. Write $Z$ for the result. Every tuple site is now in $O(Z)$, and every witness used lies in $O(Z)$ since $X\subseteq O(Z)$. Given $Z$, there are at most $L_0(Z)^j$ tuples. At each of at most $kj$ sites record at most $h$ witnesses through it in $O(Z)$ and the deleted position on each, padding unused slots. This recovers $X$ even for repeated deletions. The number of records is at most $(1+k L_0(Z))^{hkj}$. Summing over roots and using the $L_0$ moment estimate of order $(1+hk)j$ above gives
$$
 \mathbb E L_h^j\le n^2\exp(C_{k,h}j^2).
$$
Use $j=\lfloor c'\ln n\rfloor$ with sufficiently small $c'>0$ in Markov's inequality. This proves (2). For any fixed integer $l$ we may require $L_h\le n^\rho$ at every free set within $l$ bit changes of $X$, at a cost of at most $(n+1)^l$ times the exceptional probability by counting preimages.

Write $D_d(X)$ for the number of progressions counted by $M_d(X)$ with exactly two sites absent from $X$. If $Z$ is obtained by deleting $x$ from $X$, each newly available site has an old witness through $x$ lying in $O(Z)$. Hence at most $(k-1)L_0(Z)$ sites become available. One site lies on at most $k$ progressions of a given step. Thus
$$
 |M_d(X)-M_d(Z)|+|D_d(X)-D_d(Z)|\le C_k(1+L_0(Z)).
 \tag{3}
$$
The extra term accounts for the changed occupation of $x$. Two free sets at distance at most $l$ can be joined through their intersection by at most $l$ such edits.

## 3. Two comparisons on the unmasked sample

For fixed $0<u<v<1$ and fixed $h$, except with probability smaller than any prescribed inverse power of $n$, simultaneously for all $d$,
$$
 M_d\le n^u\ \Longrightarrow\ M_{d,h}\le n^v,\qquad
 M_d\ge n^v\ \Longrightarrow\ D_d\ge n^u .
 \tag{4}
$$
We give the counts since an unconditional expectation comparison need not survive conditioning on a rare event.

For the first implication fix an order $j$ independent of $n$. On an input with $M_d\le n^u$ but $M_{d,h}>n^v$, choose any ordered $j$-tuple counted by the latter statistic, with repetitions. Make the same deletions as in Section 2, using at most $khj$ changes. Restrict inputs to the good neighborhood in (2), with $\rho<u$ and radius $khj$. At the output $Z$ we have $M_d(Z)\le2n^u$ for large $n$ by (3). The tuple can therefore be specified in at most $(2n^u)^j$ ways, and the deletion records in at most $(1+kn^\rho)^{khj}$ ways. Divide by $F$ and by the at least $n^{vj}$ choices per input. Choose $\rho$ so $kh\rho<(v-u)/2$ and then $j$ sufficiently large. The discarded inputs cost less than any inverse power by (2).

For the second implication start with $M_d\ge n^v$ but $D_d<n^u$. Choose one available progression $P$ of step $d$. Clear all sites outside $P$ belonging to any progression through two of its sites. Fill $P$ except for its first two terms, setting those two absent. At most $c_k$ sites have been edited since a pair determines at most $\binom k2$ progressions. The output is free and either omitted term can be added. In fact, a violation involving only one site of $P$ contradicts its original availability, and any different progression using at least two was cleared outside $P$. The progression $P$ itself still misses at least one term after either addition. This makes $P$ count in $D_d$.

Repeat this operation $j$ times, always choosing from the current $M_d$, on inputs good within radius $c_k j$ for $\rho<u$. Throughout the path (3) gives $M_d\ge n^v/2$ and $D_d\le 2n^u$ for large $n$. To reverse one edit choose its progression among the current $D_d$ and give the old bits on the bounded edit region determined by it. With $F$ possible final sets the fraction of these inputs is at most $(2^{c_k+2} n^{u-v})^j$. Again take $j$ large and sum the two error estimates over at most $n$ steps. This proves (4).

## 4. What the mask retains

A hidden site survives singleton removal exactly when it lies in $O(Y)$. For any fixed $B$ we can choose $h=h(k,a,B)$ so that, with error $o(n^{-B})$,
$$
 O(Y)\subseteq O_h(X).
 \tag{5}
$$
Indeed, for each site outside $O_h(X)$ take $h+1$ insertion witnesses before drawing the mask. After removing the site itself from each, greedily select at least $(h+1)/((k-1)\binom k2)$ disjoint sets, by bounded pair incidence. Each must meet $S$ for the site to enter $O(Y)$. These independent events have probabilities at most $(k-1)p$. Take $h$ sufficiently large and sum over sites.

Choose $0<\rho<\min(a/4,\epsilon/16)$ and assume $L_h(X)\le n^\rho$. Condition only on $X$ when estimating mask probabilities. Bound each failure event intersected with (5), adding the probability that (5) fails separately. We never condition on (5). Join sites of $O_h(X)$ occurring in a common progression there. This graph has maximum degree at most $(k-1)n^\rho$. The residual graph embeds in its restriction to $S$ on (5), since visible ones belong to $X$. A connected set of $l$ sites can be listed starting from one site and adjoining a neighbor of some earlier site at each step. The probability of any connected set of $l$ hidden sites is thus at most
$$
 n\big(l(k-1)n^\rho\big)^{l-1}p^l.
$$
Choose $l$ a sufficiently large constant. This gives the component bound.

If $M_d\le n^{2a-\epsilon}$, (4) gives $M_{d,h}\le n^{2a-\epsilon/2}$. Every surviving label of this step uses at least two hidden sites. Among more than $k^2 m$ surviving labels one can select $m$ disjoint original progressions, since each meets at most $k^2$ of that step including itself. The probability of such a selection on (5) is at most
$$
 \big(n^{2a-\epsilon/2}\tbinom k2 p^2\big)^m.
$$
Choose $m$ a large constant and sum over steps. This proves the first implication in (1).

If $M_d\ge n^{2a+\epsilon}$, (4) gives $D_d\ge n^{2a+3\epsilon/4}$. For each of these progressions take the closed neighborhood of its two missing sites in the graph on $O_h(X)$. Each neighborhood has $O_k(n^\rho)$ sites. A site belongs to $O_k(n^\rho)$ neighborhoods because each possible missing site lies on at most $k$ progressions of this step. Thus at least $c_k n^{2a+3\epsilon/4-2\rho}$ neighborhoods can be selected disjointly by a deterministic rule given $X$. On each ask that the two missing sites be hidden and every other site of the neighborhood be visible. These independent trials have success probability at least $p^2/2$ for large $n$. Both missing sites lie in $O(X)\subseteq O(Y)$ and all other terms of the progression are visible ones. On (5) no third hidden site can share a surviving constraint with either missing site. Each success gives a distinct component counted by $J_d$. The expected number of trial successes is at least $c'_k n^{3\epsilon/4-2\rho}$, whose exponent exceeds $\epsilon/2$. The trial count stochastically dominates a binomial variable with the same number of trials and probability $p^2/2$. Its lower tail bound and a union bound over steps prove the second implication. All polynomial error bounds can use exponent $B+3$ before summation. This proves the theorem.

## 5. Returning to the weighted question

The first assertion in Section 1 is equivalent to $\Pr(\Phi\le n^\delta)\ge n^{-O_{k,\delta}(1)}$ for every $\delta>0$. Indeed $\Phi\le t$ gives $\tau_t=0$. Conversely if $\mathbb E2^{-\tau_t}\ge n^{-C}$, splitting at $s=\lceil(C+1)\log n\rceil$ gives $\Pr(\tau_t\le s)\ge n^{-C}/2$ for large $n$. Restoring those sites adds at most $ks$ progressions per step. Apply this at exponent $\delta/2$ to obtain the probability claim at $\delta$.

For $1\Rightarrow2$ apply this probability claim at $2a-\epsilon$ and choose $B$ larger than its polynomial loss. The first half of (1) gives the result. Clearly $2\Rightarrow3$. For $3\Rightarrow1$ take $2a+\epsilon<\min(\delta,1)$, with $\epsilon$ as in the theorem. Again choose $B$ larger than the loss. On the event in assertion 3, apart from probability at most $n^{-B}$, (1) gives $\Phi<n^{2a+\epsilon}$ for large $n$. This proves the equivalence. The polynomial lower bounds involve the joint experiment over $X$ and the mask.

**Exceptional scales.** On an exceptional plateau as in [the exponential plateau theorem, (2)–(3)](exponential-plateau.md), take $2a+\epsilon<\beta$. Assume a fixed fractional deficit $H-r_k(n)\ge\eta H$ with $H=\log_2 F$ and use the theorem's small cost threshold $c_0$ for step exponent $2a+\epsilon$ and deficit $\eta$. Except with probability smaller than any inverse power, some step in its deterministic restricted list must occur on at least $n^{\epsilon/2}$ isolated pairs. This locates an obstruction in components of the smallest possible nontrivial size. Proving assertion 3 would exclude those plateaux. It would still leave possible simultaneous sharp drops of entropy density without the plateau hypothesis. Neither the all-length counting asymptotic nor the explicit formula in Erdős #142 follows here.

## 6. A necessary condition even without a plateau

Let $H=\log_2 F$ and assume $H-r_k(n)\ge\eta H$ for fixed $\eta>0$. For any fixed $0<a<1/2$, there is $c=c(k,\eta)>0$ such that, except with probability smaller than any inverse power, the restriction has at least
$$
 c\,n^{-2a}H
 \tag{6}
$$
distinct two-site components. Consequently its number of unforced hidden sites exceeds the log count of completions by at least $(2-\log_2 3)c\,n^{-2a}H$. This is an assertion about the conditional law for the observed exterior. Each isolated pair contributes $2-\log_2 3$ to that difference.

**Proof.** First we show that $D=\sum_d D_d$ is at least $c_1H$ except with probability $2^{-\Omega(H)}$. Use [the bounded degree leaves of the exponential plateau proof, Section 1](exponential-plateau.md), without any comparison of lengths. Except on leaves of total probability at most $2^{-\eta H/4}$, there are at least $\eta H/(2k)$ disjoint progressions $P$ entirely among the undetermined sites. The constraints after erasing positive pins and dropping progressions meeting negative pins have sizes 2 through $k$ and degree bounded by a constant $L=L(k,\eta)$, counting all labels. For each $P$ choose a minimal residual constraint $E(P)\subseteq P$ and one original progression $Q(P)$ producing it. These $Q(P)$ are distinct since the $E(P)$ are nonempty and disjoint. They may have different steps from $P$.

Take the union $U_P$ of all residual constraints meeting $P$. It has size at most $k^2 L$, includes $P$ and, by the neighborhood count in the cited proof, we can retain $\Omega_{k,\eta}(H)$ disjoint such neighborhoods. Prescribe precisely $E(P)$ minus two selected sites occupied inside each retained $U_P$. Given any feasible exterior, this prescription and either single addition are valid. Any violated residual constraint meeting $U_P$ would have to meet $E(P)$, hence lie entirely in $U_P$ and inside a proper subset of $E(P)$, contrary to minimality. By uniformity the prescription has conditional probability at least $p_0=2^{-k^2 L}$. It puts $Q(P)$ into $D$ since its other terms are positive pins. With $m$ retained neighborhoods and $Z$ successes we have $\mathbb E[2^{-Z}\mid\text{leaf}]\le (1-p_0/2)^m$ by successive conditioning. This gives the claim by Markov's inequality.

Choose $0<\rho<\min(a/4,(1-2a)/8)$. On such an $X$ fix $\lceil c_1 H\rceil$ progressions counted in $D$. Take $h$ as in (5) for the desired error and assume $L_h(X)\le n^\rho$. Use the same neighborhood trials as in Section 4. Each neighborhood now has $O_k(n^\rho)$ sites, and a site belongs to $O_k(n^{2\rho})$ neighborhoods. There are $O_k(n^\rho)$ possible missing sites in its closed neighborhood and at most $n^\rho$ progressions through each. Greedily color intersecting neighborhoods differently using at most $O_k(n^{3\rho})$ colors.

Discard color classes with fewer than $n^{1-4\rho}$ members. They contain $O_k(n^{1-\rho})=o(H)$ members altogether. Within every remaining class of size $s$ the independent trials give at least $sp^2/4$ successes except with probability $\exp(-\Omega(sp^2))$. Here $sp^2\ge n^{1-4\rho-2a}$ grows as a positive power. Sum over classes, then account for failures of (5). Each success supplies an isolated pair on (5), and any such pair arises from at most $\binom k2$ progressions since two positions determine a progression. This proves (6).

**What the remaining case would require.** If the polynomial weighted bound holds for every exponent and a sequence with fixed fractional deficit survives, then for every fixed $\xi>0$, choosing $2a<\min(\xi,1)$, a polynomial fraction of the joint experiments along this sequence must display **at least $n^{1-\xi}$ distinct step labels on isolated pairs**. Indeed use assertion 3 of Section 1 and (6) with an error exponent larger than the polynomial loss. Each step accounts for at most $b$ pairs there. The conclusion follows from $H=n^{1-o(1)}$. This still permits a diffuse distribution of steps.

**Why dispersion is a real obstruction.** In [the parallel construction, Section 2](parallel-traces.md) take $M=1$, $L=3$ and the single low digit 1 for every sufficiently large $n$. The digit check is unchanged and yields $g=n^{1-o(1)}$ disjoint progressions of distinct steps and no others. On this induced system $H=g\log_2(2^k-1)$, $r=(k-1)g$ and $\tau_t=0$ identically for every $t\ge1$. Each block yields an isolated pair precisely when exactly two sites are hidden and all its visible sites are occupied. Independently across blocks this has probability $\binom k2 p^2(1-p)^{k-2}3/(2^k-1)$. Thus the total has order $p^2 H$ with high probability while every step occurs at most once. A proof excluding this behavior on $[n]$ must use information beyond these induced-system estimates.
