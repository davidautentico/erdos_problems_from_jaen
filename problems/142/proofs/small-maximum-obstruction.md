# The cost of a small maximum on induced sets

David Rosa · 22 December 2026 · AI-assisted research with Codex

For triples, the factor $2^{-\Delta}$ in the [extension lower bound](extension-cubes.md) is attainable to relative error $o(1)$ on connected induced subsets, even at deficits just above logarithmic. Thus recovering a polynomial fraction on full intervals requires information beyond that bound and the size of the deficit.

Use a ground set $S\subseteq[N]$ throughout, with $F(S)$ free subsets, maximum size $r(S)$ and $\Delta=\log_2 F(S)-r(S)$. Let $X$ be uniform among those subsets, $O_S(X)$ the sites $i\in S$ with $X\cup\{i\}$ free, including occupied sites, $M_d$ the number of triples of step $d$ in $O_S(X)$, and $\Phi=\max_d M_d$. All logs are binary except $\ln$.

**Theorem.** For all large $N$ there is an integer $m=N^{1-o(1)}$ with the following property. Choose any integer $1\le d=d(N)\le N/400$ and any real $B=B(N)\to\infty$ with $B=o(m)$. There are connected induced triple systems with $|S|\asymp r(S)\asymp r_3(N)$ and
$$
 \Delta=B+O(1),\qquad
 (1-o(1))2^{-\Delta}\le\Pr(\Phi=0)\le\Pr(\Phi<t)
 \le\Pr(M_d<t)\le (1+o(1))2^{-\Delta+O(Bt/m)}
 \tag{1}
$$
for every $t>0$. In particular take $B=(\log N)^2$. For this same family and each fixed $0<\delta<1$ the probability of $\Phi<N^\delta$ is $(1+o(1))2^{-\Delta}$, smaller than every inverse polynomial. This example does **not** refute the interval estimate.

## 1. Changing the widths

Use [Sections 1–2 and 5 of the cyclic construction](step-obstruction.md). Choose $D$ largest with $N_0(D)\le N/(\ln N)^2$, where
$$
 M=D!,\quad s=D^3,\quad m=sM,\quad
 b=\lceil\log(4s)\rceil,\quad N_0=(16D)^{D+2b+2}.
$$
Then $\ln M\sim\ln N$ and $\log M=o(s)$. Change the widths to
$$
 a=s\log 7-B/M,\qquad p_i=\lceil ia\rceil-\lceil(i-1)a\rceil,
 \quad P=\sum_{i=1}^M p_i,\qquad
 2^{B-1}\le\rho=7^m2^{-P}\le 2^B.
$$
We still have $p_i=(\log 7+o(1))s<3s$. Thus there are enough binary labels in the same realization. The core fits in $[l]$, $l=\lfloor N/49\rfloor$, with exactly the following triples.

* Each $T_i$ consists of $s$ disjoint triples of step $d$ with places $0,1,2$.
* Each $U_i$ has $p_i$ sites, colored as evenly as possible in three colors. Each pair of $u\in U_i$ and a site $x$ of $T_i$ or $T_{i+1}$ with place different from the color of $u$ has one private site $2u-x$ in $V$, making a triple. Indices are cyclic.

Write $q=|V|$. The core has rank exactly $r_0=q+P$. Taking $U\cup V$ attains this. For the upper bound consider any free set, and charge each occupied site in $T_i$ to losses in $U_i$ and the private sites for its links. If only one place is represented, at most $s$ sites are selected in $T_i$, and at least $p_i-\lceil p_i/3\rceil>s$ sites of $U_i$ have an occupied neighbor there. If at least two places are represented, at most $2s$ sites are selected and all $p_i>2s$ sites have such a neighbor. Each such $u$ costs its own absence or that of a private site. All costs use distinct sites by construction.

## 2. A weighted count

For $0<z\le1$ let $W(z)=2^{-r_0}\sum_X z^{M_d(X)}$ on free subsets of the core with availability computed in the core. Put $z_*=1-4B/m$, positive for large $N$. We prove
$$
 \rho\le W(1)\le 1+\rho+O(2^{B-cs}),\qquad W(z_*)\le1+o(1).
 \tag{2}
$$
The lower bound takes $U$ empty. For the second estimate, the important observation is that if the selections in $U_{i-1}$ and $U_i$ are both empty, availability on $T_i$ is governed solely by its own disjoint triples. Of seven choices on each triple, the four of size at most one make all three sites available. Thus the local factor $7^s$ may be replaced by $(3+4z)^s$ in an upper bound, ignoring every other contribution to $M_d$.

Here are details controlling the mixed selections. Use the three types from [Section 3 of the cyclic construction](step-obstruction.md), according to the selection in $U_i$. Full means two or more colors have at least $s/100$ selections each, empty means no selections, and other covers the rest. After summing over private sites and dividing out $2^q$, the local factor per triple in $T_i$ at $z=1$ is
$$
 \prod_{h=0}^2(1+2^{-m_h})-2^{-\sum_h m_h},
$$
where $m_h$ counts selected points of colors different from $h$ in $U_{i-1},U_i$. This sums over proper subsets and accounts for each lost private site once.

After also dividing by $2^{p_i}$, the sum for a full type is at most $1+e$ and for an other type at most $e$, where $e=2^{-c_0s}$ for a sufficiently small absolute $c_0>0$. These bounds are uniform in the predecessor. Indeed the full bound uses $(1+2^{-s/100})^{3s}$. For a nonempty selection with no large color there are at most $2^{0.27s}$ choices and the factor per triple is at most $17/4$. For just one large color there are at most $2^{1.18s}$ choices and the factor is at most $2(1+2^{-s/100})^2$. The choice counts use color classes of size at most $s$ and binary entropy $h_2(1/100)<0.081$. Both costs after normalization decay exponentially because $p_i/s\to\log 7$.

For an empty type write $g_i=7^s2^{-p_i}$. Its cost is at most $g_i$, multiplied by the following improvements when applicable.

* After a full type the multiplier is at most $(1+e)/7^s$.
* After an empty type the multiplier at $z_*$ is at most $((3+4z_*)/7)^s\le 2^{-2B/M}$ by $1-x\le\exp(-x)$.

For a fixed cyclic type string apply these bounds pointwise before summing, splitting the other type into zero or one large color. The bound per triple then depends only on the current subtype and predecessor type, so the numbers of allowed selections at the indices multiply. For a run of $u$ consecutive empty types, telescoping gives $\prod g_i\le4\cdot2^{Bu/M}$, allowing for wraparound. At $z_*$ the $u-1$ internal transitions thus bound the run cost by $4\cdot 2^{B/M}$, retaining the extra saving after a full type. At $z=1$ the product over all runs costs at most $2^B$ times four per run, again retaining that saving.

The all-empty string contributes $\rho$ at 1 and at most $\rho 2^{-2B}$ at $z_*$. The all-full string costs at most $(1+e)^M$. In any remaining string let $j$ count other types and $h$ count full-to-empty transitions. Then $w=j+h\ge1$, there are at most $w$ empty runs and at most $3w$ type changes. Thus at most $3(1+3M)^{3w}$ strings need be counted for that $w$. Each costs at most
$$
 (1+e)^M (4\cdot 2^{B/M}e)^w
$$
at $z_*$, since $(1+e)/7^s\le e$. At 1 use $(1+e)^M 2^B(4e)^w$. Now $B/M=o(s)$ and $\log M=o(s)$, so geometric summation proves (2). In particular $W(1)=(1+o(1))\rho$ even if $B$ exceeds $s$.

## 3. Returning to probabilities

Use the connected enlargement in [Sections 4–5 of the cyclic construction](step-obstruction.md) with $u=r_3(l)$. It adds an apex, $u$ disjoint pairs and one extra site paired with a core site via the apex. Omitting the apex contributes $2^{2u+1}$ copies of the core count. Including it contributes at most $2\cdot3^u$ copies. The rank becomes $r_0+2u+1$. Thus $2^\Delta=(1+O((3/4)^u))W(1)$. Also $r_0\le u$ and $r_3(N)\le50u$, giving the size claims since the core size is $O(r_0)$.

With the apex absent, every available core triple stays available. In the normalized weighted sum with denominator $2^{r(S)}$, the contribution from apex presence is at most $(3/4)^u W(1)=o(1)$ since $u\ge r_0\ge P>2m$. Consequently
$$
 \Pr(M_d<t)\le 2^{-\Delta}z_*^{-t}(1+o(1)).
$$
Here $-\log z_*=O(B/m)$. For the lower bound choose a fair subset of the maximum set consisting of $U\cup V$ and all added sites except the apex. Each site of $T_i$ has at least $s$ disjoint pairs in $U_i\cup V$ that block it when both selected. The apex has $u$ disjoint pairs. The probability of any failure is at most $3m(3/4)^s+(3/4)^u=o(1)$. Otherwise the available set is precisely that maximum set. This proves (1).

In the full interval $H=\log F([N])\ge 8u$ by the three dilations in [Section 7 of the earlier example](step-obstruction.md), whereas $\log F(S)\le3u+1+o(u)$. Thus this support has full-law probability at most $2^{-(5/8-o(1))H}$. The example shows a limit of the extension method. The remaining question is whether the entire interval can sustain a comparable imbalance.

## 4. A finite check with integer bounds

Use the original unit-step encoding of [Section 2](step-obstruction.md) for the core alone at $D=64$, $B=2^{30}$, $s=2^{18}$, $2^{313}<m<2^{314}$. It fits in $[2^{1060}]$. Here $2^{p_i}>7^s/4$ since $B<M$. Take $e=2^{-1310}$. The full-type excess is at most $6s2^{-2621}\le e$ by the geometric series. The other-type cost is at most
$$
 4\cdot2^{0.27s}(17/28)^s+
 4(1+e)2^{2.18s}/7^s\le e,
$$
using $(17/28)^2<1/2$ and $7^5>2^{14}$. Also $(1+e)/7^s\le e$. With $x=8(1+3M)^3e$, the tilted count excluding the all-empty string is bounded by $(1+2Me)(1+3x/(1-x))<1+2^{-400}$. That string adds at most $2^{-B}$. Finally $z_*^{2^{250}}\ge1-2^{250}(1-z_*)$ by Bernoulli's inequality. For this core the [rational checker](../code/tilted_maximum.py) verifies the estimates giving
$$
 1-2^{-400}<2^\Delta\Pr(\Phi=0)\le
 2^\Delta\Pr(M_1<2^{250})<1+2^{-27}.
$$
The first bound uses $3m(3/4)^s<2^{-400}$ as in Section 3. This checks numeric bounds in the proof without enumerating the enormous core.
