# Erdős 287 · Denominator gaps in Egyptian fractions

[Index](../../README.md) · [Statement](https://www.erdosproblems.com/287) · [Tracker](https://erdosproblemaday.com/problem/287) · [Research log](RESEARCH.md)

For integers $k\ge 2$ and $1<n_1<\cdots<n_k$ satisfying
$\sum_{i=1}^k 1/n_i=1$, must $\max_{1\le i<k}(n_{i+1}-n_i)\ge 3$?
The example $(2,3,6)$ attains three.

## Partial result

[Disjoint obstructions for sparse gaps in Egyptian fractions](proofs/packing.md)
uses the weighted estimates from [Peng, v1](https://hexagonmath.org/pdf/2612.00039v1).
For sufficiently large $M$, it gives at least $CM/(\log M)^K$ disjoint
adjacent pairs in $[M/e+1,M]$ with a distinct large prime assigned to
each entry. Here $C>0$ is fixed and $K=26\cdot 2^{16000000}$.

If the reciprocal sum is one and ends at $M$, every such pair must be
missing. More generally, if the first denominator is at most $M/e+1$
and all gaps are at most two, the reduced denominator of the sum has
at least that many distinct large prime factors. The paper gives a
tradeoff covering intermediate cases. It leaves the finite range
between known computations and the asymptotic argument unresolved.

## Reproduction

From the repository root run

```sh
python3 problems/287/code/check.py
```

Python 3.10+ suffices. The [checks](code/check.py) use rational arithmetic
for the probability margin, enumerate possible independent eight-sets
up to rotation, verify a toy fourth moment and test a finite variant of
the tradeoff on 518,732 sets. These checks do not verify the analytic
estimates. See the [log](RESEARCH.md) for the precise scope.

## Submission

[Revision d99c9fd](https://github.com/davidautentico/erdos_problems_from_jaen/tree/d99c9fdd107eba2b83c7e0e07a92a4e8a4e4acf5/problems/287)
was submitted as a partial result on 22 December 2026. Review is pending.

## Completion of the small-prime tests

The [completion theorem](proofs/completion.md) concerns the interval
from $\lceil M/3\rceil$ to $M$. For sufficiently large $M$, after
prescribing sites divisible by powers above $Y=M^{2/3}/100$ of
primes at most $Y$, separate high-power tests and the endpoint and
gap constraints suffice to clear **all** those primes from the
reduced denominator. One can even arrange a sum strictly between
$1$ and $1+2/M$. This result leaves the larger primes uncontrolled.

The [square-pair note](proofs/squares.md) shows how adjacent high
powers can prevent completion and bounds how many scales bounded
multipliers of prime squares can cover. Both proofs are independent
of Peng's estimates.

```sh
python3 problems/287/code/complete.py
python3 problems/287/code/squares.py
```

See the [research log](RESEARCH.md) for the exact witnesses, review
and remaining obstacle.

[Revision 6a2c6c0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/6a2c6c008877bbf4d84810daf5349983e1d201c9/problems/287)
was submitted separately as a partial result on 22 December 2026.
Review is pending.

## Multi-site switches and exponential approximation

The [switch proof](proofs/switches.md) constructs, for every sufficiently
large composite maximum $M$, sets starting at $\lceil M/3\rceil$ with
successive gaps at most two and reciprocal sums strictly on either side
of one, each within $\exp(-cM^{2/3})$ for an absolute $c>0$.
Deleting $pj$ and $pk$ together when $j+k=p$ changes the sum by
$1/(jk)$ while preserving cancellation at the prime $p$.

The [extension](proofs/pruning.md) accommodates prescribed omissions
with very large prime factors. It identifies an interval of primes
that still divide every reduced denominator in that construction.
The proof gives a limitation of this method. **Problem #287 remains open.**

Run the [finite experiments](code/switches.py) from the repository root.

```sh
python3 -B problems/287/code/switches.py
```

All six reconstructed sums are checked with exact rational arithmetic.
The parameters for these finite tests differ from those in the
asymptotic proofs. See the [research log](RESEARCH.md) for the results.

[Revision 1464d01](https://github.com/davidautentico/erdos_problems_from_jaen/tree/1464d0114fcc4165dc6e775ff979b7288b8d0ec2/problems/287)
was submitted as a partial result on 22 December 2026. Review is pending.

## Mandatory omissions and simultaneous corrections

The [new theorem and certificate explanation](proofs/mandatory.md)
treat primes above $2M/\log M$. For sufficiently large $M$, no
multiple of such a prime can appear if the reciprocal sum is one.
Adjacent compulsory omissions in the required span prove the gap.

For the interval from $\lceil M/3\rceil$ to $M$, if the prescribed
large-prime omissions respect adjacency and endpoints, one can retain
them and approach one on either side within
$\exp(-M/(2\log^{12} M))$. The proof constructs a grid of attainable
sums and determines which lower prime residues it can correct
simultaneously. It also proves that the constructed grid misses one.

The [exact checker](code/mandatory.py) and [216 certificate rows](code/mandatory.txt)
verify #287 for every maximum through $2^{256}-1$. This independent
check is below the previously reported finite range.

```sh
python3 -B problems/287/code/mandatory.py
```

See the [research log](RESEARCH.md) for verified scope and open cases.

[Revision e236c99](https://github.com/davidautentico/erdos_problems_from_jaen/tree/e236c9992753f496bf0f59224e5abdd227da878b/problems/287)
was submitted as a partial result on 22 December 2026. The current
[Section 1](proofs/mandatory.md#1-a-common-dilation-for-the-initial-levels)
clarifies how the candidate lists cover both residue and width sites.

## Prime rows and exact lifting

The [row reduction](proofs/rows.md) tests whether the reduced
denominator divides $D=\operatorname{lcm}(1,\ldots,\lfloor M/\log^a M\rfloor)$
for fixed $a>1$. Short rows usually force omissions. Long rows
usually let us prescribe every site adjacent to another row.
An interval estimate for random reciprocal subset sums bounds the
exceptional set. The test retains all prime powers above the cutoff.

For first denominator $\lceil M/3\rceil$ and $a>12$, Section 4
gives a sufficient condition for turning a passing assignment into
sum one. If the test passes but exact completion is impossible,
many exceptional rows must interfere with a single lower prime-power
correction. The proof does not rule this out or settle #287.

The [exact solver](code/rows.py) checks two minimal contradictions
on selected rows and a finite example where the modular test passes
but equality fails.

```sh
python3 -B problems/287/code/rows.py
python3 -B problems/287/code/row_sweep.py
```

[Revision 9165635](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9165635e8c7fefa70f0f6bc66913c3f20f9ba4eb/problems/287)
was submitted as a partial result on 22 December 2026. Review is pending.

## Varying protecting primes and dilations

The [new grid theorem](proofs/dilations.md) allows arbitrary compatible
choices on all sites that do not divide the lcm $D$ through
$V=M/\log^a M$, for any fixed $a>1$. With first denominator
$\lceil M/3\rceil$, the attainable sums near one contain a translated
grid of step $1/D_*$ with $D_*\mid D$ and $\log D_*\sim V$.
The theorem bounds the loss in log modulus and shows that failure
to reach one after passing the high tests requires a positive
fraction of the possible neighbours at one lower level to be blocked.
Even one missing prime can matter. **The full question is unresolved.**

Run the [local experiments](code/dilations.py) with Python 3.10+.

```sh
python3 -B problems/287/code/dilations.py
```

The [research log](RESEARCH.md) describes the four tests and their limits.

[Revision dcfecd5](https://github.com/davidautentico/erdos_problems_from_jaen/tree/dcfecd50d4be66b640be0e6b8dd0843fe20cae5c/problems/287)
was submitted as a partial result on 22 December 2026. Review is pending.

## Simultaneous repairs of blocked denominators

The [repair theorem](proofs/repairs.md) allows the assignments on high
prime-power rows to change. Fix a family of choices in each row so
that any combination respects the gaps and endpoints. For sufficiently
large $M$, up to $M^{1/5}$ lower prime-power levels can be repaired
together if each has sufficiently few individually impossible requests
as defined in Section 1. A failure beyond that range would require
a large graph of competing requests. Neither that graph nor a level
with many impossible requests has been excluded.

The [finite search](code/repairs.py) finds three selected prime rows
where two corrections work separately but conflict under the restriction
to even deletions in the lower rows. Freeing a single odd site resolves
the conflict. These are local modular tests. Problem #287 remains open.

```sh
python3 -B problems/287/code/repairs.py
```

[Revision bb87ec2](https://github.com/davidautentico/erdos_problems_from_jaen/tree/bb87ec27647aecf912617259eed375a12e554d77/problems/287)
was submitted as a partial result on 22 December 2026. Review is pending.

## Coordinating odd and even deletions

The [mixed-parity proof](proofs/parity.md) lets both parities use
the whole interval. Fix compatible high-site choices and endpoints
$\lceil M/3\rceil,M$. If completion fails despite passing the high
tests, some lower prime-power level has almost all eligible sites
blocked by prescribed neighbours. At odd levels this holds on both
parities simultaneously.

If at most $(\log M)^C$ levels are deficient for a fixed $C$, the
proof reduces exact completion to modular tests on a further
polylogarithmic number of sites. It also determines an asymptotically
sharp [density threshold](proofs/parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums)
for incomplete modular reciprocal subset sums. The number of
deficient levels is uncontrolled in general. **#287 remains open.**

Run the [checker](code/parity.py) for exact buffer counts, a case
requiring two parity changes and small extremal computations.

```sh
python3 -B problems/287/code/parity.py
```

[Revision 84849ec](https://github.com/davidautentico/erdos_problems_from_jaen/tree/84849eccae61b3443ff7a8eb2100bd348d193eb8/problems/287)
was submitted as a partial result on 22 December 2026. Review is pending.

## Changing high rows to repair deficient levels

The [sparse graph proof](proofs/sparse-repair.md) gives simultaneous
repairs when each deficient level has a positive proportion of
candidates whose two neighbours can be kept together. For a
polylogarithmic number of deficient levels it reaches the original
target of $2J/\sqrt{\log\log M}$ clear sites at each of them, under
the block or local change condition of Sections 1 and 5.

For modular row constraints and sufficiently large fixed $a$, the
[modular repair theorem](proofs/sparse-repair.md#6-removing-the-size-condition-for-modular-families)
removes the bound on the number of deficient levels. A separate
[obstruction theorem](proofs/sparse-repair.md#7-a-failure-propagates-through-many-high-rows)
does not assume any local repairs. Write $F=(\log M)^a$. If a
point of the translated grid cannot be reached while preserving
the modular values, at least $F^{2-\varepsilon}$ distinct high
rows must participate in the obstruction, for $a$ sufficiently
large in terms of $\varepsilon$ and then $M$ sufficiently large.
The proof does not exclude such configurations or settle #287.

The [finite checks](code/sparse_repair.py) distinguish forced
omissions, restrictions created by pinning a site and conflicts
between individually feasible repairs.

```sh
python3 -B problems/287/code/sparse_repair.py
```

[Revision 443ffe0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/443ffe0a80501f6af2ca00649e20460d43f05aa6/problems/287)
was submitted as a partial result on 22 December 2026. Review is pending.
