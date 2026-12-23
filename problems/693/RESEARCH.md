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
