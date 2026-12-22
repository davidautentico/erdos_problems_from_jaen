# A lower bound for trace covers from adaptive interval queries

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. A free set contains no increasing $k$-term arithmetic progression. Let $X$ be uniform on the $F=F(n)$ free subsets of $[n]$, $H=H(n)=\log_2 F(n)$, and $O(X)=\{i\in[n]:X\cup\{i\}\text{ is free}\}$. Given an integer $t\ge0$, call $S$ admissible if it contains at most $t$ progressions of each step. A test $(S,Y)$ on an admissible $S$ prescribes a free subset $Y\subseteq S$ as the exact intersection with $S$. Write $C_t$ for the least size of a family of free rows realizing all tests, and $\tau_t(X)$ for the minimum number of deletions making $O(X)$ admissible. All logs except $\ln$ are binary.

**Interval bound.** For any fixed $\eta>0$, all sufficiently large $n$ and every integer $m$ with $1\le m\le n/((1+\eta)\ln n)$, put $A=\lceil n/m\rceil H(m)-H$. Then
$$
 \max\{\log(F/C_t),\ 2\mathbb E\tau_t(X)\}\le C_{k,\eta} A .
 \tag{1}
$$
This includes $t=0$. The trace loss is linear in the partition cost, avoiding the extra logarithmic factor in the [earlier estimate for $H-r_k(n)$](blocking-entropy.md) applied via $C_t\ge 2^{r_k(n)}$. It gives the polynomial ratio if $A=O(\log n)$. The proof uses a more local cost that can be much smaller when the algorithm stops early.

In particular, for $\Phi=\max_d e_d(O(X))$ with $e_d$ counting progressions of step $d$, one has $\Phi\le k\tau_0$, since each removed site hits at most $k$ progressions of a fixed step. Hence $\mathbb E\Phi\ll_{k,\eta} A$. Under the same comparison $C_t/F\ge1-O_{k,\eta}(A/(t+1))$ by Markov's inequality, since $\Phi\le t$ forces the row $X$ by the trace $X$ on $O(X)$. This controls a first moment. The [earlier bound on the second moment](typical-runs.md) has an additional subpolynomial term.

## 1. Distributing weights across many supports

Use any deterministic decision tree that asks membership of distinct coordinates along each path. The next question and whether to stop depend only on the previous answers. Assume that at termination the set $S$ of **all sites except those queried and answered zero** is admissible. Thus $X\subseteq S$. Let $P$ count positive answers, $N$ count zero answers at sites of $O(X)$, and $J=P+N$.

Assign the test $(S,X)$ weight $2^{-J}$ for each input $X$. To see feasibility, fix any free row $W$. Simulate the tree answering zero at every queried site outside $W$ and tossing a fair coin at each queried site in $W$. At termination output the simulated positive sites and the unqueried members of $W$. Equivalently run the tree on the intersection of $W$ with a uniform random subset of $[n]$, which is always free.

If $W\cap S=X$, then $X\subseteq W\subseteq O(X)$. Following the path of $X$ in this simulation requires at most $J$ prescribed coin tosses, since only queried sites in $O(X)$ can need a toss. On that path the output is $X$. For fixed $W$ these events for distinct realized tests are disjoint, so their weights sum to at most one. Every covering family therefore has size at least $F\mathbb E 2^{-J}$.

In fact this weight gives a **packing of disjoint fibers** of at least the same size. Choose one fair bit per site independently in advance, using the same bits for every simulated row. Retain the test for $X$ if the prechosen bits match the answers of $X$ on every queried site in $O(X)$. This has probability $2^{-J}$ since sites on one path are distinct. Every row realizing a retained test decodes to that test's $X$. Hence two different retained tests cannot share a realizing row. Some choice of the bits retains at least the expected number of tests.

At each reached node the conditional completions with the next bit one are paired by deletion with those with an available zero at that site. Hence $\mathbb E N=\mathbb E P$. Removing the $N$ sites from $O(X)$ leaves a subset of $S$. It follows that
$$
 \log(F/C_t)\le -\log\mathbb E 2^{-J}\le 2\mathbb E P,
 \qquad \mathbb E\tau_t\le\mathbb E P.
 \tag{2}
$$
In particular for $t=\lfloor n^\delta\rfloor$ it would suffice to find such trees with $O_{k,\delta}(\log n)$ expected positive answers.

## 2. Selecting low-probability questions

At each node write $S$ for the current complement of observed zeros. While $S$ is inadmissible take a progression of an excessive step entirely in $S$, breaking ties deterministically. Of its $j$ unqueried sites ($1\le j\le k$), ask one of smallest conditional probability $p$ of presence. This is a counting argument, with no computational efficiency claim.

Always
$$
 p\le \frac{2^{j-1}-1}{2^j-1}\le\frac{2^{k-1}-1}{2^k-1}.
$$
Indeed, condition further on every other site outside the $j$ sites. The possible subsets on the $j$ sites form a nonempty downset missing the whole set, since all other sites of the progression are fixed present. Their mean size is at most the mean over all proper subsets. To see this, the fraction retained on each size level is nonincreasing by double counting containment between consecutive levels. Reweighting the proper-subset size distribution by these fractions can only decrease the mean, by nonpositive covariance with size. Unconditioning and taking the smallest marginal gives the claim.

On a queried site $i$ put $w_i=\log(1/(1-p))$ if it is blocked in the completed $X$, zero otherwise. Let $W_*=\mathbb E\sum_i w_i$, counting only the questions asked. Conditional on the node the chance of being blocked is $1-2p$. Hence
$$
 \mathbb E P\le (2^k-1)\ln(2)\, W_*,
 \tag{3}
$$
using $\log(1/(1-p))\ge p/\ln 2$. One can also bound $\mathbb E P$ by the expected number of positive answers of this same tree continued to $t=0$, if its choices agree until stopping. The argument below permits different choices for each $t$.

## 3. Charging adaptive questions to an interval partition

Here is the adaptive version of [the blocking inequality, Section 2](blocking-entropy.md). Partition $[n]$ into arithmetic progressions $G$, allowing singletons. For each blocked queried site choose any witnessing progression, independently of this partition. Call the site separated if all other members of that witness lie outside its part. Then
$$
 2^{1-k}\mathbb E\sum_{i\text{ separated}}w_i
 \le \sum_G H(|G|)-H .
 \tag{4}
$$
Color the parts independently with two fair colors to give sides $U,V$. For fixed colors, start with the mutual information between the two side strings. At each node use the conditional distribution at that node and consider the mutual information between the two remaining strings. When a question on side $U$ is asked, its expected decrease is the mutual information of that bit with the remaining $V$ string by the chain rule. The same holds with the sides reversed. The coordinate is fixed at the node, so adaptivity has no further cost. Telescoping and discarding the nonnegative information remaining at the leaves bounds the sum of expected decreases by the initial information, at most $\sum_G H(|G|)-H$ by entropy subadditivity.

Each decrease is the expected binary relative entropy of the prediction given the opposite remaining bits relative to the original prediction at that node. If the rest of the witness lies on the opposite side, this new prediction forces zero and the contribution equals $w_i$. Earlier answers are already known. The query path and chosen witnesses do not depend on the colors. For each separated site this color event has probability at least $2^{1-k}$. Averaging proves (4).

Take $T=(1+\eta)\ln n$ and $\theta=\sum_{k<q\le T,\ q\ \mathrm{prime}}\ln q$. For each of these primes use two partitions. From each end in turn form $\lfloor n/(qm)\rfloor$ strips of length $qm$, split them by residues modulo $q$, and split the unfinished interval into consecutive pieces of length $m$ with a possible shorter last piece. Each partition has at most $\lceil n/m\rceil$ parts of size at most $m$. In one orientation a given queried site is in a full strip since $qm\le n$. If $q$ does not divide its witness step, all other sites of that witness have different residues from it. Summing (4) with weights $\ln q$ yields
$$
 (\theta-\ln n) W_*\le 2^k\theta A
$$
since the prime divisors of each step weigh at most $\ln n$. The prime number theorem gives $\theta=(1+\eta+o(1))\ln n$. This and (2)–(3) prove (1).

The charging estimate can use just the visited nodes. In particular with $T=\beta\ln n$ for $0<\beta<1$ and $n/m\ge T$, the expected number of positive answers at nodes where, conditional on the node, a blocked site always has some witness missing prime weight at least $a\ln n$ is $O_{k,\beta,a}(A)$ for fixed $a>0$. Choose a witness maximizing the missing weight, use (4) with these primes and sum (3) over those nodes. Here missing weight means the sum of $\ln q$ over the specified primes not dividing the step. Other nodes may concentrate on multiples of large products of small primes.

The partition cost is not known to be logarithmic at every length. The argument leaves open the polynomial estimate on full intervals, and the [plateau obstruction](trace-compression.md) still does not account for every possible exceptional scale.
