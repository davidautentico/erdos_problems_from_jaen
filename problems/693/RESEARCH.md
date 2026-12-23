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
