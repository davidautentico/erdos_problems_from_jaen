# Disjoint progressions at one step on an exceptional plateau

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Let $F(n)$ count subsets of $[n]$ avoiding all nonconstant $k$-term arithmetic progressions, $H=\log_2 F(n)$, $r$ the maximum size of such a free set, and $X$ uniform among them. Write $T_{d,j}$ for the number of subsets with **exactly** $j$ progressions, all of step $d$, pairwise vertex-disjoint. In particular $T_{d,1}=G_d$. Logs are binary except $\ln$.

**Result.** Suppose $H-r\ge\varepsilon H$ with fixed $\varepsilon>0$. For all sufficiently large $n$ there are nonnegative integers $s_d=s_d(X)$, chosen deterministically, with the following properties. Constants $c,C>0$ depending only on $k,\varepsilon$ can change between displays.

* Except with probability $2^{-cH}$ or less, $\sum_d s_d\ge cH$.
* For every $X$ there is a list of disjoint progressions, $s_d$ of step $d$, each missing exactly one site in $X$. **Every sublist** can be made the complete list of progressions by filling its holes and deleting at most $C$ sites per chosen progression. The deleted sites are in a fixed bounded set of candidates per chosen progression. Individual insertions without deletions may create several progressions.
* With $u_d=\mathbb E s_d$, simultaneously for every $d$ and $j\ge1$,
$$
 \frac{T_{d,j}}F\ge C^{-j}\mathbb E\binom{s_d}{j}
 \ge C^{-j}\binom{\lfloor u_d\rfloor}{j},\qquad
 \sum_{j\ge0}T_{d,j}z^j/F\ge(1+z/C)^{u_d}\quad(z\ge0).
 \tag{1}
$$
In particular $u_d\le C G_d/F$.

Along such a sequence, if $m$ is an integer test length with $Q=n/m$, $\liminf Q/\ln n\ge\beta$ for fixed $0<\beta<1$, and $A=\lceil Q\rceil H(m)-H=o(H)$, there is a deterministic set $\mathcal D$ of at most $n^{1-\beta+o(1)}$ steps with
$$
 \Pr\left(\sum_{d\in\mathcal D}s_d<cH\right)\le 2^{-cH/\sqrt{\ln n}}.
 \tag{2}
$$
Thus the sample typically permits a sublist of size $n^{\beta-o(1)}$ at one step, which can depend on the sample. Also there is for each length a **fixed** (sample-independent) $d\in\mathcal D$ with $u_d\ge cH/|\mathcal D|\ge n^{\beta-o(1)}$, so the entire range in (1) holds at that same step. For instance $T_{d,j}/F\ge (cH/(j|\mathcal D|))^j$ for $1\le j\le cH/|\mathcal D|$, decreasing $c$ as needed.

The earlier [single-step test](single-steps.md) treated $j=1$. The [simultaneous test](switches.md) counted arbitrary progressions without requiring disjointness. Here disjointness concerns all original sites, including any sites fixed present by a decision tree. These are necessary conditions. We do not exclude every exceptional length or solve Erdős #142.

## 1. Removing shared sites

A family of holes $B\subseteq[n]\setminus X$ is admissible if no progression in $X\cup B$ uses two or more holes and each $v\in B$ creates at least one progression on insertion, all such progressions sharing some point of $X$ (which may depend on $v$). Call the progressions for $v$ its witnesses. Write $\sigma$ for the largest size of an admissible family. By the [simultaneous test, Sections 1–3](switches.md), the deficit hypothesis implies $\Pr(\sigma<bH)\le 2^{-bH}$ for some fixed $b>0$ and all large $n$. For clarity, only its local pattern argument is needed. Use the [decision tree](one-progression.md) with a sufficiently large fixed threshold so the log number of leaves is at most $\varepsilon H/4$. In a leaf let $w$ count sites in nontrivial components of the minimal residual constraints. The isolated free sites together form a free set, so there are at most $r$ of them. Leaves with $w\le\varepsilon H/4$ thus have total probability at most $2^{-\varepsilon H/2}$. In all other leaves [Section 2 of the simultaneous test](switches.md) gives $\mathbb E[2^{-\sigma}\mid \text{leaf}]\le 2^{-\gamma w}$ for fixed $\gamma>0$. Markov's inequality gives the assertion for small enough $b$.

Choose a largest family deterministically. Deterministically take a maximal collection of pairwise disjoint witnesses with distinct holes. Write $l$ for its size and $R$ for the union of its sites in $X$. Then $|R|\le(k-1)l$. Every witness of every unselected hole meets $R$, by maximality and the condition on two holes.

Here the probability under the **full interval law** is important. Fix $R$ and consider inputs having this $R$ and at least $t$ unselected holes. For any subset $J$ of their first $t$ holes in natural order, form
$$
 Y=(X\setminus R)\cup J.
$$
This is free. Given $R,Y$ put back $R$ and repeatedly take the first remaining progression in a fixed total order and delete a point of it, branching over its at most $k$ sites. There is a branch recovering the input by deleting exactly $J$. Indeed every remaining progression contains exactly one outstanding hole, and each outstanding hole retains a witness throughout, since all its other sites are in $X$. A branch of length $j$ specifies both $X$ and $J$. Stop at the first free set. The successful branches for fixed $R,Y$ are prefix-free, so their weights $k^{-j}$ sum to at most one (each node has at most $k$ children). Summing gives
$$
 \#\{X\text{ as above}\}\,(1+1/k)^t\le F.
 \tag{3}
$$

The number of possible free $R$ of size at most $\delta H$ is $2^{O_k(\delta\log(2/\delta)H)}$ for fixed small $\delta>0$. Indeed use the [tree, Section 2](one-progression.md) at $L=\delta^{-2}$. Its leaf index costs $O_k(\delta\log(2/\delta)H)$ bits and the free string has length $O_k(H/\delta)$ with at most $\delta H$ ones, so the binomial sum bound gives the same cost. Take $t=\lfloor bH/2\rfloor$ and then $\delta$ small enough to absorb this cost in (3). Consequently $l\ge cH$ except with probability at most $2^{-cH}$, since otherwise either $\sigma<bH$ or there are at least $t$ unselected holes with $|R|\le\delta H$.

## 2. A list allowing every sublist

Put $K=\binom k2$. Each hole has at most $K$ witnesses, since all contain the hole and one common point, and their positions determine the progression. For each chosen witness $P$, and each alternative witness at its hole, deterministically designate one point of the alternative outside $P$. It lies in $X$. Now mark each of the $l$ disjoint chosen witnesses independently with probability $1/2$. Retain $P$ if marked and none of its designated points lie in any marked witness. Its retention probability is at least $2^{-K}$ since at most $K-1$ other marks need to be absent. Fix a marking attaining at least the expectation, using deterministic ties. The retained list defines $s_d$.

For any sublist insert its holes and delete its designated points. Every desired progression survives and all alternatives are broken. No other progression is possible by admissibility. Each deleted point is in a progression containing two sites of a desired progression, giving at most $kK^2$ candidate points per survivor. From the output we know the sublist as progressions. To recover the input specify the inserted point in each and a subset of the candidate deletions. The recovered input determines the original list, so multiplicity is at most $C^j$ for $j$ selected progressions, with $C=k2^{kK^2}$. This proves the first inequality of (1). Discrete convexity of $s\mapsto\binom{s}{j}$ (nondecreasing first differences) and monotone linear interpolation give the second. Summing the first and applying Jensen gives the generating function estimate.

## 3. A full-interval bound on the step list

For any partition $\mathcal P$ of $[n]$ into arithmetic progressions, singletons allowed, let $s(\mathcal P)$ count retained progressions meeting more than one part. The same reconstruction, summing over **all** sublists of these progressions with weight $C^{-j}$, gives
$$
 \mathbb E(1+1/C)^{s(\mathcal P)}
 \le 2^{\sum_{P\in\mathcal P}H(|P|)-H}.
 \tag{4}
$$
Indeed, the output has no progression internal to a part and the total number $j$ is read from the output. This argument uses no degree bound.

Put $T=\min(Q,\beta\ln n)$ and $a=\sqrt{A/H}+1/\sqrt{\ln n}$. Take $\mathcal D$ to consist of $1\le d<m$ for which
$$
 \sum_{k<q\le T,\ q\ \mathrm{prime},\ q\nmid d}\ln q\le a\ln n.
$$
By the prime number theorem the log weight of these primes before exclusions is $(\beta+o(1))\ln n$. Thus each retained integer in $\mathcal D$ is a multiple of a product at least $n^{\beta-o(1)}$, from $2^{o(\ln n)}$ possible products. This gives the size bound.

Use the consecutive partition at length $m$ and, for each such prime $q$, the [two strip partitions](grid-threshold.md). Starting from either end take $\lfloor n/(qm)\rfloor$ strips of length $qm$, splitting each by residues modulo $q$, and the leftover interval into consecutive pieces of length $m$ and possibly one shorter. Each partition has at most $\lceil Q\rceil$ parts of size at most $m$. Every progression with $d\ge m$ crosses the consecutive partition. When $q\nmid d$, it crosses at least one of the two strip partitions since its first point belongs to a full strip in at least one orientation, and the next point is in a different residue.

For any fixed small $\lambda>0$, (4) and a union bound show that all these crossing counts are at most $\lambda aH$ except with probability at most
$$
 (1+2T)2^{A-\lambda aH\log(1+1/C)}\le 2^{-c_\lambda H/\sqrt{\ln n}}.
$$
Here $A=o(aH)$ and $H\ge r=n^{1-o(1)}$ by the [Behrend bound](counting-addendum.md). On that event the number of listed progressions outside $\mathcal D$ is at most
$\lambda aH+2\lambda aH(\beta+o(1))/a$. Take $\lambda$ sufficiently small compared with the list lower bound. This proves (2), and averaging gives the fixed-step assertion.

The [finite checker](../code/disjoint_steps.py) enumerates the largest admissible families with deterministic ties on small intervals, verifies the weighted reconstruction and tests every sublist of the resulting packing for each input.

**Remaining issue.** A bound on the counts at even one suitably chosen order $j$ per step could now rule out such a plateau. Neither a subpolynomial peak estimate nor a contradiction for shorter, sharp entropy drops follows from this argument.
