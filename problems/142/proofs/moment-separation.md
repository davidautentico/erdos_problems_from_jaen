# A change of one in the number of defects

David Rosa · 22 December 2026 · AI-assisted research with Codex

The [second-moment reduction](available-degrees.md) concerns orders $j\ge2$. Here is a limitation on going in the opposite direction. It concerns **induced subsets of intervals** for triples. The uniform free law on all of $[N]$ remains a separate problem.

Write $F_i(S)$ for the number of subsets of $S$ containing exactly $i$ nonconstant triples, with no restrictions on overlap or steps. Put $F=F_0(S)$. Let $T_{d,i}(S)$ count the subfamily with all $i$ triples disjoint and of step $d$. Logarithms are binary except $\ln$.

**Theorem.** For all sufficiently large $N$, any prescribed $1\le d\le N/400$, and any integer $1\le h\le\ln N$, there exists $S\subseteq[N]$ with connected triple hypergraph, $|S|\asymp r_3(S)\asymp r_3([N])$, and
$$
 \log F-r_3(S)=o(1),\qquad
 \sum_{i=1}^h F_i(S)/F=o(1),\qquad
 T_{d,h+1}(S)/F\ge N^{1-o(1)}.
 \tag{1}
$$
In particular even the total count for one triple can be negligible while the prescribed-step two-triple count is nearly $NF$. The one-order jump has the largest possible exponent. Deleting the first point of one deterministically chosen triple of a disjoint family and recording the point gives $T_{d,h+1}\le N F_h$.

## 1. Adjusting the relative weights

Use the [cyclic construction, Sections 1–5](step-obstruction.md), with one change to its widths. We specify the parameters and the count needed from that proof. Let $D$ be the largest integer with
$$
 N_0=(16D)^{D+2b+2}\le N/(\ln N)^2,\qquad
 s=D^3,\quad b=\lceil\log(4s)\rceil,\quad M=D!,\quad m=sM.
$$
Thus $\ln m\sim\ln N\sim D\ln D$. The core has three layers. The first, $T$, consists of $m$ disjoint triples of step $d$, grouped into $M$ blocks of $s$ triples. There are $p_i$ sites in block $i$ of the second layer $U$, and $q$ private sites in the third layer $V$. Put $P=\sum_i p_i$. The only other triples have one site in each layer with a different private site for each. The bipartite links and their placement are exactly those of the cited construction.

Take
$$
 R=D\binom mh 7^{-h},\qquad a=s\log 7+\frac{\log R}M,\qquad
 p_i=\lceil ia\rceil-\lceil(i-1)a\rceil,\qquad
 \rho=7^m2^{-P}.
$$
Here $1<R$ and $\log R=O((\ln N)^2)=o(s)$ uniformly for large $N$. Consequently $p_i=s\log 7+O(1)$ and
$$
 \frac1{2R}\le\rho\le\frac1R,\qquad
 \prod_{i\in I} 7^s 2^{-p_i}\le2
$$
for nonwrapping consecutive intervals $I$, by telescoping. The integer embedding in $[\lfloor N/49\rfloor]$ still works since $p_i\le 3s$ and it uses at most $4s$ available labels per field with the same allocation as before.

Write $B=2^{q+P}$. For the core $S_0$, the normalized free count is
$$
 F_0(S_0)/B=1+\rho+O(2^{-cs})
 \tag{2}
$$
for some absolute $c>0$. Indeed the proof of [Section 3](step-obstruction.md) uses the local widths only through $2^{p_i}\ge 7^s/2$, the color size bound $s$ and the product estimate on intervals, all unchanged. More explicitly, its all-empty $U$ type contributes $\rho$, its all-full type at most $(1+2^{-c_0s})^M$, and the mixed strings cost at most
$(1+2^{-c_0s})^M\sum_{l\ge1}(CM)^{3l+1}(4\cdot2^{-c_0s})^l=O(2^{-cs})$.
The free subsets avoiding $T$ or avoiding $U$ already contribute $1+\rho-2^{-P}$. Hence the normalized free count meeting **both** layers is $O(2^{-cs})$, reducing $c$ if needed.

## 2. Counting all small orders

Suppose a subset of the core meets both $T$ and $U$ and has $i$ triples. Delete one point from each complete $T$ triple and the private site of each crossing triple. This removes at most $i$ points, leaves at least one $T$ site, and leaves $U$ untouched. It gives a free subset meeting both layers. The deleted set has at most $(N+1)^i$ possible descriptions, by listing sites and padding. Thus the normalized number of these inputs is $O(2^{-cs}(N+1)^i)$.

For $1\le i\le h+1$ an input avoiding $T$ is impossible. An input avoiding $U$ with exactly $i$ triples has exactly $i$ complete triples and a proper subset on every remaining triple, with arbitrary $V$. Thus
$$
 \rho\binom mi7^{-i}\le\frac{T_{d,i}(S_0)}B
 \le\frac{F_i(S_0)}B
 \le\rho\binom mi7^{-i}+O(2^{-cs}(N+1)^i).
 \tag{3}
$$
The error is negligible uniformly, even relative to the main term, because $(\ln N)^2=o(s)$.

For $i=h$ the main term is between $1/(2D)$ and $1/D$. The ratio of the term of order $i-1$ to that of order $i$ is $7i/(m-i+1)=o(1)$ throughout this range. Thus the sum through $h$ is $O(1/D)$, whereas the next term is at least $(m-h)/(14D(h+1))=N^{1-o(1)}$. Also $r_3(S_0)=q+P$ exactly, since $U\cup V$ is free and (2) is less than two.

## 3. Enlargement and full-interval weight

Use the connected enlargement in [Sections 4–5](step-obstruction.md) with $l=\lfloor N/49\rfloor$, a maximum free filler of size $u=r_3([l])$ and the apex. Omitting the apex multiplies all counts by $2^{2u+1}$ and preserves all progressions up to translation. Including it gives at most $2\cdot 3^u F_0(S_0)$ free sets by the $u$ pairs at the apex. Any set with $i$ violations containing the apex can be made free while retaining it by deleting at most $i$ other sites. Thus relative to $2^{2u+1}B$ its contribution is at most $(N+1)^i(3/4)^u F_0(S_0)/B$, negligible for $i\le h+1$ by Behrend. The normalized free count is $1+o(1)$, giving the exact enlarged rank $q+P+2u+1$. Connectivity and size are unchanged. This proves (1).

In the full interval $H=\log F_0([N])\ge8u$ by three iterations of $r_3([3l])\ge2r_3([l])$. The enlarged rank is at most $3u+1$. Even after allowing $o(H)$ extra sites and $2^{o(H)}$ proposed supports, the contribution to $T_{d,i}([N])/F_0([N])$ from such configurations is at most $2^{-(5/8-o(1))H}$ for $i\le h+1$. Indeed the sparse free additions cost $o(H)$ bits by [the sparse coding argument](blocking-entropy.md), and deleting one point per defect costs $O(i\log N)=o(H)$ bits. Thus this construction separates moment tests on induced systems only.

## 4. Explicit core with a small first moment

For $D=64,h=1$ the connected core alone, with step one in the original integer embedding, lies in $[2^{1060}]$ and satisfies
$$
 \log F-r_3(S_0)<2^{-312},\qquad F_1(S_0)/F<1/63,\qquad T_{1,2}(S_0)/F>2^{303}
$$
where $F=F_0(S_0)$. Here $s=2^{18}$, $M=64!$, $m=sM$, $R=64m/7$. Since $1<R<2^{320}$ and $320<M$, we still have $2^{p_i}\ge 7^s/2$ and $p_i\le3s$. Indeed $s\log(8/7)>1$. Thus the [finite type bounds in Section 6](step-obstruction.md) still give at most $1+2^{-400}$ for the normalized free count with $U$ nonempty. The total normalized free count lies between one and $W=1+1/R+2^{-400}$, giving the deficit bound by $\log W\le2(W-1)$. The free count meeting both layers after normalization is at most $2^{-400}+2^{-m}$ since $P\ge m$. The core has at most $3m+(1+4s)3m<2^{340}$ sites. A one-defect input meeting both layers needs exactly one deletion in Section 2, so the normalized contribution is at most $2^{340}(2^{-400}+2^{-m})$. The other inputs contribute $\rho m/7\le1/64$. Finally $T_{1,2}/F\ge\binom m2/(98RW)$. The [integer and rational checks](../code/moment_separation.py) verify the displayed inequalities using $2^{-m}\le2^{-400}$ without constructing the core.
