# A nearly linear prescribed-step count at vanishing entropy deficit

David Rosa · 22 December 2026 · AI-assisted research with Codex

For $S\subseteq[N]$ let $F(S)$ count its subsets with no three-term arithmetic progression of positive step, let $r(S)$ be their maximum size, and let $G_1(S)$ count subsets having exactly one progression, of step one. All logarithms are binary except $\ln$.

**Theorem.** There are induced subsets of intervals of unbounded length $N$ such that
$$
 \log F(S)-r(S)=o(1),\qquad
 G_1(S)/F(S)=N^{1-o(1)}.
 \tag{1}
$$
One can require the induced triple hypergraph to be connected, with $|S|\asymp r_3(N)$ and $r(S)\asymp r_3(N)$. This concerns the uniform law on free subsets of $S$. The ambient interval itself is not covered by the construction.

Thus even an additive $o(1)$ counting deficit cannot imply a subpolynomial prescribed-step bound for arbitrary induced systems. In particular the [activity average](run-charge.md) need not control the endpoint at activity one. The proof of the average applies to induced subsets by keeping the absent coordinates fixed at zero.

## 1. The intended triples

Let $D$ tend to infinity, $M=D!$, $s=D^3$, and set
$$
 a=s\log 7+\frac{\log D}{M},\qquad
 p_i=\lceil ia\rceil-\lceil(i-1)a\rceil\quad(1\le i\le M),
 \qquad P=\sum_i p_i.
$$
Thus $p_i=s\log 7+O(1)$, $P=\lceil Ma\rceil$, and
$$
 1/(2D)\le 7^{sM}/2^P\le1/D,\qquad
 \prod_{i\in I}7^s 2^{-p_i}\le2
 \tag{2}
$$
for every consecutive interval $I$ of indices, by telescoping the ceilings.

Use three layers, called $T,U,V$. At each index $i$:

* $T_i$ consists of $s$ disjoint unit-step triples, with the three places in each triple numbered $0,1,2$.
* $U_i$ has $p_i$ points colored $0,1,2$ as evenly as possible.
* For every $u\in U_i$ and $t\in T_j$ with $j=i$ or $j=i+1$ cyclically (index $M+1$ means 1) and with the place of $t$ different from the color of $u$, put a private point $2u-t$ in $V$.

The required progressions are just the triples in $T_i$ and the triples $(t,u,2u-t)$ specified in the third rule. Write $q=|V|$. We first realize exactly this list in an interval and then count.

## 2. Realization by integer digits

Order the permutation vectors $v_1,\ldots,v_M$ of $(1,\ldots,D)$ cyclically so that consecutive vectors exchange two consecutive **values**. For existence, recursively list permutations by adjacent position swaps, inserting the new largest symbol in every possible position in alternating directions on successive rows of the smaller list. Consecutive rows join with the new symbol at the same end. For two symbols the list closes by one swap. For each larger size the preceding list has even length, so the first and last rows also end the traversal with the new symbol at the same end as its start. The inductive closing swap thus works. Taking inverses converts adjacent positions to consecutive values.

The following set of distinct vectors is triple-free:
$$
 \mathcal C=\{3v_i:1\le i\le M\}\ \cup\
 \{2v_i+v_{i+1}:1\le i\le M\}.
$$
Indeed, writing $R=\|v_i\|^2$, the two types have squared norms $9R$ and $9R-4$, respectively, since
$$
 \|2v+w\|^2=9R-2\|v-w\|^2.
$$
Moreover each vector in $\mathcal C$ identifies its ordered pair of permutation vectors uniquely **among all pairs**. For the larger norm the pair is identical. For the smaller norm their squared distance is two, so $2v+w=3v+(w-v)$ has a unique decomposition by rounding each coordinate after division by three.

In any nonconstant vector triple, the average endpoint squared norm exceeds the middle squared norm by the squared step length. Thus the middle would have lower norm. Two higher endpoints would force squared step length four, impossible since the difference of the endpoints has squared length sixteen and all coordinates divisible by three. With one higher endpoint write the triple starting there as $3v,3v+z,3v+2z$. Now $\|z\|^2=2$. By rounding at the middle, $w=v+z$ is the successor of $v$. But $3v+2z=2w+v$ would require the reverse ordered pair as well. A cycle of length greater than two listing each permutation once cannot contain both directions. This proves the assertion.

Take $b=\lceil\log(4s)\rceil$. Use distinct binary vectors $e_j$ of length $b$ as labels within an index, reusing the labels at other indices. For all sufficiently large $D$ there are enough labels. Use coordinates in the following order, with the last coordinate least significant:
$$
 t=(-1,-v_i,e_j,0,h),\quad 1\le j\le s,\quad h\in\{0,1,2\},
 \qquad
 u=(0,v_i,0,e_l,0),\quad 1\le l\le p_i .
$$
Here each interior zero in a binary field denotes the zero vector of length $b$. Form the prescribed $V$ vectors by $2u-t$. Their permutation fields are in $\mathcal C$ and identify the ordered index pair. The two label fields and last coordinate recover the individual points. Thus no extra cross-layer triple occurs, and all private points are distinct.

Inside $U$ a triple must have constant permutation field by strict convexity of the squared norm, then constant binary label. Inside $T$ the same argument leaves just the three places at a fixed label. Inside $V$ the permutation field must be constant by the property of $\mathcal C$, and both scaled binary fields must also be constant. For the resulting fixed pair of labels at most two places are allowed. There is no triple there.

Add $3D$ to each coordinate and use base $16D$, then add one to the encoded integer. All shifted digits lie between zero and $6D$, so second differences are smaller than the base in absolute value. Reduction and division from the last digit show that integer triples are exactly the coordinatewise triples. The first field orders the layers and forces any crossing triple to visit all three. The $T$ triples have step one. The construction fits in
$$
 N_0=(16D)^{D+2b+2},\qquad \ln N_0=(1+o(1))D\ln D=(1+o(1))\ln M.
 \tag{3}
$$

## 3. Counting the two large contributions

Call the resulting set $S_0$. Fix the selected subsets of all $U_i$. Sum first over the $V$ choices, dividing out $2^q$. Each selected $T$ point at place $h$ in $T_i$ carries a factor $2^{-m_h}$ where $m_h$ counts the selected points in $U_i$ and $U_{i-1}$ of colors different from $h$ (take $U_0=U_M$). This holds because every cross-layer pair has its own private point. The factor for each of the $s$ triples of $T_i$ is
$$
 L(m)=\prod_{h=0}^2(1+2^{-m_h})-2^{-\sum_h m_h}.
$$
All $U$ choices with $T$ empty give $2^P$, and taking every $U_i$ empty gives $7^{sM}$, with one overlap in the normalized count. We claim
$$
 F(S_0)/2^{q+P}=1+7^{sM}2^{-P}+O(2^{-c s})
 \tag{4}
$$
for an absolute $c>0$.

For an upper bound classify the selected subset of each $U_i$ into three types. A color is large if at least $s/100$ of its points are selected. Normalize the local contribution by $2^{p_i}$. The following bounds sum over the subsets of the indicated type and are uniform in the preceding selection.

* **Full type** means at least two large colors. Each $m_h\ge s/100$, so the normalized contribution is at most $(1+2^{-s/100})^{3s}\le 1+\delta$, where $\delta=2^{-c_0s}$ for some small absolute $c_0>0$.
* **Empty type** means no points selected. Its normalized contribution is at most $7^s2^{-p_i}$. Immediately after a full type it is at most $(1+\delta)2^{-p_i}$.
* **Other type** includes all remaining nonempty selections. Its normalized contribution is at most $\delta$ after decreasing $c_0$ if necessary. Indeed, each color class has size at most $s$ for large $D$, and fewer than $s/100$ selections in a class have at most $2^{h_2(1/100)s}\le 2^{0.09s}$ choices by the binary entropy bound. With no large color there are at most $2^{0.27s}$ choices, and even one selected point gives $L(m)\le (3/2)^2\cdot2-1/4=17/4$. With one large color there are at most $3\cdot 2^{(1+2h_2(1/100))s}\le 2^{1.18s}$ choices for large $s$ and $L(m)\le 2(1+2^{-s/100})^2$. Both products after raising the respective $L$ bounds to $s$ and dividing by $2^{p_i}$ are exponentially small.

For a fixed cyclic string of types the local bounds multiply. Indeed the upper bounds for $L(m)^s$ used within each type or subtype depend at most on the preceding **type**, so there is no independence assumption on adjacent factors. The all-full string costs at most $(1+\delta)^M$ and the all-empty string contributes exactly $7^{sM}2^{-P}$ after normalization.

For every other string let $j$ count other types and $l$ count transitions from full to empty. Then $r_0=j+l\ge1$. There are at most $r_0$ runs of empty types. By (2) each run costs at most four, splitting a wrapping run in two. Each run directly after a full type earns an extra factor $(1+\delta)/7^s\le\delta$. Thus the normalized bound for a string is at most $(1+\delta)^M(4\delta)^{r_0}$. There are at most $3r_0$ changes of type, since each of the $j$ other positions touches at most two changes and each empty run also touches at most two, with the transition from other to empty already counted. More explicitly, changes touching other account for at most $2j$, full to empty for $l$, and empty to full for at most $j+l$. Hence at most $(C M)^{3r_0+1}$ strings have the indicated $r_0$, by specifying change locations and types. Since $\log M=o(s)$, summing gives $O(2^{-c s})$. Together with the lower count this proves (4).

The sets supported on $U\cup V$ are all free, and (4) is less than two for large $D$. Thus $r(S_0)=q+P$ exactly, since a free set one larger would already generate too many subsets. By (2) and (4), $\log F(S_0)-r(S_0)=\Theta(1/D)$.

With $U$ absent, fill one of the $sM$ triples and take any proper subset of each other triple, with arbitrary $V$. This gives
$$
 G_1(S_0)\ge 2^q sM 7^{sM-1},\qquad
 G_1(S_0)/F(S_0)\gg sM/D=N_0^{1-o(1)}.
$$
The ratio is at most $N_0$ by deleting the first term of the unique triple and recording its position.

## 4. Connectivity and size relative to the ambient extremal number

The core $S_0$ is connected in the graph joining sites that share a triple. Indeed a point of $U_i$ connects to two places of each triple of $T_i$ and $T_{i+1}$. These triples connect their own sites, and every private point is on a link. The maximum number of triples through a site is $O(s)$, hence $O((\log N_0)^3)$.

Here is a connected enlargement using the apex construction of [the earlier example](connected-example.md). This enlargement allows a high-degree site. Let $A$ be a maximum triple-free set in $[3N_0+1,4N_0]$, $a_0=|A|$, and choose $z\in S_0$. Put $L=20N_0$. Before translating by one to start at one, use the set
$$
 \{0\}\ \cup\ \{L+x:x\in S_0\cup A\}\ \cup\
 \{2(L+y):y\in A\cup\{z\}\}.
$$
It fits after translation in $[N]$ with $N=49N_0$. The offsets in the three layers lie between zero and $8N_0$, so their second differences have magnitude at most $16N_0<L$. Thus layer indices form an arithmetic sequence. In layer one the gap between $S_0$ and $A$ exceeds both spans. Layer two is free for the same reason. The only new triples are the ones through zero, one for each $y\in A\cup\{z\}$. This proves connectivity.

Omitting zero gives $2^{2a_0+1} F(S_0)$ choices. Including it gives at most $2\cdot3^{a_0} F(S_0)$ choices by the disjoint pairs over $A$. The new rank is $r(S_0)+2a_0+1$ for large $D$, since adding the apex costs at least $a_0$ sites from these pairs. The extended deficit is still $o(1)$ and the step-one ratio is at least the old ratio divided by $1+(3/4)^{a_0}$ using only the samples omitting zero. Finally $r_3(N)\le49a_0$ by blocking and $|S_0|=q+P+3sM=O(r(S_0))$. This proves the size claims.

The estimate is a limitation of arguments that depend only on an induced set's size, rank and entropy. There is no lower bound here on the probability of sampling these configurations under the uniform law on the whole interval. The fixed-step problem on full intervals and Erdős #142 remain open.

## 5. Any prescribed step up to a constant fraction of the interval

In fact for every sufficiently large $N$ and every integer $1\le d\le N/400$, there is a connected $S\subseteq[N]$ with the size conclusions above, $\log F(S)-r(S)=o(1)$ and
$$
 G_d(S)/F(S)=N^{1-o(1)},
$$
uniformly in $d$. Here $G_d$ counts sets with exactly one triple, of step $d$. The set $S$ can depend on $d$.

Take the largest $D$ with $N_0(D)\le N/(\ln N)^2$, using (3). Since $\ln N_0(D+1)/\ln N_0(D)\to1$, we still have $\ln M\sim\ln N$. Choose a prime $8<p\le 2\ln N$ not dividing $d$. Such a prime exists by the prime number theorem, since the log of the product of these primes exceeds $\ln N$ for large $N$.

Write $z$ for the nonnegative integer encoding all shifted coordinates **except** the last in Section 2, and $h\in[-2,2]$ for the unshifted last coordinate. Replace the old encoding by
$$
 1+pz+d(h+2).
$$
Equality of two codes forces equality of $h$ modulo $p$, hence exactly, then equality of $z$. In a triple the second difference of the $h$ coordinates is divisible by $p$ and of magnitude at most eight, so again each coordinate forms an arithmetic sequence. Conversely all the intended progressions are preserved, with the triples of $T$ now having step $d$. Their orientation, and that of the cross-layer triples, is immaterial to the count.

These codes fit in $[m]$ for $m=\lfloor N/49\rfloor$, since $1+pN_0+4d\le N/100+o(N)$. Repeat Section 4 with $m$ in place of $N_0$. Blocking gives $r_3(N)\le50r_3(m)$ for large $N$. The same lower count applies with $G_d$ in place of $G_1$, and deleting the first term still gives $G_d(S)/F(S)\le N$.

In particular for any fixed $0<\beta<1$ we can prescribe
$d=\operatorname{lcm}(1,\ldots,\lfloor\beta\ln N\rfloor)=N^{\beta+o(1)}$
by the prime number theorem for prime powers. This covers steps divisible by all the small grid moduli in [the fixed-step test](single-steps.md). It does not show that such steps carry significant weight in the full interval.

## 6. An explicit finite instance

The connected core alone at $D=64$ fits in $[2^{1060}]$ and satisfies
$$
 0\le \log F(S_0)-r(S_0)<0.023,\qquad G_1(S_0)/F(S_0)>2^{304}.
$$
Here $s=2^{18}$, $b=20$, $M=64!<2^{296}$. The following bounds make the large-parameter qualifications in the count explicit. The [integer check](../code/step_instance.py) verifies the numerical inequalities without constructing the core.

We have $2^{p_i}\ge 7^s/2$ and $p_i\le3s$ since $a=s\log 7+6/M$ and $s\log(8/7)>1$. Thus every color class has size at most $s$. Take $\delta=2^{-1310}$. For a full predecessor or full current selection use
$$
 (1+2^{-s/100})^{3s}-1\le 6s\,2^{-2621}\le\delta,
$$
by bounding the binomial series by a geometric series. The normalized other-type cost is at most
$$
 2\cdot 2^{0.27s}(17/28)^s+
 2(1+\delta)2^{2.18s}/7^s\le\delta.
$$
Here $h_2(1/100)<0.081$, $3\cdot 2^{1.162s}\le2^{1.18s}$, $(17/28)^2<1/2$ and $7^5>2^{14}$. Also $(1+\delta)/7^s\le\delta$.

Encode the initial type and at most $3r_0$ changes by their locations and next types, padding with a blank symbol. The number of strings for each $r_0\ge1$ is at most $3(1+3M)^{3r_0}$. Put $x=4(1+3M)^3\delta<2^{-413}$. As $(1+\delta)^M\le1+2M\delta$, the total outside the all-empty string, including the all-full one, is bounded after normalization by
$$
 (1+2M\delta)(1+3x/(1-x))<1+2^{-400}.
$$
Consequently $F(S_0)/2^{q+P}\le U=1+1/64+2^{-400}$, giving the exact rank $q+P$. The numerical claims follow from $U^{1000}<2^{23}$ and $sM/(7\cdot128U)>2^{304}$ using (2) and the lower count in Section 3.

## 7. Why this example does not settle the interval question

In fact one can exclude the support of the enlarged example under the full law. Write $m=N_0$ in Section 4 or $m=\lfloor N/49\rfloor$ in Section 5, and put $a_0=r_3(m)$. Since the core fits in $[m]$, the enlarged rank is at most $3a_0+1$. On the other hand $r_3(3l)\ge2r_3(l)$ by using the first and last $l$ sites, where the intervening gap excludes crossing triples. Three iterations give $H=\log F([N])\ge r_3(N)\ge8a_0$. Consequently a uniform free set in $[N]$ lies in this $S$ with probability at most
$$
 2^{-(5/8-o(1))H}.
$$
The same estimate holds for membership up to $o(H)$ extra sites, even allowing $2^{o(H)}$ candidate supports of this form. Indeed the log count of possible extra free sets is $o(H)$ by [the sparse coding argument in Section 6](blocking-entropy.md). The contribution of these supports and sparse additions to $G_d([N])/F([N])$ satisfies the same exponential bound. Delete the first term of the unique triple and record its position in $O(\log N)=o(H)$ bits, using $H\ge r_3(N)$ and the [Behrend bound](counting-addendum.md). An upper bound for the full interval has to exploit more than the parameters in (1).
