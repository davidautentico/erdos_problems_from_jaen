# Erdős 1186 · Research log

[Overview](README.md) · [Proof](proofs/bound.md) · [Checks](code/check.py)

## 2026-12-22 · Selection and scope

The [board](https://erdosproblemaday.com/problem/1186) and
[teorth database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)
both listed 1186 as open. We excluded existing directories 142, 287, 302
and 307. The open label alone was unreliable. For example, we set aside
319 after finding [an asymptotic solution](https://hexagonmath.org/pdf/2611.00781v1)
and 272 after finding [a claimed exact determination](https://zenodo.org/records/25211062).
We chose 1186 for the concrete opportunity to improve a bound for all
large lengths with a checkable probabilistic argument. No objective
difficulty ranking is assumed.

The [original entry](https://www.erdosproblems.com/1186) cites Erdős
[Er80, p. 93]. The random benchmark is $1/((k-1)2^k)$.
[Parrilo, Robertson and Saracino](https://arxiv.org/abs/math/0609532)
studied length three. The tracker covers [Toledo's claim](https://erdosproblemaday.com/day/1186-toledo-delta-3-equals-117-over-2192-refereed)
and [Dano's December submission](https://erdosproblemaday.com/submission/mj72zs)
on length four and other fixed lengths. We found no matching general
bounds. Searches cannot establish priority.

## 2026-12-22 · Construction

1. Repeating the coloring from Theorem 6.3 of
   [OpenAI, September 2026](https://github.com/openai/math/blob/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf)
   immediately gives the exponent constant $10^{-5}$. That transfer
   alone contributes no new construction.
2. A global union bound for all affine signatures charges the entire
   first partition against the sparse flip budget. With the new parameters
   the available word estimate is too large. Instead fix one label,
   recover a rational approximation from a repeated visit and count
   nearby words. Apply a local lemma a second time to exceptional events.
3. A single norm center permits pairs symmetric about a projection,
   reducing the guaranteed number of independent flips. Randomizing
   centers separately for coarse boxes resolves this for ordinary
   progressions. Refining near every coarse boundary keeps the exceptional
   progressions within one box so their band sequence remains quadratic.
4. Requiring no ordinary survivors would cost a union bound over all
   starts and steps. For multiplicity we only need their conditional
   expectation. For the shorter van der Waerden interval we can afford
   the union bound. Random unit dilations alone would not give uniform
   steps on the prime-power group.

## 2026-12-22 · Finite diagnostics

Python 3.12 checked 628 progressions with $k=7,D=2,H=2,q=2^{61}-1$,
including forced returns and cut hits. These are toy parameters.
The program uses dyadic shells with the same width inequality as the
geometric mesh. There were 130 words without repeats, 240 confined
repeats and 258 rotating repeats. The checks include exact separation,
return orders, affine lifts and quadratic bands. Exhaustive enumeration
gave $A(9;3)=1$. On $[101]$ the restricted host count was 212 with
maximum multiplicity seven. None of these data prove the theorem.

## 2026-12-22 · Review and open issue

Codex (GPT-6) developed the proof and wrote and ran the diagnostics.
A separate GPT-6 subagent read the draft adversarially. It identified a
missing factor of two for a monochromatic exceptional word. Section 5 now
indexes events separately by target color. The referee reread the correction
and the added comparison in §6 and reported no outstanding objection.
This is internal AI review. No human verification or priority is claimed.

The obstruction is on the lower side. Even a lower bound of the form
$2(k-1)\delta_k\ge k^{-Ck}$ would exclude cyclic avoidance above
$k^{Ck}$. Restricted dilation averaging still requires control of the
finite forcing length. Next, try a direct supersaturation inequality for
ordinary intervals by optimizing weights on host steps in §6 and track
explicitly where a finite forcing input is needed.

## 2026-12-22 · Publication and receipt

The public proof and code matched the local files byte for byte at
[9f4d599](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9f4d5992c67ce6f57ae28348aeed94adf60706a1/problems/1186).
Erdős Problem a Day returned HTTP 200 and confirmed that submission
[yjakrp](https://erdosproblemaday.com/submission/yjakrp) was queued as
a partial result under David Rosa with AI involvement disclosed. The
verdict is pending. Check for objections before citing external review.

## 2026-12-22 · Second investigation

[Window averaging proof](proofs/windows.md) · [Experiment](code/windows.py)

The first submission had no public verdict when checked. We rechecked
the proof and turned to the lower bound. The new asymptotic coefficient
is about 1.22377 in front of $A(m;k)/(2(m-1)(m-k+1)\log J)$.
This improves the earlier coefficient $e^{-\gamma}$ by a factor tending
to 2.17963. It does not settle the order of the minimum over colorings.

### Attempts and comparison

* [Dano's Theorem 2.7a](https://github.com/DanoTom/erdosexploration1/blob/main/DRAFT_PROOF.md)
  weights dilations by their smooth part. Summing its constraints with
  reciprocal weights caps the coefficient at one when all relative
  steps are weighted equally. We therefore also restrict the physical
  size of the dilation, which prevents collisions between distant scales.
* [Pór and Wood](https://arxiv.org/abs/math/0511262) studied integral
  multiplicative Sidon sets and obtained the order $1/\log k$ for
  maximum density. Our obstruction allows fractional weights changing
  with the ambient interval, including dependence on host placement.
  We bound them by grouping factorizations into lists whose products
  give common multiples. The upper and lower bounds for the best host
  multiplier now agree up to absolute factors.
* Two obstacles to pushing the earlier upper construction further are
  the complexity of the first partition and the count of perturbation
  events through a key. With $H$ at least of order $D$ and the estimates
  in that proof, budgeting $D H\log k$ for the global word count and
  $D\log k+(k/D)\log k$ for local events favors dimensions near
  $\sqrt k$ up to logarithmic factors. This diagnoses the existing
  estimates only. We found no stronger construction.
* The initial three classes of small prime factors gave a factor 15/8.
  Treating a single small prime separately improves this to the stated
  series. The packing argument needs internal separation of divisor
  products. A naive count allowing four competitors against a class 1
  anchor gives a load as high as 9/8. The incompatible pair and triple
  substitutions in §1 rule out that configuration.

### Checks and review

The integer experiment represents logarithms of primes by masses in
units of 1/120. It keeps exact ties between total masses and checks
subset separation, with multiplicities for distinct labels of equal
mass. It examined 170,543 multisets and 291,888 constraints including
115,164 overlaps. Maximum load was one. This model omits approximate
ties and is only a stress test. The series estimate uses floating point
with a separate mathematical tail bound. Run both scripts from the
[overview](README.md#reproduction).

A separate GPT-6 subagent reviewed the proof adversarially, including
the arbitrary-weight bound. The draft clarified the prime square tests
and how to fill the lists. The referee then checked the revised singleton
argument, constants and order of limits. No objection remains from that
AI review. Codex (GPT-6) wrote the proof and ran the tests. External
verification and priority remain open.

### Obstruction and next step

Even optimal weights on whole hosts extract only order
$A(m;k)/(m^2\log J)$ at each fixed host length. Using only one forced
progression still requires control of $W_2(k)$, with no upper bound at
the scale needed here. A concrete next experiment is to penalize the
relative steps separately, use weighted finite coloring minima as in
Dano's general program and test whether normalized gains over the
whole-host ceiling grow with the number of step classes.

## 2026-12-22 · Window averaging submission

The public proof and code matched the local files at
[revision e4b061d](https://github.com/davidautentico/erdos_problems_from_jaen/tree/e4b061dd4db249792997479fb55db9302db7507e/problems/1186).
After the shared hourly rate limit cleared, Erdős Problem a Day returned
HTTP 200 and confirmed that [aee7cs](https://erdosproblemaday.com/submission/aee7cs)
was queued for #1186. The submission was labeled partial, signed David
Rosa and disclosed AI involvement. This follows the earlier upper-bound
submission yjakrp. No public verdict was available for either at this check.
The lower-bound obstruction and next experiment above remain current.

## 2026-12-22 · Third investigation

[Color-sensitive proof](proofs/chains.md) · [Reproduction](README.md#reproduction)

The two earlier submission URLs returned no public verdict when checked.
The goal was to get past the whole-host bound by using the actual
color patterns. The new result is $\delta_4>1/300$. It is a fixed-length
improvement and a limitation theorem for the proposed method.

### Prior work and strategy changes

* The [Dano submission](https://erdosproblemaday.com/submission/mj72zs)
  and its [pinned manuscript](https://github.com/DanoTom/erdosexploration1/blob/7ee074b92320ad7bb97305f1d03d0f17cf997d4e/DRAFT_PROOF.md)
  supplied the pair identity, the modulo-six decomposition and a benchmark.
  We ran the pinned independent verifier on the author's 480-cell certificate.
  It passed and reported a bound of approximately 0.00218924718. The new
  proof has its own integer checks and does not assume this bound.
* Initial numerical searches weighted relative steps and subtracted sums
  of triangular distance kernels on entire chains. The tested combinations
  fell short of the length-four benchmark. At length five the searches
  with relative steps one and two gave no improvement on zero. These
  exploratory objectives used approximate tail costs and are not bounds.
* Instead of trying to bound the number of odd splits separately, we
  kept the full residual cost of each split. Grouping the steps by the
  exponent of two modulo three lets a 12-bit recurrence see three scales
  at once. A direct enumeration of short words loses too much at block
  boundaries. The dynamic program computes minima through length 257.
  The weight can exceed one near zero because the residual still stays
  nonnegative. Monotonicity of the kernel sections permits a direct
  midpoint error estimate and a constant diagonal shift.
* The search for a length-five analogue led to the random affine masks
  on the Rudin–Shapiro sequence. See [Sobolewski](https://arxiv.org/abs/2204.05287)
  for background on runs in pattern sequences. The obstruction in §5
  extends to higher moments by elementary binary polynomial evaluation.
  A separate table construction includes exponentially many odd parts
  for pair tests.

### Verification and review

The [chain verifier](code/dyadic.py) computed residual lower bound
0.017154425565251118 (display rounded), passing the rational comparison
against 0.01715. The [matrix verifier](code/spectrum.py) checked all
four reflection blocks with positive integer margins, the least being
51,974,668,127 on this run. The two conservative estimates combine to
give a strict lower bound of $108761/32400000$, above $1/300$.
The [unit tests](code/test_chains.py) compare the recurrence with
direct enumeration through length 14, exhaust affine masks on 64
points and quadratic masks on 16, and check the small evaluation ranks.

Codex (GPT-6) developed and ran this work. A separate GPT-6 subagent
reran both verifiers, checked 3,000 matrix entries by direct rational
formulas, compared six chain cases through length 16 with brute force,
and reviewed both proofs adversarially. It reported no outstanding
objection. We clarified endpoint ownership and integer quotients. This
is internal AI review. External assessment and priority remain open.

### Current obstruction and next experiment

At length five even unrestricted pair coefficients cannot certify a
positive count using dyadic chains alone. The local distributions in §5
match the moments of independent fair colors while avoiding every target
progression in those chains. They need not be consistent between chains.
This is a genuine obstruction to the attempted generalization. It is
compatible with the positivity of $\delta_k$ for every fixed $k$.

Next, test whether requiring consistent distributions on overlapping
chains with odd ratios 3 and 5 rules out the local witnesses at length
five. Include fourth moments on the intersections. A positive numerical
optimum would still need an exact certificate and an interval transfer.

## 2026-12-22 · Chain proof submission

The public proof, both verifiers and the small tests at
[revision 0ccb902](https://github.com/davidautentico/erdos_problems_from_jaen/tree/0ccb902d4d9f06bb5eb80495120f15017ec2bf21/problems/1186)
matched the reviewed local files byte for byte. After the hourly limit
cleared, Erdős Problem a Day returned HTTP 200 and confirmed that
[pna9ce](https://erdosproblemaday.com/submission/pna9ce) was queued for
#1186 as a partial result under David Rosa with AI involvement disclosed.
The external verdict is pending. The obstruction and next experiment
above still apply.
