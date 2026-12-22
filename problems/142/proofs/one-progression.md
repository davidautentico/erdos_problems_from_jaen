# A single-progression test for the counting problem at every scale

David Rosa · AI-assisted research with Codex

Fix an integer $k\ge3$. On $[n]=\{1,\ldots,n\}$ let $F$ and $G$ count subsets containing respectively zero and exactly one nonconstant $k$-term arithmetic progression. Count each progression once, in increasing order. Write $r=r_k(n)$ for the maximum size of a set counted by $F$. All three quantities depend on $n$ and $k$. Logs in entropy bounds are base two.

**Proposition.** For every $0<\varepsilon<1$ there is $c=c(k,\varepsilon)>0$ such that at every sufficiently large $n$,
$$
\log_2 F>(1+\varepsilon)r \quad\Longrightarrow\quad G\ge c r F.
$$

In particular, $G=o(F\log F)$ along any sequence suffices for $r\sim\log_2 F$ there. We give a proof of $\log F=O_k(r)$ below as part of the argument. Since $F\ge 2^r$, the conclusion follows. Equivalently, if $X$ is uniform among the sets counted by $F$, the expected number of missing points whose insertion creates exactly one progression is $kG/F$. This follows by deleting any one of the $k$ points of the unique progression. The sufficient condition can thus be tested without knowing $r$.

This concerns the Cameron–Erdős counting question and gives a conditional route toward Erdős #142. We do not prove the smallness condition or an explicit growth law for $F$. The result imposes no regularity assumption on adjacent scales.

### Comparison to earlier work

[Morris, Ortega and Rué](https://arxiv.org/pdf/2607.17746) prove the all-scale constant-factor bound in their Theorem 1.4. We adapt the product and random grid ideas in their Section 5. The decision tree below records both positive and negative answers. This produces disjoint subcubes that remain disjoint even when the free coordinates are edited to introduce a progression. The last step recovers exactly one progression despite coincidences of residual edges. We have not established priority.

## 1. Supersaturation far above the maximum

For every fixed $a>0$, whenever $V\subseteq[n]$ and $t=|V|/r$ is above a sufficiently large constant depending on $a,k$, the number of progressions in $V$ exceeds $|V|t^a$.

To see this take $B=a+2$, $m=\lfloor n/t^B\rfloor$. The Behrend lower bound (equation (2) in the paper above, applied to triples) gives $t\le n/r\le\exp(O(\sqrt{\log n}))$, so $m$ tends to infinity uniformly. Put $u=\lfloor n/(2m)\rfloor$. Taking extremal low and high digits in $[m]$ and $[0,u-1]$ in base $2m$ gives $r\ge r_k(m)r_k(u)$. Indeed, each second difference of the low digits in a progression must be a multiple of $2m$ of absolute value below $2m$. Thus both digit sequences are progressions and both must be constant. Applying Behrend to $u$ gives
$$
r_k(m)/m\le (r/n)\exp(O_B(\sqrt{\log t})).
$$

Choose a prime $2n<p<4n$ by Bertrand's postulate. Pull $V$ back to $[m]$ along $i\mapsto b+si\pmod p$, with $b$ uniform and $s$ independently uniform nonzero. The expected size of this preimage is $m|V|/p$, at least $2r_k(m)$ for large $t$. Every progression in the preimage maps to an ordinary progression in $V$ because second differences have magnitude below $p$. Each fixed progression in $V$ has probability at most $m(m-1)/(p(p-1))$ of appearing, by tracking its two endpoints under the inverse affine permutation. The map is injective. Deleting a point per progression from the preimage shows that the expected number of its progressions is at least $m|V|/(2p)$. Consequently $V$ contains at least $|V|(p-1)/(2(m-1))$ progressions, as required.

## 2. A decision tree independent of the extremal number

For $L\ge2$ construct a partition by membership queries. Each leaf fixes some coordinates to zero and others to one. Its free coordinates carry constraints of sizes $2$ through $k$. The valid completions are precisely the subsets containing no entire constraint. The full subcubes, including their invalid completions, are disjoint.

Start with all progressions as constraints. When a point is excluded, discard every constraint containing it. When included, erase it from those constraints. Keep all copies, including repeated constraints and those containing other constraints. Each surviving constraint retains its original label. A singleton forces exclusion. Discard infeasible branches. Process forced points in increasing order. In ties below choose the largest point, then the largest size.

After propagating forced exclusions let $d_j(x)$ be the current degree of a free point $x$ among size $j$ constraints, and let
$$
M=\max_{x,\,2\le j\le k} d_j(x)^{1/(j-1)}.
$$
Use zero for an empty maximum. Stop if $M\le L$. Otherwise query a maximizing point, recording its maximizing size $j$, and branch on the answer. Only unforced queries are counted. The terminal degree is at most $D=\sum_{j=2}^k L^{j-1}$.

**Claim.** The log of the number of leaves is $O_k(r\log(2L)/\sqrt L)$, uniformly for $L\ge2$ and sufficiently large $n$.

Group queries along a path by $b\le M<2b$, for $b=L,2L,4L,\ldots$. The groups need not occur in order. At the first query of a given group, if $v$ points remain free, then $v\le C_k r\sqrt b$. Indeed, all progressions wholly among those points are still size $k$ constraints. For $v/r$ large, Section 1 with $a=2k$ and the size $k$ degree bound give $(v/r)^{2k}\le (2b)^{k-1}$. Smaller ratios are absorbed in the constant. Thus the group has at most $C_k r\sqrt b$ queries.

Each positive answer in this group at maximizing size $j$ creates at least $b^{j-1}$ constraints of size $j-1$. Count only these births for this group and size. Any pair of free points occurs together in at most $K=\binom{k}{2}$ constraints, by the positions they can occupy in an original progression. Just before a counted birth, the degree at size $j-1$ is at most $(2b)^{j-2}$, with zero singletons before any query. Immediately after that query each remaining point has degree at size $j-1$ at most $(2b)^{j-2}+K$.

Charge each counted new constraint to the first of its points subsequently removed from the free coordinates, or to a point still free at the leaf if it survives. At the last counted birth involving a given charged point before its removal or termination, all earlier constraints charged to it are still present. Thus each point receives at most $(2b)^{j-2}+K$ charges for this group and size. Summing over sizes, the group has at most $O_k(r/\sqrt b)$ positive answers.

Encode the positions of positive answers separately within each group. This determines the entire path. When decoding, the current state specifies the next group, query and index within that group, including when a group reappears. By the binomial sum bound the log cost per group is $O_k(r\log(2b)/\sqrt b)$, using the trivial bound of one bit per query for bounded $b$. There are only finitely many possible groups at fixed $n$, since degrees are bounded by the initial number of progressions. Summing the geometric series with its linear factor proves the claim. The proof uses $r$ to bound the number of codes, but the tree makes no queries to an extremal-number oracle.

At a leaf the same supersaturation estimate gives at most $O_k(r\sqrt L)$ free points. Taking $L=2$ proves $\log_2 F=O_k(r)$.

## 3. A uniform estimate from bounded-degree subsets

For each leaf let $S$ be its free points and $\mathcal P(S)$ the progressions wholly contained in them. Define
$$
Q_L(n)=\max_{S\text{ from a leaf}}
\sum_{J\subseteq\mathcal P(S)}(-1)^{|J|}2^{|S|-|\bigcup J|}.
$$
By inclusion-exclusion the sum counts progression-free subsets of $S$. We have discarded all conditions involving fixed positive coordinates, so this bounds the number of completions of the leaf from above. Conversely every set counted by this sum is itself allowed on $[n]$. Therefore
$$
0\le \log_2 F-\log_2 Q_L(n)\le O_k(r\log(2L)/\sqrt L).
$$
In particular $\log_2 Q_L(n)\sim\log_2 F$ for any $L\to\infty$. Each point in a sum belongs to at most $L^{k-1}$ progressions. This is a uniform reduction to counting on restricted sets, with an explicit finite procedure that takes only $k,n,L$ as inputs. Evaluating the sums can still be expensive. It leaves the growth rate in terms of $n$ undetermined.

## 4. Introducing a single progression

We prove a quantitative version. For $K=\binom{k}{2}$ and $D=\sum_{j=2}^k L^{j-1}$ we have
$$
0\le \log_2 F-r\le O_k(r\log(2L)/\sqrt L)+k\,2^{k^2D+kK^2}\,G/F.
$$
This implies the proposition by taking $L$ large in terms of $k,\varepsilon$.

Choose a uniform progression-free set $X$ and let $T$ denote its leaf. For each leaf take a maximal disjoint family of inclusion-minimal residual constraints. Write $a_T$ for its size and $v_T$ for the number of free points. Its union meets every constraint. Taking all free points outside that union together with all fixed ones gives a progression-free set. Thus $v_T\le r+k a_T$. The base-two entropy chain rule gives
$$
\log_2 F=H(T)+H(X\mid T)\le \log_2(\#\text{leaves})+r+k\,\mathbb E a_T.
$$
Here $T$ is determined by $X$, and a leaf has at most $2^{v_T}$ completions.

For each member of this disjoint family $E$ let $U$ be the union of constraints meeting $E$. We have $E\subseteq U$ and $|U|\le k^2 D$. In each valid completion clear $U$ and insert $E$, changing no fixed coordinate. Every new progression has residual constraint equal to $E$ by minimality and the clearing rule. At least one such progression exists. For a fixed $E$ the multiplicity of the map is at most $2^{k^2D}$. Outputs from distinct members are disjoint because their surviving violated constraints identify $E$. Outputs from different leaves are disjoint because their fixed decisions differ.

We now have at least $F\,\mathbb E a_T/2^{k^2D}$ distinct sets whose progressions all share at least two points. To convert each to a set with exactly one progression, keep its lexicographically first progression $P$ and delete every point outside $P$ belonging to any other progression. No new progression is created. The output determines $P$. Every deleted point lies in a progression sharing two points with $P$. There are at most $K^2$ such candidate progressions, by choosing two points of $P$ and their positions. Hence at most $2^{kK^2}$ preimages are possible, even across different leaves. Thus $G\ge 2^{-k^2D-kK^2}F\,\mathbb E a_T$, as needed.

## 5. Why a pointwise estimate is insufficient

It is tempting to try to show that **every** progression-free set has $o(r)$ missing points creating exactly one progression. This is false, even for an exponentially large family. Put $b=2k-1$, $n=bm$ and use zero-based intervals. Fix a progression-free $A\subseteq[0,m-1]$ of maximum size $s=r_k(m)$. Inside the union of blocks
$$
\bigcup_{a\in A} (ba+\{0,\ldots,k-1\})
$$
every progression lies within one block. The second difference of the low digits has magnitude at most $2k-2<b$, hence is zero, and the high digits must be constant by the choice of $A$.

Omit one point from each block independently. This gives $k^s$ distinct progression-free sets, each with at least $s$ insertions creating exactly one progression. Partitioning the ambient interval into $b$ intervals of length $m$ gives $s\ge r/b$. Yet these examples occupy at most $(k/(2^k-1))^s$ of the uniform distribution because *any* proper subset of each block is allowed. The argument for the sufficient condition must control an average or use other information.
