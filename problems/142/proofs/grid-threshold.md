# A fixed logarithmic comparison for overlap

David Rosa · 22 December 2026 · AI-assisted research with Codex

Use the notation of [Lower bounds for overlap](lower-overlap.md). Fix $k\ge3$ and $\eta>0$. Write $H=\log_2 F_k(n)$, $r=r_k(n)$, and $P_n(1/4)$ for the probability that two independent uniform progression-free sets have at least $H/4$ points in common.

**Theorem.** For any sequence $n\to\infty$ it suffices to find **one** integer $m=m(n)$ satisfying
$$
 1\le m\le \frac{n}{(1+\eta)\ln n},\qquad
 \frac{H(m)}m\le(1+o(1))\frac{H}n
 \tag{1}
$$
to conclude $H\sim r$ and $P_n(1/4)\ge2^{-o(H)}$. Here $H(m)=\log_2 F_k(m)$. No uniformity over the shorter lengths is assumed. The multiplier $1+\eta$ is fixed. Section 7 of the companion note gives a limitation for long grids below multiplier one, for arbitrary sparse induced systems. We claim no necessary threshold for intervals.

## Proof

Fix a decision-tree threshold $L\ge2$, with $N_L$ leaves as in [the tree proof](one-progression.md). Keep the inclusion-minimal residual constraints in each leaf $T$, discarding duplicates. They have sizes from 2 to $k$ and degree at most $D=\sum_{j=2}^kL^{j-1}$. Let $e_T$ count them and draw the leaf by sampling a uniform valid set. For any partition $\mathcal P$ of $[n]$ into arithmetic progressions (singletons allowed), let $c_T(\mathcal P)$ count constraints meeting multiple parts. The [cut inequality, Section 1](cuts.md) at activity one gives
$$
 \gamma\,\mathbb E c_T(\mathcal P)\le
 \sum_{G\in\mathcal P}H(|G|)-H,\qquad
 \gamma=\frac{\log_2(1+4^{-k^2D})}{k^3D^3}.
 \tag{2}
$$
Indeed, the neighborhood argument there applies to any choice of discarded minimal constraints. Every original progression inside one part that avoids fixed absences contains, after removing pins, a minimal constraint inside the same part. Thus relaxing across parts still gives a free subset in each part, and the decision subcubes are disjoint. This proves the same exponential moment bound with the displayed product count, then Jensen gives (2).

Set $Q=\lfloor(1+\eta)\ln n\rfloor$. For each prime $q\le Q$, form two partitions. From the left, take $\lfloor n/(qm)\rfloor$ consecutive blocks of length $qm$, splitting each into its $q$ residue classes of length $m$. Split the leftover interval into consecutive pieces of length $m$ and possibly one shorter piece. Repeat starting from the right. Each partition has at most $\lceil n/m\rceil$ parts of length at most $m$. Hence the right side of (2) is at most
$$
 A=\lceil n/m\rceil H(m)-H.
$$

The blocks of length $qm$ cover at least half the interval from each end, since $qm\le n$. For any two different free sites $x,y$ of one minimal constraint, whenever $q\nmid(x-y)$ at least one of the two partitions separates them. Indeed in one partition $x$ belongs to a length-$m$ residue grid and $y$ cannot be in that grid. The primes dividing $x-y$ have total log weight at most $\ln n$, whereas
$$
 \vartheta(Q)=\sum_{q\le Q,\ q\ \mathrm{prime}}\ln q=(1+\eta+o(1))\ln n
$$
by the prime number theorem. Summing (2) for both partitions with weights $\ln q$ therefore gives
$$
 (\vartheta(Q)-\ln n)\,\gamma\,\mathbb E e_T\le 2\vartheta(Q) A.
 \tag{3}
$$

The number of unqueried coordinates is at most $r+e_T$, since deleting one point per minimal constraint gives a valid completion with all remaining sites present. The entropy of the leaf index is at most $\log_2 N_L$, so
$$
 H-r\le\log_2 N_L+\mathbb E e_T
 \le \log_2 N_L+
 \frac{2\vartheta(Q)}{\gamma(\vartheta(Q)-\ln n)} A .
 \tag{4}
$$
Under (1), $0\le A=o(H)$ since $m/n\to0$. Take $n\to\infty$ first at fixed $L$, then $L\to\infty$ using $\log_2 N_L=O_k(r\ln(2L)/\sqrt L)$. This proves $H\sim r$. The overlap assertion follows by taking both samples inside a fixed maximum set at cost $2(H-r)$ bits, then using one binomial mass at $\lceil H/4\rceil$ on $r$ trials with success probability $1/4$.

Thus a positive fractional deficit forces a positive rise of the shorter entropy density at **every** $m$ in the stated range, for large $n$. We cannot exclude such simultaneous rises. In particular neither the unconditional all-length overlap criterion nor Erdős #142 is settled here.

## The other side of a possible exception

The criterion also works looking forward. Suppose instead there is an $N=N(n)$ with
$$
 n\le N/((1+\eta)\ln N),\qquad H(N)/N\ge(1-o(1))H/n.
$$
Apply (1) at $N$ with test length $n$. Then $H(N)\sim r(N)$ and $r(N)\le\lceil N/n\rceil r(n)$ by interval restriction. Thus
$$
 (1-o(1))H\le nH(N)/N\le(1+o(1))r(n).
$$
Consequently an exceptional sequence with $(H-r)/H$ bounded below by a positive constant would require a fixed fractional drop in entropy per site on **both** sides. For fixed $\eta$, all admissible shorter lengths must have density higher than at $n$, and all admissible longer lengths must have density lower than at $n$, by factors bounded away from one. Otherwise one could extract a subsequence satisfying one of the criteria.

## Why scalar comparisons can still stall

Here is a test of the inequalities alone. Define real profiles $R(t),J(t)$ on $t\ge1$, initially $R=J=t$. At each $N=2^{2^j}$, $j=1,2,\ldots$, let $d=2^{1-j}$ be their current common density. Use
$$
\begin{array}{c|cc}
 & R(t)&J(t)\\ \hline
 N\le t\le2N & dN & d(t+N)/2\\
 2N\le t\le3N & dt/2 & 3dN/2
\end{array}
$$
and continue both at density $d/2$ until the next change. Both profiles are nondecreasing, with nonincreasing densities and hence subadditive. The negative logs of their densities are $O(\ln\ln(3t))$. For every $1\le m\le t/3$,
$$
 J(t)\le (1-b)R(t)+b\,t R(m)/m,\qquad b=\log_2(2(1-2^{-k})).
$$
Indeed, during a change $R(m)/m\ge d$ and $J(t)\le(R(t)+dt)/2$, with $b>1/2$. Elsewhere the claim follows from equal profiles and monotone densities. This even implies $J(t)-R(t)\le b( t J(m)/m-J(t))/(1-b)$ by rearrangement. Yet $J(2N)/R(2N)=3/2$ infinitely often, with a density drop on each side. These profiles only test scalar estimates. No progression system realizing them is claimed.
