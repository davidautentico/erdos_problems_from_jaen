# A sharp moment obstruction to the tilted variance test

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

Keep the notation and hypotheses of [the sparse-window note](tilts.md). The arithmetic input here is its estimate (5) for the actual score $Y$. We ask what can be deduced about its exponential reweighting from its first $2r$ moments alone, even retaining integer multiplicities on $0,\ldots,kH$.

**Result.** There are two nonnegative integer histograms with exactly the same total $M$ and moments through order $2r$ as the arithmetic score. The first is supported within $O_r(\sigma)$ of $\lambda$. The second has the same support restriction except for a fraction $p\asymp\lambda^{-r}$ at zero. They need not be realizable by divisor counts. The first passes the variance test at every nonnegative tilt. For the second, the variance reaches $\lambda^2/(2\log M)$ for the first time at
$$
t\lambda=r\log\lambda-\log\log M+O(1).
$$
Here $\log\log M=\log L+O_k(1)$. Thus (2) of the sparse-window note cannot be extended materially using only these fixed moments. A zero score does **not** imply a missed divisor window.

## 1. Interior of the moment set

Let $d=2r$ and $v(x)=(x,x^2,\ldots,x^d)$. The standard normal moment vector $g=\mathbb E v(Z)$ is interior to the convex hull of finitely many $v(x_i)$ at bounded real points. Indeed for each unit direction $w$ the polynomial $w\cdot(v(x)-g)$ has mean zero and is nonconstant. It must take positive values, since the normal law gives positive mass to open intervals. The same positive lower bound, halved, holds at that point for all nearby directions. A finite subcover of the unit sphere gives the claim by separation. In particular a ball of fixed positive radius about $g$ remains in the hull if each point is perturbed sufficiently little.

Use integer sites $b_i$ obtained by rounding $\lambda+\sigma x_i$ to nearest integers. Since $\sigma^2\asymp\lambda\to\infty$, the normalized sites $(b_i-\lambda)/\sigma$ converge to $x_i$. They lie in a bounded interval and the original sites belong to $[1,kH]$ eventually because $\lambda=o(H)$.

In both constructions reserve $B=\lfloor\sqrt M\rfloor$ copies of each of the $d+1$ consecutive integers $b,b+1,\ldots,b+d$ where $b=\lfloor\lambda\rfloor$. Reserve also either zero copies of 0 or $m_0=\lfloor\varepsilon M\lambda^{-r}\rfloor$ copies, with a sufficiently small fixed $\varepsilon>0$. By (5) the normalized moments of the original histogram tend to $g$. Subtracting the reserved counts and dividing by the remaining mass changes this vector by $O(\varepsilon)+o(1)$: the norm at zero is $O((\lambda/\sigma)^d)=O(\lambda^r)$, and the other reserved sites have bounded normalized vectors. The residual moment vector lies in the preceding ball. Thus there are **real** nonnegative multiplicities at the $b_i$ realizing the residual moments and total. This uses only convex geometry. Subtraction is in the moment vector, regardless of whether the starting histogram actually contains the reserved sites.

## 2. Integer correction

Round those real multiplicities down. The missing quantities in the coordinates $\binom{Y}{j}$ for $0\le j\le d$ are integers of size $O_r((1+kH)^d)$ since the original and the reserved sums are integers and we dropped less than one unit per site. Equality in normalized power moments including order zero implies equality in these binomial coordinates by the invertible change of basis.

The matrix $[\binom{b+i}{j}]_{0\le j,i\le d}$ has determinant one. Indeed its Vandermonde determinant on consecutive integers is $\prod_{j=0}^d j!$ before dividing by the leading coefficient denominators. Its inverse is integral with entries of size at most $(1+kH)^{O_r(1)}$ by cofactors. Hence integer corrections of size polylogarithmic in $n$ on the reserved consecutive sites restore all moments exactly. Their negative parts fit in the reserve $B$. Even if a site overlaps an earlier site the corrections can be added to the total there. This proves both histogram claims.

## 3. Effect of tilting

The first histogram has variance $O(\sigma^2)=O(\lambda)$ at every tilt just by its support. This is $o(\lambda^2/\log M)$. In the second one write $u=t\lambda$. Uniformly for $0\le u\le r\log\lambda+O(1)$ the ratio of the tilted mass at zero to the rest is
$$
\frac{p}{1-p}\exp(u+O(u\sigma/\lambda))=(1+o(1))p e^u,
\qquad p=m_0/M\sim\varepsilon\lambda^{-r}.
$$
If the tilted fraction at zero is $q$, the variance is
$$
q(1-q)(\lambda+O(\sigma))^2+O(\sigma^2)
$$
by conditioning. At $u=r\log\lambda-\log\log M+c$ with bounded $c$, the variance divided by $\lambda^2/\log M$ tends to $\varepsilon e^c$. For a sufficiently negative fixed $c$ the upper estimate stays below $1/2$ throughout the preceding interval because $q$ is increasing and the within-group term is negligible uniformly. For a sufficiently positive fixed $c$ it exceeds $1/2$. Continuity proves the assertion.

The two histograms show that even the exact arithmetic moment data do not determine the variance near this transition. They do not predict that the actual arithmetic score makes such a transition.

## 4. Including the next odd moment

When $k\ge4$ is even, (5) also gives the moment of degree $2r+1=k-1$. We can match that extra order too. In §§1–2 use $d=2r+1$ and, for the second histogram only, reserve another $m_0$ copies at $b'=\lfloor2\lambda+1/2\rfloor$. This site lies in $[1,kH]$ eventually. It is the only additional exception to the central support restriction. The two outliers have normalized locations $-\lambda/\sigma$ and $\lambda/\sigma+O(1/\sigma)$. Their odd powers of order $2r+1$ sum to $O(\lambda^r/\sigma)$ by the mean value theorem. The lower powers sum in absolute value to $O(\lambda^r)$. The residual normalized vector therefore stays inside the same fixed ball for sufficiently small $\varepsilon$. The integer correction applies unchanged.

For $u\ge0$ the extra high site has tilted probability $O(p)$ since its weight is no larger than any central weight. Its contribution to variance is $O(p\lambda^2)=O(\lambda)$. For $0\le u\le r\log\lambda+O(1)$ the ratio of zero to central mass in the new construction is
$$
\frac{p}{1-2p}\exp(u+O(u\sigma/\lambda))=(1+o(1))p e^u.
$$
Including the high outlier in the denominator changes this ratio by a factor $1+O(p)$. Hence the crossing estimate persists. The constructions cover the normalized score moments through degree $d_*$ in (5) of the sparse-window note.
