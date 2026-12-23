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
