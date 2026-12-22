# A second-moment bound from interval partitions

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Let $F(n)$ count subsets of $[n]$ free of nonconstant $k$-term arithmetic progressions, $H(n)=\log_2 F(n)$, $r=r_k(n)$ the largest free size, and $X$ a uniform free set. Abbreviate $F=F(n)$ and $H=H(n)$. A site is available if adding it to $X$ leaves a free set, including when it already belongs to $X$. For a positive integer $d$ write $M_d=M_{d,0}$ for the number of step-$d$ progressions all of whose sites are available. Let $T_{d,j}$ count sets with exactly $j$ progressions in total, all disjoint and of step $d$. Logs are binary except $\ln$.

**Theorem.** For any fixed $\eta>0$, all sufficiently large $n$, and any integer $m\ge1$ with $Q=n/m\ge(1+\eta)\ln n$, put
$$
 A=\lceil Q\rceil H(m)-H.
$$
Uniformly in $d$ and integers $j\ge1$,
$$
 \boxed{\displaystyle
 \mathbb E M_d^2\le C A(1+A),\qquad
 T_{d,j}/F\le C^j A(A+j)^{j-1}.}
 \tag{1}
$$
Here and below constants may change and depend only on $k,\eta$. The earlier [degree comparison](available-degrees.md) gives a loss exponential in a square root of a logarithm for fixed order. Here the bound is linear in $A$ after taking a square root for $A\ge1$. The argument uses a likelihood ratio for the two sides of a partition and chooses repairs using only bits already fixed. A [companion note](typical-runs.md) controls the maximum chosen **after** observing the sample.

In particular, for $\alpha=1/\lceil\log_2 k\rceil$,
$$
 \sum_{l=1}^J\ \max_{2^l\le n<2^{l+1}}
 \frac{\max_d \|M_d\|_2}{H(n)}
 \ll_k J^\alpha\log(2J).
 \tag{2}
$$
These are partial results toward Erdős #142. We do not know that the cost $A$ can be made subpolynomial.

## 1. An exponential moment for a cut

Expose membership bits in natural order. Write $p_i=\Pr(i\in X\mid X\cap[i-1])$. By deletion $p_i\le1/2$. Let $w_i$ be zero for an available site and $\log(1/(1-p_i))$ otherwise. Write $W=\sum_i w_i$ for the **sample** sum. We prove
$$
 \mathbb E 2^{cW}\le 2^{A/4}
 \tag{3}
$$
with $c=c(k,\eta)>0$.

First fix a partition into arithmetic progressions of cost $A'=\sum_P H(|P|)-H$. Color its parts with two colors, forming sides $U,V$. For each bit let $p_i^*$ be its conditional probability given the past and the entire opposite side. Let $l_i,l_i^*$ denote the probabilities assigned to the actual bit by the two predictions $p_i,p_i^*$. Put
$$
 B_U=\sum_{i\in U:\ p_i^*=0}\log\frac1{1-p_i},\qquad
 R_U=\prod_{i\in U} l_i/l_i^*
$$
and similarly for $V$. Given $X_V$, exposing the bits in $U$ gives $\mathbb E[R_U 2^{B_U}\mid X_V]\le1$. Indeed the conditional expectation of the next likelihood ratio is the sum of the unstarred probabilities over outcomes of positive starred probability. If $p_i^*=0$ it is $1-p_i$, exactly canceled by the extra factor, and otherwise it is at most one. All ratios are evaluated on positive-probability outcomes.

Writing $P_U,P_V$ for marginal probabilities of the observed side strings, the chain rule gives
$$
 R_U R_V=F P_U P_V.
$$
The numerator of the product is $1/F$ and the denominator is the product of the two conditional string probabilities. By Hölder with four factors,
$$
 \mathbb E 2^{(B_U+B_V)/4}
 \le \left(\frac{\mathbb E[R_U2^{B_U}]\,\mathbb E[R_V2^{B_V}]\,
                   \mathbb E[1/P_U]\,\mathbb E[1/P_V]}F\right)^{1/4}
 \le 2^{A'/4}.
 \tag{4}
$$
Indeed the inverse marginal expectations are support sizes, bounded by the products of the free counts on their respective parts.

For each blocked site choose one progression witnessing the block, before choosing a partition or colors. As in [the blocking estimate](blocking-entropy.md), take a random prime $k<q\le (1+\eta)\ln n$ with probability proportional to $\ln q$, and one of two orientations uniformly. From that end divide $\lfloor n/(qm)\rfloor$ strips of length $qm$ by residues modulo $q$, and split the leftover into consecutive parts of length $m$ and possibly one shorter. Thus $A'\le A$. Each site is in a full strip in at least one orientation, and if $q$ does not divide the chosen step, all other sites of the witness are outside its part. The log weight of prime divisors of the step is at most $\ln n$ whereas the total weight is $(1+\eta+o(1))\ln n$ by the prime number theorem. Consequently the probability of separation is bounded below. With independent fair colors, the other sites are then all on the opposite side with conditional probability at least $2^{1-k}$. In this case $p_i^*=0$. Thus for each fixed sample the mean of $B_U+B_V$ over the cuts is at least $4cW$ for some fixed $c>0$. Jensen and (4) give (3).

## 2. Counting sites by earlier bits

Flag a site if it is occupied with $p_i<1/4$, or blocked with $p_i\ge1/4$. Denote the number of flags by $Z$, and the count of the first kind by $N$. The second count is at most $W/\log(4/3)$.

We claim for every integer $j\ge1$ that
$$
 \mathbb E Z^j\le (Cj)^j A(A+j)^{j-1}.
 \tag{5}
$$
First, $\mathbb E W^j\le C^j A(A+j)^{j-1}$. For $A\le1$, use $(c\ln 2)^j W^j/j!\le 2^{cW}-1$ and (3). For $A\ge1$, the tail at $A/(4c)+x$ is at most $2^{-cx}$, so $\|W\|_j\le C(A+j)$ by integration. Absorb $(A+j)/A\le1+j$ into the exponential constant.

Conditional on the past, the blocking probability is $1-2p_i$, by pairing the completions containing $i$ with those allowing its insertion. Hence the conditional mean of the indicator for a flag of the first kind is at most twice the conditional mean of $w_i$, since for $p_i<1/4$ we have $(1-2p_i)\log(1/(1-p_i))\ge p_i/2$. In particular $\mathbb E N\le 2\mathbb E W$. For $j\ge2$ write $N_i$ for the running count through $i$. The increments are zero or one, so
$$
 \mathbb E N^j\le j\mathbb E\sum_i (N_{i-1}+1)^{j-1}(N_i-N_{i-1})
 \le 2j\mathbb E[(N+1)^{j-1}W].
$$
The predictable factor is essential since $w_i$ can depend on the future. Put $u=\|N\|_j$. Use the predictable bound $(N_{i-1}+1)^{j-1}\le j^{j-1}+e N_{i-1}^{j-1}$, according as $N_{i-1}<j$ or $N_{i-1}\ge j$. Thus by Hölder
$$
 u^j\le2j^j\mathbb E W+2ej u^{j-1}\|W\|_j.
$$
Either the first term is at least half the left side or $u\le4ej\|W\|_j$. This proves (5) with the bound on the second kind of flag.

## 3. Ordered repair

Fix $d$ and a set counted by $T_{d,j}$. Process the interval in order, copying its bits except for the following decisions. At the first term $i$ of each of the $j$ progressions, evaluate $p_i$ using the already written output prefix. If $p_i\ge1/4$, delete the first term. Otherwise keep it and delete the last term of that progression. No other edits are made.

Every prefix is free since each completed progression has lost one term and the input had no other progressions. A free prefix has positive probability by extending with zeros. The disjointness of the progressions prevents contradictory edits even if their spans interlace. The final set is free, and each first term is flagged. Indeed a deleted first term is blocked by its remaining progression, and a retained first term has the required low probability. The output and the marked starts recover the input by filling their runs. Therefore
$$
 T_{d,j}/F\le\mathbb E\binom Zj\le \mathbb E Z^j/j!,
$$
which proves the second bound of (1). In particular $G_d/F\le C A$ for $G_d=T_{d,1}$.

## 4. Available runs

A run counted in $M_d$ can be filled after clearing $O_k(1)$ sites. Indeed any other progression created must meet the run at least twice, as every run site is individually available. All possible outside points of such progressions are determined by pairs from the run, with at most $\binom k2$ progressions per pair. Delete all occupied candidates outside the run, then fill it. The resulting unique progression identifies the run, and the original bits on it and the candidate sites specify the input. Thus $\mathbb E M_d\le C_k G_d/F$.

For an ordered pair of available runs, at most $O_k(1)$ choices of the second per first meet it or create a further progression entirely in the union. For the latter, two points in one run determine a third in the other up to bounded choices, fixing the relative translation as $d$ is fixed. For every remaining pair the same deletion argument applied to the union leaves exactly those two disjoint progressions. There are at most two orders to record and $O_k(1)$ bits to restore. Consequently
$$
 \mathbb E M_d^2\le C_k(\mathbb E M_d+T_{d,2}/F).
$$
This proves the first assertion of (1), including zero cost.

Finally use $T_{d,2}/F\le r^2$ by deleting first terms and marking their second terms among at most $r$ occupied sites. The same argument gives $G_d/F\le r$. Hence $\|M_d\|_2\ll_k H$. In the [dyadic argument for the first moment, Section 3](run-charge.md), for large $l$ take $\eta=1$, $2^l\le n<2^{l+1}$ and $m=2^{l-s}$ with $s=\lceil3\log l\rceil$. There $A/H\ll_k l^{-3}+b_{l+s}-b_{l-s}$ when the difference is at most one, with $b_i=-\ln(H(2^i)/2^i)$ nondecreasing and $O_k((1+i)^\alpha)$. For larger differences use the trivial norm estimate above. Since $\sqrt{A(1+A)}\le A+1$ and $H\ge r=n^{1-o(1)}$, the additive reciprocals are summable. Each increment occurs $O(\log(2J))$ times up to $J$, proving (2).
