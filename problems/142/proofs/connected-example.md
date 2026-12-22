# A connected example for the intersection bound

David Rosa · 22 December 2026 · AI-assisted research with Codex

The [overlap inequality](overlap.md) bounds the negative log compatibility probability by a constant times the square root of the entropy times the negative log probability of a large intersection. We show that this order cannot be improved for arbitrary **connected induced progression hypergraphs**, even on sets of size comparable to the maximum free size in the ambient interval. The construction has a vertex of high degree. It does not settle the bounded-degree leaf problem or model the uniform measure on the full interval.

Fix $k\ge3$. Use zero-based intervals. We write $r_k(N)$ for the maximum size of a set containing no nonconstant $k$-term progression in an interval of length $N$. Put $b=2k-1$, choose a maximum free $A\subseteq[0,M-1]$, and put $s=|A|$. Here $s$ tends to infinity with $M$, since even the powers of two avoid triples. Choose $m$ of its members to be active, $1\le m\le s$. Let
$$
 L=4kbM,\qquad x_a=L+ba,\qquad N=kL.
$$
Our induced set $S\subseteq[0,N-1]$ consists of
* the point 0,
* the points $j x_a$ for $a\in A$ and $1\le j\le k-1$,
* the extra points $x_a+i$ for active $a$ and $1\le i\le k-1$.

The induced progressions are precisely the $s$ progressions $0,x_a,\ldots,(k-1)x_a$ and the $m$ active blocks $x_a,\ldots,x_a+k-1$. Indeed each point is $jL+u$ with $0\le u<kbM$. The second differences of the low parts have magnitude less than $L$, so the layer indices of a progression form a progression. If nonconstant they visit all $k$ layers in order. Layer zero forces the first term to be zero, and the layer-two point forces the step to be an anchor $x_a$. In a constant layer $j\ge2$ the set is an affine image of $A$, and layer zero is a singleton. In layer one the second differences of $i\in[0,k-1]$ have magnitude below $b$, so the high digits in $A$ must be constant. This proves the list.

All sites lie in one connected component. Its size $1+(k-1)(s+m)$ is comparable to $r_k(N)$, since $s\le r_k(N)\le4k^2 b s$ by partitioning into intervals of length $M$.

## Exact leading factors

Let $Z(t)$ count free subsets of $S$ by size. If zero is absent the system consists of $m$ disjoint $k$-edges and $l=(k-1)s-m$ isolated vertices. Thus for $t=1,3$,
$$
 Z(t)=(1+t)^l((1+t)^k-t^k)^m(1+O_k(e^{-c_k' s})),
$$
for some $c_k'>0$, uniformly in $m$. In fact, conditional on omitting zero, different indices $a$ are independent under weights $t^{|I|}$. To insert zero, at every index one must avoid selecting the entire list $x_a,2x_a,\ldots,(k-1)x_a$. Selecting just that list is allowed at each index, even at an active one. It has probability bounded below by a positive constant depending only on $k,t$ since there are at most $2k-2$ sites at an index. The ratio of the contribution with zero present to the one with it absent is $t$ times the probability of avoiding all these lists. This proves the estimate.

Write $H=\log_2 Z(1)$. For independent uniform free subsets $X,Y$ of $S$ put $P_0=\Pr(X\cup Y\text{ free})$ and $p=\Pr(|X\cap Y|\ge H/4)$. Each site of a free union can belong to the first set, the second or both. Thus $P_0=Z(3)/Z(1)^2$, giving
$$
 -\log_2 P_0=m\log_2\frac{(2^k-1)^2}{4^k-3^k}+O_k(e^{-c_k's}).
$$
The coefficient is positive because an edge can be split into two proper subsets. Thus even a single connected component of the natural size can have a linear loss by taking $m=s$.

## The square root is necessary

Take $m=\lfloor s^{3/4}\rfloor$. The independence number of $S$ is $r'=l+(k-1)m$ for large $s$. Omitting zero attains this. Including it gains one point but loses at least one per inactive index, and cannot gain at any active index. Hence $H-r'=m\log_2(2(1-2^{-k}))+o(1)$. By [the overlap bound (2)](overlap.md) we have $-\log_2 p=\Omega_k(m^2/s)$.

For the other direction, with probability tending to one both samples omit zero. Conditional on this, the contribution to their intersection from the $l$ isolated sites alone is binomial with parameters $l,1/4$. The integer $d=\lceil H/4\rceil$ satisfies $d=l/4+O_k(m)$ and $l\asymp_k s$. The single value $d$ has probability at least $2^{-O_k(m^2/s+\log s)}$ by Stirling's formula. Explicitly its negative binary log is
$$
 l\left[u\log_2(4u)+(1-u)\log_2(4(1-u)/3)\right]+O(\log l),\qquad u=d/l.
$$
The bracket has value and first derivative zero at $1/4$ and bounded second derivative near that point. Since $m^2/s\asymp\sqrt{s}$ absorbs $\log s$, we obtain
$$
 -\log_2 p\asymp_k m^2/s,\qquad
 -\log_2 P_0\asymp_k\sqrt{H\,(-\log_2 p)}.
$$
In particular a power greater than $1/2$ of the **normalized** overlap loss cannot uniformly bound the normalized compatibility loss up to a constant in this class. This concerns the order of the estimate and makes no claim of an optimal constant. Deleting the single point 0 splits the entire example into bounded pieces.
