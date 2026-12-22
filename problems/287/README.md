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
