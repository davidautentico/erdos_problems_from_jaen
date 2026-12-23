# Capping each residue completion ratio at two

David Rosa · 23 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Use the [exterior law](residue-entropy.md) on a uniform free $X\subseteq[n]$. Let $O_h(X)$ consist of sites whose insertion creates at most $h$ progressions. Thus $O_0$ includes $X$. Write $M_d$ for the number of step-$d$ progressions in $O_0$, $\Phi=\max_d M_d$, and $K=\binom k2$. Logs are binary except $\ln$.

## 1. An exterior test for a step chosen after sampling

For a prime $q>k$, one class $V$ and $U=X\setminus V$, restore a site $y\in V\setminus A_U$ if all progressions in $U\cup\{y\}$ share some term other than $y$ and at least one has step $d$. Write $B_{U,d}$ for these sites. Use the actual ratio from the [partition calculation, Section 3](pair-partitions.md) and its capped version
$$
 R_{V,d}=\frac{F(A_U\cup B_{U,d})}{F(A_U)},\qquad
 S_d(X)=\frac{1}{|\mathcal P|}\sum_{q\in\mathcal P}\sum_{V\bmod q}
 \log\min(2,R_{V,d}).
$$
Here $\mathcal P$ consists of primes in $[Q,2Q]$, with $Q=n/\exp(\sqrt{\ln n})$. Only sufficiently large $n$ are considered. Every ratio uses just its exterior. The same row supplies all exteriors. Their marginal probabilities are $F(A_U)/F([n])$.

**Theorem.** For any fixed $B>0$, with probability at least $1-n^{-B}$, simultaneously for every step $d$,
$$
 c_k\min(M_d,Q/\ln n)-E\le S_d\le C_k M_d+E,
 \qquad E=\exp(C_{k,B}\sqrt{\ln n}). \tag{1}
$$
With the cap removed, the lower bound holds with $M_d$ in place of the minimum, and the same upper bound holds. In particular for every fixed $0<\delta<1$ and sufficiently large $n$,
$$
 \Pr(\max_d S_d\le c_k n^\delta/2)-n^{-B}
 \le\Pr(\Phi\le n^\delta)
 \le\Pr(\max_d S_d\le 2 C_k n^\delta)+n^{-B}.
$$
Thus the inverse polynomial lower bound for all fixed positive exponents is equivalent for these two statistics, by decreasing the exponent and then choosing $B$ larger than the polynomial loss. By [the restriction theorem](hidden-pairs.md) this would give bounded repetitions for every fixed masking exponent and exclude the exceptional plateaux there. We do not have this lower bound. The [aggregate entropy test](residue-entropy.md) also covers the case without a plateau.

## 2. A deterministic comparison over primes

Let $Y_d$ consist of sites $y$ satisfying the restoration rule with **all of $X$** in place of $U$, requiring at least one violation. Write $N_d=|Y_d|$. These sites belong to $O_K$, since their witnesses all use a common pair of points. Write $L_h$ for the maximum progression degree in $O_h$.

For each blocked site choose one witness. If the site lies in $A_U$ it must have lost this witness, so $q$ divides its step. Thus, summed over primes and classes, there are at most $n$ such extra allowed sites, since $Q^2>n$. For a blocked site whose witnesses have no common other term, fix a list of at most $k$ witnesses demonstrating this. Start with one witness and for each of its other terms take a witness missing that term. Membership in $B_{U,d}$ requires loss of at least one listed witness. If all witnesses share a term but none has step $d$, restoration is impossible. Consequently, simultaneously for all $d$,
$$
 \sum_{q,V}|B_{U,d}|\le|\mathcal P|N_d+kn .
$$
Also $\log R_{V,d}\le |B_{U,d}|$ by deleting restored sites.

For $q\nmid d$ every $y\in Y_d$ belongs to the corresponding $B_{U,d}$ since a step-$d$ witness survives. Call such $y$ good for $q$ if it lies on no progression in $O_K$ with step divisible by $q$. Over the primes at most $(1+L_K)N_d$ incidences are lost by these two requirements. In a class let $G$ be its good sites and $e$ the number of extra allowed sites. At least $2^{-e}F(A_U)$ free subsets of $A_U$ avoid the extra sites, by deletion. Each of these subsets may be extended by **any** subset of $G$. A new internal progression would lie in $O_K$, touch $G$ and have step divisible by $q$. The extensions are distinct as $G$ is disjoint from $A_U$. Hence
$$
 \log R_{V,d}\ge |G|-e,\qquad
 \log\min(2,R_{V,d})\ge\mathbf1_{|G|>0}-e.
$$

Put $P=|\mathcal P|$ and assume $1+L_K\le P/2$. Then $\sum_{q,V}|G|\ge PN_d/2$. Any two distinct sites share a class for at most one prime in this range. Thus $\sum_{q,V}|G|^2\le PN_d+N_d^2$. By Cauchy–Schwarz, for $N_d>0$ the number of occupied classes across the primes is at least $(PN_d/2)^2/(PN_d+N_d^2)$. This proves
$$
 \tfrac18\min(N_d,P)-n/P\le S_d\le N_d+kn/P. \tag{2}
$$
For $N_d=0$ the same bounds are immediate. Without capping, summing $|G|-e$ gives $N_d/2-n/P$ as lower bound. The argument works for any $Q>\max(k,\sqrt n)$ with $2Q\le n$ and the stated degree condition. Our choice gives $P\asymp Q/\ln n$ by the prime number theorem, so $n/P=\exp(O(\sqrt{\ln n}))$.

## 3. Comparing two local counts without a growing multiplicative loss

For every fixed $B>0$ we prove with error at most $n^{-B}$, simultaneously in $d$,
$$
 M_d\le C_k N_d+E,\qquad N_d\le C_k M_d+E. \tag{3}
$$
By [the moment estimate in Section 2](hidden-pairs.md), $\mathbb E L_K^j\le n^2\exp(C_k j^2)$ for positive integers $j$. For any fixed $A>0$, taking $j=\lceil\sqrt{\ln n}\rceil$ gives $L_K\le D=\exp(C_{k,A}\sqrt{\ln n})$ outside probability $n^{-A}$. Call these rows regular.

Suppose $Z=X\setminus\{x\}$ with $x\in X$. Changes in availability occur only at sites having an old witness through $x$ and now available. Hence $|M_d(X)-M_d(Z)|\le k(k-1)L_K(Z)$. For a site changing membership in $Y_d$, a witness must have disappeared through $x$ and the site must belong to $O_K(Z)$ by monotonicity. The site $x$ itself remains available. Every disappeared witness at a changing site lies in $O_K(Z)$, so $|N_d(X)-N_d(Z)|\le(k-1)L_K(Z)$.

Use two directed operations, with input count $f$ and reverse count $g$.

* For $(f,g)=(M_d,N_d)$ choose a counted progression $P_0$. Clear every point outside it on a progression sharing at least two of its sites. Set its first site absent and the rest present. The row is free and the first site has exactly one insertion witness, $P_0$. Indeed a violation meeting the chosen progression once contradicts original availability, and any different one meeting it more often was cleared. The output and this first site determine the region of at most $b_k$ edited sites by the step. Recording the original bits there suffices.
* For $(f,g)=(N_d,M_d)$ choose a counted site $y$ and delete a deterministically chosen common term $x$ of its witnesses. The site $y$ becomes available. A designated step-$d$ witness now lies in the available set since all its other sites belonged to the input. Given this progression, specifying $x,y$ recovers the input.

Thus there are $f$ choices at each input, at most $C g$ incoming choices at each output for a constant $C=C(k)\ge1$, and paths of at most $b_k$ free single edits for a move (delete before adding). Stop at the first move visiting an irregular row, even at an intermediate edit. For a regular output of a completed regular move both counts changed by at most $C' D$ for a constant $C'=C'(k)$.

Here is the count for paths stopped early. Set $j=\lceil(B+5)\log n\rceil$. Use dyadic $m$ with $m\le f<2m$ and consider regular starting rows with
$$
 f>16 C g,\qquad m\ge 16 C j C' D .
$$
For up to $j$ regular moves $f\ge m/2$ and $g\le m/(4C)$, by the change bounds. Give a path weight $(2/m)^i$ after $i$ moves. At every continuing row the sum of outgoing weights is at least the incoming weight. Conversely each regular endpoint receives at most unit total weight for paths of a given length, in fact at most $2^{-i}$ by reversing moves with at most $m/4$ choices each. Use only paths originating at the indicated starts.

For a first irregular visit on move $i$, the preceding endpoint is within $b_k$ changes of an irregular row. There are at most $(n+1)^{b_k}n^{-A}F([n])$ such endpoints. Each has at most $n$ outgoing choices, and the weight multiplier is at most one. Summing over the possible stopping times and the regular paths of length $j$ bounds the fraction of these starts by
$$
 2^{-j}+jn(n+1)^{b_k}n^{-A}.
$$
This avoids imposing regularity on an entire ball of radius proportional to $\log n$. Choose $A>B+b_k+12$, sum over the two directions, steps and dyadic ranges, and include the initially irregular rows. Smaller $m$ cost only $O_k(jD)$ additively. This proves (3). On regular rows $1+L_K\le P/2$ for large $n$. Applying (2) and increasing constants gives (1).

## 4. A fixed repetition threshold

Fix $0<a<1/2$, $p=n^{-a}$, and an integer $l\ge2$ with $2al>1$. Let $J_d$ count isolated pairs of step $d$ after the [random restriction](hidden-pairs.md) with hiding probability $p$. Set $\psi(x)=\min(x^l,x)$ for $x\ge0$. At these same $a,l$,
$$
 \Pr(\max_d J_d<l)\ge n^{-O(1)}
 \quad\Longleftrightarrow\quad
 \Pr_X\left(\sum_d\psi(p^2S_d)\le O(\ln n)\right)\ge n^{-O(1)}. \tag{4}
$$
In the [conditional repetition criterion, (2)](pair-repetition.md) this holds with $e_d$ in place of $S_d$. Here $e_d$ counts pairs of sites permitting exactly $00,01,10$ with the other bits fixed, such that $11$ gives a step-$d$ progression. We have
$$
 N_d\le e_d\le (k-1)N_d+M_d.
$$
Indeed when one endpoint is occupied the absent one belongs to $Y_d$, and conversely each such site has at least one and at most $k-1$ possible occupied partners, the common terms of its witnesses. When both are absent a witnessing progression is available and identifies the pair by its two missing sites.

On the good event of (1)–(3) it follows that $S_d\le C e_d+E$ and $\min(e_d,Q/\ln n)\le C S_d+E$, increasing constants. Since $p^2Q/\ln n$ grows faster than $\ln n$, a sum on the right of (4) of size $O(\ln n)$ excludes every $e_d\ge Q/\ln n$. For the remaining comparisons use $\psi(Cx+y)\le C_l'(\psi(x)+\psi(y))$ for fixed $C$, by bounding the argument by $(C+1)\max(x,y)$. The total additive cost is at most $O(n(p^2 E)^l)=o(1)$. Choose the error exponent $B$ larger than the loss in either probability lower bound. This proves (4).

The estimate missing in (4) concerns the joint law of the exteriors. The cap bounds each class contribution by one but there can be many contributing classes of a single step. Neither the all-length counting asymptotic nor Erdős #142 follows.
