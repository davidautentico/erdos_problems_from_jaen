# Lower bounds for overlap and a comparison across one logarithmic factor

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Call a subset of $[n]$ free if it contains no nonconstant arithmetic progression of length $k$. Let $r(n)=r_k(n)$ be the largest free size, $F(n)$ the number of free sets and $H(n)=\log_2 F(n)$. At the ambient length write $r=r(n)$, $H=H(n)$, $\Delta=H-r$. For two independent uniform free sets $X,Y$ put
$$
 P_n(x)=\Pr(|X\cap Y|\ge xH),\qquad
 b=\log_2(2(1-2^{-k}))\in(0,1).
$$
The [overlap criterion](overlap.md) identifies $P_n(1/4)\ge2^{-o(H)}$ with $H\sim r$. Our results below give a lower bound at $1/4$ under a local condition, and a bound at smaller thresholds valid at **every length**. The all-length result at $1/4$ and the explicit asymptotic in Erdős #142 remain open.

## 1. Two local comparisons

For $2\le w\le n/\ln n$ and **every** integer $1\le m\le n/(w\ln n)$,
$$
 H\le (1-b)r+b\frac{n}{m}r(m)+O_k\big(r E_k(w)\big),
 \qquad E_k(w)=w^{-1/(k+1)}\exp\{C_k(\ln(2w))^{\alpha}\},
 \quad \alpha=1/\lceil\log_2 k\rceil .
 \tag{1}
$$
Here and below $C_k$ can be taken sufficiently large. In particular $E_k(w)\to0$. The coefficient $b$ comes from charging the lost choices in a leaf containing forbidden edges. Set
$$
 u=\frac{n r(m)}{mr}-1,\qquad v=\frac{n H(m)}{mH}-1.
$$
Rearranging (1) in two ways gives
$$
 \frac{\Delta}{H}\le
 \min\left\{b\max(u,0),\frac{b}{1-b}\max(v,0)\right\}+O_k(E_k(w)).
 \tag{2}
$$
For the second bound use $r(m)\le H(m)$ and subtract $bH$ from the two sides of (1). Thus either the extremal density or the counting entropy per site can supply the comparison.

**Lower bound at the requested threshold.** If the right side of (2), with a valid error allowance, is at most $x\le1/2$, then
$$
 -\log_2 P_n(1/4)\le H\left[2x+(1-x)D_2\left(\frac1{4(1-x)}\middle\|\frac14\right)\right]+O(\log(2H)),
 \tag{3}
$$
where $D_2(p\|q)=p\log_2(p/q)+(1-p)\log_2((1-p)/(1-q))$. Both samples belong to the power set of a fixed maximum set with probability $2^{-2\Delta}$. Conditional on this, the intersection is binomial with parameters $r,1/4$. Retain only $\lfloor(1-x)H\rfloor\le r$ trials. Its mass at $\lceil H/4\rceil$ gives (3) by Stirling's formula, uniformly since the relevant fractions stay away from 0 and 1 for large $H$.

Consequently on **any** sequence with $w\to\infty$ arbitrarily slowly and $m=\lfloor n/(w\ln n)\rfloor$, either $r(m)/m\le(1+o(1))r/n$ or $H(m)/m\le(1+o(1))H/n$ suffices for $-\log_2 P_n(1/4)=o(H)$. One can even alternate between the two comparisons. A failure by a fixed fraction forces a positive drop in **both** densities, uniformly for every $m\le n/(C\ln n)$ with $C$ sufficiently large in terms of that fraction and $k$.

## 2. Controlling the size and number of leaves

Use the [decision tree, Sections 1–2](one-progression.md). For threshold $L\ge2$ write $N_L$ for the number of leaves. We need the following bounds, uniform in $L$ for large $n$,
$$
 |S|\le r\exp\{O_k((\ln(2L))^\alpha)\},\qquad
 \log_2 N_L\le\frac rL\exp\{O_k((\ln(2L))^\alpha)\},
 \tag{4}
$$
where $S$ denotes the free coordinates of any leaf. We give the details to quantify the dependence on $w$.

Whenever a set of unqueried coordinates $V$ has all full progression degrees at most $L^{k-1}$, the first estimate in (4) holds for $V$. Put $l=\lfloor n/L^k\rfloor$. If $l<2$, use $|V|\le n$ and the Behrend–Rankin estimate
$$
 r(t)\ge t\exp\{-O_k((\ln(2t))^\alpha)\}
$$
from [Morris, Ortega and Rué, equation (2)](https://arxiv.org/pdf/2607.17746). Otherwise choose a prime $2n<p<4n$ and pull $V$ back to $[l]$ under a uniformly random affine permutation modulo $p$. Each progression in the pullback maps to an ordinary progression in $V$, possibly reversed, since second differences have magnitude less than $p$. Tracking the inverse images of two fixed endpoints bounds the chance of seeing each particular progression by $l(l-1)/(p(p-1))$. By deleting one point per progression in the pullback,
$$
 \frac{l|V|}{p}\le r(l)+\frac{|V|L^{k-1}}k\frac{l(l-1)}{p(p-1)}.
$$
The last term is at most half the left side. With $a=\lfloor n/(2l)\rfloor$ the digit product $r\ge r(l)r(a)$ holds by taking both digit sets free in base $2l$. The low digit second differences have magnitude below $2l$, so each digit sequence must itself form a progression or be constant. Since $a\asymp n/l\asymp L^k$, applying Behrend–Rankin at $a$ proves the assertion.

For clarity, the tree query score is the largest $(j-1)$-st root of the current labelled degree at residual size $j$, after propagating singleton exclusions. For a dyadic score range $B$ to $2B$, $B=2^i L$, the free coordinates at first entry number at most
$$
 v_B=r\exp\{O_k((\ln(2B))^\alpha)\}
$$
by the preceding argument with $2B$. There are at most $v_B$ queries in this range. Each positive answer at size $j$ creates at least $B^{j-1}$ constraints of size $j-1$. Charge each to its first subsequently removed point, or to a surviving point if none is removed. At the last such birth charged to a point, all earlier births charged to it for this range and size are still present. Before the query its degree at size $j-1$ is at most $(2B)^{j-2}$, taking zero for singletons. At most $\binom{k}{2}$ new labels can meet it at that query, by the positions of two specified points. Hence there are $O_k(v_B/B)$ positive answers. This argument allows the score to re-enter a range.

Recording their query indices within that range costs $O_k(v_B\ln(2B)/B)$ bits by the binomial sum bound. The deterministic state gives the next range when decoding. Summing over $i\ge0$ proves (4), since $(x+y)^\alpha\le x^\alpha+y^\alpha$ and $\sum_{i\ge0}2^{-i}\exp(O_k((i+1)^\alpha))$ converges. In particular $H=O_k(r)$ by taking $L=2$.

## 3. Proof of the comparison

We can assume $w\ge 2^{k+1}$ by increasing constants. Put $L=w^{1/(k+1)}$, $Q=\lfloor L^k\ln n\rfloor$. In any leaf, the $s=|S|$ free sites span at most $sL^{k-1}/k$ progressions. Give each prime $q\le Q$ weight $\ln q$. The sum of the weights dividing any one step is at most $\ln n$. Since $\sum_{q\le Q,\ q\text{ prime}}\ln q\gg Q$ by Chebyshev's estimate, for some $q$ at most $O_k(s/L)$ of the progressions lie inside individual residue classes modulo $q$. Remove one point per such progression. Break each class into blocks of at most $m$ terms of step $q$ to obtain
$$
 s\le(n/m+q)r(m)+O_k(s/L),\qquad qm/n\le 1/L.
$$
Thus $s\le n r(m)/m+O_k(s/L)$, since the claim is automatic when $s\le n r(m)/m$.

For the free coordinates alone the probability that a fair subset avoids the progressions is at most $(1-2^{-k})^{s-r_S}$, where $r_S$ is their independence number. Indeed, reveal the sites of an edge until the first absence, then discard constraints containing that point and erase included sites from all others. Success at each step costs a factor at most $1-2^{-k}$. An empty residual edge means failure. Every successful path needs at least $s-r_S$ absences since they must hit every edge. This is the [avoidance estimate](union-components.md). Discarding restrictions from pins, the log count on the leaf is therefore at most
$$
 s+(s-r_S)\log_2(1-2^{-k})=b s+(1-b)r_S\le b s+(1-b)r.
$$
Take the largest such bound and add $\log_2 N_L$. Both this cost and $O_k(s/L)$ are $O_k(r E_k(w))$ by (4). This proves (1).

## 4. Paying a quadratic cost at one quarter

For the same $w,m$ as in (1), put
$$
 z=\max\left(0,\frac{n r(m)}{mH}-1\right)\le\min\{\max(u,0),\max(v,0)\}.
$$
There is a constant $\delta_k>0$ such that whenever $z+E_k(w)\le\delta_k$,
$$
 -\log_2 P_n(1/4)\le O_k\left(H\big[z^2+E_k(w)\big]+\log(2H)\right).
 \tag{5}
$$
This improves the linear loss in (3) for small density changes. The cost of conditioning on a leaf still enters linearly.

**Finite bound.** Take any leaf with $s$ free sites, $p$ positive pins and $f$ valid completions. Set $a=s-\log_2 f$. Write $B(t,j)=\Pr(\operatorname{Bin}(t,1/4)\ge j)$. For any integer $h\ge0$, its contribution to the probability of at least $d$ common sites, from pairs in this leaf, is at least
$$
 \left(\frac f{F(n)}\right)^2
 \left[1-2^{a-(1-b)(h+1)}\right]_+^2
 B\left((s-2kh)_+,d-p\right),
 \tag{6}
$$
where $y_+=\max(y,0)$. These bounds may be summed over leaves.

Indeed, start with independent fair bits on the $s$ sites and apply the first-absence search of Section 3 to **all** residual constraints including those from pins. Fix a deterministic query order depending only on the past. The probability of finishing successfully after more than $h$ steps is at most $(1-2^{-k})^{h+1}$, since every step requires an absence among at most $k$ new bits. Conditioning on success costs a factor $2^a$. On a successful path of at most $h$ steps, at most $kh$ sites have been examined. The untouched bits are independent and fair, since all constraints have already been hit. Given two such paths from independent samples, at least $(s-2kh)_+$ sites are untouched in both, and their overlap is binomial. The fixed positive pins give another $p$ common sites. This proves (6).

**Application.** Choose a leaf maximizing $f$, so $\log_2 f\ge H-\log_2 N_L\ge H-O_k(H E_k(w))$. By Section 3,
$$
 H-O_k(H E_k(w))\le s\le H(1+z)+O_k(H E_k(w)).
$$
Thus $a\le H z+O_k(H E_k(w))$. Use $h=\lceil(a+1)/(1-b)\rceil$, so the square bracket in (6) is at least $1/2$. For large $n$ and sufficiently small $\delta_k$, $t=\min(\lfloor H\rfloor,s-2kh)$ lies between $3H/4$ and $H$, with $H-t=O_k(H(z+E_k(w))+1)$. Ignoring pins, use just the mass at $j=\lceil H/4\rceil$ on $t$ trials. Its negative binary log is at most
$$
 tD_2(j/t\|1/4)+O(\log(2H))=O_k(H(z+E_k(w))^2+\log(2H)),
$$
by Taylor's theorem on a compact subinterval of $(0,1)$. Adding $2\log_2 N_L+2$ proves (5).

## 5. A lower bound without any exceptional lengths

There are constants $c,C,x_0>0$ depending only on $k$ such that at every sufficiently large $n$ and every $0<x\le x_0$,
$$
 -\log_2 P_n(x)\le CH\exp\{-c(\ln(1/x))^{1/\alpha}\}+\log_2(1/x)+2.
 \tag{7}
$$
In particular for **every** positive sequence $x_n\to0$, $P_n(x_n)\ge2^{-o(H)}$ at all lengths. If $x_n<1/H$, use $1/H$ instead since the integer event is unchanged. For fixed small $x$, (7) gives a rate decreasing faster than any power of $x$ as $x\downarrow0$. It does not show that rate is zero for a fixed positive threshold.

Choose a leaf with at least $F(n)/N_L$ completions. By (4) its log count is at least $H/2$ for all sufficiently large $L$, uniformly in $n$. Condition on both sets reaching this leaf, at a probability cost at most $2\log_2 N_L$ bits. Let $p_i$ denote inclusion probabilities on the $s$ free coordinates under the uniform completion. By entropy subadditivity,
$$
 H/2\le\sum_i h_2(p_i)\le4\sum_i\sqrt{p_i}.
$$
Here $h_2$ is binary entropy, and $h_2(p)\le4\sqrt p$ follows from $-p\ln p\le(2/e)\sqrt p$ and $-(1-p)\ln(1-p)\le p$. Two applications of Cauchy–Schwarz give
$$
 \mathbb E[|X\cap Y|\mid\text{both in leaf}]\ge\sum_i p_i^2\ge\frac{(H/8)^4}{s^3}\ge H\exp\{-C_1(\ln(2L))^\alpha\}.
$$
Take $L=\exp(c_1(\ln(1/x))^{1/\alpha})$ for a sufficiently small $c_1>0$, then take $x_0$ small enough that the last bound is at least $2xH$ and $L$ is sufficiently large. Since $|X\cap Y|\le H$, the conditional probability of at least $xH$ common sites is at least $x$. Applying (4) to the conditioning cost and absorbing the sublinear exponent into the constant in $1/L$ proves (7).

## 6. Scope

[Pollard and OpenAI Codex](https://open-author-production.up.railway.app/files/a4fba6ae-5124-488d-923f-8a196f86215b.pdf) prove a logarithmic-density-one statement and give a sufficient regularity condition using a power of $\log n$. The [earlier direct comparison](counting-addendum.md) here used $(\ln n)^{100k}$. The single logarithmic factor in (1) comes from choosing a weighted prime, tuning the tree and allowing a slowly diverging $w$. The estimates do not rule out simultaneous drops in both densities. No priority claim is made.

## 7. A limitation of long grids

Here a grid is an increasing arithmetic progression of integers in $[n]$. Write $F(U)$ for the number of free subsets of $U$, and $\tau(U)$ for the fewest points whose deletion makes $U$ free. For every fixed $0<\eta<1$, all large $n$ admit a set $S\subseteq[n]$ with the following properties.

* The progressions in $S$ form a perfect matching of $M\ge r/(4(2k-1))$ edges. In particular $M=\Theta_k(r)$.
* For **any** family of grids of length at least $n/((1-\eta)\ln n)$ with nonnegative weights $w_G$ covering each point of $S$ to weight at least one, and with $\sum_G w_G |G|\le Cn$ for any fixed $C$,
$$
 \sum_G w_G\tau(S\cap G)\ge M-o(r).
 \tag{8}
$$
If the point weights on $S$ are exactly one, the left side is also at most $M$, and
$$
 0\le \sum_G w_G\log_2 F(S\cap G)-\log_2 F(S)=o(r).
 \tag{9}
$$
* For independent uniform free subsets of $S$, the probability of intersection at least $\frac14\log_2 F(S)$ is $2^{-\Theta_k(r)}$.

Thus even a fractional grid partition with negligible loss in the log count can retain almost the entire deletion cost. This rules out a uniform $o(r)$ deletion estimate on such grids from bounded degree and size alone. It leaves open stronger estimates using the weight of the leaf in the full interval.

**Prescribing the step.** For any integer $1\le d\le n/(2k)$, take a maximum free set in $[\lceil n/2\rceil]$. Its size is at least $r/2$ by bisection. Partition it by the quotient $\lfloor a/d\rfloor$ modulo $2k-1$ and by whether the remainder lies below $\lceil d/2\rceil$. For a largest cell $B$, put
$$
 S=\{a+id:a\in B,\ 0\le i<k\},\qquad M=|B|.
$$
These points lie in $[n]$ and are distinct since the quotient modulo $2k-1$ determines $i$. In any progression the remainder sequence has second differences divisible by $d$ and of magnitude below $d$. Thus the remainders and hence the quotients form arithmetic sequences. The indices $i$ now have second differences divisible by $2k-1$ of magnitude at most $2k-2$. So the indices and therefore the original points $a$ form arithmetic sequences too. Freeness of $B$ makes $a$ constant, leaving precisely the indicated blocks. In particular $(k-1)M\le r$. This extends the [unit-step example](union.md).

**Long grids.** Set $Q=\lfloor(1-\eta/2)\ln n\rfloor$ and $d=\operatorname{lcm}(1,\ldots,Q)$. By the prime number theorem in the form $\sum_{p^j\le Q}\ln p\sim Q$ over prime powers, $d=n^{1-\eta/2+o(1)}$, so $d\ln n=o(r)$ by Behrend–Rankin. Each grid has step at most $(n-1)/(|G|-1)\le Q$ for large $n$. Thus the step divides $d$. Every block contributing to $S\cap G$ lies in one residue class of that step. If only partially present, all its points in $G$ are within distance $(k-1)d$ of a grid endpoint. Hence $|S\cap G|=k\tau(S\cap G)+h_G$ where $0\le h_G\le 2kd$ counts points in incomplete blocks. Summing with weights gives (8) since $\sum w_G=O(\ln n)$. Under exact coverage the left side equals $M-\sum w_G h_G/k$. Each intact block has $2^k-1$ choices and each fragment is unrestricted, giving the exact difference in (9) as
$$
 \left(1-\frac{\log_2(2^k-1)}k\right)\sum_G w_G h_G .
$$

Finally $\log_2 F(S)=M\log_2(2^k-1)$ and the largest free size in $S$ is $(k-1)M$. Their difference is $bM$. The exponential upper bound follows from the [overlap inequality (2)](overlap.md) at this positive linear deficit (the coefficient named $b$ there is a different positive constant). Taking both sets equal to a specified maximum set gives the exponential lower bound.
