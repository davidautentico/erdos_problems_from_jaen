# Disjoint available progressions and exponential lower tails

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Use the [definitions and lower bounds](extension-cubes.md) for a uniform free subset $X$ of $[n]$. In particular $H=\log_2 F(n)$, $r=r_k(n)$, $\Delta=H-r$, $O(X)$ includes occupied sites, and $\Phi=\max_d M_{d,0}$ counts the most frequent step among the $k$-term progressions in $O(X)$. Write $\nu_D$ for the largest number of pairwise vertex-disjoint such progressions with steps in $D$, and $\nu$ for all steps. Let $\nu_d$ use just step $d$.

**Theorem.** For fixed $0<\varepsilon<1$ and every sufficiently large $n$ with $\Delta\ge\varepsilon H$,
$$
 \Pr(\nu<cH)\le 2^{-cH}
 \tag{1}
$$
for some $c=c(k,\varepsilon)>0$. Now fix $0<\delta<\beta<1$. Suppose also that some integer $1\le m\le n$ satisfies
$$
 Q=n/m\ge\beta\ln n,\qquad A=\lceil Q\rceil H(m)-H\le c_0 H.
 \tag{2}
$$
For sufficiently small fixed $c_0>0$ there is a deterministic $D$ with $|D|\le n^{1-(\beta+\delta)/2}$ and
$$
 \Pr(\nu_D<cH)\le 2^{-cH},\qquad
 \Pr(\Phi<n^\delta)\le\Pr(\max_d\nu_d<n^\delta)\le 2^{-cH}.
 \tag{3}
$$
Here $c,c_0$ may depend on $k,\varepsilon,\beta,\delta$. All asymptotic statements concern fixed parameters. If only $\liminf Q/\ln n\ge\beta$ is known, the same step bound holds after adjusting $c_0$. Indeed use $\beta'=\beta-(\beta-\delta)/8$ in Section 2, where the saving in the step exponent is $\beta'-(\beta'-\delta)/4+o(1)>(\beta+\delta)/2$.

In (3) the negative log probability has order $H$, since any maximum set has $\Phi=0$. This strengthens the [earlier lower-tail test](typical-runs.md) and permits a small fixed relative cost in (2). The key is to start with whole progressions on undetermined coordinates. Their availability can be tested locally without first constructing witnesses for blocked sites.

## 1. Disjoint families in a leaf

Use [Sections 1–2 of the decision tree proof](one-progression.md). Fix $L$ so large, depending only on $k,\varepsilon$, that the number of leaves is at most $2^{\varepsilon H/4}$ for large $n$. The tree fixes certain coordinates to zero or one and leaves a set $S$ undetermined. Each original progression avoiding fixed zeros gives a residual constraint after removing fixed ones. Sizes are between 2 and $k$, and the degree counting every label is at most $B=\sum_{j=2}^kL^{j-1}$. Conditional on a leaf, completions on $S$ are uniform among the subsets avoiding all constraints.

Leaves with $|S|\le r+\varepsilon H/2$ have total probability at most $2^{-\varepsilon H/4}$ by counting their completions. In any other leaf choose deterministically a maximal disjoint family of original progressions **entirely in $S$**. Its size is at least $bH$ for $b=\varepsilon/(2k)$, since removing its union leaves a free set. Each progression $P$ of this family contains a minimal residual constraint $E(P)$, chosen deterministically. These are distinct, even if a constraint has multiple original labels.

For any subfamily of size $h$ determined before sampling the completion, put $U_P$ equal to the union of **all** residual constraints meeting $P$. It includes $P$ and has size at most $k^2B$. At least $h/(k^3B^3)$ of these neighborhoods can be selected disjointly. Indeed for any intersection with $U_P$ choose a site there, an incident constraint, a site of that constraint and an incident family member. This gives at most $k^3B^3$ possibilities including $P$.

Given any feasible exterior, leaving $U_P$ empty has conditional probability at least $p=2^{-k^2B}$ by downward closure. This makes every site of $P$ available, since adding one site cannot complete a constraint of size at least two contained in the empty neighborhood. Disjoint neighborhoods keep the conditional lower bound valid after revealing previous successes and failures. For the number $J$ of successes,
$$
 \mathbb E[2^{-J}\mid\text{leaf}]\le(1-p/2)^{h/(k^3B^3)} .
$$
For $h\ge bH/2$ this gives $J\ge cH$ except with probability $2^{-cH}$ by Markov's inequality, decreasing $c$ to absorb other exponentially small errors. The successes are vertex-disjoint. Taking the whole family proves (1).

## 2. Restricting the steps

For any partition $\mathcal P$ into arithmetic progressions, including singletons, let $C(\mathcal P)$ count the distinct minimal residual constraints meeting multiple parts in the sampled leaf. By the [cut inequality, Section 1](cuts.md) and [its partition version](grid-threshold.md),
$$
 \mathbb E 2^{\gamma C(\mathcal P)}
 \le 2^{\sum_{G\in\mathcal P} H(|G|)-H},
 \qquad \gamma=\frac{\log_2(1+4^{-k^2B})}{k^3B^3}>0.
$$
This drops only crossing minimal constraints. Any original progression within one part that avoids fixed zeros contains a minimal constraint within that part after stripping fixed ones. The full decision subcubes remain disjoint, which allows summation of the relaxed counts.

Set $a=(\beta-\delta)/4$, $T=\beta\ln n$ and take
$$
 D=\left\{1\le d<m:\sum_{k<q\le T,\ q\ \mathrm{prime},\ q\nmid d}\ln q\le a\ln n\right\}.
$$
By the prime number theorem the total prime weight before excluding divisors is $(\beta+o(1))\ln n$ and there are $o(\ln n)$ primes. Every $d\in D$ is a multiple of one of $n^{o(1)}$ products of size at least $n^{\beta-a+o(1)}$. Thus $|D|\le n^{1-\beta+a+o(1)}$, as required.

Use consecutive pieces of length $m$ with a possible shorter end piece. For each of the primes also use two partitions starting from opposite ends. Take $\lfloor n/(qm)\rfloor$ strips of length $qm$, split each into its $q$ residue classes modulo $q$, and partition the remainder consecutively as above. Each partition has at most $\lceil Q\rceil$ parts of size at most $m$, so the exponent on the right of the cut inequality is at most $A$. For any fixed $\lambda>0$ with $c_0\le\gamma\lambda/2$, all these crossing counts are at most $\lambda H$ except with probability at most $(1+2T)2^{-\gamma\lambda H/2}$.

If $P$ has step $d\ge m$, its $E(P)$ crosses the consecutive partition, since it contains two sites at distance at least $m$. If $q\nmid d$, all sites of $P$ have different residues modulo $q$ since $q>k$. A site of $E(P)$ is in a full strip in at least one orientation, since $qm\le n$ and the strips from either end cover at least half the interval. Thus $E(P)$ crosses a partition for that prime. Distinctness of $E(P)$ and summation with weights $\ln q$ show that the number of family members outside $D$ is at most
$$
 \lambda H+\frac{2\lambda H}{a\ln n}\sum_{k<q\le T,\ q\ \mathrm{prime}}\ln q
 \le (1+4/a)\lambda H.
$$
Choose $\lambda$ so this is at most $bH/2$, then fix $c_0$. Apply Section 1 to the remaining family. The union bound costs exponentially little since $H\ge r=n^{1-o(1)}$ by Behrend's bound. On $\nu_D\ge cH$, some step contributes at least $cH/|D|>n^\delta$ disjoint progressions for large $n$. This proves (3).

## 3. What the probability test decides

Along any sequence tending to infinity the following are equivalent.

* $H\sim r$.
* $\Pr(\Phi=0)\ge 2^{-o(H)}$.
* For some $t=o(H)$, $\Pr(\nu\le t)\ge 2^{-o(H)}$.

Use [bound (2) for unique extensions](extension-cubes.md), then $\Phi=0\Rightarrow\nu=0$, then (1) on any subsequence with a fixed fractional deficit. The known comparison outside a set of logarithmic density zero therefore yields the second assertion there as well.

Along sequences with $A=o(H)$ and $\liminf Q/\ln n\ge\beta>0$, one may also use $\Pr(\Phi<n^\delta)\ge2^{-o(H)}$ for **one** fixed $0<\delta<\min(1,\beta)$, by (3). A polynomial lower bound would suffice. Neither that polynomial estimate nor the subexponential estimate is established at arbitrary lengths. Even the polynomial estimate alone would leave the case with no such comparison. The explicit asymptotic requested in Erdős #142 remains open.
