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
