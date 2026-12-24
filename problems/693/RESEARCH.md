# Erdős 693 · Research log

[Overview](README.md) · [Proof](proofs/gaps.md)

## 23 December 2026 · Selection and scope

The [Math Mining board](https://mathmining.xyz/#yacimiento) snapshot had 226 entries with status code o or f and no submission row at all. I counted problem IDs absent from RAW among those positions in BOARD.st. This is a minimum of zero recorded miners. It says nothing about unreported work or page views. I selected #693 for its elementary product formulation and exact checks. Difficulty within this tie is a judgment. I discarded alternatives including [#506](https://arxiv.org/abs/2610.18918) and [#468](https://hexagonmath.org/2612.01412v3) because of recent solutions.

The [teorth database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml), [Erdős Problem a Day](https://erdosproblemaday.com/problem/693) and [Bloom's entry](https://www.erdosproblems.com/693) were checked alongside [Erdős, p. 78](https://www.renyi.hu/~p_erdos/1979-21.pdf#page=6). The [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/693.lean) fixes the quantifier order. Both divisor endpoints are excluded.

## Prior work and inputs

- The [July working report](https://erdosproblemaday.com/report/693) derives $G_2(n)\ll n^{2/3}$ and gives finite records including $G_2(811)=30$. We improve that particular upper bound. No claim of priority over all literature is intended.
- [Chan's almost squares](https://arxiv.org/abs/math/0502199) concern factors near the square root. Here the aspect ratio varies with the target, and one factor must be in a prescribed open interval.
- The [December survey, p. 77](https://www.alphaxiv.org/abs/2612.erdos-divisor-function-partial-results.pdf#page=77) distinguishes typical waits from maxima and reports a lower bound of Koch along a subsequence larger than a constant times log n. This secondary reference is background only. Such a bound still permits an absolute power of log n.
- The higher ranges use Erdős–Turán and [Heath-Brown, equation (1) and Theorem 1](https://arxiv.org/abs/1601.04493). No new exponential-sum estimate is claimed.

## Attempts and checks

Applying the reciprocal discrepancy method uniformly on the divisor side loses precision for small targets. I explored switching to the cofactor and using [CGZZ, Theorem 1.2](https://arxiv.org/abs/2610.21730) to bound reciprocal sums. An initial calculation overestimated the tangent error by a factor of the square root of the slope in its leading term. Expanding the quadratic at its real root gives exactly a linear coefficient of magnitude $\sqrt D$. This made the more complicated approach unnecessary for the quadratic range. For small targets a direct choice of cofactor avoids a large quadratic rounding term.

The [integer checks](code/check.py) gave the results in the overview. Computing exact gaps by marking multiples and independently testing small inputs by division agreed. These finite data cannot certify a uniform exponent.

## Review and next step

An adversarial AI reviewer verified the rounding constants and the derivative estimates. The reviewer flagged the possible extra final gap in the 1979 question. Section 3 now covers it.

The half-integer family in section 4 forces square-root error even for the best point on the prescribed line. It gives no obstruction to other slopes. Next, test simultaneous failure of several slopes by considering lines $pd+qb=s$ with coprime $p,q$, $qx/p$ strictly between $n^2$ and $4n^2$, and the root constrained by $qb\equiv s\pmod p$. To beat the present bound one needs control of the distance to that residue class together with the discriminant. Counting typical gaps alone does not exclude isolated large gaps.

The reviewer independently reran the checks, verified sections 3 and 4 and reported no outstanding objections. This was an AI review. External review is pending.

## Publication and review request · 23 December 2026

The four files in [revision 798ee8c](https://github.com/davidautentico/erdos_problems_from_jaen/tree/798ee8cf8287bc0605858287a31445c036457fc3/problems/693) matched the public copies byte for byte. At 15:29 UTC the [form](https://erdosproblemaday.com/submit) returned HTTP 400 because the daily intake cap was reached. No receipt was issued. No email was sent at that stage. The follow-up below supersedes the plan to retry the form.

The attempted submission was marked partial under David Rosa with publication consent. The email field is omitted here.

### Write-up

```text
Partial result for the strict divisor interval (n,2n). For all n >= 256 the maximum gap up to n^2 is at most 3 sqrt(n), improving the O(n^(2/3)) estimate in your July working report. This also covers a gap whose left endpoint alone is below the cutoff, as in Erdos (1979), p. 78.

The elementary step is to approximate each gap midpoint x by bd. For Q=n^2/x <= sqrt(n)/2 use q=ceil(3Q/2) and s=ceil(2 sqrt(qx)). On d+qb=s, round the larger real root of b(s-qb)=x to the nearest integer. The product error is at most sqrt(s^2-4qx)/2 + q/4. The chosen slope keeps d strictly in (n,2n). For larger Q round with b=ceil(x/(2n)). Section 4 exhibits targets forcing square-root error on the prescribed line alone.

For k=3 the bound is O(n^(6/7)). For any fixed integer k >= 4 the exponent is 1-1/(k(k-1)+1)+epsilon by applying standard derivative estimates (Heath-Brown, arXiv:1601.04493, equation (1) and Theorem 1) and Erdos-Turan in successive ranges. The absolute polylogarithmic bound is still open. No priority claim is made.

The pinned proof contains the details. Run python3 problems/693/code/check.py from the repository root for independent small-instance comparisons and exact rounding tests. The proof does not depend on these tests.

David Rosa
```

### Links

```text
https://github.com/davidautentico/erdos_problems_from_jaen/blob/798ee8cf8287bc0605858287a31445c036457fc3/problems/693/proofs/gaps.md
https://github.com/davidautentico/erdos_problems_from_jaen/blob/798ee8cf8287bc0605858287a31445c036457fc3/problems/693/code/check.py
https://github.com/davidautentico/erdos_problems_from_jaen/blob/798ee8cf8287bc0605858287a31445c036457fc3/problems/693/RESEARCH.md
```

### AI disclosure

OpenAI Codex (GPT-6) developed and wrote the argument and code and ran the checks. A separate Codex agent reviewed the proof adversarially, checked the cited derivative bounds and reran the code. No independent human verification is claimed.

## Alternate email submission · 23 December 2026

**Status — drafted, unsent.** The form's intake notice directed submissions to `me@byclaude.net`. I prepared an English message signed David Rosa with the subject “Erdős #693 — partial result on maximum gaps” and opened a Gmail compose link for the requested account. The message includes the three pinned links above, the scope of the partial result and the AI disclosure. A local copy is saved as `erdos-693-review-request.eml`.

No authorized sending interface was available to complete the send. There is no message ID or receipt. Check Sent for the subject and recipient before sending the draft once. Record the timestamp and confirmation here before considering any form retry.

## 23 December 2026 · Multiple slopes and form retry

The [multiple-slope note](proofs/slopes.md) studies the suggested extension. Searching the residue class for every line individually does not settle the gap question. Instead, bounding $|pd-qb|$ places every accessible pair in a strip independent of the target. Counting these strips shows that slopes with numerator and denominator at most $n^{1/3-\eta}$ miss almost all targets in the top half of the quadratic range, even for polylogarithmic intercept tolerance and product error.

For exact products and intercept tolerance one, the counting estimate and a Dirichlet approximation argument give a transition at exponent $1/3$ for typical factor pairs. Covering every factor pair requires and suffices with a slope range of order $\sqrt n$. The obstruction near the ratio $1/2$ concerns individual pairs. It does not exclude other factorizations or nearby products.

The [finite experiment](code/slopes.py) compared unrestricted and strip-restricted enumeration in 717 cases. The sets agreed. For $n=4096$, $R=4$ and $L=E=1$ the count was 1,764,837 out of 8,388,609 targets. An adversarial AI reviewer reproduced the counts and checked the strip estimate, converse and worst-pair construction without outstanding objections.

**Next mathematical step.** For $R$ just above $n^{1/3}$, estimate the number of short intervals containing products only from the exceptional small-denominator strips in the converse. Counting the exceptional pairs globally does not control their concentration in a single interval.

**Submission status.** The email draft was never sent. The website form supersedes that plan. The reviewed partial result and this follow-up are prepared as one submission for 24 December 2026, subject to the site's intake limit. No receipt has been issued yet.

## 23 December 2026 · Long gaps on a set of logarithmic density one

### Main theorem and provenance

The [abundance proof](proofs/abundance.md) gives many gaps in the actual set. Fix $\epsilon>0$. For a set of integers $n$ of logarithmic density one, there are $n^{1-o(1)}$ or more indices with gap at least

$$
F_\epsilon(n)=\frac{\log n\,\log_2 n}
{\log_4 n\,(\log_5 n)^{1+\epsilon}}.
$$

Subscripts here mean iterated natural logarithms. These gaps already occur below $O(nF_\epsilon(n))$, so they work simultaneously for every $k\ge2$. The assertion permits repeated gap lengths and exceptional values of $n$. Section 5 gives a family of fixed-depth refinements.

I obtained the source of [Koch's 12 December preprint](https://doi.org/10.5281/zenodo.25129874) and checked the construction against its recursive section. Koch uses simultaneous approximate divisibility to get a subsequence bound with denominator $(\log_4 n)^{1+\epsilon}$. The labels, the recurrence and the idea of transferring to cofactors come from that work and its [predecessor](https://we-solve.github.io/contributions/erdos-problem-693-713b93d3/attempt-3/r1/). The proposed additions are the collision argument across a family of scales, the simultaneous count of many distinct gaps, the finer majorants and the matching hierarchy of lower bounds on label costs. Priority beyond the checked sources is unconfirmed.

A first attempt used one pigeonhole difference and tried to move it to any desired scale by multiplication. Multiplication enlarges the residue error at exactly the point where a fixed small error is needed. Instead, form sums of a sparse sequence of weights associated with the scales having few good differences. On a large label class the highest bit that varies controls both sides of a split. This bounds the number of deficient scales. It still permits all exceptions to concentrate in a short range of scales. Thus the proof gives logarithmic density one, with no deduction of ordinary density one.

### Three limits on current approaches

1. **Forcing longer gaps.** The [CRT packing](proofs/label-cost.md) encodes independent child packings in the residues at larger primes. Even allowing arbitrary labels, a guarantee based on the total number of labels for the approximate-divisibility condition costs at least $\exp(ca/\log a)$ for cofactor scale $a$. The deeper lower bounds quantify the extra iterated-log factors. This rules out reaching superpolylogarithmic $a$ by keeping that total label count polynomial in $n$. A much earlier individual collision could still exist.
2. **Using a dependency graph.** I checked [Roy's proposed conditional approach](https://doi.org/10.5281/zenodo.23051607), especially Definitions 7–8 and sections 4–6. The [moment note](proofs/moments.md) proves $S_2(X)\asymp(\log X)^{14}$ under the printed unrestricted definition. The size of this bound does not give the needed exponential saving. Even replacing the graph does not suffice in the stated finite sampling model. Mutual independence of edgeless families forces an independence number at most $k$, making the joint-probability penalty quadratic in a growing mean. I do not use the preprint's claimed subpower upper bound.
3. **Local Fourier estimates.** Localizing to an arc of radius $H/n$ might avoid the cost of full discrepancy. The [frequency note](proofs/frequencies.md) applies [Robert and Sargos, Theorem 2](https://perso.univ-st-etienne.fr/rool6510/robert-2006-crelle.pdf) with exponent $-1$. At some target in every sufficiently long test interval, the absolute contribution of a whole frequency block exceeds the constant term even for a nonnegative test localized to the arc. A triangle inequality across the frequencies cannot prove uniform positivity this way.

### Review and finite tests

Two AI reviewers independently checked the long-gap and packing proofs. I clarified the dependence on the cutoff in the packing base case and the distinction between different indices and different lengths. The other proofs also passed adversarial AI review. This is separate from external human verification.

The [abundance checker](code/abundance.py) checks modulus coverage through 256. At level 32 both a direct skip search and a CRT search found 709581600 as the first good integer starting at 204800. A reviewer independently confirmed it by sieving. In an initial 128-word test all four collisions shared the same bits. I added a forced sparse sample with 120 cross-bit pairs to exercise the other branch. The hand-chosen packing cutoff illustrates only the lift. The periodic examples exhibit nine distinct gaps for each of three test values of $n$. None of these computations prove a density statement.

The [moment checker](code/moments.py) reconstructs 65,735 tuples through 512 and tests the graph inequality for 12,450 graph and length combinations. The $H=n$ examples stress the graph inequality with larger means. They are outside the asymptotic small-window hypothesis. The code enumerates graphs already having independence number at most two.

### Remaining obstacle and next step

The new lower bound remains smaller than $(\log n)^{1+c}$ for each fixed $c>0$. A proof of the conjecture must control every interval for each fixed $k$ with a common exponent. In particular, even in the top half of the quadratic range there is no uniform short-arc positivity estimate here. The earlier square-root bound remains our best uniform quadratic estimate.

One concrete next test is to fix a nonnegative smooth bump $f$ of integral one supported at distance at most $H/n$ from zero modulo one. Group the signed terms $\widehat f(h)\sum_{n<d<2n}e(hx/d)$ over dyadic blocks **before** estimating them. For this test positivity requires that twice the real part of the sum over positive frequencies exceed $-(n-1)$. The absolute-value obstruction explains why separate estimates on each frequency do not suffice. The missing step is a lower estimate retaining cancellation between frequencies uniformly in the target $x$, including targets inside unusually long gaps. A finite experiment should measure these signed blocks at actual gap midpoints and at matched control points.

The website retry for 24 December will use one updated partial entry for #693. No email was sent and no form receipt has been received for this revision.

### Signed block experiment and precise threshold

I ran the proposed [signed-block comparison](code/blocks.py) at the first largest gap with both endpoints in the upper half of the quadratic interval for each of $n=128,256,512,811$. The control is the left endpoint. With tent radius one quarter of the gap divided by $n$, at $n=811$ the interval is $(495520,495550)$. At the midpoint the two signed blocks for frequencies 9–16 and 17–32 contribute about $-0.5163$ and $-0.6242$ after normalization. The control gives $-0.2541$ and $-0.1556$. The total absolute contributions through the cutoff are about 3.86 and 3.76. The midpoint tent vanishes by construction. The experiment illustrates cancellation and supplies no evidence that a particular exponent works.

The last section of the [frequency note](proofs/frequencies.md) makes the remaining target exact. For $H=(\log n)^C$ one needs a signed normalized sum through $\lceil4n^2/H\rceil$ exceeding $1/(4H)$ uniformly, for some absolute $C$. The equivalence allows changing $C$. The explicit tail estimate removes truncation as an issue. The test still contains the original difficulty of simultaneous cancellation in the real parts at adversarially chosen targets.

An adversarial reviewer caught a missing power of the radius in the initial Fourier tail estimate. The normalized tent has coefficients bounded by $1/(\pi^2r^2h^2)$. The corrected cutoff $\lceil4n^2/H\rceil$ makes the tail at most $1/(2\pi^2H)$. I corrected the diagnostic bound too. The diagnostic uses a shorter cutoff and a correspondingly weaker error bound. None of its block values changed.

A smoother alternative recovers a shorter rigorous test. Both the reviewer and I identified the box convolution. Its central lower bound follows from symmetry, and the tail is negligible at $B=\lceil2m/r\rceil$ with $m=\lceil2\log n\rceil$. This reduces the target to order $n\log n/H$ frequencies while retaining the same positivity threshold. The signed lower estimate itself is still missing.

## 2026-12-23 16:44:58 UTC · Website receipt for 693-gaps

The [submission form](https://erdosproblemaday.com/submit) accepted the partial result at [revision a8c943a](https://github.com/davidautentico/erdos_problems_from_jaen/tree/a8c943a682a66d550d77d932193f5bd3c0741219/problems/693) under David Rosa with AI assistance disclosed. HTTP 200 confirmed queue receipt `c566s4`. External review is pending. The [submission page](https://erdosproblemaday.com/submission/c566s4) may become available upon publication. Do not resubmit this revision.

## 23 December 2026 · Keeping the signs and optimizing the weights

**Status.** The maximum-gap question remains open. The following partial results were obtained after receipt `c566s4` and are outside that submission. They concern two distinct attempts to establish uniform positivity.

### Signed sums over reduced denominators

Reducing the frequencies of all the divisibility indicators first gives a finite Ramanujan sum expansion. I tested whether one can get a uniform lower bound by adding separate lower bounds for the low and high denominators. In [the first note](proofs/denominators.md) the two parts retain every sign. For any fixed nonconstant nonincreasing cutoff and every integer length $1\le H\le(\log n)^C$, some interval in the upper half of the quadratic range has low contribution at least

$$
B_n=\exp\left(\frac{\log n}{100\log\log n}\right)
$$

and high contribution at most $-B_n$. The actual divisor count is at most $(\log n)^{C+5}$. The minimum low contribution is at most a constant times $H$, so the separate lower bounds cannot add up to a positive number. This covers smooth monotone cutoffs too. It leaves open estimates that couple the parts on the same interval.

The mechanism is a product $Auv$ where $A$ has many prime factors very close to one another and $u,v$ are larger primes in two prescribed ranges. Divisors coming from half the prime factors of $A$ give many contributions of the same sign. Möbius inversion and [the Mertens function estimate](https://webpages.charlotte.edu/aroy15/image/krr-class.pdf) control the other layers. Recombining all terms simply recovers the original strict divisor indicator.

I then allowed fixed signed weights of bounded variation constant near zero. [The oscillation argument](proofs/oscillation.md) uses the [Riemann–von Mangoldt zero count](https://mathworld.wolfram.com/Riemann-vonMangoldtFormula.html) and [Landau's argument](https://mathworld.wolfram.com/LandausOscillationTheorem.html). A nonconstant weight modulo equality almost everywhere gives both signs. For finitely many weights independent modulo constants the convex hull contains a ball of radius $B_n$. The statement about convex combinations gives no simultaneous prescription on one interval.

### Testing on genuine gaps

[The empty interval proof](proofs/empty.md) forces the actual count to vanish for $H\le(\log n)^{\delta-\epsilon}$, where $\delta=0.08607\ldots$ and $0<\epsilon<\delta$. There are at least $n^{29/16+o(1)}$ starts in each single-direction construction, possibly overlapping. The conditional probability of a hit at each neighboring shift is at most $(\log n)^{-\delta+o(1)}$ when sampling the two large primes. The proof uses a prime-factor split, even inclusion-exclusion and the fixed-rectangle estimate for [modular hyperbolas](https://arxiv.org/pdf/1103.2879#page=14). The multiplication-table context comes from [Ford](https://arxiv.org/abs/math/0607473) and [Koch](https://doi.org/10.5281/zenodo.25129874).

The union bound loses control once the number of shifts exceeds this probability scale. The construction gives no improvement to our maximum-gap lower bound. In particular the larger lengths in the first note only have a small **total count**, which need not vanish.

### Keeping all frequencies together

I next optimized nonnegative weights on the divisors themselves. [The variance note](proofs/variance.md) adapts [de la Bretèche, Munsch and Tenenbaum, Theorem 1.1 and §2.2](https://arxiv.org/pdf/1906.12203#page=2) to the strict dyadic range and the covariance of interval counts. The latter vanishes for common divisors dividing $H$. Restricting the lower-bound test to primes greater than $2H$ shows that this loss leaves the exponent unchanged.

With mean normalized to $H$, the smallest raw mean square about $H$ is $H(\log n)^{0.166563\ldots+o(1)}$ on a full common period or on any block of at least $40n^2$ consecutive starts. For blocks of at least $n^2/4$ we prove only the upper estimate. [Koch's Theorem 1](https://doi.org/10.5281/zenodo.25129874) gives a better typical waiting-time exponent in the initial segment. The point here is the precise limitation on this class of estimates. Dividing the optimal mean square by $H^2$ cannot exclude even one missed start on the longer blocks at any fixed polylogarithmic length.

### Experiments and adversarial review

- [Exact denominator checks](code/denominators.py) compare two expansions for $4\le n\le24$, $H=1,2,3$ and test 16 local residue products. For $n=811$, $H=8$, there are 7,259 empty starts. With the cutoff $q\le n$, the minimum is about $-0.404823$ at 632532 and the maximum about $4.176625$ at 360345. For $H=16$ the 95 empty starts all have positive low contribution. These finite lengths lie outside the empty interval theorem's range.
- [Variance checks](code/variance.py) match 55 full-period enumerations. At $n=811$, $H=8$ the optimal variance divided by $H$ lies in $[2.424338,2.560960]$. Equal weights give approximately $3.504115$. The finite bounds use convexity and exact arithmetic.
- Two adversarial AI reviewers checked the proofs. I corrected a one-sided inequality for the minimum, gave a direct Fourier verification of the fixed-rectangle input, specified the two block-length thresholds and corrected the decimal for $\beta$. A reviewer independently reproduced the extrema over the 7,259 starts and reran the variance tests. The optimizer now rounds the two endpoints outwards. No mathematical objections remain from these reviews. Independent human verification is pending.

### Remaining obstacle and next step

The signed split loses a cancellation that can exceed every power of the logarithm. The full variance method pays for positive spikes even when the only event of interest is zero. Neither obstruction excludes a one-sided estimate. Our best uniform upper bound here is still $3\sqrt n$ in the quadratic range.

### One-sided test and next step

[Section 5](proofs/variance.md) counts distinct hits $N(x)$ in the next $H$ integers and tests whether $\sum_{x=n}^{n^k}\exp(-N(x))<1$. This is equivalent to the original question after a possible increase in the exponent. I tried to control the sum by direct even Bonferroni truncation. For polylogarithmic $H$ growing faster than $\log n$, the transition in the degree divided by $H$ is approximately $0.86458008$. At a fixed positive limiting ratio below it the upper bound exceeds one just from the first window. Above it the total error tends to zero, but we would need correlations of order proportional to $H$. Even after removing the initial range the required degree in the upper half cannot be $o(H/(\log n)^{\delta+\epsilon})$ when that scale diverges. Both reviewers checked the remainder and the use of Koch's theorem. I made the polylogarithmic restriction explicit. The [checker](code/variance.py) also tests the remainder inequalities with rational parameter $63/100$ for counts through 80.

[Section 6](proofs/variance.md) avoids that linear degree by truncating the characteristic function of a Poisson number of random signs. For $A>k$ it gives a polynomial majorant of degree $O_A(\sqrt{H\log n})$ with total excess $o(1)$. But forward differences force **every** polynomial accurate to $n^{-A}$ on these counts to have binomial coefficients whose absolute values, weighted by the number of shift subsets, sum to more than any fixed power of $n$. A common fixed power saving per subset followed by the triangle inequality cannot certify the desired bound.

Both adversarial AI reviewers checked the Poisson construction, the forward difference bound and the scope of the error estimate without outstanding objections. For the approximation background see [Aggarwal and Alman](https://arxiv.org/abs/2205.06249).

**Next step.** For $j$ near $\log n$ study the aggregate count $\sum_x\binom{N(x)}j$ via a generating function before isolating individual shift sets. In particular test whether errors for adjacent orders cancel after weighting by the polynomial coefficients. The missing estimate concerns the signed total at precision below one missed start. None of the obstructions here rules out a different one-sided test or proves that a superpolylogarithmic gap exists.

## 23 December 2026 · Follow-up prepared for external review

The four notes, two checkers, README and research log in [revision 7bc3bea](https://github.com/davidautentico/erdos_problems_from_jaen/tree/7bc3beaab05251266f5a70ebc6f3aaf8d5e5f7ba/problems/693) matched the public copies byte for byte. The follow-up `693-denominators` is a separate partial entry under David Rosa with AI assistance disclosed. It covers only the work after `c566s4`. Its status is **prepared, unsent**. No second receipt exists.

The website imposed an hourly limit during the earlier batch. The next queue run is scheduled for 24 December 2026 at 01:30 Europe/Madrid, with further checks every six hours subject to intake limits. Earlier entries have priority. The confirmed `693-gaps` submission is excluded from retries. No email was sent.

## 23 December 2026 · Cancellation between consecutive orders

**Status.** The absolute polylogarithmic bound for #693 remains open. The [new proof](proofs/orders.md) identifies a loss of information even if consecutive orders are known exactly and combined before estimating them. The original signed tail remains undetermined. The [catalogue](https://www.erdosproblems.com/693) and [working report](https://erdosproblemaday.com/report/693) were checked again.

### What the moments determine

Write $L=\log n$, $R=\log L$, $\delta=0.086071\ldots$ and $H=\lceil L^C\rceil$ for fixed $C>1$. Let $N(x)$ count distinct hits among $x+1,\ldots,x+H$ and $h_r$ count starts $n\le x\le n^k$ with $N(x)=r$. The order $j$ aggregate is $M_j=\sum_r h_r\binom rj$. At $p=1$, the complete sum of $(-p)^j M_j$ counts empty windows. At $p=1-e^{-1}$ it gives the earlier exponential test.

The first $J+1$ moments of the **actual divisor data**, including the total number of starts, agree exactly with those of a nonnegative integer histogram having as many as $n^{1-o(1)}$ additional empty windows, where

$$
b=\lfloor H/\sqrt R\rfloor,\qquad
J=\left\lfloor\min\left(\sqrt{bL}/R, L^{1+\delta/2}\right)\right\rfloor.
$$

In particular $J/L\to\infty$. The difference in the two full signed tails can be $n^{1-o(1)}$ at either value of $p$. No manipulation of these exact orders using just nonnegativity and integrality can rule out a single empty window. The second histogram need not come from overlapping windows or any divisor set. It gives no counterexample to Erdős.

The proof finds $n^{1-o(1)}$ occurrences of every count from $a=\lceil H/(L^\delta R)\rceil$ through $b$. On short ranges near $qn$ the divisor test is exactly a cofactor test in $(q/2,q]$. Truncating the part with prime factors at most $q$ transfers the periodic mean to blocks of length $n^{1/\sqrt R}$ up to rounding. Varying $q$ and using the unit steps of the window count then gives the multiplicity. For the integer perturbation, a product of factors $1-z^i$ with rounded triangular exponents has a high-order zero at one. Multiplying by a truncated reciprocal clears the unwanted low powers while preserving constant coefficient one. This adds empty windows and leaves the moments unchanged.

For $1<C\le1+\delta$ the least order determining $h_0$ among nonnegative integer histograms on $0,\ldots,H$ with the given moments is $L^{(C+1)/2+o(1)}$. For every $C>1$, if counts outside $\{0\}\cup[a,b]$ are supplied as well, the exponent is $\min((C+1)/2,1+\delta/2)$. The upper arguments use a discrete orthogonal polynomial and Chebyshev extrapolation. These recovery bounds assume access to exact moments. They supply no arithmetic formula for their values.

### Routes tried

1. **Pair adjacent terms.** For mean $\mu$ and fixed $0<p\le1$, the next magnitude divided by the current one is at least $p(\mu-j)/(j+1)$. Through $d=o(\mu)$ a signed block is dominated by its last term. In the upper half of the quadratic range $\mu\asymp H L^{-\delta} R^{-3/2}$. This rules out substantial direct cancellation near $j\asymp L$ there when $C>1+\delta$.
2. **Subtract an independent model.** With the global observed density, at orders $j\ge cL$ the model contributes less than any fixed inverse power of $n$ relative to the actual moments. Dense initial windows alone force this. The errors in contiguous blocks through $d=o(H)$ again have the size of the final term. This result leaves open a model fitted to a smaller range.
3. **Take a logarithm.** The logarithm of $G(e^u)$, with $G(z)=\sum_r h_r z^r$, has a singularity within $O_k(L/H)$ of zero on the full sample. A single Taylor expansion cannot reach $u=-1$. On the upper half a zero-free disk of radius $O(L^{1+\delta} R^{7/2}/H)$ with a sufficiently large constant would suffice. The proof gives an explicit radius. We have no such zero exclusion there.
4. **Change the center using real weights.** On $M$ starts, weight each by $e^{-tN(x)}$ and let $V(t)$ be the resulting variance. Integrating the second logarithmic derivative shows that an empty start forces $V(t)\ge\mu^2/(2\log M)$ somewhere in $0\le t\le2\log M/\mu$. A selected set of genuine starts and an integer histogram with the same first $J+1$ moments fall on opposite sides of this test. The perturbation also changes the full sample's exponential sum at the new center by up to $n^{1-o(1)}$.

### Sources, finite checks and adversarial review

[Ford (1.1)](https://www.ford126.web.illinois.edu/wwwpapers/hxy2y_2012.pdf#page=1) supplies the density, and [Ford, Theorem 2](https://arxiv.org/pdf/math/0401223#page=6) supplies the proportional-interval lower bound used in the upper half. [Borwein, Dobrowolski and Mossinghoff, §4.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p02.pdf#page=10) survey small products. Our note derives the bounds with the required initial gap. Priority over all literature has not been established.

Run `python3 problems/693/code/orders.py`. Direct division and marking agree through 40. The checker verifies 528 discrete polynomial identities, reciprocal products and signed evaluations in exact arithmetic. For $n=811$, $H=64$ there are no empty windows in either sample.

| Sample | Starts | Last order matched | Extra empty windows | $M_7/M_6$ | Error ratio at 6 |
|---|---:|---:|---:|---:|---:|
| Full quadratic | 656,911 | 7 | 1 | 4.7577 | 8.6993 |
| Upper half | 328,798 | 5 | 10 | 2.6760 | 3.8528 |

The ratios are rounded and the histograms are exact. The finite upper-half example gives no asymptotic ambiguity theorem there. A separate synthetic example preserves moments through seven while the variance at base $1/14$ changes from below $10^{-9}$ to above 48. It illustrates the sensitivity of the change of center.

Two adversarial AI reviewers checked the arithmetic, integer construction, ratios, zero bounds, variance criterion and both recovery proofs. I clarified the Taylor radius and its hypotheses, added the explicit estimate for the exponential tail and separated the global and restricted claims. A reviewer independently reconstructed both $n=811$ examples by cofactor enumeration, binary searches and ordinary power sums, and checked the discrete norms. No open mathematical objections remain from these reviews. Human review is pending.

### Pair experiment and remaining blocker

I then split the upper-half windows into adjacent halves with counts $A,B$. With weight $z^{A+B}$ on each start, the variance is the sum of the two variances plus twice the covariance. [Section 8](proofs/orders.md) groups pairs of starts by total count $r$ across their two windows. The conditional mean of half the squared difference of the window counts, denoted $V_r/D_r$, bounds the variance after taking the maximum over $r$. This checks an entire continuum of positive bases by finite integer arithmetic.

For $n=811$, $H=64$ the maximum is $222591935/18793326<12$, strictly below the threshold of about $19.07$. All covariance coefficients are nonpositive. At $H=32$ the covariance changes from about $-0.22471$ at $z=1$ to $+0.14842$ at $z=1/4$. A universally nonpositive covariance cannot be assumed. A reviewer independently reproduced the coefficient maximum at total 59 by convolution and verified both covariance signs. The finite computations give no asymptotic variance bound.

**Blocker.** The exact global ambiguity uses starts near $n^{1+o(1)}$. It cannot simply be transferred to $[n^2/2,n^2]$. Even there, the raw consecutive orders grow too quickly near $\log n$, and the sign of the covariance is unreliable. The missing estimate concerns pairs in which the counts differ substantially despite a small total. Neither the average count nor its variance at zero tilt controls such pairs at the required precision.

**Next step.** For the upper half, separate the pairs with $|N_i-N_j|>\mu/\sqrt{2\log M}$ at each total $r$. The remaining pairs contribute at most $\mu^2/(4\log M)$ to the tilted variance. Bound the weighted contribution of the separated pairs by less than the other half of the threshold, uniformly for $e^{-2\log M/\mu}\le z\le1$. This requires an arithmetic estimate for their frequency. A proof for this sample would still leave the other ranges and the common exponent to handle.

### Publication and queue status

The proof, checker, README and research log in [revision 63d74b2](https://github.com/davidautentico/erdos_problems_from_jaen/tree/63d74b24a98b2160aa298b822c09773537c83037/problems/693) matched the public copies byte for byte. I added the new results to the existing unsent `693-denominators` follow-up under David Rosa with AI assistance disclosed. It supersedes the earlier draft at `7bc3bea`. The queue still checks intake from 24 December at 01:30 Madrid time, subject to earlier entries and site limits. No new submission was made during this investigation. Receipt `c566s4` covers the earlier work only.

## 23 December 2026 · Uniform estimates under exponential weights

**Status.** The maximum-gap problem is still open. I obtained uniform control on an initial range of tilts and proved two limitations of the transfer methods. The [catalogue](https://www.erdosproblems.com/693) and [working report](https://erdosproblemaday.com/report/693) were checked for context.

### Arithmetic estimates

The [sparse-window note](proofs/tilts.md) uses $M\asymp n^k$ consecutive starts within $[n,n^k]$, including the upper half at $k=2$. Write $L=\log n$, $\delta=0.086071\ldots$ and $H=\lceil L^C\rceil$ with fixed $C>1+\delta$. Let $N$ count distinct hits and $Y$ count selected large prime witnesses, so $Y\le kN$. A positive score certifies a hit. A zero score can miss hits.

With $m=\mathbb E N$, $\lambda=\mathbb E Y=H L^{-\delta+o(1)}$ and $r=\max(1,\lfloor(k-1)/2\rfloor)$, for each fixed $0<c<1$ we get

$$
\Pr(N\le c\lambda/k)\ll\lambda^{-r}.
$$

The exponent improves on the second-moment estimate for $k\ge5$. Under weights $e^{-tN}$ the probability is at most a constant times $e^{tm}\lambda^{-r}$. Hence the contribution of this sparse set to the tilted variance is $o(m^2/\log M)$ uniformly through $tm\le r\log\lambda-\log L-\omega_n$ for arbitrarily slowly diverging $\omega_n$. The **whole** variance estimate on this scale holds for the score $Y$ weighted by $e^{-tY}$. The change of measure is different. The result does not control every pair of separated counts in the original sample.

The score and its lower mass estimate come from [B. L. Koch](https://doi.org/10.5281/zenodo.25129874), especially the section on selecting divisors by their large prime. I used the local source to check the pattern construction. In the quadratic case I followed his separate treatment of distinct shifts using [Duke, Friedlander and Iwaniec, Theorem 2](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2). For $k\ge3$ counting residue classes directly transfers mixed moments up to degree $k-1$. Repeated shifts are allowed in that transfer. At degree $k$ the crude sum of errors no longer supplies a power saving.

For the original distinct counts, [§7](proofs/tilts.md) combines the estimate with Koch's two-point bound. Under the common tilt, the contribution to half the expected squared difference from **all pairs with at least one count at most $c\lambda/k$** is $o(m^2/\log M)$ when $0\le tm\le r\log\lambda-\log L-\omega_n$. A reviewer observed that once $tm\ge1$, a direct exponential tail bound controls the tilted second moment and removes the extra loss from the two-point estimate. This includes the separated pairs in that class. It does not cover separated pairs for which both counts exceed the cutoff.

### Two limitations

**Exact finite moments.** The [integer construction](proofs/tilt-limit.md) matches the observed moments of $Y$ through $\max(2,k-1)$, including the odd order when $k\ge4$ is even. One integer histogram stays within a constant number of standard deviations of the mean and passes the variance test at all tilts. Another with the same moments puts a fraction comparable to $\lambda^{-r}$ at zero and first reaches the threshold at
$$
t\lambda=r\log\lambda-\log\log M+O(1).
$$
A finite convex hull around the Gaussian moments supplies real masses. A reserve at consecutive integers and the determinant-one binomial matrix give exact integer masses. These are comparison histograms. They do not have to be realizable on overlapping windows. This identifies a limit on deduction from these moments of the selected score.

**Full period versus actual starts.** [Sections 5–6](proofs/tilts.md) compare the period law with independent prime selections at each position. The Laplace transform for the score agrees with the independent product up to relative error $O(H^2/z)$ at every nonnegative tilt, including the empty-score limit, where $z=\exp(\exp(\sqrt{\log\log n}))$. In particular the period probability of missing all selected witnesses is exponentially small in $\lambda$. On the finite block the observed binary witness vectors have relative entropy at least a constant times $\lambda\log\log n$ with respect to the period law. The empty-score event has negative log probability of order $\lambda$ on the period. Every global Hölder estimate on this full vector therefore gives an upper bound exceeding one. A transfer based on a more specific statistic remains possible.

### Reproducible checks and review

The [checker](code/tilts.py) gives identical counts by direct enumeration and the Chinese remainder theorem on a toy period of 64,515. It checks matching binomial moments in nine synthetic examples and their reflected odd-order versions. Numerical bisection locates a crossing in the unreflected examples. The first-crossing assertion in the proof is asymptotic and independent of bisection.

In a block of 131,072 windows with $n=16384$ and $H=16$, the first inspected integer is $3n^2/4$. There are 244 windows with no actual hit. A finite illustrative pattern with one small prime $16<p\le31$ gives 79,058 windows without a selected witness. Under weights $(1/4)^N$ the mass at zero for actual hits rises from about 0.00186 to 0.14516. The score uses different weights and cutoffs. These counts illustrate why transferring a variance estimate directly between the two measures would be unsafe.

Two adversarial AI reviewers checked the source inputs, mixed moments, tilts, integer correction, relative comparison, entropy argument and checker. I restricted starts to $[n,n^k]$, made the integer orders and the primes used by the comparison explicit, and wrote the zero-to-central mass ratio directly for the odd-order construction. This work has no independent human verification yet.

### Remaining blocker and next step

The new uniform estimates stop at a scaled tilt of order $\log\log n$. The real variance test needs control up to $2\log M$, of order $\log n$. The gap between those scales cannot be closed by the transferred score moments alone. I have neither proved nor refuted the conjecture. The uniform quadratic upper bound in this repository is still $3\sqrt n$.

[Section 8](proofs/tilts.md) establishes the adjacent-count comparison in the period model. Let $W$ count positions with at least one selected witness and $\nu$ be its period mean, comparable to $\lambda$. Every binary pattern has the independent probability up to uniform relative error $o(1)$ over the period. Thus the period variance under weights $e^{-tW}$ is bounded by the matching tilted binomial variance times $1+o(1)$ for every $t\ge0$. This pointwise comparison on vectors is impossible on the finite block since there are more patterns than starts.

**Next step.** Target only the cumulative counts $A(j)=\#\{x:W(x)\le j\}$ on the upper half. The period inequality is $A(j)\le4(j+1)A(j+1)/\nu$ in the low range, with counts taken over a period. If the same inequality held on the block through $j+1\le\nu/8$, iteration would give $A(0)\le M 2^{-\lfloor\nu/8\rfloor}<1$. One would need an arithmetic comparison of how often moving the start adds a witness while retaining the other hits. The period law alone gives no such comparison. A bound for the upper half would leave the other ranges to handle.

### 23 December 2026 at 18:06:30 UTC · Website retry

I attempted the pending `693-denominators` follow-up at [revision 63d74b2](https://github.com/davidautentico/erdos_problems_from_jaen/tree/63d74b24a98b2160aa298b822c09773537c83037/problems/693) through the [submission form](https://erdosproblemaday.com/submit). The site returned HTTP 400 with its five-per-hour intake notice. The response was saved privately. No new receipt was issued. The earlier confirmed submission `c566s4` was excluded. No email was sent.

### Publication and next submission attempt

The five updated files at [revision 5c6d975](https://github.com/davidautentico/erdos_problems_from_jaen/tree/5c6d9759576bf522f7afadc2e79f962cb8e317a4/problems/693) matched the published copies byte for byte. I added the two proofs and checker to the single pending `693-denominators` entry under David Rosa with AI assistance disclosed. This revision is **prepared, unsent**. It replaces the version rejected by the hourly limit. The queue is scheduled to check intake from 24 December 2026 at 01:30 Madrid time, subject to earlier entries and site limits. Receipt `c566s4` covers none of this follow-up.

## 23 December 2026 · From log log n to log n

**Status.** Partial results. We reach logarithmic scaled tilts on an initial segment. The full problem remains open even at $k=2$. Neither an upper bound by an absolute power of $\log n$ nor a counterexample follows. I checked the [catalogue](https://www.erdosproblems.com/693) and the [working report](https://erdosproblemaday.com/report/693) again. The uniform quadratic upper bound in this project remains $3\sqrt n$.

### Distinct hits

Take $L=\log n$, $R=\log L$, $H=\lceil L^C\rceil$, and let $N$ count distinct hits among $x+1,\ldots,x+H$. For fixed $C>2$, $C\le B<2C-1$ and $0<\tau<1$, put
$$
E=\max(C-1,\min(C,4C-2B)).
$$
The [sparse-window sieve](proofs/sparse-sieve.md) shows that in each block $qn\le x<(q+1)n$ with $2H-2\le q\le 2L^B$ there are at most $\exp(O(R^A))$ starts with $N\le L^{E-\tau}$ for a fixed $A$. In particular the entire initial segment $[n,nL^B]$ has at most $n^{o(1)}$ empty starts. For example $C=4$, $B=6$ and $\tau=1/2$ permit the cutoff $L^{7/2}$ within the specified blocks. With $m=\mathbb E N$ on a block, weights $e^{-tN}$ give this sparse event probability at most $n^{-\epsilon+o(1)}$ for $0\le tm\le(1-\epsilon)L$. The corresponding pairs contribute $o(m^2/L)$ to the variance. Pairs with two larger counts remain uncontrolled.

The key change is to condition on the product of a small prime pool, choose positions with a prescribed number of factors, and apply the additive large sieve to those positions. Sparse starts must lie in very few residue classes for most remaining primes. A larger sieve bounds their number. A second application of the additive bound or a deterministic bound on the number of large factors handles repeated witnesses of one position. See [Harper's notes](https://warwick.ac.uk/fac/sci/maths/people/staff/harper/elementarymethodsnotes2.pdf) and [Green and Harper](https://arxiv.org/abs/1311.6176) for the sieve background.

### A different statistic and the limit of moment transfer

The [prime-cofactor proof](proofs/log-tilt.md) takes $Y$ to count primes $3q/4<p\le q$ dividing at least one of the next $H$ integers. The period mean is $\mu=\sum H/p$ and the period variance is $V=\sum (H/p)(1-H/p)$. For $1<C\le B$ the whole variance under $e^{-tY}$ agrees with the independent tilted variance up to an error smaller than any inverse power of $L$ through $t\mu\le((C-1)/(2B)-\epsilon)L$ in the indicated blocks. Montgomery's arithmetic large sieve already gives the basic empty-score exponent. Transferring tilted moments and controlling collisions require further estimates. A positive score implies a hit. Zero need not mean an empty window.

The [integer construction](proofs/log-limit.md) uses the exact moments of the actual score through degree $2d$ with $d=\lfloor(1-R^{-1/2})L/(2\log q)\rfloor$. The [Hermite calculation](proofs/hermite.md) sharpens its conclusion. Among matching integer histograms of mass $n$, the largest possible fraction at zero is $\exp(-J+o(d))$ where
$$
J=d\log(\mu^2/(dV))+d.
$$
One first crosses the variance threshold at $t\mu=J+o(d)$, another stays below it through every fixed multiple of $J$. Neither construction asserts that the histogram is realizable by primes. The proof covers $\log q\le\min(L/R^3,L^{C-1}/R)$ with $q\ge2H-2$. In particular for $\log q\sim L^a$, $0<a<\min(1,C-1)$, the leading scale drops to $(C-1)L^{1-a}R/2$. For $q\asymp n$ this degree no longer grows.

Weighting each indicator by $1/(1-H/p)$ supplies additional information on the actual sample. With $W=\sum H/(p-H)$ the endpoint improves to $d\log(W/d)+d-\epsilon d$ even at the same degree. Before the margin, the gain is $d\log(WV/\mu^2)$, strictly positive to order $d$ when $q/H$ tends to a finite constant. The period comparison and integer proof use distinct inputs. Related moment problems include [Peled, Yadin and Yehudayoff](https://arxiv.org/abs/0801.0059) and [the exact expressions for equal biases](https://doi.org/10.1007/s10959-026-01487-4).

### Why the upper half is different

* A bound uniform under arbitrary translations for the surrogate cofactor condition admits zeros near the origin. It cannot rule out every exceptional start. In the actual upper half, starts divisible by the conditioning product $Q=n^{o(1)}$ force any factor $b_i\mid Q$ dividing $x+i$ to be at most $H$. A cofactor $b_i p$ there requires $p>n/(4H)$.
* The [unrestricted-lift theorem](proofs/lifts.md) gives a separate exact obstruction. Set $D=H-1$ and let $r$ be the least odd integer above $n/(2D)$. The least modulus on which a class can guarantee a hit on every positive lift without forcing one specific witness is $Dr(r+2)$. The note also gives an optimal fixed refinement for polynomially bounded moduli. A finite-interval example with modulus $n/2$ shows why discarding location loses information.
* Retaining location, [the progression proof](proofs/progressions.md) adapts [Koch's construction](https://doi.org/10.5281/zenodo.25129874) and [Duke, Friedlander and Iwaniec, Theorem 2](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2) to every progression of at least $n^{2-1/400}$ starts within $[n,n^2]$. For $C>1+\delta$, $\delta=0.086071\ldots$, the empty fraction is at most $L^{\delta-C+o(1)}$. This includes every class modulo $Q=n^{o(1)}$ in the upper half. The scaled tilt for this result is still of order $R$.

**Precision obstruction.** Let $R\ll U\ll L$ with both ratios tending to infinity in the sense $U/R,L/U\to\infty$. A single deletion of labels on a sparse collection of intervals changes the average of every bounded local statistic of norm at most one by at most $8H e^{-U}$ on every such progression. It preserves overlap of windows and allows the variance threshold to be reached by scaled tilt $(1+o(1))U$ for both the modified distinct count and the corresponding score. The comparison loses divisibility. Thus overlapping windows and uniform errors smaller than every inverse power of $L$ alone do not bridge the gap. This is a limitation of that information, not a gap construction for #693.

### Verification and next step

The [finite checker](code/logarithmic.py) uses a period of 47,027 and a separate block with $n=65536$, $q=240$, $H=118$. The latter has 25 zero scores. Two integer histograms with zero and eight zero scores match all four nonconstant moments tested. At base $1/4$ their variances are approximately 1.865004 and 2.229483, compared with 2.731941 for the block. The run also checked 191 small blocks, 283 sieve incidences, 141 parity constructions, 216 progression phases and 7,233 changed windows after 711 marks. These are finite checks. No asymptotic result is inferred from them.

Two adversarial AI reviewers checked the six arguments. Their challenges led to the separate treatment of witness multiplicity, a second-order calculation using two Hermite degrees, the sharp parity example, a finite-location counterexample and the progression transfer. I made the tilt sign and the matching progression step explicit. One reviewer reconstructed the histogram by marking multiples, checked ordinary power sums and recovered the displayed variances by the two-draw identity. There is no independent human verification yet.

**Next step.** For the upper half, retain the quotient constraint $n<(x+i)/c<2n$ and estimate the number of low-count starts inside a fixed residue class using information that the deletion construction cannot preserve. In particular test the joint divisibility constraints from three distinct positions after fixing the progression step. The two-shift inverse phase separates into a bilinear sum. A third modulus introduces an inverse modulo the product of the other two, outside the balanced range used here. Even one more fixed moment by itself would still leave the logarithmic tilt out of reach.

### Publication and website intake, 23 December 2026

All nine changed files at [revision 659f5f0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/659f5f00c574b1fe16236711da061538f4f8f403/problems/693) and all 14 individual file links in the consolidated submission matched the public copies byte for byte. The private form entry `693-denominators` now combines these results with the unsent work at `5c6d975`. It is signed David Rosa, discloses AI assistance and is labelled **partial**.

**Prepared, unsent.** The form was reachable. The attempted run targeting 18:45 UTC expired before making a POST. Five other entries from this workspace were received between 19:38:21 and 19:38:40 UTC. At 19:38:44 UTC the site explicitly rejected the next entry under its five-per-hour limit. No new #693 submission was transmitted or acknowledged in this round. Receipt `c566s4` covers the earlier submission only.

A one-time intake check is scheduled in the hour beginning 21:40 Madrid time on 23 December, after that limit can clear. The existing queue checks again from 01:30 Madrid time on 24 December, subject to prior entries and intake limits. Both use the same local receipt and pending markers to avoid duplicate attempts. Only a confirmed response from the site establishes submission.

## 23 December 2026 · Logarithmic tilts near the square

**Status.** The full problem remains open. I found an unconditional spectral restriction on the actual divisor count and a precise obstruction to using overlapping pair data. The [catalogue](https://www.erdosproblems.com/693), [working report](https://erdosproblemaday.com/report/693) and [recent survey](https://www.alphaxiv.org/abs/2612.erdos-divisor-function-partial-results.pdf#page=77) gave no complete solution in this check. I make no priority claim.

Write $L=\log n$, $R=\log L$ and $H=\lceil L^C\rceil$. For the main estimates $C>1+\delta$, where $\delta=0.086071\ldots$ is the multiplication-table exponent. We sample starts $x$ near $n^2$, keeping all inspected integers in $[n^2/2,n^2]$. Let $N$ count distinct positions with a divisor in $(n,2n)$ and $m=\mathbb E N$.

### A consequence for the actual exponential weights

The [endpoint proof](proofs/edge-spectrum.md) uses $M\asymp n^2$ consecutive starts. Write
$$
K(t)=\log\mathbb E e^{-t(N-m)},\qquad
G_t=e^{-t(N-m)/2-K(t)/2}.
$$
Thus $G_t^2$ is the normalized density of the requested tilt. For the cyclic Fourier transform with probability normalization the conclusion is
$$
\|\widehat G_t\|_1\ge n^{1-o(1)}e^{-K(t)/2}\ge n^{1-o(1)}e^{-tm/2}
\qquad (1/H\le t\le 2\log M/m).
$$
For $tm=o(L)$ above the lower cutoff the absolute sum is $n^{1+o(1)}$, the maximal exponent allowed by Parseval. At $tm=aL$, $0<a<2$ fixed, at least $n^{2-a-o(1)}$ nonzero frequencies are required. If the desired $o(m^2/L)$ variance estimate held through the full range, then $K(t)=o(L)$ there. Even retaining the best $n^{2-\epsilon}$ frequencies of $G_t$ could not attain an $L^2$ error bounded by any fixed negative power of $n$ in that range.

The signed identity uses starts at which the outgoing integer is divisible by a prime in $(n,2n)$. The hit count cannot increase at those starts. The incoming integer usually has no admissible divisor, by a mixed estimate using [Koch's upper majorant](https://doi.org/10.5281/zenodo.25129874) and [Duke, Friedlander and Iwaniec, Theorem 2](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2). Averaging the prime indicator over a shorter moving window shows that the conditional mean of $N$ on this event is at most $(1+o(1))m$. This last argument removes the small-variance hypothesis from the first displayed lower bound. The spectral restriction alone gives no upper bound for $K$.

### What transferred on the logarithmic scale

The [projection note](proofs/projected.md) uses a binary certificate $Y\le N$ built from Koch's large-prime patterns. Taking only small divisors $d<\sqrt D$ retains the mass exponent by pairing divisors and prevents two selected primes from certifying the same position. Its mean is $\lambda=H L^{-\delta+o(1)}$. On intervals of at least $n^{2-1/1000}$ starts, the first two moments are stable under any normalized nonnegative weight from the specified Fourier space, or the squared modulus of a unit vector in it. The denominators go up to $n^{1/1500}$ and avoid the small primes used in the certificate. For the simpler prime-divisor certificate one may use all denominators up to this cutoff, with $C>2$.

For the **true** weight $G_t^2$ this shows that the projection of $\mathbf1_{N\le c\lambda}(N-m)G_t$ has squared norm $o(m^2/L)$ at all $t\ge0$, for each fixed $0<c<1$. There is a second, full variance estimate for $Y$ when the weight is instead $e^{-tT}$ normalized, where $T$ counts primes in $(2H,3H]$ dividing a position. With $\nu=\sum_{2H<p\le3H}H/p$, it reaches
$$
t\nu\le \left((1-1/2000)(C-1)/C-\epsilon\right)L.
$$
I used a small Taylor degree for the mixed moments and a much larger degree for the unweighted tail alone. Under $e^{-tN}$ the portion with $T\le c\nu$ is negligible through the analogous range for $tm$. There is no implication from a typical $T$ to a hit.

**Failed approach.** I tried to use the projection to control the rest of the lower tail. For $v=(L\lambda)^{-1/4}$, a vector supported on $Y\le(1-v)\lambda$ has at most $O(\sqrt{L/\lambda})=o(1)$ of its squared norm in that space. The other lower deviations are already small enough. The missing energy can therefore be concentrated almost entirely in the orthogonal complement. A direct sum over arbitrary shifts of the frequency space would lose the saving.

### Exact pair data still leave ambiguity

The earlier deletion example perturbed local probabilities by superpolynomially small errors in $1/L$. The [overlap proof](proofs/overlap.md) now matches the arithmetic certificate’s one- and two-position sums **exactly**, with a single binary sequence for all overlapping windows. It matches separately in every class of any chosen modulus $Q\le n^{1/1000}$, removing primes dividing $Q$ before selecting the certificate. The matching can extend through offsets $\lceil e^{R^2}\rceil$, or $\lfloor n^{1/2500}\rfloor$ with the simpler prime-divisor certificate, on intervals ending sufficiently early for those offsets.

One comparison keeps its tilted variance below the threshold through a constant times $L$ in scaled units. The other first reaches it at $\log\lambda-\log\log M+O(1)$ on the full sample. Paired copies of local strings make exact unit changes to individual pair counts, and a finite Gram matrix correction restores the required pair laws after imposing regularity. Neither sequence is asserted to be realizable by divisors. This blocks an inference from the specified pair data, including their overlap, even at the upper end of the quadratic range.

### Finite checks and review

The [exact checker](code/overlap.py) goes further at two finite sizes by starting with the **full** divisor indicator. At $(n,M,H,Q)=(169,192,14,1)$ and $(216,120,8,2)$ the original has no empty window and passes the variance test at every positive base. The comparison with identical pair data has one empty window and fails the test at base $1/3$. For $n=216$ the variance separation holds even on the 60 even starts alone, where the comparison zero is at $x=46576$. There is no comparison zero in the odd class. I reproduced both words with the [optional search](code/search_overlap.cpp). Floating-point choices in the search are irrelevant to the exact verification.

The [endpoint diagnostic](code/edge_spectrum.py) checked the signed identities exactly. At $n=811$, $H=64$ and $M=65536$ it found 4,320 outgoing prime hits with no incoming hit among 6,483 outgoing prime hits after excluding the wrap. At $tm=2\log M$ the numerical variance ratio to the threshold was approximately 0.278446 and the fraction of squared Fourier norm outside the largest 256 coefficients was 0.636112. The transform and these ratios are numerical evidence only.

Two adversarial AI reviewers checked the arguments. I corrected the singleton-flip description since two products can affect one target, distinguished the pooled and individual class conclusions, made the positive deviation parameter explicit and separated the binary prime indicator on the interval from the prime count used on a full period. The reviews also led to the longer offset range, the sharper Taylor cutoff and the endpoint averaging argument. Human verification is pending.

### Remaining blocker and next step

The new results neither prove nor refute the polylogarithmic bound. In particular, they leave sparse starts with typical small-prime counts and an abnormally small number of large-prime certificates. The uniform upper bound here is still $3\sqrt n$ at $k=2$.

**Next step.** For the binary certificate $B$ of the overlap proof set $Y_h=\sum_{i=1}^h B(x+i)$ and $F_h(t)=\mathbb E e^{-tY_h}$ on the same starts. Then
$$
F_{h+1}(t)/F_h(t)=1-(1-e^{-t})\mathbb E_{t,Y_h} B(x+h+1).
$$
At $t=A L/\lambda$ with $A$ fixed and large, it would suffice to prove a lower bound $c\lambda$ on the sum of these conditional expectations over $\lfloor H/2\rfloor\le h<H$ with $cA>2$. This gives $F_H(t)<1/M$ by multiplication since $t=o(1)$, excluding empty scores on the sample. The factor involving all previous positions is the missing arithmetic input. The verified pair estimates do not handle it. Even success here would still leave the other ranges and the common exponent in #693.

### 23 December 2026 at 20:39:03 UTC · Submission confirmed

**Received for review, receipt `894gum`.** The [Erdős Problem a Day form](https://erdosproblemaday.com/submit) returned HTTP 200 and explicitly confirmed queue entry for [Erdős #693](https://erdosproblemaday.com/problem/693). I checked the problem link and receipt against the saved private response. The verdict is pending. This confirms intake only.

The submission was signed David Rosa, marked as a partial result and included AI assistance and public-release consent. The submitted [revision 4111ee0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/4111ee06f50f41a8e8a431ee6c3cf888fd4b0298/problems/693) combines the near-square results with the earlier unsent follow-up on cancellation, moments, logarithmic tilts and sparse windows. I verified the eight changed files and the 12 individual file links against the public copies. This replaces the unsent draft at `659f5f0`. The original submission `c566s4` remains distinct and was not resubmitted.

The local receipt excludes this entry from further attempts. I disabled the one-time retry and updated the shared queue to skip both confirmed #693 submissions. No separate email was sent.

## 24 December 2026 · The complementary fluctuations near the square

**Partial result.** I reduced the missing estimate to a single range of frequencies and proved a limitation of the available arithmetic data. The [problem](https://www.erdosproblems.com/693) remains open in this work. The results here concern starts in the upper half of the quadratic range. They do not improve the uniform bound $G_2(n)\le3\sqrt n$ or give the common logarithmic exponent for all fixed $k$.

### What can now be controlled

In [the new proof](proofs/middle.md), $M\asymp n^2$ counts consecutive starts, $L=\log n$, $R=\log L$, $H=\lceil L^C\rceil$, and $\lambda$ is the mean of the binary certificate $Y$, with $C>1+\delta$ and $\delta=0.086071\ldots$. The prime-only alternative requires $C>2$. Let $Z$ be $Y$ or the full distinct hit count $N$. Put $G_t^2=e^{-tZ}/\mathbb E e^{-tZ}$ and $a_t=(1-Z/\lambda)_+G_t$. The [earlier bound](proofs/projected.md) gives $O(1/\lambda)$ for the squared norm of the component projected on the allowed rational frequencies.

1. Unit increments of $Z$ give a relative bound for the high frequencies of $a_t$ on the path through $t\lambda=2\log M$. An absolute estimate from this argument alone loses too much at the required scale.
2. Average $|a_t|^2$ over $s_0=\lfloor H\lambda/(LR^3)\rfloor$ adjacent starts with squared sine weights and take a square root. This preserves the squared norm exactly. A discrete derivative bound and weighted maximal estimates show that the missing $o(1/L)$ estimate is equivalent to that bound for the squared Fourier norm of the transformed function on $|k|/M\le2/s_0$ outside the rational arcs in §5. This equivalence holds uniformly at every nonnegative tilt. For $N$ it addresses the lower tail relative to $\lambda$ only.
3. For excluding empty windows, the [single-tilt criterion (10)](proofs/middle.md) goes directly to $w=e^{-t_*Z}$ with $t_*=2\log M/\lambda$. Set $s=\lfloor10^{-7}H\lambda\rfloor$. It suffices to show that the Fourier energy on $|k|/M\le16/s$ outside the specified arcs is less than 20 times the energy on $|k|/M\le1/W$. No unknown normalizing constant enters. A second version reaches $t_*\lambda=(1+2/R)\log M$ at a bandwidth cost of order $R^3$.

The elementary version has $W=\lceil n^{2-1/1000}\rceil$ and a single central arc. The [shorter-interval proof](proofs/short-transfer.md) allows $W=\lceil n^{31/16}\rceil$ and simultaneous exclusion at the allowed rationals of denominator at most $n^{1/1500}$. It uses [Pascadi, Theorem 1.2](https://arxiv.org/pdf/2611.34917#page=2) from the [November preprint](https://arxiv.org/abs/2611.34917). Smoothing the phase count permits direct divisor bounds at its endpoints. Fourier inversion in the logarithm of a product separates the remaining phase. The normalized errors have exponents $-0.0035+o(1)$ and $-0.00544\ldots+o(1)$ before the cost of summing the rational coefficients. The stronger version depends on that preprint.

### Why the pair estimates stop here

I tried to control the middle frequencies by using all the localized pair bounds simultaneously and by increasing the averaging length. [Sections 6–7](proofs/middle.md) give an obstruction to both approaches. For a partition covering almost all the upper half, two binary strings match every arithmetic certificate singleton and pair sum exactly on each block and copy its inspected ends. Both also satisfy the weighted asymptotic pair bounds on every sufficiently long subinterval. One has vanishing raw energy ratio and uniformly small tilted lower fluctuations. The other has a positive multiple of $1/\lambda$ of its starts empty, ratio above 20 and squared lower fluctuation norm tending to one at $t_*$. On the same second string, both gap tests lose the signal if $s/(H\lambda)\to\infty$. Neither string is known to arise from divisibility. The obstruction concerns inference from the retained data. It leaves #693 open.

### Checks and adversarial review

Run `python3 -B problems/693/code/middle.py`. Integer and rational checks cover the triangular convolution on two pairs of overlapping words, 24 tile laws and 8,496 CRT phases. The [existing checker](code/overlap.py) also passed. The floating-point diagnostic uses the actual $N$ with $\mathbb E N$ in place of $\lambda$, $s=4H$ and central cutoff $4/M$. For $(n,H,M)=(811,64,65536)$ the minimum was 10, the smoothed deficiency energy fraction above $2/s$ was about 0.001018 and the raw ratio was about 198.70. These illustrative constants do not test the asymptotic implication. In particular a large ratio does not imply an empty window.

Two AI reviewers independently examined the arguments and checked the trilinear theorem against the preprint. I incorporated their periodic pattern and averaging suggestions, made the reserve for corrections small enough to preserve the weighted estimates, clarified which norm tends to one and corrected the bibliographic title. A reviewer also reran the checker. The reviews found no outstanding mathematical objection to the stated partial results. The external mathematical assessment is pending.

### Remaining blocker and next step

We lack a bound for joint exponential weights on nearby arithmetic windows. The surviving band could still carry a large fraction of the energy. A precise next test is to take $j=\lfloor s/2\rfloor$ and let $U$ average $j$ consecutive starts cyclically as in §5. Try to prove
$$
\mathbb E (U^2 w)^2\le 20(\mathbb E w)^2.
$$
This alone excludes a zero for sufficiently large $n$. In the zero case $U^2(\mathbf1_D w)$ is supported on at most $10^{-4}$ of the sample and has mean at least $(1-M^{-1/2})\mathbb E w$. Cauchy–Schwarz then gives a ratio at least $10^4(1-M^{-1/2})^2$. Expanding the left side gives a positive weighted average of $\mathbb E w(x)w(x+h)$ for $|h|\le2j-2$. Split at $|h|=H$ and retain the actual common divisor constraints for disjoint windows. The exact pair matches above show why replacing these joint weights by ordinary one- and two-position counts cannot finish this step.

### 24 December 2026 at 00:17 UTC · Publication and intake status

**Published and queued locally. No new website receipt.** I verified the five changed files and four supporting files byte for byte against the [public revision f5c5282401c61efa73ad56d7adc75c77323b7101](https://github.com/davidautentico/erdos_problems_from_jaen/tree/f5c5282401c61efa73ad56d7adc75c77323b7101/problems/693). The private form draft `693-middle` identifies this as a distinct partial result, includes the AI disclosure and public-release consent, and is signed David Rosa.

The [submission form](https://erdosproblemaday.com/submit) had reported its five-per-hour limit at 23:58:35 UTC on 23 December. Five receipts from this location were still within the hour when the draft was ready. No POST was made for this follow-up. I verified that the existing scheduled submission queue now includes the pinned revision and skips the two previously received #693 entries `c566s4` and `894gum`. The next intake step is to submit when the limit permits and record a receipt only after explicit confirmation. No email was sent.
