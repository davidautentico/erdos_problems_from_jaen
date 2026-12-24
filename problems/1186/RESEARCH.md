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

## 2026-12-22 · Fourth moments and overlapping five-term progressions

The [overlap proof](proofs/overlap.md) establishes a restricted-difference
theorem and an exact optimum for two stationary 21-coordinate laws.
The original question remains open. The steps tested are $jd$ and $2jd$
for $1\le j\le5$. The two windows share 11 positions. This keeps the
odd multipliers 3 and 5 inside each window and compares moments across
the ratio 2. It does not impose separate matching against windows based
at $3d$ or $5d$.

### References and search

The [problem](https://www.erdosproblems.com/1186) asks for interval
bounds. [Lu and Peng](https://arxiv.org/abs/1107.2888) study cyclic
progression counts. [Dano's submission](https://erdosproblemaday.com/submission/mj72zs)
includes a length-five upper bound. For the elementary interval comparison
we used the [forcing length 178](https://www.sciencedirect.com/science/article/pii/0012365X79900906)
and [§6 of our first note](proofs/bound.md). Searches for recent work on
length five, prescribed differences and fourth moments did not establish
priority. The three previous submission links had no public verdict when
checked during this investigation.

### Searches and failed approaches

1. Short isolated words did not separate the local laws. Averaging over
   translations without enforcing stationarity loses information. A
   dense linear program for that approach stalled. We stopped it and
   switched to a graph of overlapping words. No inference depends on
   solver failure.
2. Keep length-21 words avoiding all five steps internally. Link their
   length-20 prefix and suffix, identifying simultaneous sign flips.
   Repeatedly pruning vertices without a predecessor or successor left
   86,571 states and 136,693 edges. Periodic walks supply stationary
   trial laws, sometimes requiring two traversals to return to the
   original sign. A mixture of 21 periods annihilates all pairs, even
   with steps 3 and 5 included. A fair global flip kills all odd moments.
3. Enforcing only selected fourth moments already gave a positive
   inequality. The initial rounded certificate gave 0.001288 with unit
   total pair weight. Allowing signed contributions at coincident lags
   and all shapes on the overlap gave a stronger objective. For each
   window, search over mixtures of periodic walks. Maximize the least
   pair correlation subject to equal overlap moments and unit mass at
   each level. Symmetrize by reversal and sign. For each quartic shape
   $0,i,j,h$ with $h\le10$ include its reflection. Use a longest-path
   recurrence with the current dual weights to find further cycles
   violating the dual inequalities, then refit. The final pool in this
   search had 1,008 cycles. We solved the active equations over the
   rationals by fraction-free elimination and cleared denominators.
   The resulting small supports and dual coefficients suffice to
   reproduce both bounds without replaying the heuristic search.

### Exact evidence and further experiments

[The verifier](code/overlap.py) uses the [fourth-moment data](code/five/).
It reproduced the fraction in (1), with 51 and 48 periods for the two
laws. It also checked the 21-period comparison and all 1,048,576 edges
per level up to global flip. The potential computation took 223 and
158 updating passes with this implementation. The edge check includes words
containing monochromatic progressions. No solver tolerance enters the
proof.

[The second script](code/test_overlap.py) agreed on 5,002 direct word
tests per level. It also checks the interval constants by fractions.
Its optional linear programs used Python 3.12, NumPy 2.5.5 and SciPy
1.18.1. Running the following from the repository root ignores the given
mixture weights and optimizes on the supplied periods.

```sh
python3 problems/1186/code/overlap.py
python3 -B problems/1186/code/test_overlap.py --fit
```

The degree-four fit returned approximately $-0.00318023645$. Adding
the single sixth moment on $H=\{0,1,2,3,5,6\}$ changed the fit to
approximately $-0.01447308942$ **on that support only**. In the exact
witness the difference of the moments on $2H$ and $H$ is

$$
\frac{327358534700655700153905226727968}
{183798996979894735230395123500872467}.
$$

That difference excludes this witness from full consistency. The
second search below checks whether other mixtures can attain the same
objective.

### Obstruction at degree four

The model forces a hit at 315 integers using the parity of the sum of
315 signs. At 314 the local conditions allow avoidance. The obstruction
is stronger for the unrestricted interval estimate. Mixing the optimal
laws with constant words bounds the output of the triangular averaging
argument with full endpoint losses by $9.43\cdot10^{-7}$, even after
any nonnegative reweighting of the ten tests. The elementary host bound
exceeds $2.30\cdot10^{-6}$. The mixing example has no asserted global
realization.

This motivated repeating cycle generation with equality on $H$ and
its reflection, then comparing complete distributions on the intersection.

### Adversarial review

Codex (GPT-6) developed and ran the argument and experiments. A separate
GPT-6 referee identified an improvement from 316 to 315 by keeping the
odd-square lower bound. We incorporated it and the referee checked the
revised proof. The referee reran both scripts, independently checked
the scores on all $2^{21}$ words per level, reconstructed the three
witness distributions and tested 90,114 small cyclic cases. It found
no outstanding mathematical objection. We clarified multiplicities,
edge orientation and the count of updating passes. This was internal
AI review. Priority and external assessment remain open.

## 2026-12-22 · From fourth moments to the entire overlap

The first four-moment draft was published in [revision 6bafd1f](https://github.com/davidautentico/erdos_problems_from_jaen/tree/6bafd1fa17a86ebd9392c0e4d7ac9a3529fa7847/problems/1186).
The submission site returned its hourly rate limit without a receipt.
We used the wait to test the stronger conditions in [§6](proofs/overlap.md).

### What changed when new periods were allowed

| Matching on the 11 shared signs | Optimal minimum pair correlation, rounded | Least set size forced by the local conditions |
| --- | ---: | ---: |
| All moments through degree four | −0.003180236451 | 315 |
| Also the products on $H$ and $6-H$ | −0.003182963817 | 315 |
| Entire joint distribution | −0.003925559159 | 255 |

The original 99 periods gave a misleading estimate of the improvement
from adding a sixth moment. A second search introduced further periods
and recovered almost all the previous objective. Reversal makes the
two additional moments equal within each symmetrized law. For the upper
certificate the reflected sum cancels because both moments match.
The change is strict, yet too small to affect the integer threshold.

For full matching we used even products up to degree ten with reflections.
On the graph of avoiding 11-bit words we projected away differences of
potentials and pair terms before choosing a basis by pivoted QR. This
left 175 candidate functions in the numerical search. Repeatedly fitting
the growing program from scratch became slow. We kept the solver basis
when introducing cycles and restarted from the tight columns after a
stall. The final run reached 1,622 cycles. We recovered integer scores
and period weights by solving active systems over the rationals. A
unit penalty on $M$ failed the potential check with the full scores.
Using ten times that penalty passed. This affects the quantitative
count on finite intervals and leaves the avoidance optimum unchanged.

The proof is independent of basis selection and the heuristic stopping
criterion. [The additional verifier](code/more_overlap.py) checks the
higher degree scores on every word up to sign, and reconstructs the
two full distributions by counting each origin, direction and flip in
the 55 and 54 periods. All 2,048 probabilities agree. These witnesses
can be coupled on the intersection but need not extend to an actual
global coloring with the prescribed differences.

```sh
python3 problems/1186/code/overlap.py
python3 -B problems/1186/code/more_overlap.py
python3 -B problems/1186/code/test_overlap.py --fit
```

All checks passed. The optional fits compare the original support with
the union of the three supports, dropping the given weights. On the
union all three numerical results agreed with the exact values above
to the displayed precision. Those fits are diagnostic only.

### Remaining obstacle and next step

Even matching the whole overlap leaves a ceiling of $1.44\cdot10^{-6}$
for the specific averaging and endpoint calculation in §5. It cannot
improve the elementary $2.30\cdot10^{-6}$ benchmark. No higher moment
on those 11 signs can add information beyond the full joint law.
This proves a limitation of that calculation, leaving the true $\delta_5$
and its analogues for growing lengths open.

Next, apply (2) on each finite progression with step $d$ or $2d$ and
retain the start and end states. Optimize the combined boundary terms
over consistent prefixes and suffixes before summing over $d$. This
tests a different source of loss from the moment conditions. An
alternative is a third window based at $3d$, sharing positions with
both existing windows.

### Review of the extension

A second GPT-6 referee reviewed §§1–6, all three programs, the seven
data files and both updated summaries. It reran the verifiers and the
optional fits, independently evaluated 6,291,456 edge scores by bit
masks and reconstructed the witness distributions. Its checks included
avoidance, stationarity, minima and all 2,048 overlap moments per pair.
It reported no outstanding mathematical or implementation objection.
It did not recreate the initial search or establish priority. External
assessment is still pending.

## 2026-12-22 · Length-five submission

All 13 files of the [submitted revision 4ba1f86](https://github.com/davidautentico/erdos_problems_from_jaen/tree/4ba1f8660f3e9bf45c285bc1e4da765e6c4288aa/problems/1186)
matched the reviewed local files byte for byte when fetched from the
public repository. After the hourly limit cleared, Erdős Problem a Day
returned HTTP 200 at 17:51 UTC and confirmed that [mrf4dr](https://erdosproblemaday.com/submission/mrf4dr)
was queued for #1186 as a partial result under David Rosa with AI
involvement disclosed. The submission includes the 255-integer extension.
It awaits external review. The remaining obstacle and next step above
still apply.

## 2026-12-22 · Endpoint counts and the chain at step 3d

The [new note](proofs/endpoints.md) proves $\delta_5>6.50\cdot10^{-6}$.
The elementary rough-step bound in the first note was approximately
$2.30\cdot10^{-6}$. The improvement comes from selecting whole hosts
according to the positions of their endpoints. Independently, the
three-chain calculation reduces the sufficient set size for prescribed
differences from 255 to 147. Neither result determines the exact interval
constant or the order for growing lengths.

### Literature and comparison

The [previous receipt](https://erdosproblemaday.com/submission/mrf4dr)
still had no public verdict when checked. We consulted the
[problem statement](https://www.erdosproblems.com/1186),
[the 178 input](https://www.sciencedirect.com/science/article/pii/0012365X79900906),
[Dano's reviewed submission](https://erdosproblemaday.com/submission/mj72zs)
and the [pinned manuscript](https://github.com/DanoTom/erdosexploration1/blob/7ee074b92320ad7bb97305f1d03d0f17cf997d4e/DRAFT_PROOF.md).
The length-five comparison on that submission includes an upper bound
of $1/384$. Its general packing program motivates the step constraints.
We use weights depending on the interval size and retain the incomplete
last block on each chain. These searches do not establish priority.

### Intervals and the growing-length multiplier

For a fixed step we can maximize the total weight exactly. Group the
possible starting positions along each residue chain into blocks of
$m-k+1$. The last start in a block supplies a common test and selecting
only the first attains the upper bound. The incomplete block changes
the leading constant after summation over steps. The general formula
applied to the earlier [window weights](proofs/windows.md) gives a
factor tending to $\zeta(2)$, bringing the coefficient multiplying
$A(m;k)/(2(m-1)(m-k+1)\log J)$ to approximately 2.01303.

For $m=178$ we first tried fixed weights on smooth parts up to 5,000.
The numerical result was around $4.88\cdot10^{-6}$. For a rough
part $b$ the useful choices depend on $n/b$. We split its range into
75 bands, starting at 177 and successively rounding up a factor of
1.12. We optimized each band separately, retaining 44-smooth parts up
to 5,000. For the upper certificate we used 67 bands with finer control
of the smooth-part cutoff, combining the exact single-step bound with
the total test capacity at each step. The final unbounded band uses
the simpler $1/174$ bound. Rounding packing weights down and cover
prices up in units of $10^{-7}$ produced the supplied certificates.

The [optional refit](code/refit_hosts.py) ignores the stored weights
and uses the endpoints only. With Python 3.12, NumPy 2.5.5 and SciPy
1.18.1 it returned $6.5017683660\cdot10^{-6}$ for the packing and
$9.4581222897\cdot10^{-6}$ for the cover before the tail. These are
numerical experiments. The independent [exact checks](code/hosts.py)
give the following bounds, displayed rounded.

| Quantity | Value |
| --- | ---: |
| Packing lower certificate | $6.501767723846943\cdot10^{-6}$ |
| Upper certificate including all remaining smooth parts | $1.097163364405915\cdot10^{-5}$ |

### Three-chain search and failed candidates

We extended the periodic-word search from the [two-chain experiment](proofs/overlap.md)
to three levels. The pairwise intersections have sizes 11, 7 and 7.
The linear program maximizes a common lower bound on 60 pair correlations,
matching either all products up to degree four or the entire distribution
on each intersection. Reversal and global sign symmetry reduce the
number of constraints. The column search uses a longest-path recurrence
on the graph of avoiding words, adds cycles with excess score and
retains the active columns when the simplex iteration limit intervenes.
We solved the active primal and dual systems over the rationals using
fraction-free elimination. The verified certificates suffice to
reproduce the optima without retracing the numerical search.

An early endpoint prototype treated the constant term of an expanded
hit as having zero span. This charged hits before their five positions
were present. The correction assigns span $4j$ to every term of a
relative-step-$j$ test. Direct evaluation checks this convention.
An initial fourth-moment candidate gave $0.006040488747702722$ for
the magnitude of the optimum. The exact potential test failed even
with the penalty multiplied by ten. Tightening solver tolerances and
adding one omitted cycle changed the magnitude by about
$3.46\cdot10^{-11}$. The revised integer checks pass.

| Matching required on each overlap | Magnitude of optimum | Least forcing size under the local conditions | Combined maximum endpoint loss in units of $d$ |
| --- | ---: | ---: | ---: |
| Products through degree four | 0.00604048871309 | 167 | 17.36889614 |
| Full distribution | 0.00687556893335 | 147 | 16.07185389 |

These maxima sum the separate chain maxima, with multiplicities.
The witnesses certify sharpness for the pairwise conditions and parity
bounds only. They are not asserted to extend to a single coloring.

### Reproduction and adversarial review

Run these commands from the repository root. Only the optional last
command needs third-party packages.

```sh
python3 -B problems/1186/code/hosts.py
python3 -B problems/1186/code/triple.py
python3 -B problems/1186/code/test_endpoints.py
python3 -B problems/1186/code/refit_hosts.py
```

All four programs passed. The [finite tests](code/test_endpoints.py)
check 3,232 single-step counts and the combined test loads for six
intervals through length 9,999. They also compare 1,224 direct initial
and edge scores with the Walsh calculations.

Codex (GPT-6) developed and ran this work. One separate GPT-6 referee
checked every packing and cover row, independently integrated the
clipped functions, checked 52,382 single-step cases, and reviewed the
general packing lemma and its singleton improvement. A second GPT-6
referee reconstructed the witness laws, checked all six potential
maxima with a direct-product implementation, and tested the interval
transfer on 72 colorings including $n=60d$. We clarified the assumptions
on periodic weights and strengthened the printed lower bounds on the
endpoint losses to 12.83 and 11.28 so that the ceiling follows from
the displayed numbers. The verifier now checks these comparisons
explicitly. Neither referee reported an outstanding objection. This is
internal AI review. External assessment and priority remain open.

### Current obstructions and next step

The two fixed scores with separate endpoint estimates and the indicated
triangular averaging cannot give more than $1.57\cdot10^{-6}$, even
with arbitrary nonnegative penalties. The separate interval packing
does better. Counting one hit per 178-term host under unit test capacity
cannot give $1.10\cdot10^{-5}$, even with arbitrary weights on starts
and steps. Neither ceiling is an upper bound on $\delta_5$.

Next test which five-term progressions can be the unique hit in a
178-term host. For each orbit under reflection, force the proposed
hit and forbid the others, recording a witness or a checkable
unsatisfiability certificate. Such exclusions could replace the uniform
one-hit constraint by information about the coloring. For the three
chains a separate possibility is to couple the endpoint states before
maximizing their total contribution.

## 2026-12-22 · Endpoint and three-chain submission

All 13 changed files in [revision 5f3ae58](https://github.com/davidautentico/erdos_problems_from_jaen/tree/5f3ae58a48be751fad9ce24aaf968a70a0c77d2b/problems/1186)
and the two earlier dependencies matched the public GitHub copies
byte for byte. At 18:33 UTC Erdős Problem a Day returned HTTP 200
and confirmed that [2frqkk](https://erdosproblemaday.com/submission/2frqkk)
was queued for #1186 under David Rosa with AI assistance disclosed.
The submission is partial. External assessment and priority remain
open. The method limitations and next experiment above still apply.

## 2026-12-22 · The only hit in 178 terms

The [catalog](https://erdosproblemaday.com/problem/1186) still lists
the general question as open. The previous receipt 2frqkk had no
public verdict when checked. The relevant classical comparison is
[Some new Van der Waerden numbers](https://www.sciencedirect.com/science/article/pii/0012365X79900906)
on the threshold 178 and critical colorings. A search for the
single-progression classification did not locate an earlier proof.
This is no priority claim. See also [Dano's submission](https://erdosproblemaday.com/submission/mj72zs)
for the remaining gap at length five.

### What changed

The [new note](proofs/rare.md) gives all twelve possible unique
hits, in six reflection pairs. It establishes
$A(m;5)=m-177$ for $177\le m\le181$. Restricting the steps to at
most 44 leaves these values unchanged. With the old packing weights
and new host lengths the certified lower bounds on $\delta_5$ are

| Host length | Minimum hits | Lower bound in units of $10^{-6}$ |
| ---: | ---: | ---: |
| 178 | 1 | 6.50 |
| 179 | 2 | 12.85 |
| 180 | 3 | 19.05 |
| 181 | 4 | 25.10 |

Already length 179 exceeds the previous one-hit ceiling of 11 in
these units. At 181 the bound exceeds even the ceiling of 22.2 for
using every singleton exclusion as a separate local linear rule.
The exact value of $\delta_5$ and the growing-length order remain
unresolved.

### Search and failed approaches

* Solving a separate feasibility problem for each proposed hit would
  repeat the same exclusions. Instead split into parity classes.
  Only 66,554 first classes, modulo color exchange, are hit-free at
  length 89. Search their completions once to cover every proposed
  singleton. Reflection is needed for even steps. Applying it again
  to the odd-step counts would double them incorrectly.
* A prototype allowed bits outside the first sixteen distances in
  the lookup calculation. We discarded those results. The final
  implementation masks the low distances, checks every individual
  bit selection at startup, and uses explicit shifts above sixteen.
  A direct loop checks the hit count again at every leaf. This loop
  alone could not detect false pruning, so the search rules and
  independent checks matter.
* Positions alone leave a loophole. A single test $(2,44)$ in 179
  positions appears at allowed starts in both 178-term windows.
  The actual coloring of the window excludes every one-point
  extension with no new hit. Testing both ends avoids relying on
  a particular choice of representative.
* The same search at 180 needs up to one hit in the first class.
  First testing the budget two gave no completions. Taking budget
  three and checking all leaves for extensions settles both 180
  and 181. Step 45 would have added extra conflicts in the packing
  file. The extension calculation succeeds without it.

### A new obstruction and next experiment

The prices in the old cover also produce fractional assignments to
individual tests. Mark the last two or four ranks in every block of
174 ranks along a step chain. These assignments satisfy every separate
local linear inequality in the respective models of §4. In particular
the rules through 181, used in this way, cannot give
$4.54\cdot10^{-5}$. This ceiling allows signed coefficients in
each local inequality. It does not cover joint distributions on
intersecting blocks or more detailed restrictions on multiple hits.

Even without taking convex hulls, the four formal hits $(i,1)$ for
$6\le i\le9$ on 182 terms pass all those local rules. No coloring is
asserted. A fifth actual hit would require further information.
For a direct test, a hypothetical 182-term word with four hits of
steps at most 44 must have all four inside its middle 180 terms,
since both 181-term windows already need four. Each of the two
middle parity classes could have two internal hits. This case is
outside the search budget used here. Next enumerate middle classes
with budget two and track possible colors at both exterior positions
during completion. Reject any branch once both colors at one exterior
position would add hits. This tests the next minimum while exploiting
the overlap between the two 181-term windows.

### Reproduction

The commands in [§6](proofs/rare.md#6-reproduction) regenerate the
search logs and check the exact bounds. The explicit witness attains
all five finite upper bounds. The separate optional command
`python3 -B problems/1186/code/test_rare.py` now checks 270 marked-rank counts,
429 direct weighted host sums and formal patterns at 179, 182 and
185. These finite diagnostics give no extrapolation to other lengths.

### Internal adversarial review

Codex (GPT-6) developed and ran the search and proof. Two separate
GPT-6 referees reviewed the draft. The search referee recompiled and
reproduced the 178 log, checked the symmetry factors and extension
indexing, and tested the search against brute force for even lengths
14 through 20 with both budgets under an undefined-behavior sanitizer.
The referee also checked the explicit word and compared the full
180 log with the draft. We clarified that an extension adds **at least**
one hit. The example at $(1,7)$ can gain two.

The interval referee independently checked all 75 packing rows and
67 cover rows and integrated the clipped triangles by trapezoids
with outward rounding. This gave the same bounds, including the
lower estimate $2.51089698489685\cdot10^{-5}$. The referee checked
1,352 host sums per model and every host in the formal 182 example.
The 180 log was missing during the first review while the computation
was running. Both logs are now included and the referee checked them
against the outputs. The independent reviews are internal AI checks.

## 2026-12-22 · Four hits at 182 and five at 183 and 184

The [updated proof](proofs/rare.md) supersedes the stopping point
above. The 183-term host gives $\delta_5>3.065\cdot10^{-5}$. This
is more than 4.7 times the earlier $6.50\cdot10^{-6}$ guarantee.
The general problem and the exact fixed-length coefficient are open.

At 18:57 UTC the submission form returned its hourly limit for the
[version through 181](https://github.com/davidautentico/erdos_problems_from_jaen/tree/dbef5b396059ac63d881f30fdc96f35717f1f05b/problems/1186).
All eight changed files and four dependencies had matched the
public copies. We used the wait to test the next extension.

### A failed extrapolation and its replacement

The first search tried to disprove the existence of four hits at
182. A surviving word refuted the extrapolation $A(m;5)=m-177$.
It has precisely the hits $(6,9),(5,27),(2,44),(3,44)$.
[Single flips](code/plateau.py) preserving four hits of steps at
most 44 reached 969 distinct words, none with a free extension.
This experiment alone says nothing about other components.

For a proof we used both 181-term windows. Every hit of a putative
four-hit 182-term word must avoid both ends. Orient the word so
the first parity class has no more internal hits than the second.
If the first class has two, neither an odd-step hit nor an endpoint
hit is possible. The [full run](code/rare-182.txt) returned 301,
1,180 and zero completions from first classes with zero, one and
two hits. The counts need not be orbit counts. Every completion
forces a fifth hit at either end in either color, even excluding
step 45. The two shorter searches also reproduced the original logs
with the extended budget logic.

Allowing a fifth hit and testing further extensions from the
single-flip component gave a 184-term example with exactly five
hits. Prepending a one gives six at 185. The proof uses the printed
witnesses and direct scans through the maximum possible step.
The exact inequalities are now

$$
A(181;5)=A(182;5)=4,\qquad
A(183;5)=A(184;5)=5,\qquad 5\le A(185;5)\le6.
$$

### Further review

A separate scalar implementation by the search referee reproduced
all 178-term counts and the forbidden colors at each end. It visited
the first parity class in increasing order and used direct comparisons
in place of bit selection. That referee also checked the new pruning
rules against exhaustive small cases through length 22, independently
recovered the 969 words and checked the final C++ source and logs.
Neither reviewer independently reran the long 180 and 182 searches.

The interval referee integrated the longer host weights independently
and confirmed $3.06565469486527\cdot10^{-5}$ as a lower estimate.
For the fifth mark, the finite diagnostic originally stopped one
triangle too soon when the chain length just missed a multiple of
174. We added the potential final triangle and tests at length 173.
The proof and certificate sum over all ranks and were unaffected.
The referee verified the 184- and 185-term witnesses, all 35 hosts
in the Boolean obstruction at 185 and the stronger scope of the
ceiling. Both internal AI reviews ended without outstanding objections.
External assessment and priority remain open.

### Current obstruction and next experiment

Even all additional valid exclusions below five hits on individual
hosts of lengths 178 through 182, together with the minima through
184, cannot give $5.73\cdot10^{-5}$ by the linear method of §4 if
every pattern of at least five hits remains allowed. The formal five
step-one hits at starts 8 through 12 satisfy all those rules at 185,
yet the coloring would force an extra step-two hit. Thus a joint
constraint already matters for the next finite question.

For a new search at 185, all three 183-term windows of any five-hit
word must share all its hits. Only positions 3 through 183 can then
occur in hits. Enumerate the middle 181 positions while tracking
the sixteen color choices for the four exterior positions. Drop a
choice as soon as it would force an exterior hit. Unlike the previous
search the two parity classes differ in size and reflection preserves
each class, so both assignments of the smaller hit budget must be
considered. Two hits in that class now permit a mixed hit. The
previous zero allowance on mixed hits in this case cannot be reused.

## 2026-12-22 · Singleton and extension submission

All ten project files for this result and the four earlier dependencies
in [revision 4ef7e32](https://github.com/davidautentico/erdos_problems_from_jaen/tree/4ef7e327bb97d6c52800f33f3a680ee367844cfb/problems/1186)
matched their public GitHub copies byte for byte. At 19:33 UTC
Erdős Problem a Day returned HTTP 200 and confirmed that
[qfxk3c](https://erdosproblemaday.com/submission/qfxk3c) was queued
as a partial result on #1186 under David Rosa with AI assistance
disclosed. This submission contains the extended proof through 184.
External assessment is pending. The obstruction and next experiment
at 185 above remain current.

## 2026-12-22 · Joint coloring constraints and the minimum at 185

The [catalog](https://erdosproblemaday.com/problem/1186) still listed
the general question as open. The previous receipt qfxk3c had no
public verdict when checked. Searches for the 185-term minimum
and related lower bounds did not establish priority. The immediate
input is [the proof through 183](proofs/rare.md). The comparison
with [Dano's submission](https://erdosproblemaday.com/submission/mj72zs)
still leaves a gap.

The [new proof](proofs/joint.md) establishes $A(185;5)=6$ even
when counting only steps through 44. Combining several window
lengths along the same step gives $\delta_5>3.733\cdot10^{-5}$,
improving our previous $3.065\cdot10^{-5}$. The exact coefficient
and the order for growing progression lengths remain open.

### What the overlaps determine

All three 183-term windows must share every hit in any putative
five-hit coloring. Forbid hits at the four exterior positions.
In each parity class this rules out its first and last positions.
A first attempt to extend the earlier parity search directly had two
problems. Reversal preserves the two classes at this odd length,
and fixing a class with two hits can leave one mixed hit. We cover
both sizes, assign ties to the shorter class, and track separate
total and mixed budgets.

The [first search](code/seeds.cpp) generated 3,962,235 normalized
90-bit words. Its order varies with thread scheduling. The first
two subtotals reproduce the 180-term enumeration. Extending by a
digit at no cost reproduces all three 182-term seed subtotals.
The [completion search](code/joint.cpp) checks record size, sort
uniqueness, fixed bit, hit counts and both comparisons. It uses
colored edges for the mixed tests with two variables. If a future
position is already charged in both colors by different edges, it
must use at least one unit of the mixed budget. This lower estimate
prunes branches without advancing the actual charges. The [log](code/joint.txt)
contains all six combinations of parity class and first budget. No
completion survived. The upper witness is the earlier 184-term word
with a one prepended.

The 185-term example does not extend to 186 without additional hits.
A separate search initially excluded six-hit words having fewer
than three internal hits in some class. We then allowed seven hits
of steps through 44 and removed both endpoint restrictions. The
[stronger search](code/joint186.txt) kept 240 representatives. All
had exactly seven such hits plus a step-45 hit. This proves that
any unrestricted coloring with at most seven hits must have at least
three in each class. Prepending zero to the 185-term example gives
eight. The interval $6\le A(186;5)\le8$ remains open here.

### Separating numerical discovery from proof

A single length-185 window with the earlier step weights gave
$3.59129\cdot10^{-5}$. The [final packing](code/joint_packing.py)
chooses several lengths by a recurrence and checks every load from
the older 75-row table. Its rational lower estimate exceeds
$3.73360\cdot10^{-5}$.

To test the previous barrier we allow any exact coloring constraint
on up to eleven hit indicators together with the stated host rules.
Each small family can have any one specified test as its unique
hit. The proof uses positive correlation for monotone events and
a calculation with exact minimum $1/512$ in its numerical comparison.
The resulting local laws on hit indicators can agree with one
another on smaller families. The model requires agreement with
the large hosts only on single hit probabilities.

Simply modifying the old cover to impose the eleven-test cap gave
a ceiling of about $6.474\cdot10^{-5}$, too large to compare with
the previous $5.73\cdot10^{-5}$. The former smooth-part cutoff
alone cost about $9.25\cdot10^{-6}$. We extended the cutoff,
used 55 marks for chains too short for the 185-term window and
66 per complete period otherwise. Optimizing uniform prices jointly
with the residual mark prices brought the [certified ceiling](code/joint.py)
below $5.707\cdot10^{-5}$. The new ceiling applies to this precise
model. It does not bound the true coefficient from above.

The first 66 ranges in [the table](code/joint-cover.txt.gz) came
from numerical linear programs using the former band endpoints.
The 50 remaining ranges use a greedy choice of prices, raising each
one until its cap or the next covered constraint. These methods
produced candidate data only. The proof verifies the price cap,
reconstructs the residual prices and integrates with directed
rounding, regardless of how the candidates were found.

For optional reconstruction run the commands below from
`problems/1186/code` with NumPy and SciPy installed. Both parts
matched the supplied uncompressed data on the development machine.
Other solvers or systems may select different prices.

```sh
python3 -B joint_fit.py > /tmp/first185.txt
c++ -O3 -std=c++17 joint_tail.cpp -o /tmp/tail185
/tmp/tail185 > /tmp/last185.txt
cat /tmp/first185.txt /tmp/last185.txt > /tmp/fit185.txt
gzip -dc joint-cover.txt.gz | cmp - /tmp/fit185.txt
```

### Adversarial review and checks

Codex (GPT-6) developed and ran this work. Two separate GPT-6
referees reviewed the proof. The search referee found that an empty
or truncated intermediate file could pass an early verifier. We
added the record and enumeration checks above. The referee reran
both completion searches on the generated seed list, independently
rescanned all 240 longer completions and checked the witnesses.
The referee did not repeat the expensive generation of 90-bit words.
We clarified the choice of the smaller count at 186 and that an
interior binary edge incurs a hit when matched. With budget left
it need not be avoided.

The [small exhaustive checks](code/test_joint.py) compare the
represented set of words with direct enumeration for all 21- and
22-bit words in scaled versions of both searches. The admissible
counts are 915,686 and 3,859,340. These tests are separate from the
proof at full size.

The interval referee checked the singleton lemma, all 49,834 smooth
parts through the cutoff and the triangle integrals independently.
The price sum was below $5.706439\cdot10^{-5}$ including the
remaining tail. Both referees independently checked the new lower
bound, one using the minimum length needed for a prescribed reward.
We made the default zero prices and rounding directions explicit
and included exact threshold assertions. Both reviews concluded
without outstanding objections. External assessment is pending.

### Current obstruction and next experiment

The eleven-test result blocks the proposed linear route even with
the new minimum. Its small laws put zero probability on every pair
of simultaneous hits, while the large hosts need many simultaneous
hits. Require consistency on pair probabilities and sum the required
pairs in each large host. This invalidates the displayed fractional
assignment of local laws. Whether other laws survive is open.

For 186 terms the untested six-hit case requires three hits in each
class. Try rejecting partially assigned first classes whenever the
mixed constraints already force more than three hits in the other
one. The current 90-bit list stops at two hits and is incomplete for
that question.

## 2026-12-22 · Joint coloring submission

All 13 changed files and 11 supporting files in
[revision 842ca49](https://github.com/davidautentico/erdos_problems_from_jaen/tree/842ca49a83cf5b35b2ca2b1a6e404268a065127d/problems/1186)
matched their public GitHub copies byte for byte. At 20:33 UTC
Erdős Problem a Day returned HTTP 200 and confirmed that
[3qa62p](https://erdosproblemaday.com/submission/3qa62p) was queued
as a partial result on #1186 under David Rosa with AI assistance
disclosed. External assessment and priority remain open. The
obstruction and the two next experiments above remain current.

## 2026-12-22 · Simultaneous hits in overlapping windows

The [proof](proofs/pair.md) studies consistency of joint hit
probabilities. The [board](https://erdosproblemaday.com/problem/1186)
still listed the problem as open. We found no public verdict for
3qa62p at the time of this work. The previous [185-term result](proofs/joint.md)
and [its singleton lemma](proofs/joint.md#4-colorings-on-arbitrary-families-of-eleven-tests)
are the inputs here. The new proof does not depend on the numerical
optimization of the previous linear certificate. No priority claim
is intended.

### From pairs to triples

* The old small laws charge no pair, contradicting the fifteen
  simultaneous pairs required in each 185-term window. This rejects
  those laws alone. The old one-test vector might have other lifts.
* Grouping tests by their five projected residues modulo 11 gives
  a way to isolate two or three prescribed hits by genuine colorings
  in an eleven-test family. A direct product estimate has three
  exceptional cases. Choosing free points explicitly resolves them.
* Simply ignoring steps divisible by 11 fails because they reappear
  as ordinary steps in other windows. We use a second experiment
  for these tests and couple the eleven subchains by three-wise
  independent activation. Each experiment guarantees six hits.
  The large rules use Boolean patterns. They do not enforce that
  all the hits and misses come from a single coloring of the window.
* The first cost estimate was 3/14000. Deleting tests absent from
  all hosts, including the exact count on short residue chains,
  reduces the ceiling on degree-three certificates to
  36955462090627177/315850941391261276000. This leaves room to
  exceed the old linear ceiling 0.00005707. The proved lower
  bound on the actual coefficient remains 0.00003733, strictly.

### Reproduction and review

Run the [rational verifier](code/pair.py) and the separate
[finite diagnostics](code/test_pair.py) as in the
[overview](README.md#reproduction). The latter builds unions of all
allowed starts for ten interval lengths up to 22,265. It also checks
all 231 nonempty activation subsets of size at most three and
compares the two roles of each set of up to three tests in chains
of lengths 16 and 17. These examples supplement the general proof.

Codex (GPT-6) developed the proof and code. Two separate GPT-6
referees checked the proof and reran the verifier. Both reproduced
the subset laws and the exceptional coloring cases independently.
One checked 80,444 endpoint cases and recomputed the divisor weights
from prime-power residues. The other checked 17,799 cases and used
inclusion-exclusion over larger divisors. Both obtained the exact
same rational ceiling. Neither repeated the earlier exhaustive
search for the 185-term minimum.

We clarified the scope of the fictitious minima, the family-dependent
colorings and the label counts. The reviews supplied a fourth-moment
counterexample, the removal of unused steps and a sharper second
moment inequality. Both referees rechecked the revised proof,
including the endpoint refinement. No objections remain from these
internal reviews. External assessment is pending.

### Current obstruction and next experiment

The laws disagree on four specified tests in nested windows. Even
the pair table has a negative formal square on 68 tests. More
generally the two 185-term windows of steps 1 and 121 starting at
1 disprove every proposal that forbids simultaneous hits at
different exponents of 11. The product of their counts must be at
least 36. This is a joint constraint beyond matching the moments
on intersections. Section 5 also proves an average product bound
for nine or more separated scales with a positive semidefinite
moment matrix and the within-fiber label exclusions.

Next add the inequalities obtained by multiplying each 185-term
minimum by an external indicator and its complement. Start with
the two steps above and allow nonzero mixed moments. For each
test pair across the two windows, check whether they can be the
only hits in arbitrary families of eleven containing them. Use
any certified failures as constraints on the other hit moments,
then test whether the resulting system still admits the earlier
one-test prices. Finite feasibility alone would leave the
asymptotic problem open.

## 2026-12-22 · Simultaneous hit submission

The five changed files and the two supporting files `joint.md` and
`joint.py` at
[revision 5076bc6](https://github.com/davidautentico/erdos_problems_from_jaen/tree/5076bc631e7bf04021634ee82779a9aa1d68015b/problems/1186)
matched their public GitHub copies byte for byte. At 21:47 UTC
Erdős Problem a Day returned HTTP 200 and confirmed that the
partial result on #1186 was queued under
[p8gz2c](https://erdosproblemaday.com/submission/p8gz2c).
It was submitted under David Rosa with AI assistance disclosed.
External assessment and priority remain open.

## 2026-12-23 · Conditional minima and global positivity

The [board](https://erdosproblemaday.com/problem/1186) now links
the [review of the previous pair result](https://erdosproblemaday.com/submission/p8gz2c).
The site marked the method ceiling verified. It gave partial
verdicts on [3qa62p](https://erdosproblemaday.com/submission/3qa62p)
and [qfxk3c](https://erdosproblemaday.com/submission/qfxk3c).
It checked the packing arithmetic and reproduced the finite results
through 181. Its rerun did not reach the 182 and 185 lower bounds.
The new [proof](proofs/conditioned.md) uses the isolation lemmas
from those notes and the pair note. Its feasibility statements and
sharp Boolean thresholds do not depend on either expensive search.

### What changes when conditioning is imposed

The old table assigns zero mass to every simultaneous hit at
different exponents of 11. Multiplying the minimum for a window
by an external indicator invalidates that rule. Its negative
formal square also prevents a positive semidefinite extension.
The previous log proposed testing the compatibility of mixed pairs.

We proved that any such pair can be the only hits on eleven
arbitrary tests. First solve the tests inside one residue class
and orient its coloring. Fixing an arbitrary orientation could
produce unwanted forces. Prescribing one suitable color avoids
this issue. A biased product bound still leaves 61 cases. The
[exact check](code/conditioned.py) tries 35,263 abstract set
systems and checks that no opposing family can block all minimal
transversals. This lemma removes the need to forbid mixed pairs.

We then restricted the support to one projected label and retained
only tests appearing as primary in some window. The independent
second moments admit coloring laws on small families and full
Boolean laws with one enforced window. The construction satisfies
both external conditioning inequalities and all square inequalities
at once. It yields a method ceiling below 0.000112533.
This is a second-order model. We have not proved feasibility of
the earlier third-order model with the new global requirements.

### Failed couplings and sharp thresholds

1. At marginal 2/21 a six-hit block of 64 works by mixing a
   six-subset with the full block. Joining [1,185] and [12,196]
   fails even though the two conditioned minima and their product
   hold in expectation. The intersection inequality in §5 rules
   it out and the [six-row law](code/threshold.py) attains the
   sharp replacement marginal.
2. At 0.1 all 63 nontrivial overlap sizes gave feasible numerical
   fits. The 59-overlap inequality gives the sharp uniform root
   for arbitrary blocks. Both reviewers found that the actual
   arithmetic windows avoid 59 when one retains as many common
   primary tests as possible. We refitted the supports and proved
   two sharper statements using the geometry.
3. For six hits even on shorter windows the sharp pair threshold
   is the 60-overlap root. For six at 185 and five on shorter
   windows it is the 56-overlap root. The [support lists](code/couplings.txt)
   and [rational check](code/couplings.py) include asymmetric
   couplings for 57 and 60. The two method ceilings are below
   0.000116968 and 0.000115613 respectively.
4. Three actual windows break both sharp pair constructions.
   The 185-term example needs a marginal above 0.097879 and the
   stronger rule on 178 terms needs one above 0.099433. These
   necessary bounds assume the chosen support and pairwise
   independence. We have no proof of sharpness for triples.
   The four-test example of §7 separately excludes independence
   of a secondary hit and a joint primary pair in a lift to
   third moments. Other mixed triple couplings remain possible.

The lower bound for real colorings is unchanged. Neither of the
new ceilings decides whether a second-order proof can exceed the
earlier 0.00005707 linear ceiling. The growing-length problem remains
open. We make no priority claim.

### Reproduction and review

The [five verification commands](proofs/conditioned.md#8-reproduction)
passed. The linear programs were used only to discover supports.
For the 56-overlap search we minimized total mass on nonempty
miss patterns at a trial miss rate, then intersected the supporting
inequality with the required moments. For the general case run
the following optional numerical reconstruction with NumPy and
SciPy from the repository root.

```sh
python3 -B problems/1186/code/couplings.py --fit > /tmp/1186-couplings.txt
diff problems/1186/code/couplings.txt /tmp/1186-couplings.txt
```

The reconstruction matched here. Different solvers may find
different supports. The proof uses rational elimination on the
recorded supports and requires no optimizer.

Codex (GPT-6) developed and ran this work. Two separate GPT-6
referees checked the proof and then reviewed the extension in §6.
The isolation referee used integer geometry at scale 144 and
independently searched 6,699 systems by vertex incidences, testing
3,253,980 blocker combinations after pruning. The threshold referee
computed the cost by inclusion-exclusion and checked the two
windows at three scales. Both verified all 65 sets of coupling
weights by independent determinant calculations. They proposed
sharper actual-window obstructions and independently checked the
revised proof. In particular we corrected the sign convention
for the 56-overlap polynomial and a trimming error. When full
sets have sizes 68 and 64 and overlap 60, the smaller one has
only four private tests. After reserving 56 common tests it can
use four more that the larger set omits. In the 185-term triple
the central window has one test unique to it, giving 63 forced
hits on the full-intersection event. Both quantitative inequalities
are checked separately in the code. Neither referee repeated the
earlier long searches.

### Next experiment

Use the six regions in the 185-term triple starting at 1, 12 and
23. Symmetrize hit patterns within regions. Determine the sharp
pairwise independent threshold by optimizing over the region counts
subject to the first two factorial moments and cross moments.
Then relax independence between the private groups, imposing
positive semidefiniteness and conditioning across translations.
The exposed obstruction applies to the present support and fixed
pair probabilities. It leaves that broader question open.

## 2026-12-23 · Conditional minima submission

Both internal referees signed off on the final argument with no
open objections. An independent count checked 501,327 admissible
tuples for length 185 and 33,512 for length 178. The seven changed
files and six supporting files at
[revision 1a14ddd](https://github.com/davidautentico/erdos_problems_from_jaen/tree/1a14dddc68559f5c2327f2e79f3d49e8cda7ffbb/problems/1186)
matched their public GitHub copies byte for byte. At 15:14 UTC
Erdős Problem a Day returned HTTP 200 and confirmed that the
partial result on #1186 was queued as
[hpcc5b](https://erdosproblemaday.com/submission/hpcc5b) under
David Rosa. The form included a summary, pinned links to the full
proof and code, and disclosure of AI assistance. External review
and priority remain open.

## 2026-12-23 · Responding to the eight site reviews

The [scope table](README.md#submissions-and-review) links to the eight
public reviews. Six carry VERIFIED. The [featured article](https://erdosproblemaday.com/day/1186-superexponentially-few-monochromatic-progressions-checked)
covers [yjakrp](https://erdosproblemaday.com/submission/yjakrp) and
mentions [pna9ce](https://erdosproblemaday.com/submission/pna9ce).
The two PARTIAL readings have a common computational dependency.
The site's runs for [qfxk3c](https://erdosproblemaday.com/submission/qfxk3c)
establish the finite inputs through 181, giving the lower bound
$2.51\cdot10^{-5}$ on its side. It did not finish 182. For
[3qa62p](https://erdosproblemaday.com/submission/3qa62p) the site
recovered the packing and ceiling, leaving the two large finite
inputs unconfirmed. This also affects the illustrative $UV\ge36$
consequence in [p8gz2c](https://erdosproblemaday.com/submission/p8gz2c).
The new triple and residue results below use neither expensive input.

### Points for a human reader

[Section 5](proofs/bound.md#5-flipping-and-counting-survivors)
now quantifies the effective range requested in yjakrp.
For a human review of the proposed $1/8$ exponent for the two-color
van der Waerden number, compare with §§2–6 of the
[September preprint](https://github.com/openai/math/blob/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf).
In particular, check the following transitions.

1. Does anchoring at a repeated label in §2 cover every exceptional
   word meeting a fixed key, including every possible return order?
2. Do the shell widths suffice near every cut, and does randomizing
   the center separately in each box leave enough distinct flip
   variables on every ordinary progression in §4?
3. Is the dependency sum in §5 small uniformly in the chosen key?
   Check the two target colors separately and the effect of conditioning
   on a survivor before summing over the shorter interval.

The site reports an AI reading. Formalization and human confirmation
remain open. The toy geometry checks in `check.py` cannot establish
the asymptotic statements.

### Replaying both long computations

[Timed log](code/runs/2026-12-23.txt) · [Shared replay](code/replay.py) · [182 adapter](code/replay182.cpp)

The searches for 182 and 185 start from exactly the same set of
90-bit words with first color zero and at most two internal hits.
The 182 run in [the original proof](proofs/rare.md) needs the
length-181 bound. At depth 90 it appends the last bit only if
the bit creates no hit. The adapter checks this directly for
each spacing 1 through 22 and passes the result and old hit count
to the original `Search.fill`. The rest of the 182 computation is
unchanged. For 185 the original `joint.cpp` checks the word data
and recomputes their hit counts. The 185 conclusion uses the
183 bound from the 182 extension argument.

We ran the completion programs on a saved file while regenerating
all seeds separately. The [comparison](code/compare_seeds.py) sorted
both lists numerically and checked exact equality and distinctness
of all 3,962,235 records. This removes worker scheduling from the
comparison. SHA-256 values in the log identify the files. A digest
alone would not prove completeness. Timings for the three stages
exclude compilation and hashing, and jobs overlapped on the same
machine. The [README](README.md#reproduction) gives the single-command
replay after checking the earlier inputs. To compare two separate
native generator outputs on one machine run

```sh
python3 -B problems/1186/code/compare_seeds.py /tmp/old.bin /tmp/new.bin
```

These are local reruns with shared code. The site's verdicts remain
unchanged. There is no externally checked SAT certificate here.

## 2026-12-23 · Three windows and correlated hits

[Threshold proof](proofs/three_windows.md) · [Coloring obstruction](proofs/off_label.md)

The sharp common hit probability under pairwise independence is
$0.098452215617\ldots$ on the length-185 triple at starts 1, 12
and 23. For the length-178 triple of step two at starts 2, 12 and
24 it is $0.100218880799\ldots$ under a hypothetical six-hit rule.
These are thresholds for the stated geometries. In $[207]$ one
law for the first triple covers all 212 hosts of lengths 178
through 185. Neither result asserts a universal threshold under
pairwise independence for all triples of arithmetic windows.

### Attempts and experiments

* The old two-window inequalities miss the forced interactions
  among the private parts. We divided the union into regions of
  constant membership. Replacing the quadratic target by successive
  tangent lines gave numerical supports. Solving for the integer
  normals and checking every tuple removed the numerical assumptions.
  The two certificates attain the roots using only 16 and 12 count
  vectors before reflection.
* Removing independence allows $p=3/32$ in both examples. At equality
  the two private counts of adjacent windows must match. This forces
  a conditional probability at least $1/8$ or $1/4$. Small explicit
  distributions attain both values. Matching the resulting pairs
  by mixtures of just empty, singleton and pair patterns fails in
  728 profiles. Adding triples and solving for rational masses works.
  The small laws agree up to order two. Arbitrary triples of 64-sets
  admit the same marginal in the Boolean model by grouping into
  two-fold covers. Four abstract sets can already require $8/85$.
* For five consecutive shifts by eleven the middle triple cannot
  freely use its extremal distribution. Its 49-fold intersection,
  if full, forces at least 42 hits in either neighboring intersection.
  Combining the three integer slacks gives $p>0.098454622947$.
  With correlations, rounding an interval circulation works at
  $3/32$ for arbitrarily many windows at one fixed step. Contiguity
  of occurrences is essential in this proof.
* Could arbitrary correlations realize actual colorings on this
  support? A first search skipped exactly the tests tracing
  $C=\{0,2,5,8,10\}$ before division. We discarded an early scalar
  prefix filter after optimized and unoptimized builds disagreed
  on the number of admissible prefixes. Shift intersections, count
  checks and a separately written verifier resolved the issue. Both
  implementations gave 364,729,836 completion visits and no survivors.
  Omitting **all** step-33 tests as well still gave no survivor,
  with 365,810,954 visits. This extra omission lets us lift the
  obstruction through division by 11 and arbitrary affine relabeling.
  Using both orientations and recursing on multiples of 11 yields
  at least $(2/2696595)n^2-O(n)$ hits outside any one chosen label.

### Verification and numerical discovery

The exact checks in [§7](proofs/three_windows.md#7-reproduction)
use integer and rational arithmetic. The two C++ programs in
[§1](proofs/off_label.md#1-the-finite-input) search the full tree
after color normalization and pruning. The following optional
reconstruction uses NumPy and SciPy from `problems/1186/code`.

```sh
OPENBLAS_NUM_THREADS=1 python3 -B fit_three.py > /tmp/three-windows.txt
diff three-windows.txt /tmp/three-windows.txt
python3 -B correlated.py --fit > /tmp/local-triples.txt
diff local-triples.txt /tmp/local-triples.txt
```

Both fits reproduced the saved data here. Other solvers may return
different supports. The proofs use only the exact checks on the
recorded files.

### Adversarial review and next step

Codex (GPT-6) developed the proof and ran the experiments. Three
separate GPT-6 subagents reviewed the work adversarially.

* One checked both independent thresholds using the unsymmetrized
  equations, recomputed all region counts, and verified the inclusion
  for the 212 hosts. It supplied a direct check of the short dual
  and suggested averaging the two orientations in the residue proof.
* Another reconstructed individual patterns for all 2,781 small
  profiles including reflections and checked the isolation inputs.
  It reviewed the shared replay adapter, independently enumerated
  the five-window slack bounds, checked the circulation argument
  and recomputed the effective range in the older proof.
* The third wrote the independent C++ verifier. A truncation error
  in an early scratch version was corrected by separating near and
  distant masks. It matched both sets of counts, suggested the
  recursion, and checked the final orientation averages and induction.

The final readings reported no open objection. These are internal
AI reviews. External assessment and priority remain open.

The obstruction is now a theorem about colorings. A single label
cannot carry all hits, no matter how their probabilities are
correlated. Our restricted lower bound does not add to the existing
total lower bound because the same hits may already have been counted.
The value of $\delta_5$ and the growing-length order in #1186 remain
unknown. Next, fix $C$ and a second label $B$. For each of the 54
choices, allow all hits with either normalized label and repeat the
178-term search, retaining explicit witnesses when it fails. For
surviving pairs test whether their mixed hit probabilities can be
realized on every eleven-test family and across steps simultaneously.

## 2026-12-23 · Completed reruns

The [timed log](code/runs/2026-12-23.txt) now contains all outputs.
The four comparisons with `rare-178.txt`, `rare-180.txt`,
`rare-182.txt` and `joint.txt` were byte-identical. The first
two runs took 33.84 and 597.48 seconds. The common seed generator
took 1169.21 seconds. The completion runs for 182 and 185 took
1159.567 and 42.552 seconds respectively. The 182 run found 301,
1180 and zero leaves after fixing zero, one and two internal hits.
The 185 run found no surviving completion. The explicit witness
and packing checks in `plateau.py` and `joint_packing.py` also
passed. The two independent searches for the new restricted
178-term result finished in 44.22 and 57.85 seconds. These
timings describe the local machine and concurrent workload.

## 2026-12-23 · Publication and submission status

All 16 files for the proofs, code, documentation and completed
timings at [revision 4dc6b3d](https://github.com/davidautentico/erdos_problems_from_jaen/tree/4dc6b3dec0e142cf759e15866cbf664acabdaa5d/problems/1186)
matched the public GitHub copies byte for byte. At 16:00 UTC
the [submission form](https://erdosproblemaday.com/submit)
returned HTTP 400 because the site had reached its daily intake
cap. The request identified David Rosa, marked the result partial,
disclosed AI involvement and linked both proofs, the timed log and
the project. No receipt was issued. A local email draft was prepared
and left unsent. Check intake before resubmitting to avoid duplicates.

## 2026-12-23 · Several residue labels

There are three distinct questions. A coloring may be allowed to
hit only within a set of labels, it may have to hit **every** test
of those labels, or each small family may get its own coloring law
with positive hit probabilities on the designated tests. Confusing
the latter two with the first would give false exclusions.

* [Residue classification](proofs/labels.md). One monochromatic
  31-term progression contains all 55 labels. Counting relative
  steps alone in the reverse incidence would miss the eleven
  possible starts for each step. The resulting lower bound for
  each label is $\delta_{31}/55$. It rules out every fixed proper
  support asymptotically but is very small. For the deterministic
  rule the 618 periodic patterns become exhaustive at 45 primary
  positions, and all steps allow only all or no hits from 110.
  For positive uniform marginals with pairwise independence on
  triples there are exactly 2,103 sets, including 275 pairs.
* [Two-label law](proofs/mixed.md). For 110 pairs one can isolate
  two kept tests even at the same exponent in one fiber. This gives
  a ceiling below $0.000108238$ for the stated conditioned method.
  The new rational incidence check controls the cases where the
  elementary probability and transversal arguments fail. The proof
  does not extend unchanged to all 275 pairs. For example, two
  adjacent disjoint runs of five positions have type $(1,5)$.
  Coloring both runs red would also color intervening tests red.
  This invalidates that construction, without excluding a law.
* [Actual colorings](proofs/label_pairs.md). Instead of a separate
  run for each possible partner of label 28, share each partial
  word until a third label appears. Retain both the exact support
  and which pairs contain it. A singleton can make many different
  allowed pairs feasible.

We next compared each surviving support with the probability
restrictions on overlapping windows.

## 2026-12-23 · Whole intervals and incompatible pairs

The [complete two-label classification](proofs/label_pairs.md)
gives 176 exact and 275 allowed pairs at length 178. The older
label 28 can occur with 42 or 44. Only 42 lasts with 28 beyond
178, up to 187. Checking both notions matters. For instance
$(32,47)$ first appears as an exact pair at 179 in this range.
Shifting suffixes as if every test were primary would give a
false 180 cutoff. It is valid when no secondary hit occurs.
With secondary hits included, the last surviving pair is
$(42,43)$ and the sharp threshold is 200.

The 275 allowed pairs at 178 and the 275 closed pairs for
three-test laws coincide only in cardinality. The intersection
has 49 elements. In fact there are [two incompatible primary
targets](proofs/label_conflicts.md) for every pair on 91
positions if no third label may hit. One either uses an
intersecting pair whose union contains a third test, or fixes
both target colors and propagates the other tests that must miss.
This rules out a single law with all cross-label pairs independent
and positive primary marginals. It permits individual colorings
using both labels. A scratch attempt to build arbitrary correlated
laws from exact singletons did not suffice. Feasibility of a target
pair by itself does not give a common distribution.

For the interval bound we first considered preserving both digits
by the identity modulo 121 on 200 positions. A shorter construction
uses 178 positions with specially chosen residues, so the possible
secondary steps avoid the prescribed labels. The initial estimate
charged two hosts per hit. Their starts are exactly 121 step sizes
apart, allowing a higher total by alternating strips of full and
zero weight followed by half weight. Taking disjoint pairs of
11-adic valuations gives the final coefficient. This off-pair
bound and the total bound cannot be added.

### Internal review and checks

* One independent reader rederived the three-test rules by
  enumerating integer progressions directly on 91 positions. It
  checked all 28,119 deterministic-pattern witnesses by residue
  sets and used a separate class-merging and clause search for
  rejected patterns. It reran the 275 conflict certificates and
  checked the two sharp deterministic thresholds.
* A second reader reviewed the mixed isolation proof, checked
  the exceptional configurations and the cost calculation and
  ran the supporting scripts. We made the finite cases and the
  scope of the moment assumptions explicit.
* A third reader checked the odd and even search stages, including
  the 8,192 jobs, the masks on random inputs and an independently
  enumerated small instance. It noticed a possible uninitialized
  read on moving worker records during vector reallocation.
  The published program initializes the word and reserves the
  vector before adding workers. We restarted the full run from
  scratch. The reader also rechecked the 687 example words, every
  field of the pair table, the 1,760 residue tuples and the strip
  calculation. The order of the two target labels in the lifting
  proof was clarified.

## 2026-12-23 · A larger lower bound for the total

The [new packing](proofs/residue_packing.md) proves
$\delta_5>4.57145\cdot10^{-5}$. This is a separate argument
from the two-label obstruction. It uses parity and the position
of each hit within its possible containing windows.

The first idea was to overlap two 185-term windows by more than
four positions, and to charge a new hit if their common test had
step one. That does not automatically control double charges
across a whole chain. The useful fact was the old enumeration
at length 186. When there are just six short hits, none can
cross parity classes. This gives weight $6/7$ to odd steps
through 44. Using the extra step-45 hit in every seven-hit
exception improves this to $3/4$ through 45. A proposed $6/7$
certificate from the first numerical fit included a negative
unit after rounding a near-zero solver variable. The checker
rejected it. The generator now removes negative noise before
normalizing, and the proof accepts only positive integer entries.

The larger gain came from varying how many adjacent starts in
each period are used, so a large relative step consumes less
capacity. A preliminary fit keeping the old weights for the
far tail gave about $4.13\cdot10^{-5}$. The first exact table
with the $6/7$ rule gave $4.46517\cdot10^{-5}$. The final
certificate uses 214 bands, including the unbounded one, and
26,217 integer entries. These are lower certificates, with no
optimality claim. The optional generator used NumPy 2.5.5 and
SciPy 1.18.1. The proof checks require neither package.

The [timed log](code/runs/2026-12-23-labels.txt) adds the
186-term search using the regenerated seeds. The output matches
`joint186.txt`. A separate [independent verifier](code/residue_independent.py)
recomputes the charge of every relative step by circular shifts
and integrates by interpolating between chain lengths. Its largest
charge is $909999997/910000000$. A further check by a second
reader integrated differences of positive parts and used a third
rounding convention. Both obtained $4.571450591621892\cdot10^{-5}$
to the displayed precision. Both reviewers caught a misstatement
that step 46 cannot fit. It can. The 186 search uses even steps
through 44 and the extra odd step 45. The corrected statement
matches the implementation. These were internal AI reviews.
The larger finite computations were run locally, without a new
independent exhaustive replication by either of these reviewers.

### What remains blocked

No pair can support the hits of an actual 200-term coloring,
even with arbitrary correlations. On the other hand, adjusting
just the placements and weights of the new windows, even with
all linear constraints valid on eleven tests, cannot certify
$7.61\cdot10^{-5}$ by §5 of the new proof. A preliminary attempt
to enlarge the old set of 66 marked starts to 88 while retaining
the old prices gave a weaker numerical ceiling near
$7.86\cdot10^{-5}$ and was discarded. These are obstacles to
specific methods. Neither gives the true value of $\delta_5$
or the order for growing $k$ in [Erdős #1186](https://www.erdosproblems.com/1186).

Next, in the untested six-hit case at 186, both classes must
have three short internal hits. For each partial class build
the two-variable prohibitions imposed on the other class by
its monochromatic triples. Check for an implication cycle forcing
both colors of one position before enumerating the remaining
three-hit prefixes. For a third label the remaining task is to
control prefixes which already use three labels by 199.

### Third labels and final review

The [extension check](proofs/label_pairs.md#5-when-the-third-label-first-appears-at-200)
starts with all 15,416 two-label extremizers of length 199.
Of their 30,832 extensions, 645 add only 30, 15,416 add only
44, and the rest add at least two labels. Only the branch adding
44 reaches 201. Exactly 1,042 words reach 207, none 208.
An independent reader checked the first 199 points by explicit
five-point masks and repeated each extension by scalar comparisons.

A reviewer also strengthened the method ceiling. After scaling
the old vector by $4/3$, every entry is below $1/8$. The new
marginal lemma in §5 of the [packing note](proofs/residue_packing.md)
retains eleven local tests by realizing all corners of that cube.
A second reader checked the argument, including the case of nine
positive and two zero coordinates. In negative controls the
independent verifier rejected an overloaded test, and the conflict
checker rejected an altered target label. All mathematical
objections raised in internal review have been addressed. External
review of these new results remains pending.

The corrected two-label search took 2,368.52 seconds with eight
workers. All 687 positive cells and the counters matched the
exploratory output byte for byte. Rebuilding the table from the
corrected transcript gave the same CSV. The two full runs share
one algorithm. The independent small searches and witness checks
do not by themselves prove completeness at 178.

## 2026-12-23 · Public verification and form drafts

All 24 changed files at [revision 307bc1d](https://github.com/davidautentico/erdos_problems_from_jaen/tree/307bc1dc53022034eecd593eb10d824ba3b844e1/problems/1186)
matched the public GitHub downloads byte for byte. Two private
form drafts separate the improved lower bound from the label
classifications. They include pinned links, run logs, partial
status and AI disclosures. The earlier request declined at the
daily cap is preserved. The three drafts are ready for
24 December 2026. No new request has been sent by form or email.

## 2026-12-23 · Nearly monochromatic progressions and the second term

The [new note](proofs/robust.md) gives a sufficient cutoff of
$L=\log k\ge48$. With $p=96L^{7/2}/\sqrt k$, the periodic
construction makes the limiting fraction of progressions with
at most $pk/4$ exceptions to one color at most $5e^{-bk}$, where

$$
b=L/4-(7/4)\log L-1-(\log96)/2+o(1).
$$

A separate cyclic coloring avoids every such nonzero-step progression
at a period of size $\exp(bk/2-o(k))$. This improves the error terms
in our earlier bounds and gives a stronger avoidance property.
The leading coefficients $1/4$ and $1/8$ are unchanged. The sufficient
cutoff still corresponds to about $7.02\cdot10^{20}$ terms.

### Background and attempts

The [OpenAI preprint](https://github.com/openai/math/tree/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026)
supplied the underlying geometric construction. The
[public reading](https://erdosproblemaday.com/submission/yjakrp) and
[follow-up article](https://erdosproblemaday.com/day/1186-superexponentially-few-monochromatic-progressions-checked)
concern the [earlier result](proofs/bound.md). That reading pointed
out that $L>256$ was needed even to get a positive flip count
with the old parameters. The new proof changes those parameters.
A fresh search for quantitative van der Waerden bounds and interval
multiplicity did not establish the order for growing $k$ or priority
for these refinements.

A repeated label need not give a periodic word. A slowly drifting
coordinate can cross a fine cut after the repeat. Requiring a
periodic flip pattern would then discard possibilities. Counting
only exactly periodic returns also misses the ordinary words with
all labels different. Instead we used a tolerance of $2/L$ for
outer balance, a separate $1/L^2$ for collisions, and estimated two
lower tails for the number of disagreements after flipping.

The first optimization in §6 only showed a limit of four numerical
inequalities. We then tried replacing the word counts by exact
probabilities and merging identical events. Section 7 proves that
this still cannot improve the second term. There are many events
using a common essential bit with otherwise disjoint supports.
For the rotating words, one vector from each line over a prime
field suffices. For confined words, move only the final coordinate
and discard overlaps by comparing bands along that line. The proof
also covers unions when every group is charged at every variable
needed by a member and the budget has a fixed margin below one.

### Tests and review

Run the [new diagnostics](code/robust.py) and [original geometry
checks](code/check.py) as in the [reproduction instructions](README.md#reproduction).
The new code checked 33,792 exceptional and 72 ordinary tail cases,
5,724 digit paths, 32 rotating words and 101 confined steps, including
three choices of center. Negative controls lose the tail estimates
when independence or the multiplicity constraint is removed. These
are finite diagnostics. The proof uses no numerical inference.

Three AI reviewers examined the work in stages. Two read the main
proof independently. Revisions specify the lifted segment, the order
of nonzero steps, and the range of $p=k^{-a}$. The reviewers also
identified the need to distinguish the small-$H$ branch from the
four numerical costs, and suggested ways to test deduplication
and grouping. Two readers checked the final strengthened §7, including
the greedy selection before the fine digit bound is available.
No internal objection remains. The new result has no external review
yet. A separate public form draft is intended for 24 December.
No submission or email was sent for this result.

### What remains blocked

The theorem limits one class of proofs. It gives no matching lower
bound on $\delta_k$. Even a lower bound of order $k^{-Ck}$ would
require excluding sufficiently large cyclic examples as explained
in [§6 of the earlier note](proofs/bound.md#6-the-gap-on-the-lower-side).

The next test is to change the random variables. On a prime
return orbit the ordinary failures through the common label are
independent despite sharing a bit. For a finite union of these
orbits, quotient by global color reversal and record which cycles
of intersections make the remaining relative colors dependent.
Test the resulting dependency criterion first on two intersecting
pencils of lines over a small prime field. A smaller graph must
justify independence from a whole family of nonneighbors.
Pairwise independence alone would leave this step unproved.

## 2026-12-23 · Relative colors and intersecting progressions

The [new proof](proofs/intersections.md) tests the dependency
criterion suggested above. We used the negative dependency
formulation of [Lu and Székely](https://people.math.sc.edu/lu/papers/randinj.pdf).
The starting point is still the [cyclic construction](proofs/bound.md)
and the [effective estimates](proofs/robust.md). No priority claim
is made for the general probability observations.

### What the change of variables buys

A root color and signs along a tree give independent coordinates.
A pencil of lines through one point can be handled without any
dependencies. For ordinary dependency on a linear hypergraph the
component condition is exact for nonconstant equal-weight two-sided
tests. The proof uses the shortest chain between two points of a test.
For the lopsided condition an odd cycle is enough to force a neighbor.

In the affine space of dimension $D$ over a field of order $h$,
the minimum directed neighborhood size for lines is $h^D-h$, a
saving of precisely $1/h$ of the former count. Symmetric ordinary
neighborhoods require a strictly larger maximum. On the cyclic
group we can still force enough triangles to retain the
$L/4-(7/4)\log L+O(1)$ parameter ceiling, even for word-by-word
choices between splitting tails and keeping them together.
The theorem permits correlated inputs within the limits of §3.
It does not bound the true optimum over colorings.

### Failed approaches and repairs

1. Deleting all single intersections fails on three lines. The
   conditional shift is $1/36$ in the three-point example. For a
   four-cycle it is negative. Pairwise independence misses both.
2. Simply counting constant outer words through one key fails for
   lopsided dependency because the correlations have the wrong
   sign. A mixed word crossing a color boundary reverses the sign.
3. An adversarial input graph can spoil every step through a chosen
   point by relating the bands of $i$ and $2i$. Count bad anchors
   before choosing the mixed progression. This leaves every one
   of its positions usable, including whichever one is more likely
   to flip conditional on failure.

### Reproduction and internal review

Run [intersections.py](code/intersections.py) with Python 3.10+.
All 24,768 candidate neighborhoods in the two small planes matched
the ordinary component criterion. Both directed minima, five cycle
shifts, 12 choices of triangle targets and splitting, 200 weighted
tests and 156 mixed and constant event comparisons passed. A finite
model of the bad-anchor issue retained at least 74 constant words
per selected anchor. These checks are independent of the proof.

Two AI reviewers read the argument independently. Both identified
the need to trim the two runs explicitly to exactly $R$ sites in
the count of bad anchors. Both checked the correction, the longer
cycles and the extension to splitting events separately by word.
One also tested the program and enumerated 48 triangle cases
independently. No internal mathematical objection remains.

### Allowing increases in conditional probabilities

For three-point lines the relative shift is $1/9$ on a triangle.
The mere strictness of the lopsided condition looked like a
possible weakness. Conditioning on many triangles attached at one
pair of sites only biases their relative color. It need not make
the whole base word fail. Attaching them along a spanning tree
makes the edge odds multiply. The obstruction in §7 survives
conditional budgets with a fixed margin below one for the combined
outer test, and even an $e^{Ck}$ factor on exceptional probabilities.
Here the input independence assumption applies to all independent
sets of the input graph. The bounds on the degree of that graph
are unchanged. Exact enumeration with three-point lines gives
conditional failure $25/81$ for one triangle per tree edge and
$625/1681$ for two, against an unconditional $1/4$.

### Uniform totals and current limit

Choosing exactly half the labels and a fixed number of keys
without replacement invalidates the sparse input graph assumptions.
A first attempt to compare probabilities in total variation
would not control conditioning on very rare events. Instead §8
uses a uniform multiplicative likelihood comparison on a smaller
family of triangles. There are enough keys of each type because
any successful second stage must hit many consecutive constant
progressions. The same parameter ceiling survives. A direct count
of 7,274 fixed-total patterns agreed with the falling factorial
formula. Two readers checked the two conditional arguments.

The obstruction is specific to the stated proofs and laws. The
growing-length problem remains open. The next concrete test is
to change the **events** themselves. For a fixed prime return
line, replace every parametrized imbalance test by one event on
its orbit under affine reparametrization. Compute the second-order
coefficient of this union under fair signs and test whether a
triangle of such orbit events still forces a neighbor. If that
coefficient vanishes, test the first nonzero higher-order term.
For a general grouping, the present per-word budgets need not
apply to the union.

### Submission of the previous result

The form initially rejected the [effective upper bound](proofs/robust.md)
at the hourly limit. On 23 December at 18:06:27 UTC the retry
returned receipt `xjqjyc` for [revision fbbbbd8](https://github.com/davidautentico/erdos_problems_from_jaen/tree/fbbbbd8a8b630f8cc82e6c5f8e9a89403ca0484b/problems/1186).
This is a queue acknowledgment. Review is pending.

### Submission of the dependency result

Both internal reviewers checked §§7–8. The revisions specify the
fixed margin, the order of the selections and the two-sided
likelihood comparison, including events of probability zero.
All six public files checked at [revision 34ebb45](https://github.com/davidautentico/erdos_problems_from_jaen/tree/34ebb45ca9570fb1001c5fb0c0cb7df7d0f5c60d/problems/1186)
matched local copies byte for byte. After an hourly limit rejection,
the form accepted the dependency note as a partial result at
20:39:00 UTC on 23 December 2026 with receipt `jjchwa`.
Both this note and `xjqjyc` are awaiting external review.

## 2026-12-24 · Entire affine orbits and joint line tests

The [new note](proofs/orbits.md) treats the question left open
by [the dependency analysis](proofs/intersections.md). Combining
all affine orderings on a prime return cycle can change which
positions matter. We first tried to transfer the pair coefficient
from a single ordering. That step is unjustified because taking
a union changes the indicator. Instead double transitivity gives
the coefficient exactly from the total sign sum $S$ on a line,
as $\mathbb E[1_A(S^2-h)]/(h(h-1))$ for the union $A$.

The [previous public reading](https://erdosproblemaday.com/day/1186-superexponentially-few-monochromatic-progressions-checked)
covers the earlier upper bound. The public URLs for the two more
recent receipts returned 404 when checked, so we have no new
external verdict on those notes. The original framework remains
[OpenAI's September preprint](https://github.com/openai/math/tree/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026).
For the conditional probability criterion see
[Lu and Székely, §1](https://people.math.sc.edu/lu/papers/randinj.pdf).
The literature check did not establish priority for the new results.

### A genuine gain on a finite subsystem

On seven lines in the affine plane of order three, the separate
events cannot pass even the directed lopsided product criterion.
Two groups of three and four lines pass with no neighbors. The
mixed difference is $-3/8192$. A claim that every mixed triangle
forces a neighbor between arbitrary groups would therefore be false.
The [Python enumeration](code/orbits.py) checks all 261,625
unordered pairs of disjoint nonempty line lists. The first
negative difference requires seven lines.

### Why the gain does not scale in the cases studied

Choosing a prime just above the return cutoff can give too much
weight to failures. We instead choose the prime according to
the balance tolerance and the dimension.
At this scale the orbit failure is rare and its pair coefficient
is at least half the failure probability times $\eta^2$. The
control of the extra visits in the last incomplete cycle is
essential. For partitions of lines we use inclusion–exclusion
through order three. One mixed triangle dominates the entire
fourth-order error in the stated range of group sizes. For
overlapping affine subspaces we instead select triangles of
subspaces attached to a spanning tree and condition on their
avoidance.

The same $L/4-(7/4)\log L+O(1)$ parameter ceiling holds for the
joint tests in §1. The hypotheses keep the distinct-label tests
and second stage from the earlier work, and vary the treatment
of the return lines. The arbitrary partition theorem uses exact
lopsided conditioning. The subspace theorem also covers the
specified conditional budgets. This leaves the actual optimum
over colorings open.

### Reproducible checks and open range

The [C++ enumeration](code/orbit_sweep.cpp) and [output](code/orbit_sweep.txt)
cover every odd prime $h\le29$. For $m=\lfloor k/h\rfloor\ge h$
the ordering of the maximum imbalance over sign assignments is
stable, so one sweep up to $m=h$ handles all $k>h$. Every
nonconstant orbit threshold in this finite reduction has positive
pair coefficient. The exact minimum of $c/a$ at 29 is
$1/134217699$. [Section 8](proofs/orbits.md#8-when-is-a-single-orbits-coefficient-positive)
also proves positivity for several ranges of unrestricted primes.
The asymptotic obstruction does not rely on the enumeration.

The next test is to address larger groups where the raw
fourth-order error in §4 can exceed the contribution of a single
mixed triangle. Subtract the independent-copy expansion term
by term. Terms that factor across the two groups cancel. Count
the remaining configurations by their shortest mixed cycle and
test whether a packing of four-cycles can reverse the triangle
contribution at the prime scale of §2. The seven-line example
is a necessary negative control.

### Review

Two independent AI readers examined the mathematical argument.
Both asked for explicit distinctions between ideal cycles and
drifting returns, and between distinct keys in the probability
comparisons and potentially repeated keys in the preliminary
flip count. The current §1 incorporates both corrections.
Both verified the seven-line result, one by direct enumeration
and one by inclusion–exclusion with connected components.
The full C++ sweep was reproduced byte for byte. An independent
check of the $h=29$, $k=36$ witness found 116 assignments avoiding
failure, all with $|S|=1$. The numerical experiments supplement
the analytic bounds and are needed for the finite assertion
through 29. External review of this new note remains pending.
