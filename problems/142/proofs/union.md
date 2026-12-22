# A sharp union inequality and a criterion for counting progression-free sets

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge 3$. Write $F=F_k(n)$ for the number of subsets of $[n]$ avoiding all nonconstant $k$-term arithmetic progressions and $r=r_k(n)$ for their maximum size. Let $X,Y$ be independent uniform draws from this family. All logarithms are base two unless specified otherwise.

**Counting criterion.** Put $H=\log_2 F$, let $P_0$ be the probability that $X\cup Y$ is progression-free, and set
$$
c_k=2-\frac{\ln(4(1-(3/4)^k))}{\ln(2(1-2^{-k}))}>0.
$$
Then at every $n$,
$$
c_k(H-r)\le -\log_2 P_0\le 2(H-r).
$$
In particular, $H\sim r$ along a sequence if and only if $-\log_2 P_0=o(H)$ along it. We may even allow $o(H)$ pairwise disjoint progressions in the union, as made precise in Section 4. Every such progression necessarily uses points from both sets.

This addresses the Cameron–Erdős counting question related to Erdős #142. We do not obtain the required lower bound on the probability for every scale, or an explicit growth rate for $r$. The constant is sharp even on full intervals if the bound is to hold for every $n$. As the [tracker review](https://erdosproblemaday.com/submission/sf6wc7) observes, $n=k$ gives one edge. The best constant for sufficiently large $n$ remains a separate question.

## 1. Interpolation for bounded edge sizes

Let $\mathcal H$ be any finite hypergraph whose edges have sizes in $[1,k]$, now allowing $k\ge2$. A set is independent if it contains no edge. Write $r$ for the largest independent size and
$$
Z(t)=\sum_{I\ \mathrm{independent}}t^{|I|},\qquad
S_j(p)=1+p+\cdots+p^{j-1},\qquad
B(p)=(1-p)^r Z\left(\frac p{1-p}\right).
$$
**Theorem.** The function $\ln B(p)/\ln S_k(p)$ is nonincreasing on $0<p<1$. Equality at two distinct arguments occurs precisely when removing singleton-forbidden vertices and redundant edges leaves disjoint $k$-edges and isolated vertices.

We first record a scalar comparison. For $0<p<q<1$, the ratio $\ln S_j(q)/\ln S_j(p)$ increases strictly for integers $j\ge2$. Indeed, with $a=-\ln p$,
$$
\ln S_j(p)=\int_1^j \frac{a}{e^{at}-1}\,dt .
$$
For $b=-\ln q<a$ the ratio of the integrand for $b$ to that for $a$ increases strictly with $t$. Its logarithmic derivative is $a/(1-e^{-at})-b/(1-e^{-bt})>0$ since $x/(1-e^{-x})$ increases for $x>0$. The ratio of integrals is a weighted average of that increasing function of $t$. In particular, setting $\beta=\ln S_k(q)/\ln S_k(p)$ and passing to the limit in $j$ gives
$$
1<\beta<\frac{\ln(1-q)}{\ln(1-p)},\qquad
1-q<(1-p)^\beta.
$$

## 2. Proof by revealing the first missing point

Prove $B(q)\le B(p)^\beta$ by induction on the number of vertices. An edgeless hypergraph has $B=1$. Otherwise fix an inclusion-minimal edge $E$ of size $m$. Under the law on independent sets proportional to $x^{|I|}$ with $x=p/(1-p)$, query vertices of $E$ until the first absent one. Given that all earlier queries were positive, choose a remaining vertex of $E$ with the smallest conditional probability of inclusion. Resolve ties deterministically. Every proper subset of $E$ is independent, so each of these conditionings has positive probability.

Let $w_i$ be the probability of the first absence after $i$ positive answers, $0\le i<m$. Then
$$w_{i+1}\le p w_i\qquad(0\le i<m-1).$$
Indeed, condition on the first $i$ positive answers and consider the next vertex and the one that would follow a positive answer to it. Write $P_{ab}$ for the conditional probabilities of their two membership bits. Minimality of the first marginal gives $P_{10}\le P_{01}$. Deleting the first vertex injects the 10 states into the 00 states with weight ratio $x$, so $P_{10}\le xP_{00}$. It follows that $P_{10}\le p(P_{00}+P_{01})$, proving the inequality.

Consequently $w$ is a convex combination of the vectors with entries $p^i/S_j(p)$ for $0\le i<j$ and zero afterwards, $1\le j\le m$. Indeed, setting $w_m=0$, the coefficients
$$
S_j(p)\left(\frac{w_{j-1}}{p^{j-1}}-\frac{w_j}{p^j}\right)
$$
are nonnegative and reconstruct $w$ by telescoping. They sum to one since every vector and $w$ have total mass one.

Use the same query order for both parameters. In branch $i$ fix the first $i$ vertices present and the next absent. Discard edges containing the absent vertex and erase the present vertices from all remaining edges. The residual hypergraph has no empty edge and has independence number $r_i\le r-i$. Write $B_i$ for its normalized polynomial. The branch contribution at parameter $p$ is
$$
p^i(1-p)^{r-i-r_i} B_i(p)=w_i B(p).
$$
At $q$, apply the induction hypothesis to $B_i(q)$ and use $1-q<(1-p)^\beta$. Summing gives
$$
\frac{B(q)}{B(p)^\beta}
\le\sum_{i=0}^{m-1}(q/p^\beta)^i w_i^\beta.
$$
The right side is convex in $w$. At the prefix vector of length $j$ its value is $S_j(q)/S_j(p)^\beta\le1$ by the scalar comparison, with equality automatic for $j=1$. This completes the induction.

**Equality.** Disjoint $k$-edges each contribute a factor $S_k(p)$ to $B(p)$ and isolated vertices contribute one. Conversely, remove forbidden singleton vertices with all incident edges, and discard redundant supersets and repeated edges. This preserves $r$ and $Z$. With $v$ vertices left, the ratio in the theorem tends to $v-r$ at zero, since there are no singleton edges. If equality holds at two distinct parameters, the ratio is constant between them and hence everywhere by real analyticity. Thus the probability that a Bernoulli-$p$ subset is independent is
$$
(1-p)^{v-r} B(p)=(1-p^k)^{v-r}.
$$
If edges remain and the smallest size is $j$, the first nonconstant term by inclusion-exclusion is $-e_j p^j$, where $e_j$ counts size-$j$ edges. Hence all edges have size $k$ and their number equals $v-r$, the minimum size of a hitting set. Two intersecting edges could be hit together, saving one point. Thus the edges are disjoint.

## 3. Pairs and maximum sets

For any hypergraph as above put $F=Z(1)$. Exactly $3^{|I|}$ ordered pairs of independent sets have union equal to a given independent $I$, by assigning each point to the first set, the second or both. Thus $P_0=Z(3)/F^2$. Apply the theorem at $p=1/2$, $q=3/4$ to get
$$
\log_2 Z(3)-2r\le(2-c_k)(\log_2 F-r).
$$
Also $Z(3)\ge4^r$ by summing over subsets of one maximum set. These are precisely the two claimed bounds. A single $k$-edge shows that $c_k$ cannot be increased for hypergraphs of rank at most $k$.

Taking $q\uparrow1$ instead shows that the number $M$ of independent sets of maximum size satisfies
$$
\log_2 M\le\frac{\ln k}{\ln(2(1-2^{-k}))}(\log_2 F-r).
$$
For progressions the [logarithmic-density theorem](counting-addendum.md) therefore implies $M=2^{o(r)}$ off a set of logarithmic density zero. This statement concerns the largest sets, not all inclusion-maximal sets.

## 4. Allowing a small disjoint family in the union

Return to the interval and let $P_s$ denote the probability that the **maximum** number of disjoint $k$-term progressions in $X\cup Y$ is at most $s$. For integers $1\le s\le r$,
$$
0\le\log_2(P_s/P_0)\le O_k\left(s\log_2(2r/s)\right).
$$

Use the decision tree proved in [Sections 1 and 2 of the single-progression note](one-progression.md) with $L=(2r/s)^4$. Its log leaf count is $O_k(r\log(2L)/\sqrt L)$, and each leaf has at most $O_k(r\sqrt L)$ free points and at most $r$ fixed positive points.

Given a pair counted by $P_s$, take a deterministic maximal disjoint family of progressions in its union. Delete all their points from both sets. The resulting pair is counted by $P_0$. To recover the original pair, record its two original leaf indices, the deleted points and for each deleted point its three-way membership information. The two leaf indices restrict the candidate points to a universe of size at most $C_k r\sqrt L$, enlarging $C_k$ if needed so that this numerical upper bound exceeds $2ks$. The repaired pair may belong to other leaves, which does not affect decoding.

The log cost for both indices is $O_k((s^2/r)\log(2r/s))$. The other data cost at most
$$
\log_2\sum_{i=0}^{ks}\binom{\lceil C_k r\sqrt L\rceil}{i}3^i
=O_k(s\log(2r/s))
$$
by the binomial sum bound. Counting preimages proves the estimate.

Since $r\le H=O_k(r)$ by the decision tree, the counting conjecture is equivalent to the existence of integers $s=o(H)$ with $-\log_2 P_s=o(H)$. One direction already holds with $s=0$. In the other direction the cost of the repairs is $o(H)$, so Section 3 applies. This equivalence has no exceptional-scale hypothesis.

The comparison uses the [Cameron–Erdős counting question as stated by Morris, Ortega and Rué](https://arxiv.org/pdf/2607.17746). The first three sections do not use a container theorem. The fourth uses the earlier decision tree. We have not established priority.

## 5. A limitation of estimates within a single sparse subset

The sharp obstruction occurs even on induced subsets of intervals of size comparable to $r$. Take $b=2k-1$, $n=bm$ and a maximum progression-free set $A$ in $[0,m-1]$. Work in zero-based intervals. On
$$
U=\bigcup_{a\in A}(ba+\{0,\ldots,k-1\})
$$
the progressions are precisely the individual blocks. Indeed the low digits have second differences of magnitude less than $b$, so they and the high digits must separately form progressions. The high digits must be constant. There are $l=r_k(m)\ge r_k(n)/b$ blocks by partitioning the large interval into intervals of length $m$.

For independent uniform draws restricted to $U$, the number of disjoint progressions in the union has the binomial distribution with $l$ trials and success probability
$$
1-\frac{4^k-3^k}{(2^k-1)^2}.
$$
Each block is sampled independently from its proper subsets, and Section 3 computes its probability of remaining free. The probability of $o(l)$ or fewer successes is exponentially small in $l$, by summing the binomial probabilities. In fact equality holds in the lower bound of Section 3 for this induced hypergraph. Thus even degree one and a ground set of size comparable to $r$ cannot force the desired estimate by themselves. This example does not model the uniform distribution on the full interval.
