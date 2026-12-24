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

## 2026-12-22 · Multi-site switches

[Grid proof](proofs/switches.md) · [Prescribed omissions](proofs/pruning.md) ·
[Finite construction](code/switches.py)

### From a row switch to a real interval

The preceding 17-row identity changes the sum by zero. A useful
nonzero change comes from deleting $pj,pk$ with $j+k=p$.
The total removed is $1/(jk)$, which can adjust a lower prime
without disturbing integrality at $p$. I used primes just above
$\sqrt M$, where a switched site uniquely identifies its prime.
The pairs are disjoint, and the two parities are separated in space
to avoid consecutive omissions.

Descending corrections alone stall when the lcm of the remaining
prime powers drops below the first denominator. I reversed the
construction. Begin with a consecutive interval of subset sums
in integer units after clearing an initial modulus of size
$M$ times a power of $\log M$. Each new prime digit costs some
width for the required residues. Extra sites replenish that width.
At the end, many even sites provide a fixed positive interval of
attainable weights. This gives a grid of spacing $1/D$ with
$\log D\sim10^{-6} M^{2/3}$. Its translation depends on the
starting set.

The full family includes even sites next to primes $s$ for which
the only multiples through $M$ are $s,2s$. These primes must be
omitted in an exact representation. The grid proof counts
$\gg M/\log M$ blocked neighbours. Simply insisting that the same
switches remain legal cannot give exact equality.

### Changing the family

The [extension](proofs/pruning.md) rebuilds the reserves while
avoiding neighbours of prescribed omissions with a prime factor
above $M/K$, where $K=(\log\log M)^A$ for any fixed $A>0$.
Auxiliary congruences protect both neighbours of the early sites.
For later sites and for the final enlargement there is enough
slack to discard blocked sites. Endpoints and the absence of two
consecutive prescribed omissions are necessary. The theorem does
not assert that omitting all multiples of all these primes is feasible.

### Exact computations

Run `python3 -B problems/287/code/switches.py` from the repository root.
The finite script starts with $\operatorname{lcm}(1,\ldots,18)$
and uses the displayed cutoffs for attempted refinements. It keeps
a consecutive run by bitset subset sums, adds attainable residue
classes, and reconstructs the adjacent grid points bracketing one.
It checks both sets independently with Python fractions. The table
rounds the signed errors for display.

| Maximum | Prime row | Cutoff | Grid denominator bits | Above one | Below one |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10000 | 101 | 65 | 90 | +7.448e-28 | −1.011e-28 |
| 16600 | 131 | 100 | 136 | +7.307e-42 | −7.036e-42 |
| 50000 | 227 | 500 | 567 | +1.500e-171 | −2.305e-171 |

At 50000 the upper witness uses nine pairs and contains 30304
denominators. The lower uses ten pairs and contains 30311.
An initial cutoff of 500 at 10000 and 16600 spent too much of
the available interval on residues. Reducing the cutoff restored
bracketing. The computations test the grid mechanism and omission
of primes above $M/2$. They do not test arbitrary prescribed masks
or prove the asymptotic bounds.

### Review and references

An independent Codex subagent checked the proofs, including all
four ranges of levels, the width induction, the auxiliary congruences
and the surviving primes. The reviewer spotted that an enlargement
could delete the left endpoint when $3\nmid M$. I excluded it and
the boundary site next to the upper prime omissions. The reviewer
also reconstructed all six examples using integer lcms and checked
the exact spacing. No substantive objection remains in the reviewed
scope. Priority and external validation are pending.

* [Bombieri–Vinogradov, Kedlaya's notes](https://kskedlaya.org/18.785/bombieri.pdf)
  supplies the averaged prime count used for the paired switches.
  The proof also uses Siegel–Walfisz, Brun–Titchmarsh, Mertens'
  estimate and the prime number theorem.
* [Restricted sums in prime fields](https://www.sciencedirect.com/science/article/pii/S0195669813000991)
  gives the Dias da Silva–Hamidoune bound.
* [Small values of signed harmonic sums](https://arxiv.org/abs/2605.04694)
  and [Dense Egyptian Fractions](https://arxiv.org/abs/math/9804045)
  are related approximation and representation work. The proposed
  contribution here is the lattice of gap-constrained sums with
  protected prime rows. Neither new proof uses Peng's estimates.

### Blocker and next step

Every prime in $(M/(2K),M/K]$ survives in the reduced denominator
of every sum on the grid built by the extension. The starting set
contains all its multiples. A nonempty reciprocal subsum among the
at most $2K$ cofactors cannot cancel modulo this prime by the
factorial bound. The available switches cannot change that residue.
The surviving primes alone contribute at least
$(1/2+o(1))M/K$ to the log denominator. This proves an obstruction
to exact equality throughout this construction even with
exponentially fine real precision.

Increasing the constant exponent $A$ merely moves this interval.
For a different strategy, investigate all mandatory omissions at
once. Start with primes above $2M/\log M$, using the lcm rather
than the factorial bound to exclude their multiples, and test for
adjacency directly. If adjacency fails to give a contradiction,
the next issue is whether the smaller prime rows can be assigned
jointly without exhausting the available neighbours. The current
construction gives no such assignment. The finite gap in #287
and the other possible starting denominators remain unresolved.

## 2026-12-22 · Switch submission

[Revision 1464d01](https://github.com/davidautentico/erdos_problems_from_jaen/tree/1464d0114fcc4165dc6e775ff979b7288b8d0ec2/problems/287)
contains both proofs and the experiment. Public copies matched all
three local files byte for byte. Erdős Problem a Day acknowledged
receipt `subdqu` for David Rosa as a partial result. The submission
disclosed AI development and review. Email review is pending.

## 2026-12-22 · Mandatory omissions

[Proof](proofs/mandatory.md) · [Checker](code/mandatory.py) ·
[Certificate](code/mandatory.txt)

### Adjacency first

For $j=\lfloor M/p\rfloor$, if $p>L(j)H_j$ then every multiple of
$p$ must be absent. Here $L(j)$ is the lcm through $j$ and $H_j$
the harmonic sum. This implies the proposed $2M/\log M$ test for
large maxima. Two adjacent omissions in $[M/e+1,M]$ settle a
maximum regardless of the starting denominator.

The exact sweep through 65536 leaves 15 maxima for exhaustive
checking. They are 3 through 10, 21, 22 and 33 through 37.
Requiring a conservative rational lower bound on $\log M$ in
addition to the lcm test gives a last miss of 157. For every
dyadic block from $2^{16}$ through $2^{256}-1$ the checker
certifies a pair $2q,2q+1$ using both tests. The first 24 blocks
use trial division, followed by 216 short order certificates.

Run from the root with Python 3.10+.

```sh
python3 -B problems/287/code/mandatory.py
```

The optional `--generate` flag regenerates the certificate before
checking it. Only the integer checks matter for validity.
This is a self-contained test of the approach. It does not improve
on the reported 959-digit finite result cited in the selection log.
A dyadic certificate cannot practically bridge the number of scales
to Peng's threshold.

### Joint corrections when the prescribed omissions are separated

The preceding switch construction protected neighbours of sites
with factors above $M/(\log\log M)^A$. Increasing that fixed exponent
cannot reach $2M/\log M$. Moreover the old progression argument
spent too much width when its auxiliary moduli grew like $\log M$.

The [mandatory-omissions proof](proofs/mandatory.md) uses a common
dilation instead, with a large-sieve bound to protect lists of
alternative sites. This initializes an interval of subset sums.
For each remaining prime power use a rectangle of cofactors.
The rows form an arithmetic progression protecting both neighbours,
and a Fourier estimate shows that the resulting subset sums cover
every residue. The lcm of a positive fraction of the rows is too
large for most Fourier phases to be small. Extra sites preserve
the interval width through all corrections.

For $K=(\log M)^a$, fixed $a\ge1$, this permits any nonadjacent
interior omissions supported on multiples of primes above $M/K$.
The new grid has denominator $D=L(M/K^{12})$ and step
$\exp(-(1+o(1))M/K^{12})$. It gives a conditional criterion for
simultaneous cancellation at smaller primes, including their
higher powers. No assertion is made that the full compulsory mask
passes the adjacency test. The result on completion uses the fixed
endpoints $\lceil M/3\rceil,M$. The adjacency certificate has no
such restriction.

### Related work and review

* [Xuyang Peng, finite reduction](https://hexagonmath.org/pdf/2612.00039v1)
  supplies context for exclusion by large primes and the upper range.
* [Pengcheng Chen, Recursive Entropy and Optimal Modular Coverage of
  Harmonic Subset Sums, Lemma 7.1](https://hexagonmath.org/pdf/2611.01291v1)
  uses quiet rows of prime products. The new proof adapts this idea
  to constrained composite rows and columns. Chen's
  [prime-power capacity paper](https://hexagonmath.org/pdf/2611.01293v1)
  addresses related losses under integrality constraints.
* [Arithmetic large sieve](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
  is used for the dilation. Sections 1–4 of the earlier
  [switch proof](proofs/switches.md) supply the initial blocks.

An independent Codex subagent checked the analytic deductions,
the cofactor construction and the width induction. It suggested
widening the surviving prime interval to $(M/K^2,M/K]$, improving
the log denominator bound to $(1-o(1))M/K$. It then checked the
revised proof, independently reconstructed both finite sweeps,
traversed the small exceptions and checked all 240 dyadic blocks.
No substantive objection remained in these AI checks. Priority
remains open.

### Genuine obstruction and next experiment

Each prime in $(M/K^2,M/K]$ starts with its entire cofactor interval
present. Apart from a set of primes of total log weight $O(K^6)$,
the interval sum is nonzero modulo its prime. The grid corrections
have denominators dividing $D$, so they cannot affect any of those
residues. Consequently every reduced denominator on this grid has
logarithm at least $(1-o(1))M/K$. No increase in the precision
along this grid gives equality. Changing the fixed exponent $a$
moves the obstruction to a new interval.

The next test is to change the starting set itself. For each prime
above $M/K^{12}$, enumerate admissible cofactor subsets with zero
reciprocal sum modulo that prime and fixed choices at the endpoints.
These prime rows do not share sites for large $M$, but their
omissions interact across adjacent integers. Propagate forced sites
between neighbouring rows and test whether a small inconsistent
group persists throughout a range of maxima even when no individual
pair of compulsory omissions is adjacent. The proof here cannot
certify this across the remaining range.

## 2026-12-22 · Mandatory-omissions submission

[Revision e236c99](https://github.com/davidautentico/erdos_problems_from_jaen/tree/e236c9992753f496bf0f59224e5abdd227da878b/problems/287)
contains the proof, checker and certificate. Their public copies
matched the local files, and regeneration reproduced the certificate
byte for byte. After the hourly limit cleared, Erdős Problem a Day
acknowledged receipt `gvuukt` as a partial result signed David Rosa.
The submission disclosed AI development and review.

The [current proof, Section 1](proofs/mandatory.md#1-a-common-dilation-for-the-initial-levels)
explicitly assigns a separate list of $h_0$ candidates to each extra
width site. Only the residue-group lists require a common scaled
residue. The existing $11002\sqrt r$ bound on the number of lists
covers both groups, so the union bound and theorem are unchanged.

## 2026-12-22 · Propagation across prime rows

The [new proof](proofs/rows.md) and [solver](code/rows.py) change
the starting set before the grid construction. At $V=M/\log^a M$,
$a>1$, let $D$ be the lcm through $V$. For each prime $p$, its row
consists of the multiples of the first power $Q_p>V$. The modular
constraint on all of these disjoint rows together says exactly that
the reciprocal sum has denominator dividing $D$. Every consecutive
pair of row sites has to contribute at least one inclusion.

### Reduction and related work

Write $L=\log M$, $u=\log L$ and let $B$ be the first height with
at least $M$ distinct rational reciprocal subset sums. Except for
$O_{a,\delta,N}(M/(BLu^N))$ rows for every fixed $N$, the rows still
needing individual choices have $(1-\delta)B<M/p<CB$. Shorter rows
have no nonempty choice. Longer rows can correct the modular sum
even with all contacts and endpoints prescribed. This conclusion
applies also to subsystems, for which large mandatory pairs need
not already give a contradiction.

* [Pengcheng Chen, Recursive Entropy and Optimal Modular Coverage
  of Harmonic Subset Sums](https://hexagonmath.org/pdf/2611.01291v1),
  especially Theorems 1.2, 1.3 and 8.2 and Sections 2, 6 and 7,
  supplies the counting scale, short-row method and reconstruction
  ideas. The first attempt used uniform measures on distinct values.
  That gave coverage but did not count subsets after deletions.
  The revised argument derives large sets with distinct subset sums
  by induction and localizes them by dilation. In the middle block
  the product residues recover the outer residues without using the
  small outer denominators as sites. This yields fair-bit mixing in
  the upper half at height $O(B)$ after arbitrary deletions up to
  $\lfloor\exp(\gamma B/(2L))\rfloor$ for almost all primes in
  the stated range. Chen's Theorem 8.2 has a different deletion
  budget at the larger height $O(Lu)$.
* The [arithmetic large sieve](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
  bounds contacts between rows. [Peng's preprint](https://hexagonmath.org/pdf/2612.00039v1)
  gives the separate eventual obstruction for the full system. No
  step here lowers his explicit threshold to the verified finite range.

### Finite experiments

Run `python3 -B problems/287/code/rows.py`. With and without elimination
the solver agrees with exact gap-path enumeration on all 2,051 tested
triples through $M=20$. Independent integer enumeration of the contact
patterns certifies two paths, on four primes for 427–609 and five
for 13118–13244. Neither path contains an edge whose two ends are
individually forced absent. Every internal row can cover either of
its two edges separately and cannot cover both. Each contradiction
is inclusion-minimal in the selected subsystem at $m=2$ throughout
569–609 and 13119–13244 respectively. Other primes can supply direct
obstructions. These checks do not extend the known finite range.

The optional [full cutoff sweep](code/row_sweep.py) tests all
$3\le M<3000$ with $m$ in
$\{2,\lfloor M/3\rfloor+1,\lfloor10M/27\rfloor+1\}$.
All 8,973 distinct endpoint pairs gave a negative result for the
search for a stronger conflict. Starting at $V=\lfloor\sqrt M\rfloor$,
a row failing with its required endpoints remains unchanged until
$V$ reaches $Q_p$. Two adjacent forced omissions persist until at
least the smaller of the two row thresholds. Jump to the largest
lower bound so obtained and repeat. In every case the full row
test was feasible at the first cutoff without a direct conflict,
and therefore at every higher cutoff by lcm divisibility. Thus
these experiments detect additional propagation only in selected
subsystems. The reviewer checked the logic of this sweep separately.

The tempting criterion of passing the modular tests and having enough
weight in optional deletions fails. At $(m,M,V)=(190,570,400)$ the 353
divisors of $D$ in the interval respect the gaps. Removing 139 eligible
even sites takes the sum from about 1.04356 to 0.60240. Exact fractions
check the inequalities. The four-prime path precludes equality.

### What lifting needs

At $m=\lceil M/3\rceil$, $K=L^b$, $b>1$, $V=M/K^{12}$, only
odd holes can interfere with the even deletions in the previous
grid. The initial dilation can avoid neighbours of all row sites.
For later corrections, excluding square divisibility at the two
protecting primes handles all prime powers above $M/K$. Each remaining
row can touch at most one site of any given correction rectangle.
The upper-half correction for long rows is disjoint from the band
where the grid needs odd neighbours. Therefore if the relaxation is
feasible but equality is impossible, after reconstructing the long
rows, more than $\eta K^6$ distinct exceptional rows must have odd
holes next to a **single** lower-level rectangle, for an absolute
$\eta>0$. Section 4 gives the precise quantifiers and a sufficient
condition for equality.

### Review, blocker and next step

A separate Codex subagent checked the analytic proof, suggested the
inductive bound for dissociated sets, and reviewed the revised proof
including the final local concentration argument. It independently
checked the path patterns by rational enumeration and the lifting
example, and verified the checker rejects optimized mode with
assertions disabled. No objection remained in this AI review.
Human verification and priority remain open.

The current bound counts exceptional rows globally. It allows far
more than $K^6$ neighbours at a particular rectangle. Also, propagation
can prove infeasibility only where we can force conflicts. The two
short paths provide no such conflict uniformly in the remaining
finite range. Neither a proof nor a counterexample to #287 follows.

Next, vary the protecting primes and the dilation at a fixed lower
power $q$. A failure would have to obstruct every permissible
rectangle there if all other levels can already be completed.
Count how many of these alternatives one exceptional row can hit,
keeping track of repeated cofactors across different dilations.
The one-hit argument so far only controls a single rectangle.

## 2026-12-22 · Prime-row submission

[Revision 9165635](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9165635e8c7fefa70f0f6bc66913c3f20f9ba4eb/problems/287)
contains the proof and both checkers. All five published files matched
the local copies byte for byte. Erdős Problem a Day acknowledged
receipt `3m5wn5` as a partial result signed David Rosa. The submission
included the negative full-system sweep and disclosed AI development,
collaboration and review. The site confirmed the entry is queued for
email review.

## 2026-12-22 · Varying the protecting primes and dilation

[Proof](proofs/dilations.md) · [Local checker](code/dilations.py)

### What changed

For a fixed $a>1$ take $L=\log M$, $F=L^a$, $V=M/F$,
$U=M/F^{12}$ and $D$ the lcm through $V$. Fix the first denominator
at $\lceil M/3\rceil$. Prescribe arbitrary bits on the nondivisors
of $D$ in the interval, retaining endpoints and avoiding adjacent
holes. Put all the divisors in initially and call the sum $s_0$.
There is one $D_*\mid D$ working simultaneously for every such
assignment. The attainable sums include
$(s_0+D_*^{-1}\mathbb Z)\cap[0.99,1.01]$, with
$$
\log(D/D_*)\ll_a M\exp(-c_a L/\log L).
$$
Thus the log modulus has advanced from the earlier scale $U$ to
$(1+o(1))V$. This assertion about arbitrary assignments does not
assume the high modular tests pass.

At $a=12b$, $b>1$, put $K=L^b$. If the high tests pass but exact
lifting fails, the previous obstruction of order $K^6$ becomes at
least $\delta_a J$ distinct blocking rows at a single power
$q\in(U,V]$, $J=M/q\ge K^{12}$. There are at most $2J$ neighbours
to count. After the long rows have been reconstructed these
blockers all belong to the previous exceptional set. The obstruction
also identifies a prime where the denominator of $s_0$ needs
a missing digit.

### Method and failed shortcuts

* Merely varying the old primes and dilation repeats the same sites.
  A product of the number of rectangles and the number of rows
  would count these repetitions. We instead vary the common column
  class modulo the product of the protecting primes, packing prime
  columns into groups. Unique protecting factors on both sides
  recover the ordered pair of protecting primes. The remaining
  large prime factors of a cofactor allow only boundedly many
  choices for the dilation and column. The one-hit calculation
  now works across all rectangles at a level because $q>2F$.
* The resulting positive fraction permits counting exceptional
  levels with a growing number of simultaneous divisibility tests.
  Enumerating all the small cofactors separately would give too
  many cases. Every relevant neighbour with a large prime factor
  avoids the entire intermediate prime interval used by the sieve.
  Proper powers are counted separately.
* The width calculation uses the [mandatory-omissions proof](proofs/mandatory.md)
  and its [prime-power extension](proofs/rows.md). For the Fourier
  argument compare [Chen, Lemma 7.1](https://hexagonmath.org/pdf/2611.01291v1).
  The sieve input is [Theorem 0.1 in the 2015 arithmetic large sieve
  notes](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf).
  Its ambient dimension remains one. The number of excluded classes
  per prime grows. [Peng's preprint](https://hexagonmath.org/pdf/2612.00039v1)
  gives the separate eventual obstruction.

### Finite experiments and review

Run `python3 -B problems/287/code/dilations.py`. These toy models
use $F=120$, $M=qJ$, protectors 5, 7, 11, prime dilations 3, 13,
19, 23 and two prime columns per packet. Each run tests 168
rectangles. The first two coverage columns count rectangles whose
first quarter supplies every residue, before and after removing
rows touching any high site. The last column also requires at least
twice as many surviving sites in the remaining quarters combined.

| $q$ | $J$ | Site uses | Distinct sites | Max uses per site | High rows hit | Before | After | With extras |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 289 | 270000000 | 484 | 411 | 4 | 199 | 2 | 1 | 0 |
| 289 | 2700000000 | 5192 | 4501 | 4 | 1804 | 71 | 34 | 25 |
| 257 | 270000000 | 566 | 486 | 3 | 200 | 0 | 0 | 0 |
| 257 | 2700000000 | 5446 | 4740 | 3 | 1883 | 38 | 18 | 13 |

In the smaller trials no rectangle passed both tests. Increasing
$J$ by a factor of ten gave examples for both a prime and a square.
The local tests do not verify the grid induction. In particular
the toy column primes exceed $q$. The checker compares two exact
subset-sum algorithms and tests high-row classification against
explicit enumeration at three smaller scales.

A separate Codex subagent reviewed the exponents, packet count,
multiplicity, growing sieve parameter, initial width and final
grid. It independently reconstructed all four finite trials with
CRT, cofactor enumeration, trial division and residue sets. It
confirmed the use of a weak inequality in the extra-site test.
No objection remains in this AI review. Priority and independent
human verification are open.

### Blocker and next step

The new estimate makes the missing log modulus smaller than
$M/\log^N M$ for every fixed $N$. It does not exclude even one
missing prime at which $s_0$ has a nonzero residue. The sieve in
Section 3 averages over $q$. At fixed $q$ its primes exceed the
entire range of $j$, so the same argument gives no useful uniform
bound. Moreover, a failure of a particular grid need not preclude
other choices. There is still no uniform contradiction for the high
tests throughout the unresolved finite range.

Next, test whether an obstructed level can be repaired by changing
the high assignment at its contacts. Add the required neighbouring
inclusions to the exact row solver, distinguishing sites that are
forced absent in every solution from ones that are absent only in
the current assignment. Search for a minimal incompatible family
of such inclusions even when each one alone is feasible. A proof
would need to control these joint conflicts across different
lower levels or exhibit an assignment satisfying them all.

## 2026-12-22 · Dilation submission

The [proof, experiments and notes at dcfecd5](https://github.com/davidautentico/erdos_problems_from_jaen/tree/dcfecd50d4be66b640be0e6b8dd0843fe20cae5c/problems/287)
matched the public files byte for byte. After the hourly limit cleared,
Erdős Problem a Day acknowledged partial submission `mq5wph` signed
David Rosa. The submission disclosed AI development and review,
described the average bound and the missing-prime obstruction, and
included the two unsuccessful small trials. Email review is pending.

## 2026-12-22 · Repairing blocked corrections by changing high rows

[Proof](proofs/repairs.md) · [Search and checker](code/repairs.py)

### From fixed choices to simultaneous repair

The last construction avoided every high neighbour when selecting
corrections for a common grid. This loses a digit if an entire lower
level is too crowded. I now ask for high neighbours of selected
multiples to be included, allowing the high assignments to change.

Freezing every even bit separates the rows but can destroy a repair.
Instead, starting with a feasible high assignment, designate one
included endpoint on each adjacent pair of high sites. Fix only
those inclusions and the required endpoints of the interval. Any
combination of the remaining modular choices across rows is safe.
A request can be individually impossible for these designations
and possible for others. A site omitted in one particular assignment
is not automatically impossible.

For $L=\log M$, $a\ge12$, $F=L^a$, the lower levels considered
are prime powers $M/F^{12}<q\le M/F$. The [precise requests](proofs/repairs.md#1-statement)
use cofactors with a large prime divisor and exclude neighbours
carrying very large prime powers. Put $J=M/q$. If each selected
level has at most $\delta J$ impossible requests for a sufficiently
small fixed $\delta$, any collection of at most $M^{1/5}$ levels
can be repaired together for sufficiently large $M$. A repair
provides available even sites covering all residues at the level.
It need not meet every request.

For a failure with more levels, a dyadic group $Y\le J<2Y$ with
$Y<F^4$ must contain a bipartite graph with more than $M^{1/5}$
vertices on each side. Every high row in this graph needs more
than $\lceil Y^{1/4}\rceil$ assignments to cover its possible
requests in the group. The minimum degrees are of order at least
$Y$ on the level side and $Y^{1/4}$ on the high side.

### Key steps and dependencies

* As in [the dilation proof](proofs/dilations.md), use many
  packets of prime columns. Insisting on a prime divisor of the
  cofactor in $[J^{0.94},J^{0.945}]$ still leaves a positive
  proportion of the sites across packets. This divisor bounds
  both the number of quiet rows and the multiplicity of walks.
  The Fourier method develops the quiet-row argument of
  [Chen, Lemma 7.1](https://hexagonmath.org/pdf/2611.01291v1).
* Hall's theorem allocates requests to short lists of high-row
  choices while permitting bounded losses at each lower level.
  Random independent choices from the lists have independent
  site effects within each level, by the one-hit property.
  Concentration of the Fourier energy then works across all
  levels. Descending through the levels only requires residues.
  The [earlier grid](proofs/mandatory.md) through $M/F^{12}$
  handles the final mass.
* Failure of the allocation gives the minimum-degree graph.
  Along short walks the product of the rational ratios of
  adjacent cofactors is determined by the two endpoint labels.
  Excluding a small number of choices prevents cancellation of
  the large prime divisors. These divisors give the lower bound
  on the number of possible last levels.
* The theorem works for general nonempty families of high bits
  with the stated compatibility. The particular high tests for
  #287 are already eventually obstructed under
  [Peng's preprint](https://hexagonmath.org/pdf/2612.00039v1).
  This proof does not reduce that explicit threshold.

### Exact experiments

Run `python3 -B problems/287/code/repairs.py`. Each example concerns
selected rows at first denominator $\lceil M/3\rceil$. They do
not impose the asymptotic cofactor filter. The checker uses the
[row solver](code/rows.py) and separate enumeration with integer
weights after clearing the cofactor lcm.

* At $M=1340$ the two requests in the row of 67 conflict when
  all even multiples must remain. Allowing one of 536, 804 or
  1072 to be omitted resolves the conflict.
* At $M=10697$ the row of 563 has seven endpoint-compatible choices.
  Either requested site is available but the pair is impossible
  even with both parities free.
* A search at selected maxima near multiples of a prime finds
  $M=339128$. The two lower rows 7937 and 9277 have unique choices
  under even deletions. The five choices in the high row 14431
  cannot meet the resulting two inclusions together. Every proper
  subsystem is feasible. Releasing just one odd multiple works in
  12 ways in the first lower row and three in the second. The
  checker prints an explicit recovery for $17\cdot7937$.

### Review, mathematical blocker and next step

A separate Codex subagent checked the analytic deductions, the
supply of large prime divisors, the allocation, the random choice,
the walk count and the descending correction order. It independently
enumerated the finite choices and the single-site releases and
recovered the same witness. No substantive objection remains in
this AI review. Priority and external verification are open.

The earlier upper bound $O_a(M\exp(-c_a L/\log L))$ on levels
with many high neighbours still permits more than $M^{1/5}$ of
them. The walk argument needs the accumulated rational ratios to
be distinguishable at relative scale $1/M$. Increasing the walk
length without changing that estimate loses the endpoint count.
In addition, a single level with sufficiently many impossible
requests lies outside the repair theorem. Even a general lifting
theorem at these endpoints would still need a passing assignment
to give a counterexample. There is no uniform exclusion of all
maxima in the remaining finite range.

Next, allow odd as well as even lower deletions while preserving
independence. Try assigning disjoint subintervals of the correction
band to the two parities with a buffer site at every boundary.
Measure how often every such split still forces incompatible
requests, starting with the three-row example. For a proof, check
whether this makes a failed level require dense obstructions of
both parities and whether the final enlargement of the initial
grid survives the added odd omissions.

## 2026-12-22 · Simultaneous repair submission

The [proof, checker and notes at bb87ec2](https://github.com/davidautentico/erdos_problems_from_jaen/tree/bb87ec27647aecf912617259eed375a12e554d77/problems/287)
matched the published files byte for byte. After the hourly limit
cleared, Erdős Problem a Day acknowledged partial submission
`ses2v3` signed David Rosa. It disclosed AI development and review,
described both remaining obstructions and included the local
three-row conflict and its recovery. Email review is pending.

## 2026-12-22 · Coordinated odd and even deletions

[Proof](proofs/parity.md) · [Checker](code/parity.py)

### What the single switch accomplishes

For each buffer $c$ strictly between $0.35M$ and $0.48M$, keep $c$
included. Permit one parity of deletions on the left of the band
and the other on the right, with only even deletions outside the
band in the lower rows. Keep the high row unrestricted apart from
the local constraints. Run `python3 -B problems/287/code/parity.py`.

| Maximum | High prime | Lower primes | Buffers tested per order | Even then odd | Odd then even | Unrestricted band assignments |
|---:|---:|---|---:|---:|---:|---:|
| 339128 | 14431 | 7937, 9277 | 44087 | 2370 | 0 | 58 |
| 16974 | 1997 | 599 | 2207 | 0 | 0 | 1 |

The first case is the previous three-row conflict. The successful
buffers form the integer interval $[148433,150802]$. In the second
case, the only recovery deletes the lower multiples with cofactors
11, 12 and 13 inside the band, requiring odd, even, odd. A single
buffer fails in both orders. These are selected modular subsystems,
without the full sum requirement. The checker groups buffers only
where they impose identical constraints, compares with the row
solver and checks each permitted assignment with integer weights.

### Removing the fixed partition

Put $L=\log M$, $u=\log L$ and $F=L^a$ for fixed $a>1$. Prescribe
all bits on nondivisors of the lcm through $M/F$, with first
denominator $\lceil M/3\rceil$. For levels $q=p^f$ between
$M/F^{12}$ (exclusive) and $M/F$ (inclusive), put $J=M/q$.
Count interior sites $qj$ with both neighbours clear, $p\nmid j$
and largest prime factor of $j$ greater than $L$. A level is
deficient below $2J/\sqrt u$ such sites.

* With no deficiency, the high modular tests suffice for equality.
  Consequently a failed assignment passing those tests needs a level
  where almost every such cofactor is blocked. For odd $q$ each
  parity has a positive proportion of candidates before blocking.
  Powers of two have only even multiples.
* For at most $L^C$ deficiencies, fixed $C>0$, one need only solve
  an additional modular and adjacency problem on at most
  $4L^{C+12a}$ sites. Mark deficient powers and close upwards at
  each prime. Add further levels when their surviving counts become
  too small, counting contacts with **maximal** marked parts. A
  weighted version of the [walk argument](proofs/repairs.md#4-why-a-conflict-graph-must-be-large)
  bounds the growth. The resulting equivalence is exact for the
  fixed high assignment under the stated hypothesis.
* Select nonadjacent sites of both parities by keeping isolated
  independent random flags. The flag decisions for a single level
  use disjoint neighbourhoods. Low rectangles can discard rows with
  flagged neighbours. A bounded dependency graph controls these
  losses. The [starting lists](proofs/mandatory.md) are protected
  against all the higher levels by the stronger dilation sieve.
  At final enlargement the neighbours of every new odd omission
  together cost $o(1)$ in reciprocal mass.

### A separate sharp modular threshold

For prime $p$ and $J=(\log p)^a$, the largest subset of $[1,J]$
whose reciprocal subset sums miss some residue modulo $p$ has size
$(\rho(a)+o(1))J$ with $\rho$ the Dickman function. Near-extremal
sets differ in $o(J)$ sites from the $\log p$-smooth integers.
The proof counts small Fourier phases by grouping lifts with a
common integer value. Groups with different values share few prime
columns. The matching construction uses the divisors of the lcm
through $(\log p)/2$. The numerical table gives exact results for
small fixed heights, without estimating a limit.

| Prime | Height 16 | Height 20 | Height 24 |
|---:|---:|---:|---:|
| 101 | 10 | 11 | 11 |
| 257 | 11 | 12 | 13 |
| 1009 | 13 | 15 | 16 |
| 10007 | 16 | 18 | 20 |

The checker branches on each cofactor, stopping when every residue
is present or the remaining size cannot improve the maximum.
It verifies the winning witness by explicit residue sets.

### References

* [Granville on Dickman's theorem](https://math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Smooth_Numbers-Computational_Number_Theory_and_Beyond-Granville.pdf)
  gives the smooth-number density.
* [Chen, Lemma 7.1](https://hexagonmath.org/pdf/2611.01291v1) motivates
  the common integer lifts. [Arithmetic large sieve, Theorem 0.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
  bounds the loss of cofactors without a suitable column prime.
* [Peng](https://hexagonmath.org/pdf/2612.00039v1) supplies the separate
  eventual obstruction for the full high tests. The new results here
  give no reduction of his explicit threshold to the verified range.

### Adversarial review and mathematical blocker

A separate Codex subagent checked the Fourier estimate, Dickman
threshold, weighted graph argument, upward closure and protection
of the low grid. It independently reproduced both buffer sweeps
and all twelve extremal counts. I clarified that the closure rule
uses the maximal prime-power part and amended the checker to enforce
the buffer even when it belongs to the high row. The reviewer checked
the revisions. No objections remained in this AI review. External
validation and priority are open.

The earlier sieve permits $M\exp(-c_a L/\log L)$ levels with many
contacts, exceeding every fixed power of $L$. It cannot establish
the deficiency hypothesis uniformly. One missing digit can still
matter. The sparse-graph estimate used here relies on short walks
whose rational products are distinguishable to relative precision
$1/M$. It does not justify the same conclusion for arbitrarily large
sets. The high modular assignment itself must still be found or
excluded. These barriers leave #287 unresolved.

Next, test whether the same sparse graph controls changes to the
original high assignment. For a deficient $q$, enumerate which
blocking high sites can be included while preserving all modular
choices and gap clauses. Restrict attention to cofactors with a prime
factor above $L$. Try to release at least $2J/\sqrt u$ positions at
every deficient level simultaneously by charging failed attempts to
other deficient levels. Distinguish genuinely forced omissions from
ones fixed by a particular choice of the high-row clauses.

## 2026-12-22 · Mixed-parity submission

The [proof, checker and notes at 84849ec](https://github.com/davidautentico/erdos_problems_from_jaen/tree/84849eccae61b3443ff7a8eb2100bd348d193eb8/problems/287)
matched the published files byte for byte. Erdős Problem a Day
acknowledged partial submission `ushd5s` signed David Rosa. It
described the conditional exact reduction, the sharp modular
threshold, the finite tests and the missing uniform estimate.
AI development and review were disclosed. Email review is pending.

## 2026-12-22 · Sparse graphs and changing the high assignment

[Proof](proofs/sparse-repair.md) · [Checker](code/sparse_repair.py)

### What can now be repaired

Use $L=\log M$, $u=\log L$, $F=L^a$, $V=M/F$ and $U=M/F^{12}$.
The baseline is a compatible assignment on the nondivisors of
$D=\operatorname{lcm}(1,\ldots,\lfloor V\rfloor)$ in
$[\lceil M/3\rceil,M]$. Each high row consists of multiples of
one prime's first power above $V$. At $q=p^f\in(U,V]$, set
$J=M/q$. A candidate is an interior $qj$ with $p\nmid j$ and
$P^+(j)>L$. It is clear if both neighbours are present, possible
if some allowed assignment keeps them both. The set $S$ of
deficient levels has fewer than $2J/\sqrt u$ clear candidates per
level in the baseline.

Suppose every deficient level has at least $\delta J$ possible
candidates for fixed $\delta>0$. Use independent blocks of at
most $B$ high rows or [local changes](proofs/sparse-repair.md#local-changes-in-large-components)
to at most $r$ rows with balls of radius $2r-1$ of size at most
$B$. In the local version count only candidates repairable by
such changes. For sufficiently large $M$ we get the following
ranges, each sufficient for exact lifting on the translated grid.

| Number of deficient levels | Bound on $B$ | Additional conditions |
|---|---|---|
| $L^C$ | $u^b$ | Fixed $C>0$, $0\le b<1/2$ |
| $\exp(L^\tau)$ | $L^{(a-1)/10}$ | Some $\tau(a,\delta)>0$ |
| $M^{1/2-\varepsilon}$ | $L$ | $a$ sufficiently large in terms of $\delta,\varepsilon$ |
| Unrestricted | $L$ | Modular families of Section 6, $a$ sufficiently large in terms of $\delta$ |

The first result reaches the proposed target of $2J/\sqrt u$ at
every deficient level while preserving $J/\sqrt u$ elsewhere. The
others guarantee enough Fourier energy for all corrections.
The last result allows arbitrary prescribed values of $D$ times
each row sum modulo one, with all compatible choices allowed
subject to fixed inclusions. This also covers nonintegral grid
translates. With all prescriptions zero and a feasible baseline,
the conclusion includes one. A feasible baseline with those zero
values is itself eventually excluded under
[Peng's estimates](https://hexagonmath.org/pdf/2612.00039v1).

### Proof development and failed approaches

* The [older walk](proofs/repairs.md) needed many return edges
  and a special large prime in the cofactor. For constant row
  capacity a return can erase the recorded prime. Instead use
  signed prime factors from both cofactors of $qj\pm1=Qh$.
  For almost all required contacts their product exceeds $2F$,
  so containment of label sets would force identical hits. An
  [Erdős–Rado sunflower](https://mathworld.wolfram.com/SunflowerLemma.html)
  supplies a private label, with the short induction included
  in Section 3.
* At greater walk lengths the signed-label proof runs out of
  return choices. Split each row by a divisor of the small part
  of $h$, cancel it on the return, and stop according to the
  actual product of the cofactor bounds. The endpoint fixes
  the remaining large primes on both steps up to a height just
  below $\sqrt M$.
* Sampling choices independently per block pays twice when a
  candidate needs two blocks. Activate whole repairs, suppress
  conflicts and apply a [read-k tail bound](https://arxiv.org/abs/1205.1478)
  level by level. The proof includes the Hölder argument.
* For modular rows there is a separate way around the size
  barrier. Add sites to obtain an inclusion-maximal baseline.
  Too many omitted cofactors with two medium prime divisors
  in one stratum would contain a nonempty collection with
  zero modular contribution by the [small-phase argument](proofs/parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums),
  adapted to prime powers. Only missing neighbours need initiate
  a change. All requested neighbours still require protection.
* Without any assumption of independent repairs, peel off high
  strata with enough unblocked sites and correct them simultaneously.
  If completion fails, a walk starting at a remaining deficient
  level reaches at least $F^{2-\varepsilon}$ distinct high rows
  with omissions at cofactor heights at least $L^2$, for $a$
  sufficiently large in terms of $\varepsilon$. This is a new
  sufficient condition for grid completion when fewer rows are
  affected. It allows arbitrarily many shorter strata.
* A naive count of one large prime per neighbour in that walk
  gives representations with potentially unbounded multiplicity.
  Instead take $l$ primes on each side with product just below
  the square root of the current cofactor height. A bounded
  $(2l+1)$st moment on each side turns the representation lower
  bound into a positive proportion of distinct indices.

### Finite checks and review

Run `python3 -B problems/287/code/sparse_repair.py`. The finite
test uses $\sqrt M<q\le V$, taking $V$ directly. It compares
the [row solver](code/rows.py) against exhaustive products of
row solutions checked using rational arithmetic.

* At 570 all 48 high rows for $V=285$ are singletons and force
  all seven contacts to fail.
* At 111 pinning 39 blocks 77 in the selected rows of 13 and 19.
  Changing both rows frees it from one of the pinned baselines.
* At 42259 the two neighbours of 38033 are individually possible
  in the selected rows of 2113 and 2377, but keeping both violates
  the clause at 19016 and 19017. Each of the other eight contacts
  can be freed separately. At most five can be freed together.
* At 10697 the four qualifying contacts with the row of 563
  can all be freed together. An initial expectation of a conflict
  here was disproved by enumeration.

A separate Codex subagent independently enumerated the four
examples and checked the pin counts and minimum changes. It
reviewed the sparse allocation, stopping rule, activation,
modular maximality, local witnesses, prime-power lift and the
moment and path counts adversarially. I specified the small
prime threshold used in the short walks, distinguished selected
subsystems from the full high tests, and made the absence of
extra fixed inclusions explicit for the propagation results.
No mathematical objections remain in this AI review. Priority
and external validation are open.

### Mathematical blocker and next step

The modular proof removes the bound on $|S|$, but cannot give
a positive fraction of possible repairs at a specified deficient
level. A single pinned solution or separate tests of two neighbours
cannot supply that premise. The propagated obstruction is much
smaller than the pool of high rows. Following a link to a new
stratum only guarantees a cofactor height exceeding $H^\theta$
for fixed $\theta<1/2$. Iteration can descend to short strata
where the residue coverage argument ceases to apply. We have
neither constructed a compatible assignment passing all high
tests nor excluded it uniformly in the finite interval left by
Peng. **Problem #287 remains open.**

Next, test whether the strata left by the removal procedure in
Section 7 can be reduced further using the actual residue needed
at each stratum. Start with the short strata whose unblocked
cofactors fail to cover every residue. Enumerate the sets of
inclusions compatible with each required residue and propagate
them through the remaining clauses. Look for an invariant on
the resulting connected components that forces either a
contradiction or a simultaneous repair. Check against exhaustive
products before treating any per-row test as a global one.

## 2026-12-22 · Sparse graph submission

The [proof, checker and notes at 443ffe0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/443ffe0a80501f6af2ca00649e20460d43f05aa6/problems/287)
matched the public files byte for byte. The sparse repair, parity
and row checkers passed in the publication worktree. After the
hourly limit cleared, Erdős Problem a Day acknowledged partial
submission `wcphz3` signed David Rosa for email review only.
It described the modular repair theorem, propagation bound,
finite example and unresolved hypotheses. AI development and
adversarial review were disclosed. External review is pending.

## 2026-12-22 · Actual short-stratum targets and coupled cycles

[Proof](proofs/residue-components.md) · [Checker](code/residue_components.py)

### Passing the required residues

Use an intermediate divisor $E$ of $D(M)$ containing
$D(\sqrt M)$, where $D(x)$ is the lcm through $x$.
For prime $p$ set $e=v_p(E)$ and $f=v_p(D(M))$.
After scaling by $p^f$, the required row sum is
$p^fz$ modulo $p^{f-e}$ at target $z$. This includes the
zero test for $z=1$. At each power first match the low digit
of the remaining target, subtract the actual contribution and
divide by $p$. Freezing the separate contributions of a particular
baseline would exclude other valid choices. An empty row still
has to meet its target.

Call a set of requested inclusions supported when some row
choice meets all of them at the actual residue. Propagating
unsupported single sites through the gap clauses is exact on
trees and components with one cycle. There is a direct
classification for two cycles. More generally the residue
algorithm optimizes any linear score on row bits on a cactus,
where each edge belongs to at most one simple cycle. Suppressing
a cycle sends a score on at most two sites to the parent row.
The pair terms inside that row have maximum degree two since
each site has only two neighbours. Thus a residue table along
paths and cycles suffices. Branching on covering endpoints of
$k$ additional clauses costs a factor $2^k$. This algorithm
remains sensitive to both the modulus and $k$.

### Why propagation and fractional coverage can fail

I first looked for a component left after discarding every row
able to cover all its incident edges. Small unpinned examples
were easy to eliminate. I then searched for two odd multiples
$n$ of a common prime such that $n-1,n+1$ belonged to separate
rows. The two halves are also neighbours. If each outside row
allows either the original or its half but never both, $n$
must be kept. Two triangles can therefore force conflicting
inclusions in the common row.

The initial example at $M=243350$ used nonzero target residues.
To obtain true zero tests I searched for neighbours of auxiliary
rows whose only modular choice is empty. Their forced inclusions
restrict the main choices. At $M=278975$ the common prime 11159
has multiples 212021 and 234339. Initially the last denominator
itself was required as an endpoint. Its neighbour 278974 is twice
139487, so a further empty row forces that inclusion even with
the endpoints relaxed.

The resulting 13 primes exclude $278975\le M\le279402$ when
the first denominator is at least 90131. They need all 14
specified clauses. The half mixtures cover every clause and
consequently pass all nonnegative weighted incident capacity
inequalities. No actual assignment works. Allowing 90130 at
the bottom or 279403 at the top makes the selected tests
feasible again. This example separates tests inside the
[existing finite range](proofs/mandatory.md), without extending it.

Keeping the eight auxiliary targets zero and varying the five
main residues independently, exactly 990048516603840 of the
56372165569611483600 vectors supporting either tested bit in
each main row separately fail the joint test. The count is for
the 14 clauses only. The proof gives the per-row calculation.

### A different way to combine many repairs

Take $m=\lceil M/3\rceil$, $L=\log M$, $u=\log L$ and any
$D(M/L^a)\mid E\mid D(M/L^b)$ with fixed $1<b\le a$.
On the original lower levels dividing $E$ above $M/L^{12a}$,
score the number of clear candidates divided by $J=M/q$.
For every weighting of the levels allow a different feasible
high assignment. A weighted score of at least $2u^{-1/3}$ for
each weighting suffices under the component incidence hypotheses
of [Section 5](proofs/residue-components.md#5-leaving-the-shorter-strata-to-the-exact-test).
There is also a linear version charging every omitted neighbour.

Finite minimax supplies a distribution doing well level by level.
Sampling component marginals independently loses at most a square
in each clearance probability. A [read bound](https://arxiv.org/abs/1205.1478)
and either a union bound or the [symmetric local lemma](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec10-14.pdf#page=3)
give simultaneous clearance. The [mixed-parity argument](proofs/parity.md)
then lifts from the actual high residues to exact equality.
The [two-row problem at 42259](proofs/residue-components.md#7-a-test-of-the-weighting-and-the-remaining-barrier)
has score five out of eight, and its maximum minimum clearance
probability is exactly one half. This game uses binary scores for
the individual contacts.

### Verification and limitations

Run `python3 -B problems/287/code/residue_components.py`.
The program compares weighted results against all 70,830 target
vectors for $5\le M\le13$ at the square-root cutoff, checks
417 further rational path instances, and verifies the example,
the counts and the two-row game. The examples do not test the
large-$M$ constants.

A separate Codex subagent reviewed the proof, checked the
certificate and target counts using independent enumeration,
and compared the weighted algorithm with exhaustive small cases.
It identified a missing guard in the interface for a nonzero
target on an omitted empty row. I fixed the guard, added a
builder retaining such rows and included its counterexample at
$[8,9]$. I also restricted the signed objective explicitly to
the row bits. The reviewer rechecked the revisions and the new
rational and game tests. No objections remain in this AI review.
External verification and priority are open.

### Mathematical blocker and next step

The two-cycle obstruction shows why independently feasible sites
and fractional row coverage cannot complete the reduction. There
is no proof that an incompatible component occurs at every
necessary span. In the other direction, the weighted theorem
still needs incidence and score bounds. Even a single weighting
concentrating on incompatible repairs can evade it. The finite
examples and [Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1)
do not close the intervening range. **Problem #287 remains open.**

Next, test whether the same obstructing weighting survives
moving one prime-power cutoff. For a heavily weighted level $q$,
replace $E$ by $E/p$ when $q$ is its highest $p$-power. Retest
(2) with the resulting carry, recompute the components, and
measure which formerly free neighbours become forced. Look
for a decreasing potential or a certificate that this transfer
must create an inconsistent component before any indispensable
low-level grid protection is lost.

## 2026-12-22 · Actual residue submission

The [proof, checker and notes at db892d4](https://github.com/davidautentico/erdos_problems_from_jaen/tree/db892d4a9cef6ed1104f7d120db5d4d7ae3c0c4b/problems/287)
matched the published files byte for byte. After the hourly limit
cleared, Erdős Problem a Day acknowledged partial submission
`ge4tvh` signed David Rosa for email review only. The submission
described the exact residue test, the 13-prime example and its
limitations, the weighted theorem and the missing uniform bounds.
AI development and adversarial review were disclosed. External
review is pending.

## 2026-12-22 · Moving prime-power cutoffs

[Proof](proofs/cutoffs.md) · [Checker](code/cutoffs.py)

### What changed

I followed the previous proposal to lower $E$ by a prime and
recompute the required residue. At $q=p^{v_p(E)}$ the deleted
cofactors must supply $(E/q)^{-1}E(\sigma-z)$ modulo $p$.
Every new assignment projects uniquely to an old one. A fixed
nonnegative weighting off the transferred levels therefore has
nonincreasing optimum for either clearance score. With transferred
weight $w<1$, the normalized remainder for ordinary clearance has
new optimum at most the old one divided by $1-w$.

The one-hit argument limits direct losses from new holes.
It fails to control loss from the elimination of good parents.
At $M=9715$, $m=3239$, testing only 607 leaves four choices.
The worst weighting among 883, 331 and 467 is uniquely concentrated
on 883. Testing 883 forces 9712 present. That eliminates the
best configurations for both 331 and 467 without a direct edge
from 883 to either one. The new optimum of the minimum-weight
game improves, even though both individual maxima decrease.
All four row equations together still pass in 37,944 ways.
The separate pair 6637, 6638 shows why this is only an example
about the selected subsystem.

### Switching from scores to counting actual holes

At a fixed final cutoff $D(\sqrt M)\mid B\mid D(M)$, project
an inclusion-maximal solution of the final congruence. In a
stratum $d=p^i$ its omitted cofactors have no nonempty zero
reciprocal sum modulo $d/p^{v_p(B)}$. Testing only modulo $p$
for this pruning step could discard necessary carries. A
Fourier and divisor count bounds omissions by
$M^{o(1)}(M/d)^{2/3}$ without an upper restriction on the
height other than $M/d<\sqrt M$.

Branch on a deficient stratum and all its as yet untested higher
powers, freezing previously decided bits along a path. Stop
when disjoint lists cover all remaining digits. Failures are
counted too. For $m\le M/2$, the total height tested at heights
at least $X$ on any path is at most $M^{1+o(1)}X^{-1/3}$.
For fixed $\epsilon>0$ the refined procedure pays only
$O_\epsilon(M\exp(-c_\epsilon\sqrt{\log M}))$ at heights
above $(\log M)^{1+\epsilon}$. The proof uses two scales for
the primes dividing cofactors and sieves the remaining contacts
on the actual interval for the candidate prime power. Sieving
over the whole range through $M$ would lose the height factor.

Counting shorter strata gives a sharp leading bound of
$(1+o(1))(M-m)\log\log M/\log M$ tested sites. Sharpness
requires a leaf guaranteeing **all** refinements at
$B=D(\sqrt M)$. At target one almost all the possible cost
comes from rows with only the all-omitted pattern. The number
of nodes is at most $2^{o(M\log\log M/\log M)}$ for that
target. The asymptotic statements concern the modular search.
They do not supply a practical bound for the outstanding finite range.

### Checks and references

Run `python3 -B problems/287/code/cutoffs.py` from the repository
root. The program counts the four-row solutions by the assignments
on the three clause pairs and tries all 24 orders. It compares
a finite variant of the tree to gap paths for $5\le M\le15$
with every allowed starting point and the target samples described
in Section 9. There were 3342 comparisons, 1539 positive outcomes,
35257 digit checks, 581 discarded choices with a zero subsum and
14 early acceptances with levels still untested. This is a finite
check of the logic, separate from the asymptotic estimates.

* The [actual residue test](proofs/residue-components.md) defines
  the two scores and explains why higher strata affect later carries.
* The [mixed-parity estimate](proofs/parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums)
  treats short lists. For the larger scales the argument extends
  [the rich cofactor count](proofs/sparse-repair.md#how-many-rich-sites-can-be-missing).
* [Rudnick's arithmetic large sieve, Theorem 0.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
  gives the intermediate-height estimate by the tuple method in
  [the dilation proof](proofs/dilations.md#3-counting-the-levels-that-may-fail).
* [Peng's preprint](https://hexagonmath.org/pdf/2612.00039v1)
  handles sufficiently large maxima separately. Its threshold
  is not used in the cutoff theorem.

### Adversarial review

A separate Codex subagent independently enumerated the row
solutions and reproduced the small comparisons using exact
fractions. I corrected a misleading label for the unconditional
contact counts, added the assertion guard and stated the
$m\le M/2$ hypothesis explicitly in the short-height bound.
The reviewer rechecked the two-scale sieve estimate, sharpness
and node bound. No objections remain in this AI review.
External verification and priority are open.

### Mathematical blocker and next step

The estimates bound total cost over all levels, yet cannot rule
out concentration on the neighbours of a single necessary level.
Even the stronger count (5) permits many more than $\sqrt M$
sites. The tree can pass the last cutoff protected by the earlier
low grid, and even a surviving modular solution at $D(\sqrt M)$
does not by itself give equality. Worsening an obstructing
weighting does not force the tree to reject. **#287 remains open.**

Next, test whether the large-height obstruction can be concentrated
in a single progression. For a selected $d$ with $H=M/d$ near
$\sqrt M$, try to force a positive fraction of $H/2<j<3H/4$,
$p\nmid j$, for which both $dj-1$ and $dj+1$ have a product of
distinct exponent-one prime factors below $\sqrt M$ exceeding
$H^\kappa$ on each side, with $\kappa>3/4$. Any blocking stratum
then has height above $H^\kappa$. Each such stratum meets at most
one site per sign, since both powers exceed $\sqrt M$. By (2)
their count is at most $M^{1+o(1)}H^{-4\kappa/3}$, which would
be $o(H)$ for $H=M^{1/2-o(1)}$. This would rule out selection
there. The direct two-progression count in Section 6 stops at
$\kappa<1/2$ because the product of the moduli must be smaller
than the list length. Measure the two neighbour divisor products
jointly, and try averaging the remainder terms over factorisations
of the moduli. Even success in this band would leave the shorter
levels and the gap between the finite and eventual bounds.

## 2026-12-22 · Variable cutoff submission

The published [proof, checker and notes at f31e04a](https://github.com/davidautentico/erdos_problems_from_jaen/tree/f31e04ab4762ad48f49106d136711054563746cd/problems/287)
matched the committed files byte for byte. After the hourly limit
cleared, Erdős Problem a Day acknowledged partial submission
`4hsky7` signed David Rosa for email review only. It described
the transfer rule, path and node bounds, sharpness for certificates
covering every refinement, the four-row example and the limits of
the modular test. AI development and adversarial review were
disclosed. External review is pending.

## 2026-12-22 · Blocking a single progression

[Proof](proofs/progressions.md) · [Checker](code/progressions.py)

### Result

Let $D(x)$ be the lcm through $x$, $S$ the sum of reciprocals
over $[m,M]$, and $B=D(M^{11/20})$. For sufficiently large $M$
and $2\le m\le M/2$, the existence of an allowed sum $\sigma$
with $B(\sigma-z)$ integral implies that the same test can be
passed at $D(\sqrt M)$ for every target in $z+B^{-1}\mathbb Z$.
The assignment may change.

For fixed $\delta>0$ with $\delta M\le m\le0.37M$ the same
hypothesis gives **exact equality** at every target of that coset
in $[S/2+\delta,S-\delta]$. This includes the target one for
$m/M$ in any fixed compact subinterval of $(e^{-2},e^{-1})$
when $\delta$ is chosen small enough. Section 9 preserves
prescribed bits with a prime-power part above $M/(\log M)^{1200a}$
for fixed $a\ge1$. Given a passing assignment with those bits,
it covers the coset between their unconstrained minimum and
maximum allowed sums with margins $(\log M)^{-5a}$ at both ends.
These conclusions require no estimate of the number of conflicting
components in the tested rows.

### How the concentration obstacle changed

The previous target was to force large products on **both**
neighbours of a single progression. The direct remainder estimate
fails once the product of the two moduli exceeds the list length.
I tried counting the exceptional progressions one step earlier.
Subtracting the conditional mean in each prime variable kills
moment terms with a vertex of degree one. A spanning forest then
bounds the contributions from shared primes. Applying the large
sieve to a power of this separately centred count yields (1).
The conditional means of the original count need a lower bound,
which follows by counting pairs of small prime divisors and
subtracting three times the triple count.

The fourth moment alone led to a cutoff just below $M^{0.52}$.
Using the sixth and eighth moments as well gives the exponent
$11/20$. The table in Section 4 bounds the number of previously
frozen strata of height at least $M^{0.2249}$ by
$M^{0.4491+o(1)}$. That is too few to block the lists of order
at least $M^{0.45}/(\log M)^4$ in the final single progression.
The proof of this step uses a divisor per sign with combined
modulus of order $M^{0.4498}$, within the length available.

To reach equality the gap between small and polynomial powers
also needed closing. A single fixed dilation can have all its
neighbours in a small exceptional set. Instead, (3) bounds the
exceptional tail by a large negative power of the height. This
pays for all the neighbours of a nested sequence of dilations.
The low grid can grow while divisors of the original dilation
are used at successive stages. For the polynomial range, extra
prime divisors of the cofactor ensure that all its prime-power
parts are small enough. The isolated flags and interval enlargement
then supply the required total mass.

### Checks and references

Run `python3 -B problems/287/code/progressions.py`. The finite
checks are separate from the asymptotic proof.

* The original two-sided exponent $19/25$ gave 12,727 joint
  hits among 80,980 indices at the seven scales in Section 10.
  No uniform estimate at this exponent is claimed.
* The independent-coordinate calculation matches direct centring
  over period 1155 for moments four, six and eight. The exponent
  table is checked using rational arithmetic.
* At $M=8$, $m=2$, $z=119/120$, the weaker test passes with
  $2,3,5,6,8$. None of the 13 allowed paths passes the stronger
  test. This rules out simply removing the large-$M$ condition.
* [The cutoff proof](proofs/cutoffs.md) supplies the rich cofactor
  and divisor estimates. For the spacing inequality compare
  [Montgomery and Vaughan, The large sieve](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf).
  Section 3 gives its own elementary argument with logarithmic loss.
* [Rudnick, Theorem 0.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
  is used for the last prime of the dilation and the short-row
  variant. The [initial lists and rectangles](proofs/mandatory.md),
  [restricted sums](proofs/switches.md#1-extending-an-interval-on-a-lattice)
  and [flag bounds](proofs/parity.md#4-simultaneous-selection-without-adjacent-deletions)
  enter the exact construction.
* [Peng's finite reduction](https://hexagonmath.org/pdf/2612.00039v1)
  gives a separate eventual exclusion. No part of it is used
  for the lifting theorem.

### Adversarial review

Two Codex subagents reviewed the proof, with a fresh blind review
of the full lifting argument. The first reviewer suggested the
higher-moment improvement and independently reproduced the finite
counts. Both flagged an ambiguous reference to the uncentred count
in the conditional-mean bound. The proof now names that function
explicitly. The revised exponent arithmetic and the extension
preserving short bits were checked. No objections remain in these
AI reviews. External verification and priority are open.

### Mathematical blocker and next step

The new count controls the spread of conflicts to long lists.
It cannot start the construction without a solution of the high
equations. At target one the shortest prime rows may force a
pair of consecutive omissions or a joint obstruction even when
separate row tests pass. No proof forces this on every necessary
span between the finite certificate and the eventual bound.
There is no effective overlap of ranges here. **#287 remains open.**

Next, test whether the high congruence can be reduced to the
short rows plus a set of longer rows independent of the chosen
short assignment. First treat every short site as a possible
blocking hole. For a longer stratum count the sites whose
neighbours escape these contacts, then repeat when a new row is
retained. Track any row that must be kept only because of the
last round of contacts. Section 9 bounds the initial exceptional
set. The difficulty with further rounds is that the proof of (3)
uses sparsity of actual holes, which need not hold for the union
of positions omitted in different solutions. Look for an incidence
bound on that union, or a family forcing it to be large. This
would isolate what must be excluded in a finite certificate.

## 2026-12-22 · Single-progression submission

The published [proof, checker and notes at 7615254](https://github.com/davidautentico/erdos_problems_from_jaen/tree/7615254482d1c8b0cee9dd0fe261da6320fccee1/problems/287)
matched the committed files byte for byte. After the hourly limit
cleared, Erdős Problem a Day acknowledged partial submission
`7urxzk` signed David Rosa for email review only. The submission
covered the high congruence, exact lifting with mass margins,
preservation of prescribed short rows, moment estimates and finite
checks. It stated the remaining gap and disclosed AI development
and review. External review is pending.

## 2026-12-22 · Assignment-independent rows

[Proof](proofs/closure.md) · [Checker](code/closure.py)

### Result

For the high test at $B=D(M^{11/20})$, there is now a single
choice of rows for every possible assignment and even every
rational target with denominator dividing $D(M)$. Take all proper
powers and short prime rows of height $H_p=M/p<(\log M)^a$ for
any fixed $a>1$. The sum of heights of additional prime rows is
$O_a(M\exp(-c_a\sqrt{\log M}))$. Every assignment on the retained
rows satisfying their equations, mutual clauses and endpoints
extends to the whole congruence. A single set and reserves work
for all $2\le m\le M/2$. For exact sums the earlier lifting
theorem has its own mass and preservation conditions.

The shorter version in Section 7 uses the entropy threshold
$b=\min\{n:s(n)\ge\log M\}$ of the row proof. It keeps prime
rows of height below $Cb$ and exceptional sites of total count
$o(M/\log^N M)$ for every fixed $N$. After further elimination
at the zero target only $O(M/\log^2 M)$ binary clauses require
joint decisions. The search can still be exponential in this
quantity.

### How the union of possible omissions was controlled

Counting omissions in a maximal solution does not control their
union over different assignments. Instead I treated every site
of a retained row as a potential blocker. Once a row enters,
all of its contacts count in future rounds, regardless of which
bits will eventually be set.

The decisive count uses the internal adjacencies of the union
of very long retained rows. Each site blocked by a row already
there charges the edge to its earlier neighbour. An edge can
pay only once. Failure of the residue test requires almost
every site of a very long row to be blocked. On the other hand,
many sites must lack an outgoing edge because their successor
has a prime factor between $M^{0.46}$ and $M^{0.49}$. The
Fourier frequencies for those primes have enough spacing to
prove this outside an exceptional set of small total height.
The short-contact sieve handles contacts with rows of height
below $\exp(\sqrt{\log M})$. This pays for all later rounds,
including rows missed by the first check.

To shorten the cutoff further, I counted tuples of contacts
inside one deletion-resistant block in each row. This controls
the number of **sites** carried by exceptional rows even when
their lengths vary. For the residual adjacency count, keeping
the local factors in the two-linear-form sieve and summing them
over cofactor pairs removes a loss in powers of $\log\log M$.

### Finite checks

Run `python3 -B problems/287/code/closure.py` from the repository root.

* At $M=782$ the selected three prime rows at zero need two
  rounds. The first pair passes together, the last row passes
  alone, and their union fails.
* At $M=297$ two rows each cover every residue on their own,
  but 36 of the 1147 coupled targets fail. Both rows are
  needed for universal extension. Zero passes on this pair.
* At $M=2170$ a feasible zero-target subsystem has two
  incomparable minimal choices above the seed. Their intersection
  is insufficient. This disproves the fixed-target analogue of
  the least-set theorem.
* At $M=26195$ with $m=8732$ the full high test has 2320
  initial rows for the example cutoff $H_p<6$ plus proper powers.
  The subsequent batches have sizes 454, 55, 17, 10 and 1.
  Each addition has a witness using only nonendpoint blockers.
  The remaining rows 271 and 311 have isolated reserves. This
  certifies minimality for arbitrary targets at this span.
* The checker also compares 64 two-row projections with direct
  enumeration for 12,908 extensions. The computations are
  separate from the asymptotic estimates.

### References

* [Actual row equations](proofs/residue-components.md#2-passing-the-actual-residue-down-a-row)
  and [the exact lifting theorem](proofs/progressions.md#1-statement)
  specify the high test and its relation to the original question.
* [The small-phase lemma](proofs/parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums)
  and [the rich cofactor estimate](proofs/cutoffs.md#very-long-lists)
  are used in Section 3. Section 7 uses the interval estimate in
  [the prime-row proof](proofs/rows.md#2-a-deletion-resistant-interval-of-cofactors).
* [Rudnick, Theorem 0.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
  gives the arithmetic large sieve in Sections 4, 7 and 8.
  The short spacing proof in Section 5 uses the elementary
  geometric sum estimate.
* [Peng's preprint](https://hexagonmath.org/pdf/2612.00039v1)
  gives a separate eventual exclusion. The reduction and
  complexity estimates do not depend on it.

### Adversarial review

Two Codex subagents checked the argument in separate readings.
One independently checked the large-sieve constants and the
fixed-zero example with rational arithmetic. The other checked
the incidence and entropy estimates, reproduced the five batches
with the opposite tie-break on blockers and verified the other
finite examples. I made the endpoint restriction for singleton
witnesses explicit, extended the block argument to $m\le M/2$
by increasing its dilation constant, and included the deterministic
orientation procedure. The revisions were rechecked. No objections
remain in these AI reviews. Priority and external review are open.

### Mathematical blocker and next step

The extension theorem resolves the proposed assignment-independent
reduction. Its least-set argument uses freedom to change targets
outside a minimal conflict. The $M=2170$ example shows exactly
why it cannot be applied unchanged at zero. The $M=297$ pair
also shows that a mandatory universal row need not cause any
contradiction at zero. The bounds still allow many simultaneous
requests in the transition band. I cannot prove that the zero
system always contains an inconsistent component in the range
between the finite checks and the eventual exclusion. **#287
remains open.**

Next, after the forced inclusions at zero, compute for each
remaining row the inclusion-minimal sets of incident sites that
cannot all be included together. A gap edge requires choosing
at least one endpoint, so these forbidden sets give an exact
Boolean formula on the orientations. Singleton and pair sets
give a two-literal satisfiability test. Determine whether larger
minimal forbidden sets are essential for infeasibility in actual
zero-target systems, starting with the 13-row certificate. Try
to bound the number of clauses that require branching on three
or more such requests, or construct a minimal zero obstruction
where the pair test passes and identify its arithmetic cause.

## 2026-12-22 · Assignment-independent row submission

The published [proof, checker and notes at 2f7a842](https://github.com/davidautentico/erdos_problems_from_jaen/tree/2f7a842e6d495d2dbb6ba097f39c830ca757d055/problems/287)
matched the committed files byte for byte. Erdős Problem a Day
acknowledged partial submission `rdfgpa` signed David Rosa for
email review only. The submission covered the uniform extension
theorem, the reduced clause count at zero, the least universal
set and its fixed-target limitation. It disclosed AI development
and review, and stated the remaining gap. External review is pending.

## 2026-12-22 · Minimal forbidden sets at zero

[Proof](proofs/forbidden.md) · [Checker](code/forbidden.py) · [Certificates](code/forbidden.txt)

I used the zero row equations and gap clauses of the
[fixed-row reduction](proofs/closure.md), with the orientation
interpretation from [residue components](proofs/residue-components.md).
The [earlier 13-row example](proofs/residue-components.md#4-a-zero-residue-obstruction-with-two-cycles)
fails 2-SAT. Its two triangles force cofactors 19 and 21 at 11159
and the central row forbids that pair. It separates singleton
propagation from pair testing only.

**Order bound.** A satisfying orientation of any collection of
forbidden-set clauses after propagation can be adjusted to give
every vertex positive indegree in a connected component with a
cycle. Only $r-1$ incoming edges beyond those first requests are
available at cycle rank $r$. This proves sufficiency through order
$r$. Counting tree components left by removing a row bounds the
eligible requests there more sharply. The checker compares this
count with positive-indegree orientations at 5,105 vertices.
Fixing $r-2$ edges off a spanning tree when $r>2$ suffices to leave
only pair tests after propagation.

**Search and failed shortcuts.** I sieved sites by their largest
prime factor and tested which neighbours could impose pins. For
each potential conflict I looked for a subset of available pins
preserving both single requests while destroying the pair. Starting
with every available pin often destroyed one or both singles.
Deleting alternative pins recovered many more possible paths. I
then traced paths alternating an adjacency with a conflict inside
the next row, requiring disjoint internal rows across groups. Pin
choices at this stage were provisional. I discarded collisions with
auxiliary rows, removed redundant pins and recomputed support from
the final lists. Only the exact certificates enter the proofs.

Forcing several requests by cycles with a common site at each
attachment worked, including at the same prime 11159 as the earlier
example. Such a construction alone leaves open a shortcut of
iteratively pinning every direction forced by the pair test.
Instead I searched for cycles with distinct ends on the central
row, requiring support of opposite choices under the pair test.
At 1439 all eight choices of one per cycle pass, and the eight
transversals are precisely the minimal forbidden triples. My first
choice of auxiliary rows had unintended consecutive omissions when
I restored unused adjacencies. I varied those rows to avoid contacts
between auxiliaries and share pins where necessary. With the final
65 rows the only extra adjacency is (37415,37416). It can be
covered in either direction under the pair test, which still forces
no remaining edge.

At 1373 allowing paths from forced cycles gives minimal obstructions
of orders four and five on the same cofactor interval. In the
order-five case 7,200 orientations pass the order-four test, with
zero passing the next test. The tests refer to the indicated
subsystems. The larger examples omit additional physical clauses.
I separately ran the bitset search on all selected clauses and on
single-clause deletions during development. The packaged checker
uses local witnesses to make the deletion tests fast.

**Mathematical blocker.** These examples do not extend the finite
range or meet [Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1).
A cycle with fixed cofactor data and a nonidentity affine return
map determines its starting prime. Even if every return map is the
identity, bounded heights force every row empty at sufficiently
large scales by the [mandatory omission bound](proofs/mandatory.md).
The four-cycle example has only identity returns, so this affine
condition by itself cannot imply pair sufficiency. The order bound
decides an existing component. It does not force any component to
be inconsistent for each remaining span. **#287 remains open.**

**Next step.** For cycles with identity return maps, normalize the
slopes of the affine row variables so adjacent sites have identical
slopes. The differences of the row intercepts divided by their
slopes are then signed reciprocals of the common site slopes.
Classify the resulting short reciprocal identities for sites above
the minimum guaranteed by integration. Test whether the identities
force coincidences among possible pins or constrain the number of
cycles that can deliver independent requests as the heights grow.

**Adversarial review.** A separate Codex reviewer independently
factored the sites, computed row projections, and checked all four
contradictions plus feasibility after each of 409 clause deletions
and 392 row deletions. The reviewer also enumerated all $2^{16}$
orientations after restoring the extra rank-three adjacency. Of
these, 180 passed the pair test with the extra request at 1559 and
40 passed with it at 1069. Every core direction was possible. None
passed the exact test. I clarified the certificate locations and
which checks use the second solver. The revised version passed
review with no open objection. This is AI review. External review
is separate.

## 2026-12-22 · Simultaneous request submission

The [public revision f9aa56e](https://github.com/davidautentico/erdos_problems_from_jaen/tree/f9aa56e81fe35723f3181f829b09d41d911071d8/problems/287)
matched the proof, checker, certificate data and both Markdown
indexes byte for byte. Erdős Problem a Day acknowledged partial
submission `q464jm` signed David Rosa for email review only.
It covers the order bound, the local counting polynomial, the
minimal examples and the test with all adjacencies on the 65 rows.
It reports the use of AI and the remaining mathematical gap.
External review is pending.

## 2026-12-23 · Reciprocal identities on short cycles

[Proof](proofs/cycle-identities.md) · [Checker](code/cycle_identities.py)

I followed the affine return calculation from the
[forbidden-set note](proofs/forbidden.md#5-a-restriction-on-extending-these-examples).
For identity returns the normalized row intercepts differ by
signed reciprocals of the common edge slopes. The proof gives
the two neighboring sites in a triangle, excludes equal opposite
slopes in a quadrilateral above $M/e+1$, and determines the two
middle edges whenever a quadrilateral requests a site twice.

**Failure of a local shortcut.** The identities allow several
cycles to make independent demands. I searched for a site $x$
whose neighbors led through pair conflicts to a common fourth
row, testing the product of cofactor ratios around each cycle.
I then followed conflicts to a common recipient prime. An initial
search with lower endpoint $0.37M$ left no possible starting
point for a representation of one. Lowering it to $M/3$ gave
additional cofactors and destroyed one of the conflicts. Varying
the upper endpoint and reselecting auxiliary primes recovered both
at $M=32100$. In the final example all 38 clauses lie within the
guaranteed span if the maximum is in $[31911,32100]$. The modular
calculation allows all multiples from 10700 to 32100. These two
quadrilaterals require cofactors 16 and 20 at 1511, which cannot
occur together with 12 and 14. This illustrates the mechanism
inside the [finite range](proofs/mandatory.md).

**Counting argument.** For a path relation $By=Ax+C$, closing
through another prime gives an exact factorization with signed
product $AB$ up to sign. I first considered bounding the divisor
count separately on every path. The factor $AB$ grows exponentially
in the path length, so that bound deteriorates too quickly.
Instead I summed the divisor weights over the integer solutions
of the tree equations by applying Hölder in opposite directions
on each edge. A closing neighbor costs one further prime condition
in [Rudnick's arithmetic large sieve, Theorem 2.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/LargeSieve1.pdf#page=2).
Its cofactor on the new prime need not be enumerated.

For $L=\log M$ and prime heights at most $L(\log L)^2$, each of
$t$ closing vertices saves a power of $L$, up to a total loss
$L^\eta$, on the indicated trees of size at most
$c(t,\eta)\log L/\log\log L$. This includes the prime band of
[the fixed-row reduction](proofs/closure.md#7-a-shorter-cutoff-at-the-entropy-scale).
Marking the short connected rank-two subgraphs costs
$O_\eta(M/L^{4-\eta})$ edges. A breadth-first tree proves that
these contain every edge of any minimal contradiction of small
ambient diameter after propagation. Separately, apart from
$O_{t,\eta}(M/L^{t+2-\eta})$ possible centers, the cycle rank
in balls of the stated radius is bounded by $200t^2$.

**Reproduction.** The checker verifies each clause deletion by
an independent modular search and checks the formulas in two
complete finite graphs on the specified prime and site ranges.
At $(M,H_0)=(10^6,20)$ and $(4\cdot10^6,30)$ the graphs have
2,276 and 12,240 triangles and quadrilaterals respectively.
With a size limit of five the rank-two marking selects 2,612
and 17,566 edges respectively. This is a finite test of the
construction. The asymptotic proof does not extrapolate these
counts.

**Blocker.** The estimate does not supply a lower bound of even
one inconsistent family per maximum. Also, a graph with two long
cycles meeting at one vertex can have every small ball a tree
and still be inconsistent when every row can take only one edge.
This abstract example rules out inferring consistency from local
tests alone. Whether the actual zero residues can sustain such
long conflicts uniformly is unresolved. The gap between the finite
certificates and [Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1)
remains. **#287 is open.**

**Next step.** Split each row into groups of contacts linked by
minimal forbidden sets after pinning. Distinct groups can be
handled separately because every forbidden set is contained in
one group. On a long path in this refined graph, first study
rows that forbid their two path sites together but allow each
separately. Count primes admitting strings of such pairs after
pins from short forced-empty rows. Compare their length with
the localization radius and test whether a longer minimal
contradiction can instead use rows whose forbidden sets all
have size at least three. In that case the minimum degree grows
and a small ball of low cycle rank has to expand rapidly.

**Adversarial review.** A separate Codex reviewer checked the
tree count, the sieve with a growing number of forms, the local
graph arguments and the reciprocal formulas. I made the range
of starting points and the propagation assumption explicit in
Section 1. Independent row enumeration confirmed the contradiction
and feasibility after all 38 single deletions. The reviewer
recounted the short cycles via common neighbors and the rank-two
configurations via disjoint paths. The latter counts by type
(two triangles sharing a vertex, then path lengths 1/2/2,
1/2/3 and 2/2/2) were 310, 92, 342, 30 and 2653, 574, 2517, 243.
The revised argument and finite checks passed with no open
objection. This is AI review.

## 2026-12-23 · Reciprocal cycle submission

The [public revision c323473](https://github.com/davidautentico/erdos_problems_from_jaen/tree/c323473cea8a2f7c8d2c4aa150decb7d0d7e68bc/problems/287)
matched the proof, checker, README and research log byte for byte.
Erdős Problem a Day acknowledged partial submission `4hzyfd`
signed David Rosa for email review only. It covers the counting
theorem, marking argument, two quadrilaterals and finite checks.
It discloses AI development and review and the unresolved
mathematical gap. External review is pending.

## 2026-12-23 · Incompatible inclusions on long paths

[Proof](proofs/propagation.md) · [Checker](code/propagation.py) · [Certificate](code/propagation.txt)

**Approach.** With pins fixed, the components of the hypergraph
of minimal forbidden sets separate the inclusion tests exactly.
At a row with two incident requests, the row can take both or it
transmits a forced inclusion. A chain of transmitting rows reduces
to a single clause on its two outside sites. I measured the minimum
number of sites that must change to pass from a solution containing
one contact to a solution containing the other. The same test applies
to a higher order forbidden set by pinning all but two of its sites.

**Arithmetic.** Write $L=\log M$, $u=\log L$, $H=L u^2$. For the
unresolved prime rows in the [fixed-row reduction](proofs/closure.md)
a change of at most five sites gives a signed rational identity
when $M$ is sufficiently large. I used relative gcds as in the
literature on [adding fractions](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/plms.70068).
Listing the full denominator data with just one pair factor
omitted loses too much at five terms. Instead I projected to the
two contacts, counted large common divisors directly and recovered
two other pair factors by a bilinear equation. The determinant
cannot vanish because no proper subsum vanishes. The resulting
bound on possible ordered contact pairs is $H^{2-1/22+o(1)}$.
Through 60, the separate finite enumeration gives 598 unordered
pairs in 1,098 identities.

**From pairs to paths.** A small set of possible contact pairs
can have individual cofactors with many partners. When an incoming
cofactor has many partners I charged the saving to the preceding
edge. Otherwise I used the next edge, controlling sites having too
many small divisors by moments. The [arithmetic large sieve](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/LargeSieve1.pdf#page=2)
is applied to whole intervals of tree parameters. Truncating those
intervals first would need a separate justification.

In the resulting prime graph $M/H\le p\le2M/L$, at most
$O_\eta(M/L^{2+1/22-\eta})$ rows have a pair of the indicated
arithmetic kind. For fixed $N$, outside $O_N(M/L^N)$ centers,
a ball of radius $R=\lfloor c_N u/\log u\rfloor$ contains only
$O_N(1)$ such rows. This works simultaneously for the possible
pins, including those from short forced-empty rows. I used the
[earlier cycle bound](proofs/cycle-identities.md) to pass from
trees to balls. In a minimal contradiction reaching depth $R$
from such a center, either a chain of at least $\lfloor\sqrt R\rfloor$
degree-two rows needs at least six changes at every step, or
there are at least $2^{\Omega_N(\sqrt R)}$ vertices. With no
pair conflicts the latter bound improves to $2^{\Omega_N(R)}$.

**Search and finite test.** I enumerated possible pins from
neighbors unsupported by the neighboring row, searched subsets
retaining both individual choices and tried to join two triangles
by alternating conflicts and gap clauses. A short path alone
does not show the cost of the transitions. I filtered the search
by enumerating exact opposing choices, requiring separation of
the rational sums and at least six changed sites. I rejected
overlaps of the path and pinning rows, then reselected pins to
get every path pin from a wholly empty row. The final 55-row
path at $M=157995$ has 430 pairs of opposing witnesses. None
has equal rational sums. A single auxiliary clause on an outer
triangle row needs only a specific unsupported site. The selected
319 clauses are minimal. The additional 65 physical adjacencies
are omitted. This example lies within the checked finite range.

**Mathematical blocker.** The five-term projection argument at
six terms permits an exponent above two. More fundamentally, a
change between distinct rational values requires a multiple of
the row prime in a nonzero numerator. Even a count of every
bounded-size rational identity would miss this possibility.
The 55-row certificate shows why the latter case must be considered.
The growth alternative provides no global contradiction, and
the finite and [eventual](https://hexagonmath.org/pdf/2612.00039v1)
exclusions still do not meet. **#287 is open.**

**Next step.** For a contact pair whose opposing witnesses have
disjoint sets of rational sums, form the two lists of distinct
rational sums with one contact present and the other absent,
plus the list with both present. A conflict at zero requires a
prime dividing numerators from both first lists and none from
the third. Group rows by cofactor interval, factor out the
common contributions of pins, and count these prime divisors
of cross-list gcds. First measure how much the exclusion by the
third list saves in the transition band. Try to make the estimate
uniform over allowable pins or incorporate their neighboring
prime conditions into the tree count.

**Adversarial review.** A separate Codex reviewer found a
transcription error in the distance-eight column, now corrected
to seven rows. I added assertions for the counts and clarified
the finite scope of the distances and the chain elimination.
Independent modular DP and backtracking with exact fractions
confirmed the revised counts and rational separation. An
independent 2-SAT check confirmed all 319 single-clause deletions.
The reviewer separately enumerated the short signed identities
and checked the projection, sieve and growth arguments. No open
objection remains. This is AI review.

## 2026-12-23 · Long-path submission attempt

The [public revision 7564d01](https://github.com/davidautentico/erdos_problems_from_jaen/tree/7564d01c1edbb74979b722c56a8dee79bd0a9d6b/problems/287)
matched the proof, checker, certificate, README and research log
byte for byte. The Erdős Problem a Day form returned HTTP 400
on 23 December because the daily intake cap was reached.
There is no receipt or pending external review for this result.
The form suggested email as an alternative. A local email draft
was prepared and left unsent.

## 2026-12-23 · Common prime divisors of competing sums

[Proof](proofs/competing.md) · [Checker](code/competing.py) · [Path data](code/propagation.txt)

**Relative to the previous step.** For each pin set I built the
three lists of distinct rational sums, containing just the first
contact, just the second, or both. The lcm through the interval
clears all denominators. Intersect the prime divisors of the first
two products by gcd, remove the divisors of the last product, then
remove primes hitting the rational intersection of the first two
lists. The survivors have a conflict with distinct rational sums
for every pair of opposing witnesses.

**Finite test.** At $M=157995$, taking the 55 path templates over
all primes in their exact cofactor classes gives 1,110 trials.
The third list removes 531 of 684 simultaneous hits. Of 153
conflicts, 147 are separated. Requiring every chosen pin to
have an unsupported neighbor and both contacts to have supported
neighbors leaves 61 separated conflicts including the original
55. These filters allow unused adjacencies. As a different test,
I used each of the 357 primes once, pinned all sites forced in
one round, and tried every live unforced pair. Of 7,908 pairs,
319 conflict and 313 are separated, spread over 47 rows. The
intervals were selected from a path, so these frequencies cannot
be extrapolated.

**Distance and the role of pins.** Write $L=\log M$, $u=\log L$.
I used [Chen's terminal decomposition](https://hexagonmath.org/pdf/2611.01299v1)
to count signed differences by the number of bounded blocks
whose rational sums change. A remainder of arbitrarily small
entropy absorbs the other sites. Up to any fixed multiple of
the entropy scale, apart from $M^\epsilon$ primes, distinct
congruent rational sums must change at least $cL$ block values.
This works for all pin choices. At most $u^5$ blocks meet possible
contact and endpoint requests outside a larger exceptional set
of $o_N(M/L^N)$ primes. Comparing only the common prime divisors
of short signed differences therefore misses a whole class of
transitions.

I tried to bound the number of possible pairs with arbitrary
pins by a fixed power below two in the height. The maximum
supported subset argument in §5 disproves that bound in general.
There is a band with $\gg L^2$ separated pairs per typical row
under varying pins in a pool of $O(L)$ sites. A version with extra
background pins attains distance $\Theta(L)$. In the very same
band the actual contacts all fit inside the deletion allowance
of the mixing lemma. Free pins and pins coming from neighbors
give very different answers.

**Coverage on the actual cofactor interval.** Reserving a small
set of prime products and conditioning the remaining rational
values on a heavy pattern gives at most $p\exp(-u^{10})$ missing
residues for $s(J)\ge(1+\eta)L$, uniformly after any $u^5$
prescribed bits, with $m\le M/2$ and the same fixed height scale
outside $o_N(M/L^N)$ primes. Splitting into two sets gives full
coverage at $(2+\eta)L$. I adapted the
[Fourier majorant argument of Chen, §5](https://hexagonmath.org/pdf/2611.01291v1)
to lower this to $(2-\sigma)L$ with absolute $\sigma>0$.
His sites $w,2w$ may not fit the interval. I used $2w,3w$ from
three-site terminal blocks, changed the weights of their four
values and proved a majorant with zero atom less than one half.
At parameter $1/64$ all 192 scaled Bernstein coefficients of the
test polynomial are positive, with minimum 990208. No numerical
value of the resulting global $\sigma$ is asserted.

**Mathematical blocker.** Section 9 applies
[Chen's Theorem 6.1](https://hexagonmath.org/pdf/2611.01299v1)
to singleton sites surviving truncation. Even correlated
probability laws cannot push the two zero-atom estimates in
this proof down to entropy $(1+o(1))L$. Near coverage still
permits many holes, and the required joint residue at zero
is fixed by the pins. An average over arbitrary row targets
does not control it. The finite exclusions and
[Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1)
still leave a range without a uniform argument. **#287 remains
open.** Priority for the refinements is unconfirmed.

**Next step.** Study the set of missing residues after separating
off the small set of possible contact sites. If the joint target
is absent, every translate obtained by subtracting an optional
contact subset sum is absent from the private-site sumset.
The two single hits give occupied translates at offsets $1/a$
and $1/b$. Count these configurations of missing and occupied
translates for the actual neighbor cofactors, first by exact
bitsets on the 47 rows, then by bounding correlations of the
missing-residue indicator at those reciprocal offsets. This
targets the location of the holes left uncontrolled by §7.

**Adversarial review.** A separate Codex reviewer identified a
missing pin budget in the interpretation of the coverage result.
I restricted that inference to at most $u^5$ prescribed positions
including both contacts, specified the height range and clarified
the exceptional set. The reviewer rechecked the changes, all
proof sections and dependencies, independently recovered every
finite table entry from the path data and reproduced the Bernstein
minimum by exact interpolation. No objections remain in this AI
review. There is no claim of independent human verification.

## 2026-12-23 · Competing sums submission

The [public revision d9904bf](https://github.com/davidautentico/erdos_problems_from_jaen/tree/d9904bf454e8cca63314311645e3a9a296569d45/problems/287)
matched the proof, checker, README and research log byte for
byte. Erdős Problem a Day acknowledged partial submission
`5w6md5` signed David Rosa for email review only. It covers the
distance bound, the distinction between arbitrary and physical
pins, the interval coverage estimates, the limitation of the
majorant approach and the finite checks. The submission disclosed
AI development and review. External review is pending.

## 2026-12-23 · Missing residues at reciprocal offsets

[Proof](proofs/offsets.md) · [Checker](code/offsets.py) · [Path data](code/propagation.txt)

**Actual target.** I switched to sums of omitted cofactors. The
target is then $U=v(J)$ for the whole interval. With pins $P$,
contacts $C$ and remaining free sites $F$, let $H$ be the missing
residues of the free sums. The symmetry $H=v(F)-H$ turns the
two-point count at $2t-v(F)$ into a count of ordered pairs of
holes with sum $2t$. Its parity is exactly membership of $t$.
For the contact masks the required offsets involve
$D=v(J)+v(P)$ and signed sums of the contact reciprocals.
Failure of a request forces a whole family of simultaneous
correlation lower bounds. They are attained in a selected
three-contact test at 881.

**Experiments.** I intersected private holes with their shifts
over all optional sites and checked the result by computing
the free subset sums again. Over 7,908 pairs the number of
conflicts averaged over the row target is 293.308801 to six
decimals, truncated. The actual count is 319. In the 47 rows
previously selected for separated conflicts the corresponding
counts are 184.957879 and 318. These samples were selected
using the path and the conflicts themselves.

I searched rows with only one or two holes after releasing
all contacts except a tested pair. I then changed the starting
denominator to add or remove a forced site while preserving the
free sites and live unforced contacts. The examples at 131 and
449 give identical missing sets in each comparison, so counting
translation patterns without the pinned contribution cannot
distinguish the opposite answers at zero. These are local tests
inside the previously checked range. They use no endpoint tests.

**Arithmetic.** For $L=\log M$, $u=\log L$, use
$M/(Lu^2)\le p\le 2M/L$ and neighbors with prime at least
$M/L^2$. The [arithmetic large sieve](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/LargeSieve1.pdf)
counts rows realizing specified contact indices. Every odd prime
in a rational relation with coefficients through two must occur
in at least two cofactors. This persists on the union of all
supports. A weighted Euler product counts those unions. Varying
its exponent for long tuples avoids a loss in the tail. Distinct
contact masks give distinct sums outside $O_\eta(M/L^{4-\eta})$
rows. Even the union of the supports for the larger coefficients
has bounded size outside $o_N(M/L^N)$ rows for each fixed $N$.
The reflected positions are disjoint there except for another
negligible set. Section 4 converts the resulting bounds on missing
masks into a sufficient condition for the gap clauses by the
symmetric local lemma.

**Mathematical blocker.** The previous upper bound on the number
of holes near the entropy threshold still exceeds the number
of all the reflected contact positions. Even with the offsets
fixed, an arbitrary symmetric set can be modified on at most
$2^{|C|+1}$ positions to give any desired minimal forbidden
family when the indicated sums are distinct and separated.
All normalized correlations of order $r$ change by at most
$r2^{|C|+1}/p$. Such modifications need not be complements of
reciprocal sumsets. Estimating general symmetric sets loses
exactly that arithmetic structure. I have no estimate controlling
the needed parities uniformly at the actual offsets. The finite
tests and [Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1)
still leave a range. **#287 remains open.** Priority for these
refinements is unconfirmed.

**Next step.** Use consistency across deletions of free sites.
For every $j\in F$ the actual missing sets satisfy
$H_F=H_{F\setminus\{j\}}\cap(H_{F\setminus\{j\}}+1/j)$.
A proposed hole must persist at both predecessors for every
choice of $j$, while an occupied neighbor needs at least one
occupied predecessor. On the 47 rows, start with the actual
required and forbidden positions and measure the number of
distinct forced holes after deleting pairs and triples of free
sites in all orders. Look for an upper bound using the shared
predecessors that excludes a pattern even when the single-set
correlation bounds pass.

**Adversarial review.** A separate Codex reviewer checked the
sieve, Euler product, symmetry, local lemma and sharpness argument.
I clarified which coordinates of equal masks are counted, the
pre-orientation incidence count, the evaluation of parity and
the scope of the reduced system. The reviewer independently
rebuilt the sample from the path data and reproduced the table,
the five examples and the two exact averages. The reviewer
also tested all 168 antichains of four contacts for the abstract
construction. No objections remain in this AI review.

## 2026-12-23 · Prepared for 24 December

The [public revision ff6bcd0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/ff6bcd03cef4705e406bad71a21394c713d996d0/problems/287)
matched the proof, checker, README and research log byte for
byte. I prepared the reciprocal-offset form entry alongside
the earlier unsent long-path entry. Both private drafts were
checked against the submission fields for partial results and
email-only review. The competing sums entry already has receipt
`5w6md5` and was left out of the queue. No entry was sent or
scheduled during this step.

## 2026-12-23 16:45:16 UTC · Website receipt for 287-propagation

The [submission form](https://erdosproblemaday.com/submit) accepted the partial result at [revision 7564d01](https://github.com/davidautentico/erdos_problems_from_jaen/tree/7564d01c1edbb74979b722c56a8dee79bd0a9d6b/problems/287) under David Rosa with AI assistance disclosed. HTTP 200 confirmed queue receipt `wpp87f`. External review is pending. This request is for private review. Do not resubmit this revision.

## 2026-12-23 · Consistency across deletions of free sites

[Proof](proofs/deletions.md) · [Checker](code/deletions.py) · [Original path](code/propagation.txt)

**Experiment.** On the 47 selected primes I took all 313
separated conflicts and propagated the joint failure across
every deletion of up to three private sites. Each forward path
gives the same set of forced holes. A backward sweep can force
extra holes, which must be propagated forward again. The least
reflected solution increased the root count for 289 conflicts,
from a total of 234,864 to 470,533. The checker verifies each
forced set against actual modular subset sums.

For 1,281 joint successes I tried falsely declaring a conflict
while retaining the single requests. At depth one 213 passed
the forward checks on zero occupancy, the two single hits and
the true hole counts as upper bounds. After closure 73 passed.
At depth two the corresponding counts are eight and four. At
depth three forward propagation alone eliminates all of them.
At $p=3719$ the false pair 32, 38 forces the entire field to
be missing after six productive backward sweeps at depth one.

**Trying the opposite bound.** With $g$ sites left there can be
at most $2^g$ occupied residues. At an occupied position each
direction must permit a move in one of its two signs. If all
signed combinations are distinct with one distinguished
coordinate restricted to zero or one, the number of different
endpoints saturates this cap. Changing the first direction
shows that the positive paths are forced. Reflection supplies
the other half. Of the 47 private sets, one is empty and 45
meet this test directly. At 4073 deleting 14 leaves a passing
set with distinguished cofactor 34. Thus two levels determine
every private sumset here, independently of the supplied true
hole counts.

**Why the finite result stalls.** I tried forcing a small
reflected set of holes and all its predecessors by translating
by sums of deleted sites. Coincidences can then force more holes
in a parent. Instead I used all rational translations taking
the remaining sumset into an arbitrary excluded subset of the
original rational values. These translations meet the required
intersection identities in every order. The
[terminal decomposition of Chen](https://hexagonmath.org/pdf/2611.01299v1)
bounds all possible translations uniformly, including the
extra ones arising from rational identities. Except at most
$M^\epsilon$ primes the relevant reductions are injective
through depth $c\log M$. Two reflected copies give the proposed
hole sets of size at most $M^\epsilon$. They respect all short
sums and their complements. They can still reject any chosen
pair while accepting its individual requests.

In a band where [interval mixing](proofs/rows.md#2-a-deletion-resistant-interval-of-cofactors)
guarantees the requests, the number of deletion levels needed
to force the correct answer by the stated rules is of order
$\log M$. For the upper bound a set of $O(\log M)$ positions
can correct any target. The lower bound is specific to the
information used by the test. A small independent example at
prime 1409 has full coverage through three levels on cofactors
1 through 18. An alternative family still forbids joint
inclusion of 13 and 17 on exactly the same deletion graph.

**Mathematical blocker.** The subset cap is vacuous for the
large private sets. Even the distinct-rational-value cap does
not fix the ambiguity above entropy $(1+\eta)\log M$. Local
consistency of the Boolean occupancy sets cannot by itself
settle which prescribed residues are absent there. This does
not resolve the interval between the finite checks and
[Peng's eventual exclusion](https://hexagonmath.org/pdf/2612.00039v1).
**#287 remains open.** Priority for these results is unconfirmed.

**Next step.** Replace occupancy by nonnegative integer counts
$N_A(x)$ of subsets representing each residue after deleting
$A$. Require total mass $2^{|J|-|A|}$, reflection, and
$N_A(x)=N_{A+j}(x)+N_{A+j}(x-1/j)$ on every edge. For odd
$p$, twice the child count is the alternating sum of the $p$
parent counts around that direction starting at $x$ and stepping
by $-1/j$. Thus an assumed zero imposes simultaneous exact
equalities on the parent. First test whether the proposed
depth-three family at 1409 admits any such count assignment
with exactly those zeros. Look for an explicit certificate
of infeasibility or a construction that lifts the ambiguity
to multiplicities.

**Adversarial review.** A separate Codex reviewer identified a
scope error in the counting paragraph. I restricted it to actual
rows with $p\le M$ and clarified the depth consumed by background
pins. I also specified least reflected solutions and moved an
update out of an assertion. The reviewer rechecked the revisions,
the terminal decomposition and mixing inputs, independently
reproduced both finite tables, and verified the signed counts
including 486 distinct expressions at 4073 after deleting 14.
The independent check at 1409 tested all 7,177 prescriptions.
Exactly the 33 requiring both 13 and 17 failed in the proposed
family. No objections remain in this AI review.

## 2026-12-23 · Deletion review draft

The [public revision aab3ce3](https://github.com/davidautentico/erdos_problems_from_jaen/tree/aab3ce389590f817a3373779f74b11da1acc9252/problems/287)
matched the proof, checker, README and research log byte for
byte. I prepared the partial-result draft for 24 December and
checked it against the review form alongside the reciprocal-offset
draft. Both are set up for email-only review. The propagation
receipt `wpp87f` is excluded from the pending drafts. I did not
send or schedule either entry.

## 2026-12-23 · Submission retry

The [submission form](https://erdosproblemaday.com/submit) accepted the
[reciprocal-offset result at ff6bcd0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/ff6bcd03cef4705e406bad71a21394c713d996d0/problems/287)
at 17:06:17 UTC as a partial result signed David Rosa with AI
assistance disclosed. The private review receipt is `yp3paj`.
At 17:06:25 UTC the [site-deletion result at aab3ce3](https://github.com/davidautentico/erdos_problems_from_jaen/tree/aab3ce389590f817a3373779f74b11da1acc9252/problems/287)
received an explicit HTTP 400 rejection at the shared hourly
limit. There is no receipt for the latter attempt.

## 2026-12-23 · Integer representation counts across deletions

**Question.** Can the false conflict at 1409 from the
[Boolean deletion test](proofs/deletions.md) survive integer
multiplicities? Can a row still give a wrong answer about a
pair when one required site is pinned?

**Results.** The [count proof](proofs/counts.md) answers the
first question negatively for the proposed support, even
over the reals. Four deletion equations telescope along sites
16, 8, 4 and 2. Reflection closes the chain. A missing joint
residue at 13 and 17 forces eight extra holes, including
$1/7+1/9+1/15$ at the child deleting 16. Thus even allowing
other holes cannot save the conflict when all three-term sums
must be occupied. The row is unchanged on moving the maximum
from $18p$ to $18p+1$ to avoid an endpoint pin.

**What failed.** At order two the enlarged set of holes has
an exact rational lift. Floating projections suggested the
candidate. The [705 signed coefficients](code/counts.txt)
give an integer verification after clearing a common denominator.
This leaves the question of an integral lift at that lower
order open. The example fails if the true counts at zero
for the root and both singletons are supplied. More generally
at 1409 the 800 triples avoiding at least one member of a given
pair give rank 704 modulo two, for every pair. Five low bits of
their true zero counts fix the table. Computing these data
already calls for information about the actual representations.

**Integer obstructions.** At 23, a gap-forced pin gives an
impossible pair accepted by positive integer counts. At 331,
an endpoint pin gives a feasible pair rejected despite 34
actual representations. Counting short subsets and complements
separately catches both first attempts. A half-integer repair
at 331 preserves all four holes. To test integer repairs, I
searched the signed kernels of Section 1. An exploratory
filter mistakenly used the first alternative's deficit in
place of the true slack. Recomputing the bound directly gives
$32-5=27$ at zero after deleting 4, 6, 11. The corrected
enumeration matches 1,426,939 quadruples at the target. Just
two survive [83 necessary inequalities](code/weight_bound.txt).
Both meet all order-three multiplicity bounds. They achieve
the minimum possible kernel norm nine. One has only the
target hole and its reflection.

**General results.** In the band of the
[interval mixing lemma](proofs/rows.md#2-a-deletion-resistant-interval-of-cofactors)
a pigeonhole argument on sparse symmetric perturbations gives
many integer tables agreeing on every tested prescription.
This changes counts away from the prescribed entries while
keeping all supports full. Separating by exact subset size
instead makes one deletion level sufficient by polynomial
divisibility at each frequency. With sizes modulo $q$, depth
$d$ and mandatory multiplicities through size $r$ and its
complement, $q+2r+d\ge n$ suffices for a row of $n$ sites.

**Reproduction.** Run both commands from the repository root.

```sh
python3 -B problems/287/code/counts.py
python3 -B problems/287/code/weight_bound.py
```

**Mathematical blocker.** The order-three integer test with
multiplicity bounds admits opposite answers on the same pair
at 331. Exact size data remove that ambiguity, yet recovering
the true table does not estimate which neighboring rows must
omit adjacent sites as the maximum varies. The finite examples
are already excluded globally. No bridge between the
[finite certificate](proofs/mandatory.md#finite-certificate)
and [Peng's eventual exclusion](https://hexagonmath.org/pdf/2612.00039v1)
has been obtained. #287 remains open. Priority is unconfirmed.

**Next step.** At 331 with $d=r=3$, test whether the two
minimum-norm alternatives admit separate even and odd counts.
At $z=-1$ an edge becomes a first difference, so a child is
determined up to a constant by cyclic summation. Its total
fixes the constant. Require the signed difference to have the
same parity as the total count and absolute value bounded by
it after subtracting known short contributions. Determine
which moduli between two and seven force the true joint
answer without assuming a norm bound.

**Adversarial review.** An independent Codex reviewer raised
the endpoint issue at 1409, then rechecked the unpinned
formulation and the equal-mass argument at 23. The reviewer
independently verified the rational and integer certificates,
the binary ranks, the half-integer scaling and the two
survivors by reversing the enumeration. They also checked
the use of interval mixing and the size argument, including
the boundary $q+2r+d=n$. No objections remain in this AI
review.

## 2026-12-23 · Publication and private review queue

All seven public files in [revision c9248a8](https://github.com/davidautentico/erdos_problems_from_jaen/tree/c9248a890e5e717a52c5dff445e269aa29c58321/problems/287)
matched the reviewed local files byte for byte. I added the
integer-count result to the existing private form queue with
the two checker commands, the pinned proof and AI disclosure.
The site-deletion draft remains ahead of it. Neither has a
receipt. The next queue run begins 24 December at 01:30
Madrid time, subject to earlier entries and intake limits.
The accepted reciprocal-offset revision is excluded from
retries.

## 2026-12-23 · Private review receipts

The form returned its hourly limit at 17:38:54 UTC. After the
window advanced it accepted both pending #287 partial results
under David Rosa with AI assistance disclosed. These are private
review receipts. Neither is a verdict.

| UTC | Topic | Public revision | Receipt |
| --- | --- | --- | --- |
| 17:45:25 | Consistency across deletions | [aab3ce3](https://github.com/davidautentico/erdos_problems_from_jaen/tree/aab3ce389590f817a3373779f74b11da1acc9252/problems/287) | `nnfv62` |
| 17:45:32 | Integer representation counts | [c9248a8](https://github.com/davidautentico/erdos_problems_from_jaen/tree/c9248a890e5e717a52c5dff445e269aa29c58321/problems/287) | `kafugn` |

## 2026-12-23 · Even and odd representation counts

**Task.** Split both norm-nine alternatives at prime 331 by
parity and test other size moduli. The [new proof](proofs/size-classes.md)
uses depth three. Here order $r$ means counting every subset
of size at most $r$ and each complement, with multiplicity.
At $B=\{2,9,14\}$ a positive answer requires residue 241.
Exactly 34 genuine subsets of the remaining row work.

**Finite results.** For the test with order three, the least
modulus forcing the true answer over the rationals is seven.
The [six certificates](code/size_classes.txt) cover separate
moduli from two through six, including both fixed ordinary
tables for parity. The upper bound follows from the earlier
[size recovery theorem](proofs/counts.md#6-recording-subset-sizes).
This leaves open the effect of requiring different moduli to
share a common projection.

**Where integrality matters.** Each signed table is determined
by one vector on $B$. Exchanging a deleted site amounts to a
cyclic window sum. At $B$ alone the numbers of vectors allowed
by the two ordinary tables have 216 and 211 digits. A direct
use of the ordinary kernel on the signed counts violates
nonnegativity. Even allowing real signed kernels, an integer
split at order three would require norm greater than 13.
A polynomial congruence bounds the cost of fractional
coefficients. The remaining small kernels number 10,528 per
table and all fail at $B$.

**Experiments and certificates.** I used floating projections
and exact corrections to find the rational certificates.
For integral vectors I reduced a basis for the transported
differences with weights reflecting the available slack,
then tested integer choices near the real solution. Uniform
weights gave many violations. Reweighting and keeping
several choices during rounding gave the [four vectors](code/exchange.txt).
The first two satisfy all order-three inequalities through two
exchanges from $B$, including all 274 triples that meet $B$.
Their forced extensions fail at 63 and 70 triples disjoint
from $B$. The last two satisfy the full integer parity test
at order two. At order three they miss by one in 22 and
eight entries respectively, on ten and four triples.
The search supplies witnesses. Exhaustion is claimed only
in the bounded-norm argument.

**Analytic results.** The recovery threshold $q+2r+d\ge n$
is sharp for full prime rows in the range of §5. For the
much shorter rows near the entropy scale in §6, I extended
the [interval argument](proofs/rows.md#2-a-deletion-resistant-interval-of-cofactors)
to exact central subset sizes. A bias matching the requested
size keeps its probability large enough for conditioning.
Pairs of cofactors $2i,3i$ disjoint from the other three blocks
control the size frequency. This yields the same sharp
integer threshold in the stated range of §6. Even the count
at a specified residue can vary. All supports stay full there.

**Reproduction.** These programs use exact arithmetic and
the Python standard library.

```sh
python3 -B problems/287/code/weight_bound.py
python3 -B problems/287/code/size_classes.py
python3 -B problems/287/code/exchange.py
```

**Mathematical blocker.** The single-modulus linear conditions
at 331 allow a false conflict through modulus six. The order-three
integer parity problem still requires simultaneous inequalities
on the disjoint triples. No argument here eliminates all signed
kernels of larger norm or produces a full order-three integer
split. In the large rows the new estimate makes feasible
requests abundant, leaving the exceptional primes and shorter
rows uncontrolled. It gives no uniform adjacent omission across
the gap between the finite checks and
[Peng's finite reduction](https://hexagonmath.org/pdf/2612.00039v1).
#287 remains open. Priority for these results is unconfirmed.

**Next step.** Add the signed moment conditions (M) in §3.
At 331 the four displayed vectors have nonzero first moments.
All signed moments through degree 12 vanish modulo 331 for
true counts. This is equivalent to an integer signed kernel.
Use the antisymmetry about 141 to impose the six odd centered
moments modulo 331 on the single vector at $B$. Then test
whether the remaining interval constraints admit an integral
solution for either ordinary table without a norm bound.
Keep this strengthened test distinct from the original parity
test.

**Adversarial review.** A separate Codex reviewer independently
enumerated true subsets and reproduced all six rational
certificates and the signed-kernel count. They recovered
the four integer tables by inverting differences from the
root and checked the 1,936 edges per table. They verified
the moment criterion, the dense-row estimates and the inputs
and conditioning in §6. I clarified true support in §5 and
the single-modulus scope, and made the checker verify the
ordinary lower bounds before counting individual deficits.
No objections remain in this AI review.

## 2026-12-23 · Parity and exact-size submission attempt

The seven files at [revision a4472a7](https://github.com/davidautentico/erdos_problems_from_jaen/tree/a4472a72f9d66ab86d80b37ae2998ae4329e4225/problems/287)
matched the public copies byte for byte. All three checkers
passed from a clean Git export. At 18:06:33 UTC the review
form explicitly rejected the new partial result at the shared
hourly limit. There is no receipt for this attempt. I added
the private submission to the existing queue, whose next run
begins 24 December at 01:30 Madrid time, subject to earlier
entries and intake limits. The two accepted entries above
are excluded from retries.

## 2026-12-23 · Signed moments and false answers in both directions

**Status.** The [joint request theorem](proofs/requests.md) proves
a limitation on this approach to #287. Even the full system of
integer parity counts, deletion equations and signed moments (M)
can give the wrong answer in either direction. The examples use
actual intervals of cofactors, with first denominator asymptotic
to one quarter of the maximum. They concern necessary local tests.
They do not construct adjacent omissions forcing the requests,
or a representation of one. The gap between finite exclusion
and eventual exclusion remains open. Priority is unconfirmed.

**What happened at 331.** I imposed the six odd centered moments
at $B=\{2,9,14\}$ for both minimum ordinary kernels and used
integer signed kernels, as proposed above. The
[discrepancy bound](proofs/moments.md#2-distribution-at-a-single-node)
shows that every six-vector occurs locally even with any eleven
reflected pairs fixed. The Fourier proof reserves twelve pairs for
Cauchy–Schwarz and bounds the rest using root counts for an odd
polynomial. This controls the local choices alone.

I scaled the transported linear forms by their available slack,
reduced the lattice basis and searched near the center with a
bounded list of candidates. I also reweighted the tight constraints
and restricted the search to triples containing a particular pin.
These runs gave no proof of full feasibility or infeasibility.
The [two exact witnesses](code/moments.txt) work through all single
exchanges and their ancestors. For the other nodes, the respective
failures include 310 and 309 triples. The full fixed-table question
with (M) at 331 is still open. Adding the **ordinary** second moment
kills both examples. This led to testing much stronger moment data
and varying the ordinary counts too.

**Moving beyond the fixed examples.** The
[lattice count](proofs/moments.md#4-counting-tables-with-all-moments-prescribed)
determines the leading log number of compatible tables in the
entropy band even with every power moment modulo $p^k$ and exact
counts on all requests. The proof uses the geometric mean of the
largest Fourier multiplier under deletions. This ambiguity alone
does not change any request.

The [new construction](proofs/requests.md) instead starts at one
deepest node, rounds while controlling the residues of both classes,
then transports to all other nodes. It uses the short-row and
interval mixing estimates of [rows.md](proofs/rows.md) and the
parity reduction of [size-classes.md](proofs/size-classes.md).

* For almost all primes in the specified short band, every
  nonempty inclusion fails in truth. The rounded tables accept
  everything. For depth $d=o(W)$ and the given mandatory range
  the required exponent of precision for any specified nonempty
  inclusion is asymptotic to $n\log2/\log p$.
* For longer rows two frequencies nearly cancel the factors at
  the deleted sites. This allows a reflected pair of zeros at
  one node while the other deepest nodes stay close to uniform.
  Every moment through degree $p-2$ is correct modulo $p$ in
  each class. Exactly one prescription at zero gets the wrong
  answer. At 449 that request has 153,050,003 true completions.

**Verification.** Run the two commands from repository root

~~~sh
python3 -B problems/287/code/moments.py
python3 -B problems/287/code/moment_holes.py
~~~

One independent Codex reviewer rechecked all 697 nodes at 331,
the discrepancy inequalities and the lattice argument. I made the
reciprocal-weight hypothesis explicit in the asymptotic application.
A second reviewer identified the sum obstruction to my original
choice of small first denominators. I moved both constructions
to starts near one quarter of the maximum, checked the prime and
frequency bounds again and included mixed prescriptions. The
reviewer checked these revisions, the precision threshold and
the input estimates, then independently reproduced the example
at 449 by splitting into two halves of 18 sites and verifying
every exchange. No objections remain in these AI reviews.

**Next step.** Study ordinary Fourier magnitudes on a selected
set of frequencies as an additional test. At one node the ratio
of proposed to true ordinary Fourier transforms is the transform
of the common integer kernel $g$ of [counts.md](proofs/counts.md).
No true factor vanishes. Bounds by one on the magnitudes of
*all* these ratios force $\sum_x g(x)^2\le1$ by Parseval, hence
$g=\delta_0$ by integrality, symmetry and mass. Determine whether
bounds on a small set chosen from the row before specifying the
request can force support at zero. Start at 449 with the two
frequencies in §4 and vary the choice of odd multiplier. A proof
must control the unchecked frequencies or exhibit another way
to move the hole.

**Pending form.** The parity and exact-size note at a4472a7
was explicitly rejected again at the shared hourly limit at
18:14:53 and 18:26:37 UTC. Neither attempt generated a receipt.
Previously confirmed submissions were left untouched.

## 2026-12-23 · Signed moment publication and form status

All seven files in [revision 573d54f](https://github.com/davidautentico/erdos_problems_from_jaen/tree/573d54f5d20c512bf2bb2a0ccee3a6fe9ae39afd/problems/287)
matched the public copies byte for byte. Both checkers passed
from a clean export. The new private submission combines the
two notes in this revision. It is separate from the earlier
parity and exact-size submission at a4472a7.

At the next check, five other submissions had received receipts
at 19:38 UTC, filling the shared hourly quota again. No additional
POST was made against that known limit. Neither #287 note has
a receipt. Both are in the existing private queue for the run
beginning 24 December at 01:30 Madrid time, subject to prior
entries and intake limits.

## 2026-12-23 · Selected Fourier magnitudes

**Status.** The [frequency selection theorem](proofs/fourier.md)
gives a mathematical obstruction to using selected Fourier
magnitudes to decide joint requests. It covers both ordinary
and signed counts and both directions of error. The choices of
frequencies may depend on the row. The theorem concerns checking
a preselected set. It does not bound an adaptive calculation
that uses other information about the counts.

**At 449.** I tried the two suggested frequencies 24 and 72.
They detect the [original profile](proofs/requests.md#4-a-finite-check-at-449),
whose nonconstant terms occur at these frequencies. Scanning
odd multipliers did not give a replacement with the same simple
bounds on the two exchange multipliers. I switched to a linear
combination of modes and added the violated positivity constraints
after each numerical solve. Enforcing the target hole alone
produced large deficits on other nodes. A search using 60 modes
and blocking the first 25 odd multipliers stalled with a worst
deficit exceeding the mean. This gives no infeasibility proof.

For ten blocked pairs the linear program converged in 14 rounds.
Rounding on reflected pairs and adjusting the center leaves
Fourier errors. I used integer changes on 32 pairs with center
compensation to reduce them. The [new certificate](code/fourier.txt)
passes the ten ordinary bounds, with the largest ratio below
0.45. Just the request for both 16 and 48 is answered incorrectly
among 2,889 prescriptions at zero. All 742 nodes and 1,444 edges
pass the integer tests with moments through degree 447. The
smallest positive class count is 2,277,238. This finite calculation
does not check the signed Fourier bounds of the asymptotic result.

**General results.** The [short-row estimate](proofs/fourier.md#4-short-rows-and-the-precision-threshold)
combines an algebraic norm with lattice rounding that gives
different tolerances at different frequencies. A small lattice
vector and its symmetric translates span the space needed for
rounding. The mean log estimate uses orthogonality for a truncated
series. Giving every class moment modulo $p^k$, with $k\to\infty$
and $k\log p\le(1-\epsilon)m\log2$, puts the transition at
unchecked fraction $(1+o(1))k\log p/(m\log2)$ in this band.
Above it there can be positive counts everywhere despite the
absence of any nonempty zero subset. At $k=1$ the proof leaves
a gap in the leading constant.

For [longer rows](proofs/fourier.md#5-longer-rows-and-a-linear-number-of-necessary-checks)
the earlier cubic profile could be blocked by checking its two
frequencies. I varied the requested sites over odd multiples
of primes. Their frequency intervals overlap with asymptotically
the expected density. Averaging the surviving profiles allows
one to control every exchange without independence of the new
factors. For every fixed depth and fraction below one third,
any selection of that many pairs can leave exactly one false
conflict, with all class moments through $p-2$ correct modulo
$p$. The stronger [phase and accuracy result](proofs/fourier.md#6-requiring-the-right-phase-and-high-relative-accuracy)
permits ordinary and signed ratios in $[1-2^{-m/2},1]$ at
the checked frequencies. Exact equality of even one ordinary
magnitude at a nonzero frequency would suffice for recovery.

The arguments use the [integer kernel](proofs/counts.md),
[transport and rounding](proofs/requests.md), and the entropy
and mixing estimates in [rows.md](proofs/rows.md). They leave
the finite and eventual exclusion ranges unchanged. They do
not exhibit a denominator sequence summing to one. **Erdős
#287 remains open.** Priority is unconfirmed.

**Reproduction and review.** From repository root run

~~~sh
python3 -B problems/287/code/moment_holes.py
python3 -B problems/287/code/fourier.py
~~~

The [optional numerical search](code/fourier_search.py) reproduced
the archived integers here. The proof uses the separate rational
checker. One independent Codex reviewer rederived the prime choices,
frequency overlap, rounding with fixed zeros and strengthened
relative error bound. I clarified the scope of transport and used
the reviewer's suggested frequency weights to improve the error
exponent. A second reviewer checked the short-row threshold and
independently reconstructed all counts and the ten magnitudes.
Their separate cosine bounds put the maximum ratio at 72 between
0.449877313343083 and 0.449877313343084. I strengthened the checker
to enforce the stated 0.45 bound and distinguished exact equality
from the two-sided test. No objections remain in these AI reviews.

**Next step.** Add a lower bound for the sum of squares of the
ordinary counts using equalities of rational reciprocal sums
before reduction modulo $p$. At every node, distinct rational
sums can merge modulo $p$, and the energy cannot decrease.
In the short band first sum the excess energy over primes by
counting the prime divisors of each nonzero numerator difference.
Compare with the energy lost by the uniform mixture in §6.
Then determine whether unchecked frequencies can carry enough
energy to pass this additional test while changing support.
The question is about arbitrary competing tables, beyond
excluding this particular mixture.

**Pending submissions.** At 19:43:22 UTC the form returned
HTTP 400 with the shared five-per-hour limit for the parity
and exact-size note. No receipt was issued. I stopped at that
explicit limit and left the signed moment note in the queue.

## 2026-12-23 · Fourier publication and submission status

The seven files at [revision 7125149](https://github.com/davidautentico/erdos_problems_from_jaen/tree/7125149a0c1720a6c24fd91a168126a475337cb3/problems/287)
matched the public copies byte for byte. Both exact checks
passed from a clean Git export. The optional numerical search
also reproduced the archived integers in that export.

The Fourier note is prepared for private review and follows
the parity and signed moment notes in the existing queue.
The scheduled run begins on 24 December at 01:30 Madrid time,
subject to the earlier entries and intake limits. None of these
three notes has a receipt at this check.

## 2026-12-24 · Parity and exact-size receipt

The form confirmed private review intake for
[revision a4472a7](https://github.com/davidautentico/erdos_problems_from_jaen/tree/a4472a72f9d66ab86d80b37ae2998ae4329e4225/problems/287)
at 23:58:28 UTC on 23 December (00:58:28 Madrid time on 24 December).
Receipt `pngegp` covers the parity and exact-size note.
The signed-moment follow-up hit the shared hourly limit at
23:58:35 UTC. I stopped at that explicit rejection. The signed
moment and selected Fourier notes remain pending.

## 2026-12-24 · Rational collision energies

**Status.** The [collision theorem](proofs/energy.md) gives a
genuine obstruction to this approach to #287. On almost all
primes in the short band, no nonempty zero subset exists.
Nevertheless a competing integer table can accept **every**
inclusion while passing the deletion, parity, mandatory subset,
power moment, selected Fourier and collision tests of §1 at
every node. Its collision energy can even be strictly above
the actual modular energy and within the same upper bound
relative to the rational energy. At fixed depth the construction
also works [simultaneously for nonzero offsets](proofs/energy.md#6-simultaneous-comparisons-at-nonzero-offsets)
formed from short signed lists of sites.

This is a limitation of the listed tests. It does not force any
particular request via neighboring rows. The interval between
finite and eventual exclusion remains open. Priority is unconfirmed.

**What worked and what failed.** Clearing denominators and
counting the prime divisors of each nonzero difference bounds
the total excess of modular collisions. The resulting estimate
does rule out the previous uniform mixtures for mixing weights
above the stated scale. Just choosing the mixing weight smaller
gives no guarantee when reduction creates no extra coincidences.

I tried a signed second difference to increase the sum of squares.
It produces negative counts one step outside the support. I looked
for compensating translates on small blocks, then used a whole
interval of integer weights available by rescaling reciprocal sites.
A small correction at a long shift restores positivity at all
holes. Its effect on the energy is bounded by telescoping. This
works even after a growing number of deletions. The positive
margin pays for a small uniform floor and removal of the selected
frequencies from the modified part. In rounding I weighted the
errors by the possible growth under exchanges, using its average
logarithm to allow depths up to $(\log N)/512$.

At fixed depth we can distribute the modification across disjoint
blocks of multiples of large primes. For a prescribed short
offset the rational correlations factor on every untouched block.
The gain on those blocks dominates the possible losses on the
others. This is how one table can pass all those comparisons
together. The proof uses the [entropy and spectral estimates](proofs/rows.md),
[integer transport](proofs/requests.md) and [frequency rounding](proofs/fourier.md).
It distinguishes arbitrary sets within the spectral budget from
the larger sets where a particular placement is used.

**Reproduction.** Run from repository root

~~~sh
python3 -B problems/287/code/energy.py
python3 -B problems/287/code/fourier.py
~~~

On $[4,15]$ the quarter-uniform mixture fails the collision
lower bound for all 1,033 sampled primes. The code counts the
excess at two offsets by two methods. A finite signed kernel
passes all 40,920 four-site deletions on the block $[16,48]$.
For the earlier false rejection at 449 the proposed energies
exceed even the true modular energies at all 742 nodes. These
checks do not establish the asymptotic bounds.

**Review.** Two independent Codex referees checked the proof,
including the shifted extension. I separated the parity profiles
in the rounding step, reserved half the exceptional-prime error
to give both tables the same upper bound, and included the
one-node converse argument because the earlier Fourier theorem
was stated for smaller depths. Independent calculations verified
the collision totals, every block deletion using polynomial
division, and the 449 energy ratios. No objections remain in
these AI reviews.

**Next step.** Add a support bound at every deletion node.
The number of occupied residues cannot exceed the number of
distinct rational subset sums of the remaining cofactors. This
excludes the new examples in the short band because they give
positive counts at every residue. First study the case where
the prime is injective on the rational values, using a count
of prime divisors of differences. At an edge adding site $i$,
the parent support is the union of the child support and its
translate by $1/i$. Compare simultaneous overlap constraints
from these unions with the exact factorization of the rational
support size over the disjoint prime blocks. The issue is
whether a different, sparse support can still make a nonempty
inclusion appear possible at zero.

## 2026-12-24 · Collision note publication

At [revision d1892dd](https://github.com/davidautentico/erdos_problems_from_jaen/tree/d1892dd7eff1277b1fd3d6475918c68caf1c8699/problems/287)
the four changed files and the three supporting checker files
matched the public copies byte for byte. Both commands above
passed from a clean Git export. The collision note is prepared
for private review after the two pending follow-ups on signed
moments and Fourier checks. All three are in the existing queue
for the run beginning 24 December at 01:30 Madrid time, subject
to the shared intake limits and earlier entries. The confirmed
parity submission is excluded from further attempts.
