# A uniform tail bound for step repetitions on the full interval

David Rosa · 23 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Let $X$ be uniform on the $F(n)$ subsets of $[n]$ avoiding nonconstant $k$-term arithmetic progressions, $H=H(n)=\log_2 F(n)$ and $r=r_k(n)$ the maximum free size. Independently hide each site with probability $0<p<1$, allowing $p$ to vary with $n$. After fixing visible bits and removing forced zeros, count the isolated two-site components by their original step labels as in [the restriction test](hidden-pairs.md). Write $J_*=\max_d J_d$. Our result controls the maximum after sampling, including masking rates near an inverse square root. Logs are binary except $\ln$.

## 1. Statement

Fix $\eta>0$ and $B>0$. For any integer $1\le m\le n/((1+\eta)\ln n)$ put
$$
 A_m=\lceil n/m\rceil H(m)-H,\quad
 R=\min\{H,\ A_m+\exp(C_{k,B}\sqrt{\ln n})\},\quad
 L=\sqrt{\ln(2n/R)} .
$$
The constant in $R$ can be chosen sufficiently large. One may minimize over $m$ before sampling. Uniformly for every integer $j\ge1$ and all sufficiently large $n$,
$$
 \boxed{\quad
 \Pr(J_*\ge 6j)
 \le 2n^{-B}+\exp(C_{k,\eta} L)\frac{(C_{k,\eta}p^2 R)^j}{j!}.
 \quad} \tag{1}
$$
With $J_*\ge j$ on the left one may instead use
$$
 3^j n^{-B}+\exp(C_{k,\eta} L)\frac{(C_{k,\eta}p^2 R)^j}{j!}.
 \tag{2}
$$
The constants multiplying $L$ and $p^2 R$ may be increased independently. We may always use $R=H$ alone with constants depending only on $k$ in those two places.

For example, for each fixed $\gamma>0$ and
$$
 p^2 R\le \exp(-\gamma L)
 \tag{3}
$$
the maximum is bounded by a constant depending on $k,\eta,\gamma$ with probability tending to one. Indeed choose a fixed $j>C_{k,\eta}/\gamma$ in (2). Here $L\to\infty$ because $H=O_k(r)=o(n)$ by [the interval tree](one-progression.md) and Szemerédi's theorem. For $p^2R\le1$ we get $J_*=O_{k,\eta}(L/\ln(2+L))$ with probability tending to one by $j!\ge(j/e)^j$ and (1). For $p^2R\gg\ln n$ with a fixed positive lower multiplier, (1) gives $J_*=O_{k,\eta,B}(p^2R+\ln n)$ with error $O(n^{-B})$, by taking $j$ a sufficiently large multiple of $p^2R+\ln n$. This last estimate also holds for smaller rates with the same additive term.

In particular (3) with $R=H$ gives a range above $n^{-1/2}$ at every length, since $(n/H)\exp(-\gamma\sqrt{\ln(2n/H)})\to\infty$. It does not reach $p=n^{-a}$ for any fixed $a<1/2$ using $H$ alone, since $H=n^{1-o(1)}$. The reduction for the weighted deletion question needs every such fixed exponent.

## 2. Total mass on a small set of sites

Put $O(X)=\{i:X\cup\{i\}\text{ is free}\}$, including occupied sites. Let $M_d$ count step-$d$ progressions contained in $O(X)$ and $D_x$ count all progressions there through $x$. By [the sample-wise cut estimate, Section 3](sample-cuts.md), except with probability $n^{-B}$ we can hit every progression in $O(X)$ by a set $T=T(X)$ of at most $c_{k,\eta}R$ sites. To see the cap by $H$, use (2) of that note for the adaptive tree with threshold zero. Its positive answers number at most $r\le H$, and the available queried zeros form a hitting set of size at most $2H+\exp(C_{k,B}\sqrt{\ln n})\le3H$ outside probability $o(n^{-B})$. Use a larger initial error exponent for both estimates. The last inequality uses [the digit lower bound](counting-addendum.md). Call the event that the required hitting set exists $G$. Choose one deterministically there and use $T=\varnothing$ elsewhere.

On $G$,
$$
 \max_d M_d\le k|T|,\qquad \sum_d M_d\le\sum_{x\in T}D_x.
$$
This first estimate uses that a site is on at most $k$ progressions of any given step. For any integer $h\ge2$ the [rooted degree estimate (3)](available-degrees.md) gives $\mathbb E\sum_x D_x^h\le n\exp(C_k h^2)$. Hölder on the product of the sample space with counting measure on the sites gives
$$
 \mathbb E\sum_{x\in T}D_x
 \le (c_{k,\eta}R)^{1-1/h} n^{1/h}\exp(C_k h)
 \le R\exp(C_{k,\eta}L),
$$
taking $h=\max(2,\lceil L\rceil)$. On $G$ we have $\sum_d\binom{M_d}j\le(kc_{k,\eta}R)^{j-1}\sum_d M_d/j!$. In particular
$$
 \mathbb E\left[\mathbf1_G\sum_d \binom{M_d}j\right]
 \le \frac{(C_{k,\eta}R)^j}{j!}\exp(C_{k,\eta}L).
 \tag{4}
$$
The exponential loss only occurs once, independent of the order $j$.

## 3. Empty pairs

Condition on the mask and visible bits. If $J_*\ge6j$, select the first qualifying step and the first $6j$ of its isolated pairs, deterministically from the conditional problem. The number of selected pairs with both endpoints empty has distribution $\operatorname{Bin}(6j,1/3)$ because the three proper words on each pair are independent and uniform. Its probability of being at least $j$ is at least $1/2$. For instance the mean is $2j$ and the variance $4j/3$, so the probability of at most $j-1$ is at most $(4j/3)/(j+1)^2\le1/3$. For the variant $J_*\ge j$ choose $j$ pairs and require them all empty, with probability $3^{-j}$.

For any empty isolated pair carrying label $d$, choose a witnessing progression of that step. Both endpoints are individually insertable into $X$, and all the other terms are visible ones. Thus the progression contributes to $M_d$ and its missing sites are exactly the pair. Distinct selected pairs give distinct progressions with mutually disjoint missing pairs, even if they share visible sites.

Now condition instead on $X$. For each choice of $j$ such progressions with disjoint missing pairs the probability of hiding all those sites is $p^{2j}$. Hence the unconditional probability of $j$ empty isolated pairs at some step is at most
$$
 \Pr(G^c)+p^{2j}\mathbb E\left[\mathbf1_G\sum_d\binom{M_d}j\right].
$$
We have not conditioned the three-word law on $G$. Applying (4) and absorbing $2$ or $3^j$ in the constants proves (1) and (2).

The proof uses the full interval through the arithmetic partition bound on $T$ and the size estimates for $H$. It gives no proof of (3) for the required fixed exponents at arbitrary lengths. The exceptional lengths in the counting asymptotic and the original growth formula remain open.
