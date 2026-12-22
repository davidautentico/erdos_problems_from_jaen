# A fixed-step consequence for an exceptional plateau

David Rosa · 22 December 2026 · AI-assisted research with Codex

Use $F,H,r,\Delta$ from [the blocking note](blocking-entropy.md). Let $G_d(n)$ count subsets of $[n]$ having exactly one nonconstant $k$-term arithmetic progression, whose step is $d$. This counts sets directly, without choosing an order or weighting insertions.

Suppose along a sequence $\Delta\ge\varepsilon H$ for some fixed $\varepsilon>0$ and there is a test length $m$ with $Q=n/m$, $\liminf Q/\ln n\ge\beta$ for fixed $0<\beta<1$, and $A=\lceil Q\rceil H(m)-H=o(H)$. Then
$$
 \sum_{d\in\mathcal D}G_d(n)\gg_{k,\varepsilon} FH,\qquad
 \max_d G_d(n)/F\ge n^{\beta-o(1)},
$$
where $\mathcal D$ consists of the steps $1\le d<m$ satisfying (8) of the blocking note. In particular a bound $\max_d G_d(n)/F\le n^{o(1)}$ would exclude such a plateau for every fixed positive $\beta$. We have no proof of that bound or exclusion of the remaining sharp drops.

**Proof.** Use the [single-progression argument, Section 4](one-progression.md) at a sufficiently large fixed $L=L(k,\varepsilon)$. Under the uniform law on free sets take a deterministic maximal disjoint family of inclusion-minimal residual constraints in each leaf. Its expected size is at least $\varepsilon H/(2k)$ by the leaf entropy bound there. For each member $E$ select one original progression giving precisely this residual constraint, with step $d(E)$. Every member has at least two unqueried points.

Discard members with $d(E)\ge m$. Their two distinct points are separated by the consecutive partition at length $m$. By [the general partition cut estimate (2)](grid-threshold.md) the expected loss is at most $A/\gamma=o(H)$, with $\gamma>0$ fixed by $k,L$. Next take $T=\min(Q,\beta\ln n)$ and $a=\sqrt{A/H}+1/\sqrt{\ln n}$. For a prime $k<q\le T$ not dividing $d(E)$, the two points have different residues and are separated by at least one of the two strip partitions of step $q$ from that same proof. The expected number of members failing the log-weight condition (8) is therefore at most
$$
 2A\vartheta_k(T)/(\gamma a\ln n)=o(H).
$$

Apply the insertion map of the single-progression proof to each retained member and every completion of its leaf. After clearing its neighborhood and inserting $E$, the violated labels are exactly the progressions with residual constraint $E$. In the final deletion step keep the **selected** progression instead of the lexicographically first one. This choice is determined by the intermediate set since its unmodified decision bits identify the leaf and its violated labels identify $E$. All deleted points still lie in progressions sharing at least two points with the kept one. Hence the same constant preimage bounds apply and the unique final progression has step in $\mathcal D$. This proves the sum bound. By Section 4 of the blocking note $|\mathcal D|\le n^{1-\beta+o(1)}$, while $H\ge r=n^{1-o(1)}$ by Behrend. Averaging proves the maximum bound.
