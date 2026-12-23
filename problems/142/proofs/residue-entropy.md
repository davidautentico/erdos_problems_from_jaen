# Completion counts under the exterior law

David Rosa · 23 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. A free set contains no increasing $k$-term arithmetic progression. Write $F(B)$ for the number of free subsets of $B$, $H=\log F([n])$, $r=r_k(n)$ and $\Delta=H-r$. Logs and entropies are in bits. Sample $X$ uniformly from the free sets.

## 1. Two tests on the same samples

For $q$ coprime to $(k-1)!$ use all residue classes $V$ modulo $q$. Write $U=X\setminus V$ and $A_U=\{y\in V:U\cup\{y\}\text{ is free}\}$. A progression touching $V$ lies inside it or meets it just once. Hence
$$
 \Pr(X\setminus V=U)=F(A_U)/2^H,\qquad h_V(X)=\log F(A_U)
$$
for free exteriors. Given $U$ the class is a uniform free subset of $A_U$. Use
$$
 D_q(X)=H-\sum_V h_V(X).
$$
Its mean is the dual total correlation of the classes. The sample value can be negative.

Also run the [membership tree, Section 2](one-progression.md) with a fixed integer threshold $L\ge2$. The leaf $T=T(X)$ specifies pins (fixed bits) and a set $S$ of remaining sites. Define $H_T$ as the log count in that leaf and $h^T_V$ as the log number of completions with the given exterior **staying in the leaf**. These are exactly the free subsets of $A_U$ agreeing with the pins in $V$. Put
$$
 D^T_q=H_T-\sum_V h^T_V.
$$
Write $C_q(T)$ for the number of distinct inclusion-minimal residual constraints in the leaf meeting several classes. Minimize over all constraints before testing for a crossing. Each constraint comes from an original progression by removing positive pins, after discarding all labels meeting a negative pin.

**Finite estimates.** There is $b=b(k,L)>0$, independent of the number and sizes of classes, such that for any $s>0$,
$$
\begin{aligned}
 \Pr(D^T_q\le b C_q(T)\mid T)&\le 2^{-b C_q(T)},\\
 \Pr(D_q<D^T_q-qs)&\le 2^{-s}.
\end{aligned} \tag{1}
$$
These estimates hold for any partition into $q$ parts using the actual completion counts, even when the formula using $A_U$ does not apply. Both estimates use the original sampling law. The first is conditional on the observed path, and the second accounts for removing that conditioning.

**Full intervals.** Use primes $\mathcal Q=\{k<q\le 2\ln n\}$ and weights $w_q=\ln q/\sum_{j\in\mathcal Q}\ln j$. Write $x_+=\max(x,0)$ and set
$$
 Z_L=\sum_{q\in\mathcal Q}w_q(D^T_q)_+,\qquad Z=\sum_{q\in\mathcal Q}w_q(D_q)_+ .
$$
For each fixed $\epsilon>0$, all sufficiently large fixed $L=L(k,\epsilon)$ and all sufficiently large $n$ with $\Delta\ge\epsilon H$, one has for some $c=c(k,\epsilon,L)>0$
$$
 \Pr(Z_L\le cH)\le 2^{-cH},\qquad
 \Pr(Z\le cH)\le 2^{-cH/\ln n}. \tag{2}
$$
Conversely, whenever $\mathcal Q$ is nonempty,
$$
 \Pr(Z_L\le\Delta+1,\ Z\le\Delta)\ge 2^{-\Delta-1}. \tag{3}
$$
Thus along any sequence tending to infinity, $H\sim r$ **if and only if** for every fixed integer $L\ge2$ there is some $t_L=o(H)$ with $\Pr(Z_L\le t_L)\ge 2^{-o(H)}$. For the unrestricted counts alone a sufficient condition is $\Pr(Z\le o(H))\ge 2^{-o(H/\ln n)}$. No plateau of entropy density is required. We have no proof of either probability bound at every length.

## 2. Information in a disjoint family of pairs

Fix the leaf, write $\mu$ for its uniform law and $C=C_q(T)$. Assume $C>0$. The degree before simplifying constraints is bounded by $B=\sum_{j=2}^k L^{j-1}$, and their sizes are between 2 and $k$. For each crossing minimal constraint $E$ take its neighborhood $N_E$, the union of constraints meeting it, of size at most $k^2B$. Greedily select $m\ge C/(k^3 B^3)$ such constraints with disjoint neighborhoods. Indeed to reach a competing constraint choose a site in $N_E$, an incident constraint, a site on that constraint, and an incident competitor.

In each selected $E_i$ choose two sites in different parts, making a pair $P_i$. Write $R=S\setminus\bigcup_i P_i$. Given $X_R$, the pairs are independent under $\mu$ since no constraint meets two pairs. If on $N_{E_i}\setminus P_i$ precisely $E_i\setminus P_i$ is occupied, the pair has law $u$ uniform on $00,01,10$. Any obstruction to the first three words involving a pair site would give a constraint properly contained in $E_i$. The word $11$ fills $E_i$.

Call this pattern on the nonpair sites a success. Given any feasible exterior of $N_{E_i}$, the probability of success is at least $a=2^{-k^2 B}$, by prescribing both pair bits zero too. Indeed any constraint damaged by the occupied prescription would meet $E_i$ and lie in its neighborhood, contradicting minimality. By disjointness the same bound holds given earlier success indicators. Thus the number $M$ of successes satisfies $\mathbb E_\mu 2^{-M}\le (1-a/2)^m$.

Let $\nu$ be uniform on a nonempty event within the leaf and $t=\log(1/\mu(\text{event}))$. Put $B_i'=(X_R,X_{P_1},\ldots,X_{P_{i-1}})$. If $I_i$ is the mutual information between the two bits of $P_i$ conditional on $B'_i$ under $\nu$, then
$$
 t\le c_1 C\quad\Longrightarrow\quad \sum_i I_i\ge c_2 C \tag{4}
$$
for positive constants depending only on $k,L$. Indeed Jensen gives $\mathbb E_\nu M\ge -m\log(1-a/2)-t$. On a successful history the reference conditional law is $u$. Its mutual information $I(u)=2h_2(1/3)-\log 3$ is positive, where $h_2$ is binary entropy. By continuity and compactness there is $\kappa>0$ such that a law on the three words with mutual information below $I(u)/2$ has relative entropy from $u$ at least $\kappa$. By the chain rule for relative entropy, exposing $R$ then the pairs, the expected number of these bad successful histories is at most $t/\kappa$, since the total relative entropy is $t$. All other successes contribute at least $I(u)/2$ each in the conditional average. This proves (4) by taking $c_1$ small enough.

## 3. Simultaneous resampling and repair

Independently mark each part with probability $p$. Denote the union of marked parts by $J$. Draw $X$ under $\nu$ independently of $J$. Keep $X$ off $J$. In each marked part $V$ draw a fresh completion from the conditional **leaf law** given the original exterior $X\setminus V$, independently given $X,J$. Call the result $Y$.

Write $\mathcal H$ for entropy. By conditioning the fresh bits also on the original sample,
$$
 \mathcal H(Y\mid J)\ge
 \mathcal H(X_{S\setminus J}\mid J)+p\,\mathbb E_\nu\sum_V h^T_V .
$$
The first term has a strict projection bound
$$
 \mathcal H(X_{S\setminus J}\mid J)
 \ge(1-p)(H_T-t)+p(1-p)\sum_i I_i . \tag{5}
$$
For each fixed marking expand the entropy of retained sites in the order $R$ (one bit at a time), then the pairs as blocks. Lower bound each term by conditioning on the full preceding blocks, including erased bits. Each single bit survives with probability $1-p$. In a pair the two parts are distinct. Its expected contribution under the full preceding conditioning is at least $(1-p)^2$ times the joint conditional entropy plus $p(1-p)$ times the sum of the two individual conditional entropies. This gives (5) by the chain rule. Different pairs need no independence of their markings.

A minimal constraint can fail only if it meets at least two marked parts. For zero or one the original sample or a single legal resampling protects it. Given $J$, clear a predetermined site of each minimal constraint meeting two or more marked parts, regardless of its bits. The repaired row lies in the leaf, as the pins never change and all minimal constraints hold. Given $J$ at most one bit per such constraint is lost. With $K=\binom k2$,
$$
 \mathcal H(Y\mid J)\le H_T+K p^2 C .
$$
Combining gives
$$
 p\,\mathbb E_\nu D^T_q \ge p(1-p)\sum_i I_i-Kp^2 C-(1-p)t. \tag{6}
$$
Take $0<p\le1/2$ fixed with $Kp\le c_2/4$. For $t\le\min(c_1,pc_2/8)C$ we have $\mathbb E_\nu D^T_q\ge c_2 C/8$. Apply this to the event in (1), taking $0<b<\min(c_1,pc_2/8,c_2/8)$. An empty event or $C=0$ gives the bound immediately.

## 4. Paying for the pins under the actual exterior law

For each part let $a_V(X)$ be the sum over queries in that part of the negative log probability of the observed answer given the path so far under the original uniform law. Forced queries cost zero. Then
$$
 \sum_V a_V=H-H_T,\qquad
 h_V-h^T_V=-\log\Pr(T\mid X\setminus V).
$$
With the exterior fixed, branch only on queries in $V$, using the **original** answer probabilities at those nodes and following the exterior deterministically elsewhere. The total path mass $2^{-a_V}$ summed over possible terminal leaves is at most one. This remains true if some branches become infeasible. Dividing by the actual conditional path probabilities shows
$$
 \mathbb E[2^{h_V-h^T_V-a_V}\mid X\setminus V]\le1 .
$$
Write $W_V=h_V-h^T_V-a_V$. Convexity yields
$$
 \mathbb E 2^{(D^T_q-D_q)/q}\le q^{-1}\sum_V\mathbb E 2^{W_V}\le1.
$$
Markov gives the second line of (1). In expectation $\mathbb E D_q\ge\mathbb E D^T_q$ by Jensen. The conditional estimate is important since the exteriors for different parts come from the same row.

## 5. All lengths and both directions

Fix $\Delta\ge\epsilon H$ and take $L$ large enough that the log leaf count is at most $\epsilon H/4$ by the cited tree bound. Except on leaves of probability at most $2^{-\epsilon H/4}$, we have $|S|\ge r+\epsilon H/2$ by counting completions. A maximal disjoint family of original progressions in $S$ has size at least $\epsilon H/(2k)$, since deleting their union leaves a free set. Each contains a distinct minimal residual constraint with at least two sites. For a progression of step $d$, all sites are distinct modulo each $q\in\mathcal Q$ with $q\nmid d$. The total log weight of divisors of $d$ is at most $\ln n$ and the prime number theorem gives total weight $(2+o(1))\ln n$. Thus $\sum_q w_q C_q(T)\ge \epsilon H/(6k)$ for large $n$.

Discard terms with $C_q(T)<\epsilon H/(12k)$. Apply the first bound of (1) conditionally for the retained terms, and the second unconditionally for every prime, using $s=b\epsilon H/(24kq)$. Their weighted contribution to $Z_L$ is at least $b\epsilon H/(12k)$ outside an error $2^{-\Omega(H)}$. For $Z$ it is at least half as large outside an error $2^{-\Omega(H/\ln n)}$. There are at most $2\ln n$ primes and $H\ge r=n^{1-o(1)}$ by the [digit bound](counting-addendum.md), so the errors give (2).

For (3) fix a maximum free set $A$. On $X\subseteq A$ all subsets of $A\cap V$ are possible given the exterior. Hence $D_q\le\Delta$. In any leaf meeting this cube exactly $2^{|A\cap S|}$ cube rows occur, and $h^T_V\ge |A\cap S\cap V|$. Under the uniform law on this cube the expectation of $2^{H_T-|A\cap S|}$ is at most $2^\Delta$ by summing leaf sizes. Thus with conditional probability at least half, $D^T_q\le\Delta+1$ for every $q$. The cube has original mass $2^{-\Delta}$. This proves (3) and the assertions following it.

## 6. Why the distinction matters

Even with arithmetic classes, one cannot extend the unrestricted sufficient test to probability $2^{-o(H)}$ for arbitrary subfamilies of the progression constraints. Let $a$ tend to infinity, $a\mid N$, $a=o(\ln N)$, and $n=(k+1)N$. On the first $N$ sites impose all progressions **within** consecutive disjoint blocks of length $a$. On the rest impose just $N$ disjoint consecutive progressions of length $k$. The first portion costs $h=(N/a)\log F([a])=o(N)$ bits by the interval tree bound and Szemerédi's theorem. For this weakened system $H=h+N\log(2^k-1)$ and $r\le h+(k-1)N$, so the deficit is linear.

With probability $2^{-h}$ the first portion is empty. For every prime $q>\max(a,k)$ all its sites then contribute a bit each to the sum of the class log counts. Each of the last $N$ edges contributes at least $k-1$ bits, since at most one site is forced. Thus
$$
 D_q\le h-N+N(\log(2^k-1)-(k-1))<0
$$
for large $N$. The remaining primes have total normalized weight $o(1)$ and $D_q\le H$. So $Z=o(H)$ on mass $2^{-o(H)}$ despite a linear deficit. The deleted progressions are essential to this example. The counting comparison at every length for the full system and the explicit formula in Erdős #142 remain open.
