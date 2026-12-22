# A sharp bound for one prescribed step

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. A free set contains no nonconstant arithmetic progression of length $k$. Let $F=F(n)$ count free subsets of $[n]$, $H=\log_2 F$, and $G_d$ count subsets with exactly one such progression, of step $d>0$. For uniform free $X$ put
$$
 B=H-2\mathbb E|X|,\qquad
 W=\sum_{i=1}^n\mathbb E\left[(1-2p_i)\log_2\frac1{1-p_i}\right],
 \qquad p_i=\Pr(i\in X\mid X\cap[i-1]).
$$
Use the natural order here. All logs except $\ln$ are binary.

**Theorem.** Simultaneously for all $d$,
$$
 \frac{G_d}F\le
 \min\left(\frac{B}{b_k},\frac{W}{w_k}\right),\qquad
 b_k=(2^k-1)\log(2^k-1)-2k(2^{k-1}-1),\qquad
 w_k=\sum_{u=1}^{k-1}\log(2-2^{-u}).
 \tag{1}
$$
Both positive constants are best possible for inequalities valid at all lengths. We also give a joint estimate for several steps, a weighted version and a quantitative restriction on the scales where the bound can be large. This is partial progress on the counting approach to Erdős #142. We cannot yet prove $\max_d G_d/F\le n^{o(1)}$ or eliminate all exceptional scales.

## 1. A conditional count

Expose $X$ in increasing order and fix a prefix through $i-1$ of positive probability. Write $p=p_i$. By deleting $i$, the number of completions with bit one is at most that with bit zero. The difference counts exactly the completions for which inserting $i$ creates a progression. Thus $p\le1/2$ and the conditional probability of a blocked site is $1-2p$.

Let $q_{d,u}$ be the conditional probability that $i$ is absent and inserting it creates just one progression, of step $d$, with $u$ terms to the right of $i$. Use $1\le u\le k-1$ and ignore the last position $u=0$. Then
$$
 \sum_{d,u} q_{d,u}\le1-2p,\qquad
 \sum_u(2^u-1)q_{d,u}\le p\quad\text{for each }d.
 \tag{2}
$$

The first estimate is disjointness. For the second, count the consecutive present predecessors $i-d,i-2d,\ldots$ until the first absence or the boundary. If $q_{d,u}>0$, their number must be exactly $k-1-u$. An extra predecessor would give a second progression by shifting the inserted progression back one step. Thus for this prefix and $d$ at most one $u$ contributes.

From any completion counted by $q_{d,u}$, insert $i$ and remove a nonempty subset of those $u$ later terms. All $2^u-1$ outputs are free, preserve the prefix and have bit one. The output determines the input by filling in all $u$ later terms and removing $i$, and also determines the removed subset. This proves (2). Finally,
$$
 \sum_i\mathbb E q_{d,u}=G_d/F\qquad(1\le u\le k-1).
 \tag{3}
$$
Indeed, remove the term with $u$ later terms from the unique progression of any set counted by $G_d$. This bijects those sets with the pairs consisting of a free set and a marked missing site in that position.

## 2. Spending the two probabilities

For any concave function $f$ on $[0,1/2]$ vanishing at the endpoints set
$$
 C_f(x)=(1+2x)f\left(\frac{x}{1+2x}\right),\qquad
 K_f(z)=\sum_{u=1}^{k-1} C_f(z(2^u-1)).
$$
For any nonnegative weights $\lambda_d$ on the possible steps with sum at most one,
$$
 \sum_d K_f(\lambda_d)G_d/F\le\sum_i\mathbb E f(p_i).
 \tag{4}
$$
In fact put $x_{d,u}=\lambda_d(2^u-1)$. For every prefix place mass $(1+2x_{d,u})q_{d,u}$ at $x_{d,u}/(1+2x_{d,u})$. The total first moment is $M=\sum x_{d,u}q_{d,u}\le p$ by (2). Add mass $2(p-M)$ at $1/2$ and $1-2p-\sum q_{d,u}$ at zero. This is a probability measure with mean $p$. Jensen's inequality followed by (3) proves (4).

Take $f(p)=h_2(p)-2p$, where $h_2$ is binary entropy, or $f(p)=(1-2p)\log(1/(1-p))$. Both are strictly concave, the latter having second derivative $(2p-3)/((1-p)^2\ln 2)$. The right sides of (4) are respectively $B$ by the chain rule, and $W$. At $z=1$ the second coefficient is $w_k$. For the first, $C_f(x)=(1+2x)\log(1+2x)-x\log x-(1+x)\log(1+x)-2x$. Substitution of $x=2^u-1$ telescopes to $b_k$. Concentrating the weight on one step gives (1).

At $n=k$ the only forbidden edge is the whole interval. Given the prefix, either an absence has already made the next bit fair, or with $u$ later sites the inclusion probability is $(2^u-1)/(2^{u+1}-1)$. The latter prefix occurs with probability $(2^{u+1}-1)/(2^k-1)$. Thus both bounds are equalities for $d=1$, with $G_1=1$. This sharpness statement is for all lengths together.

For a set of $s$ steps, uniform weights in (4) give
$$
 \frac1s\sum_{d\text{ selected}}G_d/F\ll_k B/\log(2s).
$$
Indeed $C_{h_2-2p}(x)\sim x\log(1/x)$ at zero and the coefficient is positive away from zero. The estimate applies also to the $s$ largest counts.

## 3. Entropy-density comparison

In the notation of [the blocking estimate (4)](blocking-entropy.md), take $Q=n/m$, $A=\lceil Q\rceil H(m)-H$. For any fixed $\eta>0$, whenever $Q\ge (1+\eta)\ln n$ and $n$ is sufficiently large, taking $T=(1+\eta)\ln n$ gives $W\ll_{k,\eta} A$. Consequently
$$
 \max_d G_d/F\ll_{k,\eta} A.
 \tag{5}
$$
There is no logarithmic penalty in (5). Even if only $\liminf Q/\ln n\ge1$, the endpoint argument there gives $\max_d G_d/F=o(H)$ when $A=o(H)$.

More explicitly, with $\alpha=1/\lceil\log_2 k\rceil$,
$$
 \sum_{j=1}^J \max_{2^j\le n<2^{j+1}}
 \frac{\max_d G_d(n)}{F(n)H(n)}
 \ll_k J^\alpha\log(2J).
 \tag{6}
$$
This gives $o(H)$ for the peak ratio outside a set of logarithmic density zero. It gives no subpolynomial bound there.

Indeed set $h(t)=H(t)/t$, $b_j'=-\ln h(2^j)$. By interval restriction $H$ is subadditive and nondecreasing. Thus $b_j'$ is nondecreasing, and $b_j'\ll_k (1+j)^\alpha$ by the Behrend–Rankin estimate for $r_k$ in [the earlier proof](lower-overlap.md). For $a\le b$ we have $h(b)\le(1+a/b)h(a)$ by blocking. For large $j$ choose $m=2^{j-s}$ with $s=\lceil 3\log j\rceil$. Then $Q\ge j^3$ and
$$
 1+A/H\le (1+j^{-3})(1+2j^{-3})\exp(b'_{j+s}-b'_{j-s})
$$
by comparing $n$ to $2^{j+s}$. When the exponent is at most one, (5) bounds the summand by $O_k(j^{-3}+b'_{j+s}-b'_{j-s})$. Otherwise use (1) and $B\le H$. Each increment of $b_j'$ occurs $O(\log(2J))$ times, proving (6). Discarding intervals with maxima above $j^{-(1-\alpha)/2}$ costs $o(J)$ intervals up to $J$, each of bounded harmonic weight.

## 4. A comparison averaged over activities

For $t>0$ put $Z(t)=\sum_{X\text{ free}}t^{|X|}$ and $G_d(t)=\sum_Y t^{|Y|}$ over sets counted by $G_d$. Here $n$ is fixed. Set $\rho=t/(1+t)$, $R(t)=\ln Z(t)/\ln(1+t)$ and $r=r_k(n)$. Then
$$
 \int_1^2\max_d\frac{G_d(t)}{Z(t)}\,dt\ll_k H-r.
 \tag{7}
$$
The maximizing step can vary with $t$. This does not bound the endpoint value by a constant times $H-r$.

Give free sets probability proportional to $t^{|X|}$ and use the same conditional notation. Now $p\le\rho$, the blocked probability is $1-p/\rho$ and (2) for one step becomes
$$
 \sum_u q_{d,u}\le1-p/\rho,\qquad
 \sum_u x_u q_{d,u}\le p,\qquad
 x_u=t\big((1+1/t)^u-1\big).
$$
Indeed, removing $a$ later terms and inserting $i$ multiplies the weight by $t^{1-a}$. The sum in (3) becomes $G_d(t)/(tZ(t))$.

Use natural entropy $h_e$ and $f(p)=h_e(p)-p\,h_e(\rho)/\rho$ on $[0,\rho]$. For each $u$ put mass $(1+x_u/\rho)q_{d,u}$ at $x_u/(1+x_u/\rho)$, completing the distribution at $0,\rho$ to have mean $p$ as in Section 2. Jensen gives
$$
 \ln Z(t)-\frac{\ln(1+t)}{\rho}\mathbb E_t|X|
 =\sum_i\mathbb E_t f(p_i)
 \ge K(t)\frac{G_d(t)}{tZ(t)},\qquad
 K(t)=\sum_{u=1}^{k-1}(1+x_u/\rho)f\left(\frac{x_u}{1+x_u/\rho}\right).
$$
The equality follows from the chain rule since $h_e(\rho)/\rho=\ln(1+t)/\rho-\ln t$. The coefficient is continuous and strictly positive on $[1,2]$. Multiplying the left side by $\rho/(t\ln^2(1+t))$ gives $-R'(t)$. Take the maximum before integration and use $R(1)=H$, $R(2)\ge r$ from the subsets of a maximum set. This proves (7).
