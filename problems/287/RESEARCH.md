# Erdős 287 · Research log

[Overview](README.md)

## 2026-12-21 · Selection and scope

The [finite board](https://erdosproblemaday.com/board?lean=0&state=finite)
and [community data](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)
list #287 as falsifiable. The repository already covered #142, #302 and #307.
I screened for short statements with exact finite tests and a recent proof
that might admit a refinement. [#488](https://www.erdosproblems.com/488)
already has a counterexample exposition. [#848](https://www.erdosproblems.com/forum/thread/848/proof-claims)
has a substantial full proof claim. Neither was treated as a fresh target.

## References

* [Bloom's statement](https://www.erdosproblems.com/287) and
  [discussion](https://www.erdosproblems.com/forum/discuss/287), including
  Woett's prime window. The [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/287.lean)
  also requires the first denominator to exceed one.
* [Finite claims index](https://erdosproblems.ai/wiki/problems/unit_fractions/E0287/claims)
  reports a 959-digit limit for a Ramji extension. I did not rebuild these
  certificates and use none of them in the proof.
* Xuyang Peng, [Denominator gaps in Egyptian fractions, v1](https://hexagonmath.org/pdf/2612.00039v1),
  especially Lemmas 2.2–2.3, equations (1)–(4), Sections 4 and 6.
  PDF SHA-256 4539cd7a020dcd498ed8d6c4b0d6f53327f957b6a409e32ae028e4b9e2785915.
  The paper gives a finite reduction. Its smaller threshold has triple
  base-two logarithm exceeding 128 million. The underlying analytic estimates
  are external inputs here.

## Approaches

A prime and its doubled prime neighbour would work at each scale, but
there is no available theorem giving such a pair in every required window.
Extending explicit prime chains one scale at a time cannot bridge even
the number of dyadic windows to Peng's threshold. The 26-group argument
uses a fixed positive margin in a weighted second moment. I will try to
preserve this margin and bound concentration of the weights to count
disjoint obstructions. A maximum divisor bound alone loses a subpower of
the scale. A fourth moment might keep the logarithmic exponent.

## 2026-12-22 · Result and review

The [packing proof](proofs/packing.md) preserves the logarithmic exponent.
The key is to average the fourth power of the divisor sum in a model
of independent residues. In the Fourier expansion the loss at small
primes is controlled by the phase difference, leaving the full negative
term in the local product. This yields a count of successful parameters.
Removing repeated prime labels then gives disjoint pairs. Each pair
either costs two consecutive omissions or forces its own prime in the
reduced denominator.

The recent submissions by [Pardal](https://erdosproblemaday.com/submission/nqjhwq)
and [Ecam70](https://erdosproblemaday.com/submission/y4m3gx) study random
patterns and modular roots. I found no previous statement of this
packing tradeoff in the material checked. Priority is unconfirmed.

An independent Codex subagent reviewed the proof against Peng v1,
including the CRT expansion, Fourier estimate, multiplicity and modular
step. It accepted the deduction from the stated external estimates.
It did not audit Peng's distribution theorem. I clarified the choice
of prime-valued indices and corrected a rounded-up probability display
in the script to a strict rational lower bound. No substantive objection
remained. This is AI review, pending external scrutiny.

### Experiments

Run [check.py](code/check.py) as described in the overview. The exact
ratio is approximately 3.713199221440, and the guaranteed probability
exceeds 0.0001. The toy CRT moment is 28823/35. For each maximum from
6 through 20 the code checks every subset containing the maximum for
a counterexample. It also checks the tradeoff on all 518,732 sets
starting at or below $3M/8+1$. The finite packing starts at or above
that cutoff and uses primes $p>\max(3,M/3)$, so only $p$ and $2p$
can occur and their sum of reciprocals has numerator 3. At maxima
100, 1000, 10000 and 100000 this greedy construction finds respectively
2, 10, 60 and 367 disjoint pairs. No asymptotic inference uses these counts.

### Obstacle and next step

Even one eligible pair would settle a given scale. The moment method
requires enough scale for the fixed forms and their prime distribution
estimates. Its multiplicity gain does not remove that requirement.
A finite pair with right endpoint $t$ covers only maxima from $t$
through $e(t-2)$ at best by the integral window, before the cofactor
test. Thus chaining pairs individually requires order log of the upper
threshold many certificates. Next, try to prove a uniform block
criterion by testing simultaneous modular constraints on the selected
multiples of smaller primes, allowing cancellation for each prime
separately but requiring the choices to agree at shared multiples.

## 2026-12-22 · Submission

Published the [proof and checks at d99c9fd](https://github.com/davidautentico/erdos_problems_from_jaen/tree/d99c9fdd107eba2b83c7e0e07a92a4e8a4e4acf5/problems/287).
The public proof matched the local file byte for byte.
[Erdős Problem a Day](https://erdosproblemaday.com/problem/287) acknowledged
receipt `3xf8tz` as a partial result submitted by David Rosa. Email review
is pending. The submission disclosed AI authorship of the argument and
checks, AI review and the dependence on Peng's estimates.

## 2026-12-22 · Shared multiples and a completion theorem

[Proof](proofs/completion.md) · [Witness generator](code/complete.py) ·
[Prime-square obstruction](proofs/squares.md) · [Square checks](code/squares.py)

### Question and result

The proposed simultaneous test first has to reach below the highest
powers. If $p^a\le M<p^{a+1}$ with $a\ge1$, then $p^{2a}>M$, so
the highest powers of two distinct primes cannot share any multiple
through $M$. A lower power can. I tried using the shared sites to
make the congruences inconsistent.

Instead, on the full interval from $\lceil M/3\rceil$ to $M$, there is
an exact completion criterion for all primes up to $Y=M^{2/3}/100$
for sufficiently large $M$. Prescribe all sites divisible by any
power above $Y$ of a tested prime. Provided omissions respect the
endpoints and gap condition, the separate high divisibility tests
are necessary and sufficient for simultaneous denominator cancellation.
Even a sum in $(1,1+2/M)$ can be imposed. The result is independent
of Peng's estimates. It leaves feasibility of the high prescriptions
open in general. The last part of the proof gives a growing family
where a feasible prescription exists and common multiples are selected.

The construction uses descending prime powers. Deletions at each
power are confined to even sites whose remaining tested prime powers
are smaller. This makes later corrections harmless. A direct count
of neighbouring prime squares with one rounding error per prime was
too large near $Y$. Counting by the cofactor for larger squares
instead gives the uniform bound. The pool of untested primes adjusts
the real sum after all modular corrections.

### Related work

* [Greg Martin, Dense Egyptian Fractions](https://arxiv.org/abs/math/9804045)
  gives context for building dense representations by controlling
  denominators. We claim no priority for descending prime elimination.
* [Restricted sums in prime fields](https://www.sciencedirect.com/science/article/pii/S0195669813000991)
  gives the Dias da Silva–Hamidoune bound used for the size of each
  reserve. [Thue's theorem](https://mathworld.wolfram.com/ThueEquation.html)
  is used for the cubic family only.
* The proposed contributions here are the gap-preserving completion
  with prescribed high sites and the limitation on square pairs.
  I found no matching statement in the material checked. Novelty has
  not been independently established.

### Finite experiments

Run the scripts from the repository root with Python 3.10 or later.

```sh
python3 problems/287/code/complete.py
python3 problems/287/code/squares.py
python3 problems/287/code/check.py
```

The finite search uses chosen cutoffs much larger than the asymptotic
formula at these sizes. It first tries a greedy high prescription,
then uses exact subset sums for the reserves. It checks each resulting
set independently by summing rational numbers. Failure of the greedy
search does not prove infeasibility.

| Maximum | All primes tested through | Set size | Reduced denominator bits |
| ---: | ---: | ---: | ---: |
| 1000 | 40 | 615 | 1225 |
| 5046 | 80 | 3135 | 6082 |
| 10000 | 110 | 6252 | 12900 |
| 10000 | 180 | 6217 | 11937 |

Omitting all high sites failed in initial tests because adjacent
omissions occurred. At 3000 a genuine obstruction is the pair
$41^2,2\cdot29^2$. The square note proves the conflict and shows why
this particular strategy is insufficient. For multipliers through 30
and right endpoints through $10^8$, the script compares direct
enumeration with the power recurrence, finding 17 prime pairs at the
initial index and 8 later. The asymptotic count is proved separately.

### Mathematical blocker and next step

The modular construction leaves primes above $Y$ free. In fact every
prime in $(M/2,M)$ has just one multiple, so exact integrality would
force every such prime to be omitted. The construction retains many
of them, since the final pool contains only about $M/(5\log M)$ of
roughly $M/(2\log M)$ such primes. Merely shrinking the final real
error does not fix those residues.

There is also a structural failure of the descending procedure for
all primes. A single site reserved at level $q$ without disturbing
any higher prime power must divide $\operatorname{lcm}(1,\ldots,q)$.
Once this lcm is below $\lceil M/3\rceil$, there are no such sites.
In particular the level 2 reserve disappears entirely. For this
interval, if every odd prime has already been cleared and twice the
sum is 2-integral, the sum is a half-integer. The gap condition gives
at least half the harmonic mass up to $O(1/M)$ by pairing consecutive
sites, so it lies strictly between $1/2$ and $3/2$ for large $M$.
It would already have to be one. Thus attaining those preceding
conditions would itself solve the exact equality on this interval.

The square-pair count also rules out covering every scale with
adjacent prime squares with bounded multipliers. It does not rule
out faster growing multipliers, different high powers or first-power primes.
The other starting denominators in #287 remain unrestricted by the
completion theorem. The next concrete test is to fix the compulsory
omissions above $M/2$ first, then study whether switches of several
sites preserve every large-prime row while changing a lower residue.
For a row with exactly one multiple there is no such switch touching
it. Rows with three or more multiples can already admit equal sums
of different cofactor subsets, for instance $1/6=1/10+1/15$
uses three interior multiples when $M=16p$. This identity only
illustrates the arithmetic of a switch. It does not show that the row
is feasible and changes no residue.

### Review of the second result

An adversarial Codex reviewer checked the completion proof, its
unconditional family, and the square recurrence. The reviewer
independently recomputed the four witnesses by clearing an integer
lcm, verified the local conflict and counted the 25 square pairs by
a separate prime sieve. I made the endpoint condition explicit,
explained why shared odd multiples survive, and included the reviewer's
refinement using the size of the least positive solution. No mathematical
objection remains on the stated scope. External review is pending.

## 2026-12-22 · Second submission

Published [revision 6a2c6c0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/6a2c6c008877bbf4d84810daf5349983e1d201c9/problems/287).
Both proofs and both new scripts matched their public copies byte for
byte. Erdős Problem a Day confirmed receipt `dfgw77` for David Rosa,
classified as partial and queued for email review. The submission
disclosed AI development and review.

A concrete starting example for the switch investigation came from
the reviewer. At $M=272$ and $p=17$, the cofactor sets
$\{6,8,16\}$ and $\{8,10,15,16\}$ both sum reciprocally to $17/48$.
Each therefore contributes $1/48$ after scaling by $1/17$ and keeps
the endpoint. A useful switch would need a nonzero difference.
