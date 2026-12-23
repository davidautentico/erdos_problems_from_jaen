# The probability of seeing no heavily repeated step

David Rosa · 23 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Let $X$ be uniform on the $F=F_k(n)$ subsets of $[n]$ containing no increasing $k$-term arithmetic progression. Call them free. Independently hide each site with probability $p=n^{-a}$ for fixed $0<a<1/2$. Use the [restriction rule](hidden-pairs.md). After fixing visible bits and discarding sites forced to zero, $J_d$ counts components of exactly two hidden sites carrying at least one original progression of step $d$. Different labels of the same step on the same pair count once. We give bounds at a **fixed** masking exponent and a fixed repetition threshold. The [companion argument](pair-partitions.md) bounds the same counts using full interval partitions.

## 1. A graph before masking

Call $\{x,y\}$ a pair for $X$ if, with all other bits fixed, the possible words on these sites are exactly $00,01,10$. Give it every step label of the progressions present at $11$. Every such progression contains both sites, by feasibility of the other words. Write $e_d=e_d(X)$ for the number of these pairs carrying step $d$. Any pair has at most $K=\binom k2$ labels since two positions determine a progression. For fixed $d$ the graph of its pairs has maximum degree at most $2(k-1)$ by the possible distances.

Fix an integer $l\ge2$ with $2al>1$. Set
$$
 \mu_d=p^2 e_d,\qquad
 \Lambda_l(X)=\sum_d \min(\mu_d^l,\mu_d),\qquad
 G_l=\{\max_d J_d<l\}.
$$
For some $c,C>0$ depending only on $k,l$, and for each fixed $B>0$, for all sufficiently large $n$ we have
$$
 \boxed{\quad
 e^{-C\Lambda_l(X)}
 \ \le\ \Pr(G_l\mid X)
 \ \le\ 2e^{-c\Lambda_l(X)}+n^{-B}.
 \quad} \tag{1}
$$
The lower bound holds for every $X$. The upper bound holds outside a set of $X$ of probability at most $n^{-B}$. In particular
$$
 \Pr(G_l)\ge n^{-O(1)}
 \quad\Longleftrightarrow\quad
 \Pr_X(\Lambda_l(X)\le O(\ln n))\ge n^{-O(1)}.
 \tag{2}
$$
Constants in (2) may depend on $k,a,l$. The reverse direction follows by integration. For the forward direction, given a loss $n^{-D}$ choose $B>D+2$ and restrict the upper bound to $\Lambda_l>(D+2)\ln(n)/c$. The omitted exceptional samples and this tail together contribute less than half $n^{-D}$ for large $n$.

## 2. Lower bound

Every isolated pair carrying label $d$ was already a pair counted by $e_d(X)$. Indeed its three permitted fillings stay valid when the other hidden bits are given their actual values, and the original progression giving the label is completed at $11$. Its other terms were visible ones.

For each step with $\mu_d\le1$ forbid the simultaneous hiding of the endpoints of every matching of $l$ pairs of that step. This means one forbidden event per matching. For $\mu_d>1$ forbid hiding both endpoints of any one such pair. Avoiding all these events implies $G_l$. The sum of the event probabilities is at most $\Lambda_l$, by the bound $e_d^l$ on the number of matchings. The avoidance events are decreasing in independent mask bits, so their intersection has probability at least the product of their probabilities. This positive association follows by conditioning on the last bit and inducting, since two functions monotone in the same direction on one bit have nonnegative covariance. Each forbidden event costs at most $p^2\le1/2$ for large $n$. Thus the product is at least $\exp(-2\Lambda_l)$.

## 3. A finite probability bound for events with overlapping tests

Here tests can prescribe both ones and zeros. For a finite family of events $A_i$ on independent coordinates join distinct indices if their tests inspect a common coordinate. Let $N_i$ include $i$ and its neighbors. Write
$$
 u_i=\Pr(A_i),\quad m=\sum_i u_i,\quad
 d_*=\max_i\sum_{j\in N_i}u_j,\quad
 \Delta_*=\sum_i\sum_{j\in N_i\setminus\{i\}}\Pr(A_i\cap A_j).
$$
For an empty family set $d_*=0$. If $d_*\le1/8$ and $\Delta_*\le Dm$, then
$$
 \Pr(\text{no }A_i)\le \exp(-c_Dm).
 \tag{3}
$$
We include a proof of this dependency graph estimate. Use $f_T(t)=\mathbb E\prod_{i\in T}(1-t\mathbf1_{A_i})$ for $0\le t\le1$, and $f$ for the whole family. For $i\in T$,
$$
 f_T\ge (1-2tu_i)f_{T\setminus\{i\}} .
$$
Indeed the subtracted term is at most $tu_i f_{T\setminus N_i}$ by independence. Induct on $|T|$ from the empty product, applying the bound in smaller families to put back the other neighbors. Their factors have product at least $1-2td_*\ge1/2$. This proves the claim and positivity. The same product estimate gives $f_{T_{\rm all}\setminus(N_i\cup N_j)}\le2 f$.

Differentiate the product. For the summand of $-f'$ at $i$, bound the product over the other neighbors below by $1-t\sum_{j\in N_i\setminus\{i\}}\mathbf1_{A_j}$. The first term is at least $u_i f$ by independence outside $N_i$. In each subtracted term drop all remaining factors from $N_j$ to obtain an upper bound $2t\Pr(A_i\cap A_j)f$ by independence outside the union. Hence $-f'\ge(m-2t\Delta_*)f$. Integrate up to $t=1/(4+4D)$ and use $f(1)\le f(t)$ to obtain (3).

## 4. Realizing many tests

Let $O_h(X)$ be the sites whose insertion creates at most $h$ progressions. Both endpoints of every pair lie in $O_K(X)$, since any witness at an absent endpoint must use the other endpoint. For $h\ge K$ join sites of $O_h(X)$ lying in a common progression in this set, obtaining a graph $L$. It includes all pairs. Choose
$$
 0<\rho<\min\{a/4,(2a-1/l)/4\}.
$$
By [the degree and mask estimates (2) and (5)](hidden-pairs.md), for sufficiently large fixed $h=h(k,a,B)$ using exponent $\rho/2$ in the degree bound to absorb the factor $k-1$, we may work with $X$ for which $L$ has maximum degree at most $n^\rho$, discarding probability at most $n^{-B}$. For **each fixed** $X$ the probability of $O_0(X\setminus S)\not\subseteq O_h(X)$ is at most $n^{-B}$, where $S$ is the mask. Indeed each such newly allowed site must lose a point from each of at least $(h+1)/((k-1)K)$ disjoint witness remainders. The bound follows from $n((k-1)p)^{(h+1)/((k-1)K)}$. Charge this failure separately without conditioning the mask.

For each step split its pairs into groups of size $s=\lfloor p^{-2}\rfloor$, with one smaller final group if necessary. Discard groups of size below $n^{2\rho}$. In each remaining group of size $r$ take all unordered lists of $l$ pairs with distinct endpoints and no edge of $L$ between different pairs. There are at least $(r/2)^l/l!$ lists for large $n$. Each previous pair rules out only $O_k(n^\rho)$ choices by the fixed-step degree bound.

One test asks that all $2l$ endpoints be hidden and every other neighbor in $L$ of any endpoint be visible. Its probability is between $p^{2l}/2$ and $p^{2l}$ since $p n^\rho=o(1)$. On the good mask event above, every test success yields $l$ isolated pairs of that step. For each pair, the other sites of a labeling progression lie in $X$, are neighbors in $L$ and are visible. Either endpoint alone can be added to the visible ones. Any surviving constraint touching it and a third hidden site would give an edge of $L$ to such a hidden site, contrary to the test.

The sum $m$ of test probabilities is at least $c_l\Lambda_l-o(1)$. Indeed a full group contributes at least a constant and for $e_d\ge s$ there are at least $e_d/(2s)$ full groups. When $e_d<s$ the one group contributes at least $c_l\mu_d^l$ unless discarded. The total loss from discarded small steps is at most $n(n^{2\rho}p^2)^l=o(1)$.

For the neighbor sum in (3), a site is an endpoint in at most $K n^\rho s^{l-1}$ tests, since one chooses an incident pair, a label, and the rest of that group list. Any inspected site is within distance one of an endpoint. Every test inspects $O_l(n^\rho)$ sites. Thus $d_*=O_{k,l}(n^{3\rho}s^{l-1}p^{2l})=o(1)$.

Finally condition on one test succeeding. Neighbor tests with no shared endpoints have conditional probability at most $p^{2l}$ each, so their sum is $o(1)$ by the same count. If another successful test shares an endpoint, it must share its partner, since every other neighbor of that endpoint is required visible. For exactly $j\ge1$ shared pairs there are at most $\binom lj K s^{l-j}$ choices, since one shared pair determines at most $K$ labels and each label determines its group **for that pair**. Conditional success costs at most $p^{2(l-j)}$. This includes the possibility of identical tests indexed by different labels. Summing gives $\Delta_*=O_{k,l}(m)$. Now (3) and the mask error prove (1).

## 5. What remains

By [the restriction equivalence](hidden-pairs.md), the weighted deletion bound for every positive exponent is equivalent to finding, for every $0<a<1/2$, some fixed $l$ with $2al>1$ satisfying the right side of (2). Increasing the allowed repetition threshold preserves the event in the needed direction. At one fixed $a$, (2) retains the same $l$ on both sides. A certificate based only on the largest $\mu_d$ can miss the accumulated contribution of many small $\mu_d$.

The proof of (1) also works on induced subsets. We have no unconditional estimate of the required lower tail of $\Lambda_l$ on full intervals. Even the polynomial deletion estimate would leave the case of simultaneous entropy density drops without a plateau.
