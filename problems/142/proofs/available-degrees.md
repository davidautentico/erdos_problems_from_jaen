# Disjoint progression counts and the second moment

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. On $[n]$ let $F$ count the sets free of nonconstant $k$-term arithmetic progressions, $H=\log_2 F$, $r$ the maximum free size, and $X$ a uniform free set. Let $T_{d,j}$ count sets having exactly $j$ progressions, pairwise disjoint and all of step $d$. In particular $T_{d,0}=F$ and $T_{d,1}=G_d$. Write $v_d$ for the number of absent starts $a$ whose insertion produces precisely $P_a=\{a,a+d,\ldots,a+(k-1)d\}$. All estimates are uniform in feasible $d$. Logs are binary except $\ln$. Constants $C$ can change and depend only on $k$.

**Reduction.** For all integers $j\ge 1$,
$$
 0\le \|v_d\|_j-(j!T_{d,j}/F)^{1/j}
 \le j\exp\{C(j+\sqrt{\ln(2n)})\}.
 \tag{1}
$$
In particular, the following are equivalent as $n\to\infty$.

* For each step there is some $2\le j=o(\ln n)$ with $T_{d,j}/F\le n^{o(j)}$, uniformly.
* $\max_d T_{d,2}/F\le n^{o(1)}$.
* $\max_d\mathbb E v_d^2\le n^{o(1)}$.

Indeed (1) and monotonicity of probability norms give the third assertion from the first, the third gives the second, and order two is allowed. Uniformity includes the bound on the chosen orders. The same proof applies to any prescribed sequence of steps. A first-moment estimate alone would not give this implication by monotonicity.

**An upper bound.** Put
$$
 L_d=\log_2\left(\sum_{i\ge0}T_{d,i}/F\right),\qquad
 \ln^+ x=\max(0,\ln x).
$$
We prove
$$
 (j!T_{d,j}/F)^{1/j}\le \|v_d\|_j
 \le (1+L_d)\exp\left\{C\left(j+\sqrt{\ln^+\frac{r}{1+L_d}}\right)\right\}.
 \tag{2}
$$
The last bound holds also with $L_d$ replaced by the full-interval partition cost in Section 5 when the stated separation condition holds. In particular for each fixed $j$, the left side is $o(H)$ off a set of logarithmic density zero. The error in (1) is subpolynomial throughout the requested range. In (2) we have **not** shown that $L_d$ or the partition cost is subpolynomial. This leaves both the target estimate and the exceptional scales open.

## 1. Degrees at available sites

Let $O_0(X)$ consist of sites $x$ with $X\cup\{x\}$ free. Thus $X\subseteq O_0$. Let $V_d(X)$ be the set counted by $v_d$ and $O_d(X)=O_0(X)\cup V_d(X)$. For $t=0,d$ use the following degrees. Write $D_t(a,X)$ for the number of progressions through $a$ contained in $O_t$, zero when $a\notin O_t$. For any two different fixed sites $a,z$ and integer $h\ge1$ we claim
$$
 \mathbb E[\mathbf1_{z\in X}D_t(a,X)^h]
 \le e^{Ch^2}\Pr(z\in X).
 \tag{3}
$$
The same inequality holds with the restriction on $z$ dropped from both sides. A pair of sites is in at most $K=\binom k2$ progressions, by specifying their positions.

First take $t=0$. Consider $X$ with $z\in X$ and $D=D_0(a,X)$ large, so $a\in O_0$. Select in order $h$ progressions $Q_i\subseteq O_0$ through $a$. Their sets $B_i=Q_i\setminus\{a\}$ must be pairwise disjoint, avoid $z$, and satisfy
$$
 U=\{z\}\cup\bigcup_i B_i\quad\text{is free}.
$$
With no restriction on $z$, omit it from $U$ and from the selection rules.

At any stage at most $C h^2$ choices are forbidden. Indeed at most $K$ choices hit any one old site of $U$. For a disjoint new set $B$, a new progression in $U\cup B$ using one new point has two old points determining that point up to bounded choices, and hence at most $K$ choices of the progression through it and $a$. If it uses at least two new points, it must also have an old point $x$, since $|B|=k-1$. The two new points have the form $a+u e,a+v e$ for distinct nonzero bounded integer offsets in the proposed progression of step $e$. Specifying their positions and that of $x$ in the new violation gives $x=a+w e$ with $w$ in a fixed finite set of rationals. Since $x\ne a$, the coefficient is nonzero and $e$ is determined. This proves the claimed bound. Thus for $D\ge C' h^2$ there are at least $(D/2)^h$ ordered lists.

Form $Y$ by removing $a$, filling all $B_i$, and clearing all progressions thereby formed by deleting their points outside $U$. All such progressions use at least two newly filled points. A single such point is individually allowed in $X$. Since $U$ is free, the result is free and retains $z$ when prescribed. The deletions besides $a$ belong to a set of $O_k(h^2)$ candidates determined by the list, by taking all progressions through pairs of its sites.

**Decoding.** Given $Y,a$, every $Q_i$ appears upon adding $a$. Every progression through $a$ in $Y\cup\{a\}$ contains a newly filled point, since $X\cup\{a\}$ was free. Pick the first such progression in a fixed order. Specify one newly filled point on it and the $Q_i$ containing this point, at most $kK$ choices together. Erase $B_i$ temporarily and repeat. Each unrecorded $Q_i$ survives until selected by disjointness. Every progression still present through $a$ needs a newly filled point from an unrecorded set. Hence $h$ steps suffice. Restore the original ordering in at most $h!$ ways and specify the old bits of the list sites, $a$, and the candidate deletions, using $O_k(h^2)$ bits. This recovers the input and the ordered list with multiplicity at most $e^{Ch^2}$ per output. Counting outputs with the same restriction on $z$, absorbing $2^h$ and bounding the contribution of $D<C'h^2$ trivially proves (3) for $t=0$.

## 2. Allowing one prescribed violation

For $t=d$, count ordered $h$-tuples, with repetitions, of progressions in $O_d$ through $a$. For each of their at most $kh$ sites $b$ outside $O_0$, delete from $X$ one point of $P_b$ other than $b$ and $z$, using a deterministic rule. There is such a point because $k\ge3$. Let $Y$ be the resulting free set. Every site of the tuple is now in $O_0(Y)$, since each $b$ had only the prescribed witness and deleting sites cannot create new witnesses. The optional site $z$ remains occupied.

Given $Y$ there are at most $D_0(a,Y)^h$ tuples. At each tuple site record no deletion or a position in its prescribed progression, at most $k$ choices since the start itself is never deleted on its own account. This restores $X$, even when deletions coincide. Thus the bound (3) for $t=d$ follows from the case $t=0$ at cost at most $k^{kh}$.

The key use of the retained site is that $a\in V_d$ implies $a+d\in X$. Summing (3) with $z=a+d$ over feasible starts and using $\sum_a\Pr(a+d\in X)\le r$ gives
$$
 \mathbb E\sum_{a\in V_d}(1+kD_d(a,X))^h\le r e^{Ch^2}.
 \tag{4}
$$
This avoids a factor $n/r$ in the moment estimate.

## 3. Comparing moments with exact counts

On $V_d$ join two distinct starts if they occur together in **any** progression in $O_d$. Write $b_a$ for one plus the graph degree at $a$, so $b_a\le 1+k D_d(a,X)$. Every independent set of this graph can be inserted simultaneously into $X$ to create precisely its prescribed progressions. A further progression would require at least two inserted starts. The prescribed progressions are disjoint, since overlapping equal-step runs would put the later start in $X$.

As in [the conflict identity](run-conflicts.md), $T_{d,j}/F$ is the expected number of $j$-sets of starts that can be simultaneously inserted with precisely those violations. The inverse deletes the first term of each progression. Consequently, with $B=\max_{a\in V_d} b_a$ (zero for the empty set),
$$
 \mathbb E (v_d-jB)_+^j\le j!T_{d,j}/F\le\mathbb E v_d^j .
$$
For the lower bound choose independent vertices in order, discarding at most $B$ sites per choice. By (4) and monotonicity of norms, for integers $h\ge j$ we have $\|B\|_j\le r^{1/h}e^{Ch}$. Taking $h=j+\lceil\sqrt{\ln(2n)}\rceil$ and using the triangle inequality gives (1).

## 4. Paying for simultaneous choices

Let $S$ be the size of a maximum independent set of this graph. Its subsets give distinct simultaneous insertions for each $X$. Hence $\mathbb E 2^S\le 2^{L_d}$, by summing the exact counts. In particular $\|S\|_h\le L_d+C h$ for all positive integers $h$, by integrating the tail $\Pr(S>L_d+x)\le 2^{-x}$ for $x\ge0$.

For any integer $h\ge1$, the random ordering bound and Hölder's inequality give
$$
 \sum_{a\in V_d} b_a^{-1}\le S,
 \qquad v_d\le S^{h/(h+1)}
       \left(\sum_{a\in V_d} b_a^h\right)^{1/(h+1)}.
$$
Indeed, the vertices preceding all their neighbors form an independent set with expected size the sum of reciprocals. Taking powers $h+1$ and applying Cauchy–Schwarz gives
$$
 \mathbb E v_d^{h+1}
 \le (L_d+C h)^h
 \left(\mathbb E\left(\sum_{a\in V_d} b_a^h\right)^2\right)^{1/2}
 \le (L_d+C h)^h r e^{Ch^2},
$$
where $v_d\le r$ by the second-term injection, and (4) at $2h$ handles the square. Take $h=j+\lceil\sqrt{\ln^+(r/(1+L_d))}\rceil$. Taking roots, using monotonicity of norms, and absorbing $1+C h$ in $e^{Ch}$ proves (2).

## 5. The interval comparison

Let $1\le m\le n$, $Q=n/m$, $A=\lceil Q\rceil H(m)-H$. The upper bound (2) holds with $A$ in place of $L_d$ if $d\ge m$ or there is an integer $2\le q\le Q$ with $q\nmid d$.

Indeed, for $d\ge m$ use the consecutive partition at length $m$. Every prescribed progression crosses parts. For the other condition, use the [two strip partitions](grid-threshold.md). Starting from either end take $\lfloor n/(qm)\rfloor$ strips of length $qm$, splitting each into $q$ residue classes. Split the remainder into consecutive pieces of length $m$ and possibly one shorter. Each site belongs to a full strip in at least one orientation, so every prescribed progression crosses at least one of the partitions by its first two sites. Each partition consists of at most $\lceil Q\rceil$ arithmetic progressions of length at most $m$.

Assign each vertex of a deterministically chosen maximum independent set to a partition separating its progression. For each of the at most two partitions, all subsets of its assigned vertices produce sets free inside each part. Every output determines the input and chosen subset by deleting the first terms of all violations. For the number $S_i$ of vertices assigned to that partition this gives $\mathbb E 2^{S_i}\le 2^A$, using the product of free counts on the parts. Thus $\|S\|_h\le 2(A+C h)$. Repeating Section 4 proves the assertion.

If $Q\ge (1+\eta)\ln n$ with fixed $\eta>0$, all steps are covered for large $n$. The product of primes through $(1+\eta)\ln n$ exceeds $n$ by the prime number theorem. Thus if $A=o(H)$, for fixed $j$ the upper bound is $o(H)$ since $r\le H$ and $x\exp(C\sqrt{\ln(1/x)})\to0$ as $x\downarrow0$. Such a comparison holds off a set of logarithmic density zero. Explicitly, in the [dyadic argument of Section 3](run-charge.md) for $2^l\le n<2^{l+1}$ take $m=2^{l-s}$ with $s=\lceil3\log l\rceil$. The increments of $-\ln(H(2^l)/2^l)$ across $[l-s,l+s]$ are $o(1)$ outside a density-zero set of indices, since the nondecreasing sequence grows as $O_k(l^{1/\lceil\log_2 k\rceil})$ and each increment is used $O(\log l)$ times up to index $l$. The same comparison there gives $A=o(H)$. Each excluded dyadic block costs bounded harmonic weight.

**Limit.** These bounds reduce the proposed search over orders to a second moment. They still allow a polynomial number of starts of one step on rare samples, even if $\mathbb E v_d$ is small. A plateau at a ratio below the logarithmic cutoff can also leave steps divisible by every tested modulus. No all-length asymptotic for Erdős #142 follows.

## 6. A local test allowing several witnesses

Here is a formulation with no exact-defect restriction on any modified sample. Let $w_X(x)$ be the number of progressions in $X\cup\{x\}$. Write $M_{d,t}$ for the number of step-$d$ progressions all of whose sites satisfy $w_X(x)\le t$, for an integer $t\ge0$. There is a constant $C=C(k)$ such that
$$
 \mathbb E M_{d,t}^2\le
 \exp\{C(1+t^2+t\sqrt{\ln(2n)})\}\,(1+T_{d,2}/F),\qquad
 T_{d,2}/F\le\tfrac12\mathbb E M_{d,0}^2.
 \tag{6}
$$
In particular for **any** sequence $t=o(\sqrt{\ln n})$ of nonnegative integers the target of a subpolynomial normalized count at some order $j\ge2$, $j=o(\ln n)$, is equivalent to $\max_d \mathbb E M_{d,t}^2\le n^{o(1)}$.

For the right-hand inequality delete both entire runs from a set counted by $T_{d,2}$. The free remainder and the unordered pair of deleted runs determine the set. Every site in these runs can be restored individually without creating a progression.

For the other direction consider ordered pairs of runs counted in $M_{d,t}$. For each first run discard $O_k(1)$ second runs which meet it or whose union with it contains an additional progression. Indeed, any extra progression in a disjoint union must use at least two sites from one run and a site from the other. Fix their positions within the two runs and the extra progression. Two sites in the first determine a site of the second, and two sites in the second determine its translation from a specified site of the first, since $d$ is fixed. So the number discarded, including repetitions, is at most $c_k M_{d,t}$.

Write $B$ for the union of a remaining pair. Starting from $X\setminus B$, consider all additional progressions that would occur upon filling $B$. Each has some site outside $B$. For progressions using at least two sites of $B$ delete one such outside point per progression. Their candidate sites are determined by $B$ and number $O_k(1)$. For progressions meeting $B$ just at $x$, there are at most $t$ per $x$, since the remaining points lie in $X$. Delete one outside point per such progression too. Make all choices deterministically. Denote the free remainder by $W$. Filling $B$ gives exactly the desired two progressions.

Fix $W,B$. The bits originally in $B$ and the first group of deletions cost $O_k(1)$ bits. Every progression in the second group lies in $O_0(W)$ because $B\subseteq O_0(W)$ and $X\subseteq O_0(W)$. Thus for $D(W)=\max_x D_0(x,W)$ the total number of preimages, including the ordering, is at most
$$
 C[1+kD(W)]^{2kt}.
$$
For each of the $2k$ sites one records at most $t$ progressions through it and one deleted point in each, padding unused slots. This recovers $X$ without identifying a removal order.

Let $N(W)$ count unordered pairs of mutually disjoint step-$d$ runs whose union is disjoint from $W$ and whose addition to $W$ gives exactly those two progressions. Then $N\le n^2$ and $\mathbb E N=T_{d,2}/F$. Expectations here are under the original uniform free law. For $t=0$ the multiplicity is constant. Otherwise put $q=\max(2,\lceil\sqrt{\ln(2n)}/t\rceil)$ and $q'=q/(q-1)$. By (3) without the occupied-site restriction, summed over roots,
$$
 \|[1+kD]^{2kt}\|_q\le n^{1/q}e^{Ct^2 q},\qquad
 \|N\|_{q'}\le n^{2/q}(1+\mathbb E N).
$$
Hölder bounds the normalized count of remaining pairs by the product of these bounds times $C$. Since $(\ln n)/q+t^2q\ll t^2+t\sqrt{\ln(2n)}$, adding the discarded pairs and absorbing $c_k M_{d,t}\le(M_{d,t}^2+c_k^2)/2$ proves (6).

The point of (6) is that weak blocking can be tested directly on the original sample. For triples it asks whether many parallel triples can simultaneously have few representations of each site as a midpoint or an endpoint of a triple completed by the sample. The required upper bound on this statistic is still missing.
