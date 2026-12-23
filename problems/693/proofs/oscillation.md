# Two-sided oscillation for signed denominator weights

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

Keep the notation of the [denominator note](denominators.md). Here the weight $f$ may be real and signed, of bounded variation on $(0,2)$, equal to a constant $a_0$ on some neighborhood of zero, and not almost everywhere constant. This includes every fixed hard cutoff and every fixed smooth transition with a plateau at zero. Write $L_f$ for the part with multiplier $f(q/n)$.

For each fixed $C>0$ and all sufficiently large $n$ depending on the weight and $C$, **both signs** occur at the size in (1). More precisely, for each $1\le H\le(\log n)^C$ and each $\sigma\in\{-1,1\}$ there is an interval $I\in\mathcal I$ such that

$$
\sigma L_f(I)\ge B_n,\qquad
-\sigma\big(D_n(I)-L_f(I)\big)\ge B_n,\qquad
D_n(I)\le(\log n)^{C+5}.
$$

We prove this using zeta zeros, without any zero-location hypothesis. The very large signed contributions come from the decomposition. They need not be visible in the actual count.

## 1. Oscillation of the divisor coefficient

Extend $G(t)=(f(t)-a_0)W(t)$ by zero off $(0,2)$. It is a real function of bounded variation with support in a compact subinterval of $(0,\infty)$. It is nonzero on a set of positive measure because $W(t)>0$ on $(0,2)$ except at 1. The coefficient from divisor inversion is now

$$
K_f(t)=a_0\mathbf1_{1<t<2}+J(t),\qquad
J(t)=\sum_{r\ge1}\frac{\mu(r)}r G(rt).
$$

On compact intervals away from zero this is a finite sum of functions of bounded variation. Moreover $J(t)\ll_{f,A}(\log(1/t))^{-A}$ as $t\downarrow0$ for every fixed $A>0$, by the same Möbius partial summation as in the denominator note. Indeed all contributing indices are comparable to $1/t$ and the variation is bounded independently of $t$. Thus the separated-scale estimate (2) holds for $K_f$ as well.

For $\Re s>0$ absolute convergence gives

$$
\int_0^2 J(t)t^{s-1}\,dt=\frac{\mathcal G(s)}{\zeta(1+s)},
\qquad \mathcal G(s)=\int_0^2 G(t)t^{s-1}\,dt.
$$

Here $\mathcal G$ is entire, of size $O_f(\exp(O_f(|s|)))$ by compact support in the logarithmic variable. It is not identically zero by Fourier uniqueness after $t=\exp(u)$. Jensen's formula centered at any point where $\mathcal G$ is nonzero bounds its zeros in $|s|\le T$ by $O_f(T)$ counting multiplicities (apply the formula on a disk of twice the required radius). But the [Riemann–von Mangoldt formula](https://mathworld.wolfram.com/Riemann-vonMangoldtFormula.html) gives order $T\log T$ nontrivial zeta zeros up to height $T$, counted with multiplicity. Therefore the quotient has a pole with $-1<\Re s<0$. On the real segment $[-1,0]$ it is analytic. Indeed $\zeta(0)=-1/2$, the alternating eta series excludes real zeros on $(0,1)$, and the pole of zeta at 1 becomes a zero of its reciprocal.

It follows that $J$ takes each sign on a set of positive measure arbitrarily close to zero. For completeness, suppose instead that $J$ has one weak sign almost everywhere on $(0,b)$ for some $b<1$. Subtracting the integral over $[b,2]$ removes an entire function, and reversing sign if necessary leaves the transform of a nonnegative function. Its real abscissa of convergence $s_c$ satisfies $-1<s_c\le0$ by the pole just found and convergence for $\Re s>0$. The transform extends analytically through $s_c$. Center its Taylor series at a real $s_0>s_c$ so close that the disk of convergence contains a real $s_1<s_c$. Expanding $t^{s_1-s_0}$ in nonnegative powers of $(s_0-s_1)\log(1/t)$ and applying monotone convergence shows the integral at $s_1$ equals the convergent Taylor series evaluated there. This contradicts the abscissa. This is the integral form of [Landau's oscillation argument](https://mathworld.wolfram.com/LandausOscillationTheorem.html).

## 2. Turning either sign into an interval

For the requested sign choose a continuity point $v\in(0,1/2)$ with $\sigma J(v)>0$, possible since there are at most countably many discontinuities there. Choose $w>2$ so that $1/2<vw<1$. On sufficiently small closed intervals around $v,w$, the signed sum of the two coefficients is bounded below by a positive constant. The coefficient near $w$ vanishes. Now apply sections 3–4 of the [denominator note](denominators.md) with $\sigma K_f$ in place of $K$. Those steps use only the separated-scale estimate, the central sign, vanishing above 2, and the crude divisor bound with a constant depending on $\|f\|_\infty$. The proof there gives $\sigma L_f(I)\gg_f Z$ and $D_n(I)\ll_f H(\log n)^3$, so both inequalities follow with room to spare.

## 3. Several weights at once

Suppose $f_1,\ldots,f_m$ are fixed weights as above and no nonzero linear combination is almost everywhere constant. For each fixed nonzero real vector $u$, the conclusion applies to $u\cdot(L_{f_1},\ldots,L_{f_m})$. In fact among the intervals with $D_n(I)\le(\log n)^{C+5}$ the convex hull of these vectors of signed sums contains the Euclidean ball of radius $B_n$ centered at zero for all sufficiently large $n$.

To check uniformity, for each unit direction choose $v,w$ and small intervals as above for its positive sign. Use a common continuity point of all the coefficient functions. The same positive lower bound, halved, works on a neighborhood of the direction since the coefficient vectors there are bounded. A finite subcover of the unit sphere gives finitely many constructions. The small-divisor error (2) and the off-center estimates hold uniformly for unit directions by summing the bounds for the fixed basis functions. Hence the support function of the convex hull is at least $B_n$ in every direction. Separation of a point from a compact convex set proves the claim.

The ball concerns convex combinations of intervals. It does not assert that any prescribed vector is attained on a single interval. Nonlinear relations or estimates that recombine all the denominator parts could still prove positivity.
