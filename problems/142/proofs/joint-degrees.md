# A joint bound on progression degrees at available sites

David Rosa · 24 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. A free set contains no increasing $k$-term arithmetic progression. Write $F=F([n])$ for the number of free subsets of $[n]$, $H=\log_2 F$, $r=r_k(n)$ and $K=\binom k2$. For any site weights $1/2\le w_x\le1$ let
$$
 \mu(X)=\frac{\prod_{x\in X}w_x}{\sum_{Z\ {\rm free}}\prod_{x\in Z}w_x}
 \quad (X\ {\rm free}).
$$
For fixed integer $h\ge0$, let $O_h(X)$ consist of sites whose insertion creates at most $h$ progressions. This includes occupied sites. Write $D_h(x)$ for the number of progressions in $O_h$ through $x$, zero off $O_h$. Logs except $\ln$ are binary.

**Theorem.** For integers $j\ge1$, uniformly in the weights and $n$,
$$
 \boxed{\quad \mathbb E_\mu\sum_x D_h(x)^j\le H\exp(C_{k,h}j^2).\quad} \tag{1}
$$
In particular at every length the expected total number of progressions on available sites is $O_k(H)$. If $G$ counts sets containing exactly one progression, then $G/F=O_k(H)$, by deleting the first term of that progression and using (1) at $h=1$ with all weights one. The [earlier single-root argument](available-degrees.md) gives $n$ in place of $H$ on summing. The improvement uses the full interval to encode many roots together. The [companion note](joint-scores.md) treats the completion scores and the lower tail.

## 1. Encoding a sparse set of sites

The number of free sets of size $m$, $1\le m\le r$, is at most
$$
 (C_k H/m)^{C_k m}. \tag{2}
$$
Indeed use the [interval tree, Sections 1–2](one-progression.md) with $L=(2H/m)^2$. The log leaf count is $O_k(r\log(2L)/\sqrt L)=O_k(m\log(2H/m))$. Each leaf has $O_k(r\sqrt L)=O_k(H^2/m)$ undetermined sites, of which at most $m$ are selected. The binomial sum bound, increasing the number of sites to at least $2m$ if necessary, proves (2). Constants absorb the finitely many small lengths. We use $H$ for the unweighted count throughout.

## 2. Simultaneous edits

Write $D=D_0$ and $O=O_0$. On $O$ join any two sites belonging to a common progression in $O$. Fix $t\ge2$ and call a root eligible if
* $t\le D(x)<2t$, and
* at least $t/2$ of its progressions have all sites of degree below $4t$.

Let $U$ be the number of eligible roots. In the graph induced on sites of degree below $4t$ the maximum degree is at most $4kt$. Greedily choose eligible roots at mutual graph distance at least four, obtaining at least $U/(C_k t^3)$ roots. For each chosen root use only its indicated low-degree progressions. Their unions at different roots are disjoint and no progression in $O$ meets two unions. Indeed two sites in different unions on such a progression would already be adjacent in the induced graph, even if a third site had high degree. In particular the selected roots form a free set.

Take any $m$ roots from this packing by a deterministic rule when there are enough. At each root $x$ choose an ordered list of $s$ progressions, each with the root removed to give an arm of size $k-1$. Require disjoint arms with free union. Provided $t\ge C_k s^2$, at least $(t/4)^s$ lists exist per root. Here are the details from the [root selection argument, Section 1](available-degrees.md). Meeting an old arm rules out $O_k(s)$ candidates by bounded pair incidence. A new violation using one new site has at least two old sites determining that new site up to bounded choices, costing $O_k(s^2)$ candidates. If at least two new sites occur, an old site $v$ also occurs. The two new sites have the form $x+i d,x+j d$ for distinct nonzero bounded integers $i,j$ and the candidate step $d$. Specifying their positions and that of $v$ in a violation gives $v=x+c d$ with $c$ from a fixed finite rational set. Since $v\ne x$ this determines $d$, costing $O_k(s)$ candidates.

Delete all chosen roots, fill all arms, then erase every site outside the arms on any resulting progression. Every such violation needs at least two newly filled sites by individual availability, hence two from one root's arms by separation. The arm union is free by construction and separation. All possible erasures lie among $O_k(ms^2)$ sites determined by the lists, by bounded pair incidence. Thus the output $Y$ is free and retains every arm.

Given $Y$ and the unordered root set, decode the lists in increasing order of the roots. At a root $x$ temporarily insert it and take the first violation in a fixed order. The violation must use a newly filled site, since $x$ was individually available. All sites of $Y$ belong to the original $O$, so this new site belongs to an arm of $x$ by separation. Specify it and the corresponding progression in at most $kK$ choices. Temporarily remove that arm and repeat. Unrecorded arms remain intact and supply violations through $x$ until all $s$ have been found. Restore $Y$ before decoding the next root. Record the original ordering in at most $s!$ ways per root, and the original bits on roots, arms and candidate erasures. Hence for fixed $Y$ and root set at most $\exp(C_k ms^2)$ inputs with lists are possible. The weight ratio $\mu(X)/\mu(Y)$ is also at most $\exp(C_k ms^2)$ by the number of edits.

Summing output weights and using (2) gives
$$
 \Pr_\mu(U\ge C_k t^3 m)\le
 (C_k H/m)^{C_k m}\exp(C_k ms^2)(4/t)^{ms}. \tag{3}
$$
The event is empty for $m>r$. For all sufficiently large $t$ take $s=\lfloor c_k\ln t\rfloor$ with $c_k>0$ sufficiently small. The last two factors together are at most $\exp(-b_k m\ln^2 t)$ for some $b_k>0$.

## 3. Large neighbors and the sum over scales

For sufficiently large $t$, the right side of (3) is at most $\exp(-b_k m\ln^2 t/2)$ whenever $m\ge H\exp(-b_k'\ln^2 t)$ with $b_k'>0$ sufficiently small. Summing over integers $m\ge1$ at these thresholds gives
$$
 \mathbb E_\mu \left\lfloor U/(C_k t^3)\right\rfloor
 \le C H\exp(-b_k''\ln^2 t).
$$
To account for a nonzero remainder, the greedy packing has at least one root whenever $U>0$. Thus the proof of (3) at $m=1$ also bounds $\Pr(U>0)$, using the same output count. When $H\exp(-b_k'\ln^2 t)>1$ use the trivial bound one. Absorbing the factor $C_k t^3$ by reducing the exponent shows
$$
 \mathbb E_\mu U\le C H\exp(-c\ln^2 t). \tag{4}
$$
For bounded $t\ge2$ enlarge $C$, since $\mathbb E_\mu |O|\le3\mathbb E_\mu|X|\le3H$. This follows by pairing available absences with presences at each site.

Let $R(t)=\mathbb E_\mu\sum_{x:D(x)\ge t}D(x)$. Every ineligible site with $t\le D(x)<2t$ has at least $t/2$ incident progressions touching a site of degree at least $4t$. Charge each of those incidences to such a site on the progression. At most $k$ charges reach a given site for a given progression. Therefore
$$
 R(t)\le 2t\,\mathbb E_\mu U+4k R(4t)+R(2t).
$$
Iterate using $R(4t)\le R(2t)$ and eventual vanishing. The sum of $(4k+1)^i\exp(-c\ln^2(2^it))$ for $i\ge0$ is bounded by $C\exp(-c'\ln^2 t)$, absorbing the linear factor from (4) into the exponent first. Thus $R(t)\le CH\exp(-c'\ln^2 t)$. The degree-one sites contribute at most $3H$ in expectation. Summing $(2^{i+1})^{j-1}R(2^i)$ for $i\ge1$ and completing the square gives (1) for $h=0$.

## 4. Weakly blocked sites

Count a root and an ordered $j$-tuple of progressions through it in $O_h(X)$, repetitions allowed. For every tuple site delete from $X$ one occupied point other than that site from each witness to its blocking, choosing deterministically. Write $Z$ for the result. All tuple sites are now in $O_0(Z)$, and all witnesses used lie there since $X\subseteq O_0(Z)$. Also $\mu(X)\le\mu(Z)$.

Choose a tuple site $v$ maximizing $D_0(v,Z)=d$ with deterministic ties. Then $d\ge1$. Given $Z,v$, choose the index of a progression containing $v$, that progression, the original root on it and the remaining progressions, in at most $jk d^j$ ways in total. For each of at most $kj$ sites, record at most $h$ witnesses through it in $O_0(Z)$ and the deleted position on each, padding unused slots. This costs at most $(1+kd)^{hkj}$ possibilities and recovers $X$ even when deletions coincide. Summing over $Z,v$ and applying the case $h=0$ at order $(1+hk)j$ proves (1). In particular $C_{k,h}$ can be taken to be $C_k(1+h)^2$ uniformly in $h$, since the extra factors $jk(1+k)^{hkj}$ fit this bound too.

## 5. A useful consequence

For a random subset $T$ of sites possibly depending on the sample with $\mathbb E_\mu|T|\le u\le H$ and $u>0$,
$$
 \mathbb E_\mu\sum_{x\in T}D_h(x)
 \le u\exp\!\left(C_{k,h}\sqrt{\ln(2H/u)}\right). \tag{5}
$$
Apply Hölder on the product of the probability space and counting measure, with integer order $j=\max(2,\lceil\sqrt{\ln(2H/u)}\rceil)$. For $u=0$ the left side vanishes. Compared with applying a uniform moment bound to each of $n$ roots separately, the logarithm now measures only $H/u$.
