# A shorter interval for weighted pairs near the square

David Rosa · AI-assisted research with OpenAI Codex · 24 December 2026

This supplies a larger excluded frequency region for [the middle-band test](middle.md). It uses [Alexandru Pascadi, *Sums of Kloosterman fractions and applications*, Theorem 1.2](https://arxiv.org/pdf/2611.34917#page=2), a [November 2026 preprint](https://arxiv.org/abs/2611.34917). We treat that theorem as an external input. The original, narrower exclusion with length $n^{2-1/1000}$ uses only the [earlier projection result](projected.md). A reviewer suggested smoothing the phase count and using a trilinear estimate. The calculation here separates the extra phase by Fourier analysis in the logarithm of a product.

## 1. Result

Use $L=\log n$, $R=\log L$ and $H=\lceil L^C\rceil$, $C>1+\delta$, with $\delta$ the multiplication-table exponent. Use the same binary certificate $B$, period intensity $\beta=L^{-\delta+o(1)}$ and allowed frequencies $\Theta$ as in [the projection note](projected.md) and [the binary construction](overlap.md) with $Q=1$. Thus $\Theta$ consists of reduced fractions modulo one with denominators at most $n^{1/1500}$ having no prime factor in $(z_0,y]$, where $z_0=\exp(\exp(\sqrt R))$, $y=n^{1/R^4}$. It contains zero. For the prime-only certificate with $C>2$, use $\beta=\sum_{n<p<2n}1/p$ and omit the prime-factor restriction.

For any interval $J$ of at least $n^{31/16}$ starts within $[n^2/2,n^2-H]$, and $f(x)=\sum_{\theta\in\Theta} c_\theta e(\theta x)$, $e(u)=\exp(2\pi i u)$, we have
$$
\mathbb E_J |f(x)|^2\left|\sum_{i\in U}(B(x+i)-\beta)\right|^2
\le(1+o(1))|U|\beta\sum_\theta |c_\theta|^2. \tag{1}
$$
This holds uniformly for all nonempty subsets $U\subseteq[1,H]\cap\mathbb Z$. The one- and two-site means with weight $|f|^2$ equal the unweighted model values $\beta,\beta^2$ times $\mathbb E_J|f|^2$, up to errors $O_A(L^{-A}\sum |c_\theta|^2)$ for every fixed $A>0$ (distinct offsets for the pair). The center $\beta$ in (1) can therefore be replaced by the average of these unweighted one-site means on any such interval. A center given by the mean certificate count on the full sample divided by $H$ is one example.

## 2. A progression discrepancy estimate

In the two-shift truncations of [§2 of the projection proof](projected.md), each modulus is of size $n^{1+o(1)}$, with coefficient of size at most $n^{o(1)}$. Consider any such two coefficient sequences $u_d,v_e$ with all supported moduli coprime to a progression step $b\le n^{1/750}$. Use a class modulo $b$ in $J$ with $m$ starts. Write $w=x+i$, $a=i-j\ne0$, and $c$ for the first value of $w$ in that class. Only pairs with $(d,e)=1$ are needed. For our truncations a common prime would exceed $H$ and would have to divide $a$. The conditions are
$$
w\in[c,c+bm),\qquad w\equiv c\pmod b,\qquad d\mid w,\qquad w\equiv a\pmod e .
$$
We prove that after summing the counts with weights $u_d v_e$ and dividing by $m$, the difference from $\sum_{(d,e)=1}u_d v_e/(de)$ is $O(n^{-3/1000})$. The single-site discrepancy follows already from counting each modulus with error at most one.

As in [the progression proof](progressions.md) choose $j_e$ modulo $b$ by $a+j_e e\equiv c\pmod b$. Then $w/(bde)$ has phase
$$
\phi=\frac{a\bar d}{be}+\frac{j_e\bar d}{b}\pmod1.
$$
Here inverses are taken modulo the respective denominators with the second term zero for $b=1$. Count integer translates of this phase in $[c,c+bm)/(bde)$. Smooth the resulting function of phase by convolution on the circle with a nonnegative smooth kernel supported in $[-\Delta,\Delta]$, of integral one, obtained by rescaling a fixed compactly supported smooth function. Take $\Delta=n^{-0.066}/b$.

The total error before dividing by $m$ is $O(n^{2-0.066+o(1)}/b+ n^{o(1)})$. Indeed a changed translate gives a genuine integer $w$ satisfying all three congruences, within $\Delta bde\le n^{2-0.066+o(1)}$ of an endpoint. Only one class modulo $b$ is possible. At a fixed such integer $d\mid w$ and $e\mid w-a$ give at most $n^{o(1)}$ choices by the ordinary divisor bound, since $w,w-a\asymp n^2$. Both inward and outward boundary errors are covered. As $m\gg n^{2-1/16}/b$, the normalized error is $O(n^{-0.0035+o(1)})$.

The constant Fourier coefficient gives $m/(de)$. At frequency $h\ne0$ the two endpoint terms have weights of magnitude $\ll_D |h|^{-1}(1+|h|\Delta)^{-D}$ for any fixed $D$, by integration by parts on the kernel. Their phases are
$$
h\phi-\frac{hX}{bde},\qquad X\in\{c,c+bm\}.
$$
Frequencies above $n^{0.069}$ in absolute value cost less than any fixed inverse power of $n$ by choosing $D$ sufficiently large, since $0.069>0.066+1/750$. Split signs and dyadic ranges $|h|\asymp A$, $d\asymp D_1$, $e\asymp D_2$. Negative signs or a negative $a$ can be handled by conjugating the entire sum and its weights. Split $d,e$ further by residue modulo $b$ to absorb $h j_e\bar d/b$ into the $h$ weights.

## 3. Separating the endpoint and applying the trilinear bound

On one dyadic piece put $u=\log((|h|/A)(D_1/d)(D_2/e))$ and $T=AX/(bD_1D_2)\ll A n^{o(1)}$. The remaining endpoint factor is $e(\pm T\exp u)$. Multiply this function of $u$ by a fixed smooth cutoff equal to one on the bounded range in question. Its Fourier transform has $L^1$ norm $O(\sqrt{1+T})$. Indeed the function has bounded $L^2$ norm and derivative norm $O(1+T)$. Use Plancherel and Cauchy–Schwarz up to frequency $1+T$ and use the square-integrable reciprocal frequency beyond that cutoff. Fourier inversion now separates the factor into three unit-modulus powers in $|h|,d,e$, at a cost of $O(A^{1/2}n^{o(1)})$.

For each separated sum apply Pascadi's Theorem 1.2 with variables $d,be,|ha|$. Zero-pad all three sequences, placing the second on the multiples of $b$ and the third on multiples of $|a|$. The first two ranges fit in $N_0\le b n^{1+o(1)}$, with $N_0\ge n$ by padding, and the third fits in $A_0\ll H A\ll N_0^{1/14}$ for large $n$. Coprimality is exactly $(d,be)=1$. The theorem bounds the sum by the product of the three Euclidean norms times $N_0^{11/12+o(1)}A_0^{1/6}$. The third norm is $O(A^{-1/2})$, canceling the preceding separation loss up to $n^{o(1)}$. The sums of the first and second norms over their separate residue classes cost at most $\sqrt b$ times their respective original norms. Thus the product summed over the pairs of classes costs at most $b n^{1+o(1)}$. The possible dependence of the third vector on both classes is harmless since its norm bound is uniform.

After summing all dyadic pieces, the oscillatory error divided by $m$ is at most
$$
n^{-1/12+1/16+0.069/6+(2+11/12)/750+o(1)}
= n^{-0.00544\ldots+o(1)} .
$$
Together with the smoothing error this proves the progression discrepancy in §2.

## 4. Restoring the binary score

For any two frequencies in $\Theta$ the difference has reduced denominator $b\le n^{1/750}$, coprime to every truncated modulus by construction. Apply §2 to each progression in that modulus, multiplying by its phase and using its actual fraction of starts. Summing the resulting errors for $|f|^2$ costs at most
$$
O(n^{-3/1000})\left(\sum|c_\theta|\right)^2
\ll n^{-3/1000+1/750}\sum|c_\theta|^2 .
$$
The main term is the full-period mean of the truncated polynomial multiplied by $\mathbb E_J|f|^2$. The latter equals $(1+o(1))\sum|c_\theta|^2$ by geometric summation and the spacing $n^{-1/750}$.

Use the upper and lower polynomial bounds of [§2 of the projection proof](projected.md) **before** summing over frequencies. Both are transferred with the power saving just established. Then use positivity of $|f|^2$ and the period truncation error with cutoff a sufficiently large constant times $R$ to obtain the stated one- and two-site estimates. The prime-only case uses no truncation. For both certificates use the binary diagonal on the finite interval and the period comparison only for distinct shifts. Summing with arbitrarily high logarithmic precision proves (1).
