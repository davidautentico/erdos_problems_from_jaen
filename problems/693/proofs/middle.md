# Locating the missing energy of tilted divisor windows

David Rosa · AI-assisted research with OpenAI Codex · 24 December 2026

## 1. Setting and conclusions

Write $L=\log n$, $R=\log L$ and $H=\lceil L^C\rceil$, where $C>1+\delta$ and $\delta=0.086071\ldots$ is the multiplication-table exponent. Use an interval $I$ of $M\asymp n^2$ consecutive starts in $[n^2/2,n^2-H]$. All hits are at positions $x+1,\ldots,x+H$ with a divisor strictly between $n$ and $2n$. Let $N$ count distinct hits. Let $Y$ count **certified** positions, using the [binary certificate](overlap.md) with $Q=1$, and write
$$
\lambda=\mathbb E Y=H L^{-\delta+o(1)},\qquad Y\le N.
$$
This certificate uses [Koch's prime selection](https://doi.org/10.5281/zenodo.25129874) with the smaller member of a paired set of divisors. We also allow the prime-only certificate of [the projection note](projected.md) if $C>2$, in which case $\lambda\sim H\log 2/L$. In both cases $\lambda/L$ grows by a fixed power of $L$. Means and squared norms are normalized by $M$. For $Z=Y$ or $N$ put
$$
G_t=\frac{e^{-tZ/2}}{\sqrt{\mathbb E e^{-tZ}}},\qquad
a_t=(1-Z/\lambda)_+G_t,\qquad t\ge0 .
$$
Thus $G_t^2$ is the density of the actual tilt by the chosen count. The previous [projection bound](projected.md) for $Z=Y$ controlled the small-denominator projection $\Pi a_t$ by $\|\Pi a_t\|_2^2\ll1/\lambda$. Its complement remained unknown. In fact (1) there with an arbitrary mask also gives this bound for $Z=N$, using $a_t\le(1-Y/\lambda)_+G_t$ and the arbitrary unit vector version.

We give two reductions and an obstruction.

* The original fluctuation admits a low-frequency bound and a relative high-frequency bound. At a variance-scale failure the missing energy must occur at intermediate frequencies (§2).
* A transformation preserving the squared norm shrinks the upper frequency cutoff further. For deep lower deviations a **single tilt** and a band of width $O(1/(H\lambda))$ suffice for a gap test. The result uses the true divisor weights when $Z=N$ (§§3–5).
* Exact local one- and two-position data for the certificate admit overlapping strings with opposite outcomes of the band test. They also show a limit to increasing the smoothing length (§§6–7).

The second reduction preserves the amount of energy, without claiming that the transformed Fourier coefficients are those of $a_t$. None of these conclusions bounds the middle band on the arithmetic sample sufficiently to prove the conjecture.

## 2. Two bounds in the original coordinates

Set $W=\lceil n^{2-1/1000}\rceil$. For the underlying certificate bits $B$ and $Y_l(x)=\sum_{i=1}^l B(x+i)$, the arithmetic input on any subinterval $J\subseteq I$ of length at least $W$ is
$$
\mathbb E_J\left|\sum_{i\in U}(B(x+i)-\lambda/H)\right|^2
\le (1+o(1)) |U|\lambda/H \tag{1}
$$
for every nonempty subinterval $U$ of offsets in $[1,H]$. This follows by summing [the one- and two-position estimates (4)](overlap.md) with arbitrarily high logarithmic precision and using binarity on the finite sample. The prime-only version follows from [the same two-modulus argument](projected.md). In particular $\mathbb E_J (1-Y/\lambda)_+^2\le (1+o(1))/\lambda$.

Partition $I$ into consecutive blocks of lengths between $W$ and $2W$ by absorbing a final short remainder. On each block $J$ a vector $f$ satisfies
$$
\sup_J |f|^2\le 2\mathbb E_J |f|^2+2|J|\sum_{j,j+1\in J}|f(j+1)-f(j)|^2
$$
by starting at a site with at most the mean square and using Cauchy–Schwarz. Thus for any nonnegative $D$ with $\mathbb E_J D^2\le p$ on each block,
$$
\mathbb E |fD|^2\le p\left(2\|f\|_2^2+8W^2\|\nabla f\|_2^2\right). \tag{2}
$$
Here $\|\nabla f\|_2^2$ sums squared differences along the path divided by $M$. A cyclic closing edge may also be included.

For the path use the orthonormal cosine modes proportional to $\cos(\pi k(j+1/2)/M)$ for $0\le k<M$, numbering starts by $0\le j<M$. Their difference energies are $4\sin^2(\pi k/(2M))$, by direct substitution into the path Laplacian. For the circle use $e^{2\pi i kj/M}$ with signed representatives $-M/2<k\le M/2$ and difference energies $4\sin^2(\pi k/M)$. In both cases call the nonnegative frequency $\xi$ respectively $k/(2M)$ and $|k|/M$. For any unit vector with frequencies $\xi\le1/W$, the parenthesis in (2) is at most $K=2+32\pi^2$. By duality, writing $P_{\rm low}$ for this low projection,
$$
 |a|\le D g,\quad g\ge0
 \quad\Longrightarrow\quad
 \|P_{\rm low}a\|_2^2\le Kp\|g\|_2^2 . \tag{3}
$$
The proof also works after modulation by any fixed phase if the tested vector is multiplied by the inverse phase. In particular $\|P_{\rm low}a_t\|_2^2\ll1/\lambda$.

For high frequencies of the original $a_t$ use the path to avoid any artificial jump between the two endpoints. Consecutive counts differ by at most one. For two neighboring values $z\le z'$, the corresponding amplitudes decrease by at most $G_t(z)/\lambda+(t/2)a_t(z)$ since $1-e^{-t/2}\le t/2$. Here $G_t(z)$ denotes evaluation at count $z$. Summing squares, each site being used at most twice, gives
$$
\|\nabla a_t\|_2^2\le 4/\lambda^2+t^2\|a_t\|_2^2.
$$
Let $T=2\log M/\lambda$ and $0\le t\le T$. Since $2\sin(\pi\xi)\ge4\xi$ on $[0,1/2]$, the energy at $\xi>T$ is at most $1/(4T^2\lambda^2)+\|a_t\|_2^2/16$. Consequently
$$
\frac{15}{16}\|a_t\|_2^2
\le \|P_{1/W<\xi\le T}a_t\|_2^2+O(1/\lambda+L^{-2}). \tag{4}
$$
This is an absorption estimate. Without a bound on the total energy it does not give an absolute $o(1/L)$ estimate at cutoff $T$. At cutoff $b$ with $b/(T\sqrt L)\to\infty$ the absolute high-frequency estimate is $o(1/L)$ by $\|a_t\|_2\le1$, provided such a cutoff below $1/2$ exists.

## 3. Spreading the squared amplitude

Identify $I$ with a circle only for the following transform and its Fourier analysis. Window counts are always taken on the integer line. For $1\le s<M$ set
$$
k_s(j)=\sqrt{\frac2{s+1}}\sin\frac{\pi(j+1)}{s+1}\quad(0\le j<s),
\qquad
\mathcal S_s(a)(x)=\left(\sum_{j=0}^{s-1} k_s(j)^2 |a(x-j)|^2\right)^{1/2}.
$$
Extend $k_s$ by zero on the rest of the circle. Its squared sum is one. With $f=\mathcal S_s(a)$,
$$
\|f\|_2^2=\|a\|_2^2,\qquad
\|\nabla f\|_2^2\le 4\sin^2\!\left(\frac\pi{2(s+1)}\right)\|a\|_2^2. \tag{5}
$$
Indeed $f(x)$ is the Euclidean norm of the vector $(k_s(x-y)a(y))_y$. Use the reverse triangle inequality on neighboring vectors and sum. The squared differences of the zero-extended sine vector sum to the first Dirichlet eigenvalue by the sine recurrence. It follows that
$$
\|P_{\xi>b/s} f\|_2^2\le\frac{\pi^2}{16 b^2}\|a\|_2^2 \qquad(b>0). \tag{6}
$$
Here and below the projections after applying $\mathcal S_s$ use the cyclic basis. The norm preservation holds for every $a$ and requires no bound on the tilt.

For $a=a_t$, $f(x)\le D_s(x)\mathcal S_s(G_t)(x)$ where
$$
D_s(x)=\max_{0\le j<s}(1-Y(x-j)/\lambda)_+ .
$$
For polylogarithmic $s$ we claim uniformly on the blocks in (2) that
$$
\mathbb E_J D_s^2\ll (1+s/H)R^2/\lambda . \tag{7}
$$
Ignore the first $s$ sites of $I$ at a cost $O(s/W)$ per block for wrapping. For each of $\lceil s/H\rceil$ groups of shifts, the involved windows lie in a string of length at most $2H$. Each is a difference of two prefixes. By (1) the mean square of the maximum centered prefix is $O(\lambda\log^2(2H))$. To see this, split the string into two strings of length $H$. For each, pad by zero discrepancies to a power of two. A prefix is a disjoint union of at most one dyadic interval per level. Apply Cauchy–Schwarz over the levels. At each level, summing (1) costs $O(\lambda)$ since the intervals are disjoint. The estimate applies on translations of $J$ by the requisite shifts. To avoid endpoint issues one may discard the first and last $2s+2H$ sites of each block, pad any translated averaging interval back to length $W$ within $I$, and use nonnegativity of the squares. This costs a bounded factor and an additive $O((s+H)/W)$. Summing over groups and dividing by $\lambda^2$ gives (7).

Let $s=\lfloor H\lambda/(L R^3)\rfloor$, which exceeds $H$ eventually. Combining (3), (5)–(7) with $b=2$ gives uniformly in **every** $t\ge0$
$$
(1-\pi^2/64)\|a_t\|_2^2
\le\|P_{1/W<\xi\le 2/s}\mathcal S_s(a_t)\|_2^2+o(1/L). \tag{8}
$$
For $Z=Y$, the left-hand norm squared differs from $\|(1-\Pi)a_t\|_2^2$ by $O(1/\lambda)$. Thus bounding the single band on the right by $o(1/L)$ is equivalent to that scale of control of the previous complement, with the same uniformity in $t$. It would imply the desired tilted variance bound for $Y$ via [the positive-side estimate](projected.md). For $Z=N$ this controls the lower side relative to $\lambda$, which need not equal $\mathbb E N$.

## 4. A single-tilt gap test for the full count

We can use a longer smoothing length if the goal is to detect emptiness. Set
$$
t_*=2\log M/\lambda,\qquad
D=\{x: Z(x)\le3\lambda/4\},\qquad a=\mathbf1_D G_{t_*},\qquad
s=\lfloor 10^{-7} H\lambda\rfloor.
$$
Then for all sufficiently large $n$,
$$
\boxed{\quad
\|P_{1/W<\xi\le 4/s}\mathcal S_s(a)\|_2^2<9/10
\quad\Longrightarrow\quad N(x)>0\text{ for every }x\in I .
\quad} \tag{9}
$$
This applies with either choice of $Z$. In particular $Z=N$ tests the original window law directly. The scale is $t_*\lambda=2\log M$, with no replacement of $\lambda$ by the full-count mean.

To prove this, consider the set $D^+$ of sites $x$ for which some $x-j$ belongs to $D$, $0\le j<s$. Once more discard the first $s$ sites of $I$ to handle wrapping. Split the shifts into groups of $r=\lfloor H/8\rfloor$. For a group beginning at $j_0$, every relevant window contains the $l=H-r$ positions following $x-j_0$. An occurrence of $D$ forces $Y_l(x-j_0)\le3\lambda/4$, at least $\lambda/8$ below $l\lambda/H$. By (1) and Chebyshev the fraction in a full translated interval is at most $(64+o(1))/\lambda$. The nonwrapping translated portion of a block can be enlarged to its original length inside $I$. Thus on each block
$$
\Pr_J(D^+)\le s/W+(64+o(1))\lceil s/r\rceil/\lambda
\le 10^{-4}
$$
eventually, since $64\cdot8\cdot10^{-7}<10^{-4}$. The transformed amplitude is supported on $D^+$. By (3) with $g=\mathcal S_s(a)$, the low-frequency fraction is at most $10^{-4}K$. The high-frequency fraction by (6) is at most $\pi^2/256$. Their sum is less than $0.08$.

If there is any empty divisor window then $Z=0$ there. The tilted mass outside $D$ is at most $M\exp(-3t_*\lambda/4)=M^{-1/2}$. Consequently $\|a\|_2^2\ge1-M^{-1/2}$, so (5) gives band energy greater than $9/10$. This proves (9). The same proof applies to any unit-normalized nonnegative weight concentrated on $D$, with the corresponding mass in place of $1-M^{-1/2}$.

## 5. A test on the Fourier coefficients of the actual weights

There are two versions of what follows.

* Use $W=\lceil n^{2-1/1000}\rceil$ and the frequency set $\Theta=\{0\}$ for a version using only (1).
* Using [the shorter-interval transfer](short-transfer.md), take $W=\lceil n^{31/16}\rceil$ and all the allowed rationals $\Theta$ of that note. This strengthening relies on [Pascadi's Theorem 1.2](https://arxiv.org/pdf/2611.34917#page=2). It includes primes near $n^{1/1500}$ as denominators. For the prime-only certificate it includes every reduced fraction of denominator at most $n^{1/1500}$.

In either case put
$$
\mathcal A=\{k:\min_{\theta\in\Theta}\|k/M-\theta\|_{\mathbb R/\mathbb Z}\le1/W\},
\qquad
\mathcal B=\{k:|k|/M\le16/s\}\setminus\mathcal A.
$$
Here $s,t_*,D$ are from §4. Write $\widehat w(k)=\mathbb E_{x\in I} w(x)e^{-2\pi i kx/M}$. The following sufficient condition uses no square roots and no unknown normalization. For $w(x)=\exp(-t_* Z(x))$, it is
$$
\boxed{\quad
\sum_{k\in\mathcal B}|\widehat w(k)|^2
<20\sum_{|k|/M\le1/W}|\widehat w(k)|^2
\quad\Longrightarrow\quad N(x)>0\text{ throughout } I .
\quad} \tag{10}
$$
In particular either choice of $Z$ is permitted. The condition compares a band of width $O(1/(H\lambda))$ with the central frequencies alone. There is no claim here that the inequality on the left always holds.

### Simultaneous exclusion around rationals

On every block $J$ as in §2, now using the chosen $W$, we have for any coefficients $c_\theta$
$$
\mathbb E_J \mathbf1_{D^+}\left|\sum_{\theta\in\Theta}c_\theta e^{2\pi i\theta x}\right|^2
\le10^{-4}\sum |c_\theta|^2 . \tag{11}
$$
For the strengthened version repeat the common-prefix proof of §4 with [the weighted estimate (1)](short-transfer.md). Translation changes the coefficients by unit phases. Pad nonwrapping portions to the original block length as before. The wrapping sites cost at most $s|\Theta|/W=o(1)$ times the sum of squares. This proves (11) since the main constant before rounding up is at most $0.0000512+o(1)$.

For any $g$ supported on $D^+$,
$$
\|P_{\mathcal A}g\|_2^2\le10^{-4}K\|g\|_2^2 . \tag{12}
$$
To see this take a unit vector $f$ supported in frequency on $\mathcal A$. The arcs are disjoint by rational spacing. Write $f(x)=\sum_\theta e^{2\pi i\theta x}f_\theta(x)$, demodulating each arc separately. The coefficient vector $c(x)=(f_\theta(x))_\theta$ satisfies $\mathbb E\|c(x)\|^2=1$ by Parseval. The average sum of squared increments on the path is at most $4\pi^2/W^2$. Indeed continue each demodulated Fourier sum one step past the sample. Over $M$ consecutive differences the components within each arc remain orthogonal since the frequency differences are integer multiples of $1/M$. Each difference multiplier has size at most $2\pi/W$. Dropping the extra difference only helps.

Freeze $c$ at a point of smallest norm in each block. Telescope its increments in both directions. Each increment is a constant vector used on a subinterval, so its weighted norm is bounded by the full-block estimate (11), dropping the subinterval restriction. Minkowski and Cauchy–Schwarz as in (2) give
$$
\mathbb E_J\mathbf1_{D^+}|f|^2\le10^{-4}
\left(2\mathbb E_J\|c(x)\|^2+
2|J|\sum_{j,j+1\in J}\|c(j+1)-c(j)\|^2\right).
$$
Averaging and applying duality proves (12). This step avoids multiplying a separate error by the number of rational arcs.

### Removing these arcs at every tilt

The same argument sharpens (8). Take $s_0=\lfloor H\lambda/(L R^3)\rfloor$ and let $\mathcal C=\{k:|k|/M\le2/s_0\}\setminus\mathcal A$. For either choice of $W,\Theta$ we have, uniformly for $t\ge0$,
$$
(1-\pi^2/64)\|a_t\|_2^2
\le\|P_{\mathcal C}\mathcal S_{s_0}(a_t)\|_2^2+o(1/L).
$$
Indeed (7) holds with weight $|\sum c_\theta e(\theta x)|^2$ and an extra factor $\sum|c_\theta|^2$ on the right. Repeat its dyadic proof with the weighted input for each translated dyadic interval. The discarded ends cost $O((s_0+H)|\Theta|/W)$ times the sum of squares. Thus (11) holds with $D_{s_0}^2$ in place of the indicator and $p\ll (1+s_0/H)R^2/\lambda=o(1/L)$ in place of $10^{-4}$. Telescoping exactly as above gives $\|D_{s_0} f\|_2^2\le Kp$ for each unit vector supported in frequency on $\mathcal A$. Apply Cauchy–Schwarz against $\mathcal S_{s_0}(G_t)$ and then (6). In particular $o(1/L)$ control on this smaller band is still equivalent to the corresponding control of the original complement. For $Z=N$ the reference center in this equivalence is still $\lambda$.

### A positive convolution and the energy ratio

Suppose an empty start exists. Normalize $w$ to $\rho=w/\mathbb E w$. Then $\rho\le M^{-1/2}$ pointwise outside $D$. Put $u=\mathbf1_D\rho$, $j=\lfloor s/2\rfloor$, and let $U$ average the preceding $j$ sites, including the current site, on the circle. Write $b=U^2u$. Its support is in $D^+$ and $\|b\|_2\ge\mathbb E b\ge1-M^{-1/2}$.

The key is a relative high-frequency bound. For $u\ge0$, the triangular convolution kernel gives
$$
Uu(x)\le b(x)+b(x+j).
$$
Indeed the two coefficients for each of the $j$ terms of $Uu(x)$ sum to $1/j$. Thus $\|Uu\|_2\le2\|b\|_2$. Taking one difference of the outer average yields $\|\nabla b\|_2\le 4\|b\|_2/j$. The energy at $\xi>16/s$ is at most $(s/(16j))^2\|b\|_2^2$, less than $0.017\|b\|_2^2$ eventually. By (12) the energy on $\mathcal A$ is at most $0.032\|b\|_2^2$. Hence
$$
\|P_{\mathcal B} b\|_2^2\ge0.95\|b\|_2^2 .
$$
The Fourier multiplier of $U^2$ has modulus at most one everywhere and is $1+o(1)$ uniformly in modulus on $\xi\le 1/W$, by $j=o(W)$. Since $\|\rho-u\|_2\le M^{-1/2}$, we get
$$
\|P_{\mathcal B}\rho\|_2^2\ge(0.95-o(1))\|b\|_2^2,\qquad
\|P_{\xi\le1/W}\rho\|_2^2\le(0.032+o(1))\|b\|_2^2.
$$
This contradicts the strict inequality in (10). The normalization cancels, completing the proof.

### Moving the test closer to $\log M$

The same argument permits $\eta=1/R$, $t_*=(1+2\eta)\log M/\lambda$, $D=\{Z\le(1-\eta)\lambda\}$ and $s=\lfloor10^{-6}\eta^3H\lambda\rfloor$. Use groups of $\lfloor\eta H/2\rfloor$ with common-prefix deficit at least $\eta\lambda/2$. The support estimate in (11) is at most $(8+o(1))10^{-6}+O(1/(\eta^2\lambda))+o(1)$ times the sum of squares. Outside $D$ the normalized density in the empty case is at most $M^{-\eta+2\eta^2}=o(1)$. These are the only changes to (10). This gives a test at scaled tilt $(1+o(1))\log M$ with an extra factor of order $R^3$ in the band width.

## 6. What exact local pair information cannot decide

Use either choice of $W,\Theta$ from §5 and either certificate with its stated range of $C$. Set $Z=Y$. There exist intervals $I$ covering $1-o(1)$ of the upper half, partitioned into blocks of lengths between $W$ and $2W$, with the following property.

Even when every one-position and two-position sum of the actual certificate is specified **separately on every block**, and the arithmetic bits on both ends of each block are retained, two overlapping binary sequences $b_+,b_-$ satisfy all these data. Both retain the weighted one- and two-site estimates of [the shorter-interval transfer](short-transfer.md) on every interval of at least the chosen $W$ starts inside $I$ for the chosen $\Theta$. The ratio of the two sums in (10) tends to zero for $b_+$ and exceeds 20 for $b_-$. At $t_*$ the squared norm $\|a_{t_*}\|_2^2$ tends to one for $b_-$, while it is $o(1/L)$ for $b_+$. These are binary comparisons. They need not arise from divisibility.

### Shared endpoints and exact corrections

Select prospective cuts spaced $\lfloor 3W/2\rfloor$ apart, leaving $2W$ at each end of the upper half. Move each cut by at most $\lfloor W/8\rfloor$ so that the two length-$H$ windows starting at the cut and one site before it have every subinterval discrepancy $O(\sqrt{H\beta}R)$ relative to its length times the period intensity $\beta$. This is possible by the dyadic argument of §3 on each strip of possible cuts. To use (1) on a strip shorter than $W$, enlarge it to length $W$ for the nonnegative square estimate, at a constant cost. Use the short transfer at the smaller $W$. Markov's inequality with a large constant handles both windows at once. Choose cuts through the upper half up to the last prospective cut that fits. Consecutive cuts now differ by between $W$ and $2W$. The blocks of starts run from one cut inclusively to the next exclusively. Their union fixes $I$ and $\lambda=H\beta+O_A(L^{-A})$ for every fixed $A$.

On each block separately use [the exact construction, §§3–5](overlap.md) with $Q=1$. Copy the first and last $H$ inspected bits and match the total bit sum and the pair sums at each distance from 1 through $H-1$ on the inspected string. This matches all the required sums by subtraction at the ends. Adjacent strings share exactly $H-1$ copied bits. Thus they paste to a single sequence. In either version of §5 the normalized arithmetic targets agree with their model values $\beta,\beta^2$ to within any inverse logarithmic power, including the $O(H/W)$ end cost. Write $T_0=\sqrt{H\beta}R^2$.

### A comparison with nearly constant normalized weights

The following construction uses a suggestion from an adversarial reviewer. Use paired tiles of length $P_+=H\lceil n^{1/100}/H\rceil$. Fill the interior with as many complete pairs as possible, using differences of successive $\lfloor j\beta\rfloor$ in the remainder. Independently for each pair, create one random string of length $H$ and repeat it periodically through both tiles.

To make this string, generate its **zeros** from [the count law of §5](overlap.md) with tile size $H$ and bias $1-\beta$. Explicitly set $v=H(1-\beta)$, $d=\lfloor v+\beta\rfloor$, $\theta=v+\beta-d$. The zero count is $d$ or $d+1$ with probabilities $v(1-\theta)/d$ and $v\theta/(d+1)$, respectively, and zero otherwise. The remaining probability is nonnegative since it equals
$$
\frac{\beta-v\theta(1-\theta)/(d(d+1))}{v+\beta}
\sim \beta/H
$$
by $H\beta\to\infty$. Distribute the zeros uniformly given the count. The first two factorial moments give singleton and distinct pair means $\beta,\beta^2$ for the ones. The string is either all ones or has $H\beta+O(1)$ ones.

In the latter case replace any pattern with an interval discrepancy above $T_0$ by a balanced pattern of the same count (successive floor differences with that density). This costs less than every inverse power of $L$ in each expectation. Indeed the conditional uniform law is the independent Bernoulli law conditioned on the count. By Stirling's formula this conditioning event has probability $\gg 1/\sqrt{H\beta}$, while the independent failure probability is $O(H^2\exp(-cR^4))$ by the Bernoulli tail bound. All intervals of length at most $H$ now have discrepancy **from below** at most $2T_0+O(1)$ within the repetition, even across a period boundary.

Install the correction sites of [§4 of the overlap proof](overlap.md) throughout each tile. In disjoint consecutive stretches of $6H$ sites, place one group at offset $2H$ and copy its locations in the partner. Cycle through types $0,\ldots,H-1$ within each tile. Type 0 has one site, type $h>0$ has two sites spaced $h$ apart. Overwrite these bits independently by fresh Bernoulli bits of mean $\beta$ in both partners. Each length-$H$ window meets at most one such group, and the two copies have identical unchanged neighbors to distance $H-1$. Thus the singleton flips and paired trades of the earlier proof apply. No pair at distance less than $H$ uses two copies of the same underlying pattern bit. Every such pair still has the model expectation up to the stated replacement error away from the copied ends and remainder.

There are $\gg W/H^2$ independent opportunities per type in each block, with probability $\gg\beta^2$ for each required orientation. Binomial concentration supplies $\gg W\beta^2/H^2$ in both directions. Total and lag counts concentrate to within $W n^{-1/5}$ of expectation, by bounded differences over independent tile pairs with changes $O(P_+)$ and exponent $\gg W n^{-2/5}/P_+$. The remainder and copied ends cost $O(P_++H)$. With probability tending to one these statements hold simultaneously for every block. The correction supply dominates the errors even after the singleton flips multiply each pair error by at most five. Perform the integer corrections, using each opportunity at most once.

Every count is now at least $\lambda-O(T_0+1)$, including at the regular copied ends. Consequently $\|a_t\|_2^2\ll R^4/\lambda=o(1/L)$ at all tilts. Except for windows meeting the ends, remainder or tile boundaries, each count is either $\lambda+O(1)$ or $H+O(1)$. The latter case has frequency $o(1)$ by the common mean and $\beta=o(1)$. The exceptional fraction is $O(H/P_++P_+/W)$, polynomially small in $n$. On it $w e^{t_*\lambda}\le\exp(O(t_*T_0+t_*))=n^{o(1)}$. Since $t_*=o(1)$, this proves $w e^{t_*\lambda}\to1$ in mean square. Parseval gives the asserted ratio for $b_+$, as the denominator contains the constant mode.

### A comparison with many empty windows

Use the original tiles of common prime size $6H<P<12H$ in [§§4–5 of the overlap proof](overlap.md). Reserve a vanishing fraction $q_n$ of each block at the beginning for the correction pairs, leaving independent free tiles throughout the rest of the interior apart from a remainder of length $O(P)$. We may take $q_n$ smaller than every inverse power of $L$ while large enough for correction. Indeed let $e_n$ be the maximum normalized arithmetic target error over the blocks plus the maximum individual expectation error from replacement of irregular correction tiles in the earlier proof. Both are smaller than every inverse logarithmic power. Take
$$
q_n=\sqrt{e_n+n^{-1/5}}
$$
and round the reserve down to whole pairs. The supply per type in either direction is $\gg q_n W\beta^2/H^2$, which dominates $W(e_n+n^{-1/5})$ and the end costs. The previous concentration argument applies here with $P$ in place of $P_+$. Use the original count law with bias $\beta$ in the free tiles. The chance of an all-zero free tile is $\sim1/(P\beta)$, so binomial concentration gives a fraction $\gg1/\lambda$ of empty windows per block untouched by correction.

### Uniform weighted estimates for both comparisons

For $b_+$ consider the random sequence before correction. For $b_-$ ignore the reserve and $O(H)$ neighboring sites. In both cases also ignore the copied ends, remainder and windows touching them. For any interval $J$ of at least $W$ starts the ignored portion is contained in $O(|J|/W)$ intervals of length $O(q_n W+P_++H)$. Its contribution with weight $|f|^2$ as in [the transfer note](short-transfer.md) is smaller than every inverse power of $L$ times $\sum|c_\theta|^2$ after averaging. Indeed on a subinterval of length $r$ the unnormalized sum of $|f|^2$ is at most $(r+O(|\Theta|n^{1/750}))\sum|c_\theta|^2$ by geometric summation.

On the remaining sites, apply bounded differences to each singleton and pair sum multiplied by $e((\theta-\theta')x)$, separately for its real and imaginary parts. For each $J$ there are $O(|J|/P_+)$ independent pairs affecting it for $b_+$, with changes $O(P_+)$, and the same bounds with $P$ for free tiles of $b_-$. Thus the previous deviation bound with $|J|$ in place of $W$ holds simultaneously for all intervals, offsets and frequency pairs by a polynomial union bound. Summing with coefficients costs at most $|\Theta|n^{-1/5}\sum|c_\theta|^2$ in the normalized error. Expectation errors are bounded pointwise before applying the nonnegative weight.

For $b_+$ there is one more issue. A small number of deterministic corrections might land where $|f|$ is large. Avoid this by restricting eligible correction stretches in every block to the first $q_n$ fraction of its complete tile pairs, rounding down. Here enlarge $e_n$ in the definition of $q_n$ to include the pattern replacement error for $b_+$. The reserve still contains $\gg q_n W/H^2$ opportunities per type, and its orientation supply dominates all errors by the same calculation as for $b_-$. Its weighted cost, including neighboring windows, obeys the preceding subinterval estimate. This proves the claimed simultaneous weighted moment estimates on the actual corrected strings.

For $b_-$, at $t_*$ the normalized tilted mean satisfies
$$
t_*\mathbb E_{t_*}Z\le-\log\mathbb E e^{-t_*Z}\ll\log\lambda
$$
by nonnegativity of relative entropy. Thus $\|a_{t_*}\|_2^2=1-o(1)$ since $(1-z)_+^2\ge1-2z$ for $z\ge0$. The verified weighted estimates give (11), so the argument of §5 forces the ratio above 20. Although these comparisons have no separate divisor count $N$, the argument uses only the existence of a zero of $Z$.

## 7. A sharp bandwidth limitation for the pair data

One can choose the **same** $b_-$ in §6 so that for every sequence $s<M$ with $s/(H\lambda)\to\infty$ the ratio in (10), recalculated with this $s$, tends to **zero**. So does the energy in (9) with this $s$. Thus the order of magnitude of the bandwidth in these two tests at $t_*=2\log M/\lambda$ cannot be reduced using the information retained in §6 alone. This concerns the gap tests, without a sharpness claim for the different variance scale in (8).

For a cyclic average $U_u$ on $u$ consecutive sites ending at the current site, we show that the corrected negative comparison satisfies
$$
\|U_u\rho-1\|_2^2\ll H\lambda/u+o(1),\qquad
\rho=w/\mathbb E w,\qquad
\lceil H\lambda\rceil\le u\le \lceil H\lambda^2\rceil. \tag{13}
$$
Use the same free tile length $P$ on every block. In an infinite string of independent free tiles the expectations of $w$ are periodic of period $P$. Their average $m_0$ over a period is $\gg 1/\lambda$, since at least half the offsets admit a whole window inside a single tile and the tile is empty with probability $\sim1/(P\beta)$. These expectations refer to randomness in the construction. The parameters $t_*,\lambda$ are fixed by the target data.

On a site where every window in the average lies inside the free region of one block, the expected average is $m_0+O(P/u)$ by periodicity. The variance is $O((P+H)m_0/u)$. Sites farther than $P+H$ apart involve disjoint tiles, and for closer sites the absolute covariance is bounded by twice the expectation at the first site since the weights are in $[0,1]$. The sum of those expectations over $u$ consecutive sites is $O(u m_0)$ by nonnegativity and periodicity. Thus the expected squared error about $m_0$ is
$$
O\big(m_0^2 H\lambda/u\big)
$$
using $P\asymp H$, $u\ge H\lambda$ and $m_0\gg1/\lambda$.

Average these squared errors over the sample, counting only the indicated sites and dividing by $M$. A change of one free tile changes this statistic by $O((u+P+H)/M)$. Bounded differences gives deviations below $n^{-1/5}$ simultaneously for all the indicated integer $u$ with probability tending to one, since there are $O(M/P)$ independent tiles and $u$ is polylogarithmic. Intersect this event with the successful events in §6. All omitted sites together have fraction $O(q_n+(u+P+H)/W)=o(m_0^2)$ even after correction. Each omitted squared error is at most one. Taking $u=\lceil H\lambda^2\rceil$ first proves $\mathbb E w=(1+o(1))m_0$ by preservation of the sample mean. This gives (13).

Now take $u=\lfloor\min(\sqrt{s H\lambda},H\lambda^2)\rfloor$. Then $u/(H\lambda)\to\infty$ and $u/s\to0$. On $|k|/M\le16/s$ the averaging multiplier has modulus $1+o(1)$ uniformly. By (13) and Parseval the total nonconstant energy of $\rho$ in this range is $o(1)$. This proves the ratio assertion.

Finally put $K_s=k_s^2$ with counting-measure convolution. Its sum of absolute first differences is at most $4/s$ by unimodality. Thus
$$
\|K_s*(\mathbf1_D\rho)-1\|_1
\le M^{-1/2}+4u/s+\|U_u\rho-1\|_1=o(1).
$$
The first term uses the zero windows, the second averages translated kernels against a density of mean one, and the third uses contraction. Since $(\sqrt z-1)^2\le |z-1|$ on $z\ge0$, the transformed amplitude of (9) tends to the constant one in mean square. This proves the second assertion. The averaging argument incorporates a suggestion from an adversarial reviewer.
