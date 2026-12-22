# Erdős 287 · Denominator gaps in Egyptian fractions

[Problem index](../../README.md) · [Original statement](https://www.erdosproblems.com/287) · [Research log](RESEARCH.md) · [Proofs](proofs/) · [Code](code/)

[Results](#what-the-results-tell-us) · [Reproduction](#reproduction) · [Submissions and review](#submissions-and-review) · [Contribute](#contribute)

## Statement

For integers $k\ge 2$ and $1<n_1<\cdots<n_k$ satisfying
$\sum_{i=1}^k 1/n_i=1$, must $\max_{1\le i<k}(n_{i+1}-n_i)\ge 3$?
The example $(2,3,6)$ attains three.

**Open.** Write $M=n_k$. The [finite certificate](proofs/mandatory.md) covers every $M\le 2^{256}-1$, and the [asymptotic argument](proofs/packing.md) covers all sufficiently large $M$. The two ranges have yet to meet. The finite check here covers a smaller range than earlier work cited in the [research log](RESEARCH.md).

## What the results tell us

### Why missing pairs matter

Every representation starts at or below $M/e+1$. Two consecutive integers missing between the first and last denominators force a gap of at least three. The [mandatory omission test](proofs/mandatory.md) finds such pairs by ruling out multiples of certain primes.

For sufficiently large $M$, the [packing argument](proofs/packing.md) uses [Peng’s weighted estimates](https://hexagonmath.org/pdf/2612.00039v1) to force at least $CM/(\log M)^K$ disjoint missing pairs in $[M/e+1,M]$, where $C>0$ and $K=26\cdot2^{16000000}$. It also bounds the number of large prime factors left in the reduced denominator if all gaps are at most two.

### Can individually feasible changes work together?

The [sparse repair argument](proofs/sparse-repair.md) studies the narrower interval from $\lceil M/3\rceil$ to $M$. Group denominators divisible by a high power of the same prime into a **row**. To delete a site without creating a gap of three, both neighbors must stay. A lower prime-power level is **deficient** if too few candidate sites have both neighbors present.

- Under the [modular repair hypotheses](proofs/sparse-repair.md#6-removing-the-size-condition-for-modular-families), a positive proportion of candidates at each deficient level must admit both neighbors together. With the stated bounds on local changes, repairs can then be made simultaneously, regardless of the number of deficient levels.
- The [propagation theorem](proofs/sparse-repair.md#7-a-failure-propagates-through-many-high-rows) considers fixed row residues with no extra forced inclusions. If a target on the translated grid of sums is unreachable, at least $F^{2-\varepsilon}$ distinct high rows participate in the obstruction, where $F=(\log M)^a$, $0<\varepsilon<1$, $a$ is sufficiently large in terms of $\varepsilon$, and $M$ is sufficiently large. Such configurations have yet to be ruled out.

### How the earlier results fit together

| Approach | What it establishes | Remaining limitation |
| --- | --- | --- |
| [Small-prime completion](proofs/completion.md) and [square pairs](proofs/squares.md) | Compatible high powers allow small primes to be cleared under the stated tests. Adjacent high powers can obstruct completion. | Larger primes can survive in the reduced denominator. |
| [Switches](proofs/switches.md) and [pruning](proofs/pruning.md) | For large composite $M$, sums with gaps at most two approach one from both sides within $\exp(-cM^{2/3})$. | Prescribed omissions can leave prime factors that prevent equality. |
| [Mandatory omissions](proofs/mandatory.md) | For large $M$, multiples of primes above $2M/\log M$ must be absent. Compatible omissions permit approximation within $\exp(-M/(2\log^{12} M))$ on the prescribed interval. | The constructed grid misses one. [Section 1](proofs/mandatory.md#1-a-common-dilation-for-the-initial-levels) clarifies the candidate lists. |
| [Prime rows](proofs/rows.md) and [dilations](proofs/dilations.md) | Row tests control the reduced denominator. Compatible choices yield a translated grid of sums near one. | Even one missing prime can prevent exact completion. |
| [Simultaneous repairs](proofs/repairs.md) and [mixed parity](proofs/parity.md) | Allowing odd and even deletions resolves some conflicts. With only polylogarithmically many deficient levels, a further polylogarithmic set of sites suffices for the residual tests. | The number of deficient levels is uncontrolled. |

The [repair theorem](proofs/repairs.md) allows up to $M^{1/5}$ lower levels to be corrected together under its compatibility and feasibility assumptions. The [mixed-parity argument](proofs/parity.md) shows that failure after passing the high tests requires a lower level where almost all eligible sites are blocked. For odd levels the obstruction must occur on both parities. The same note gives an asymptotically sharp [density threshold for incomplete modular reciprocal sums](proofs/parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums).

## Reproduction

Run these checks from the repository root with Python 3.10 or later.

```sh
python3 -B problems/287/code/mandatory.py
python3 -B problems/287/code/sparse_repair.py
```

The [certificate checker](code/mandatory.py) reads [216 rows](code/mandatory.txt) and should finish with `All maxima through 2^256 - 1 checked`. The [repair checker](code/sparse_repair.py) compares local tests against exhaustive combinations of row solutions. At $M=42259$, eight contacts are feasible individually but at most five can be cleared together. See [the four examples](proofs/sparse-repair.md#8-what-the-finite-feasibility-tests-distinguish).

### Earlier experiments

```sh
python3 problems/287/code/check.py
python3 problems/287/code/complete.py
python3 problems/287/code/squares.py
python3 -B problems/287/code/switches.py
python3 -B problems/287/code/rows.py
python3 -B problems/287/code/row_sweep.py
python3 -B problems/287/code/dilations.py
python3 -B problems/287/code/repairs.py
python3 -B problems/287/code/parity.py
```

The [packing checks](code/check.py) include a finite tradeoff on 518,732 sets. The [switch experiment](code/switches.py) checks six sums with rational arithmetic. The [row solver](code/rows.py) includes an example where the modular test passes but equality fails. The [dilation tests](code/dilations.py) explore which lower levels can be corrected. The [repair search](code/repairs.py) finds three rows where two corrections conflict if only even deletions are allowed. Freeing one odd site resolves the conflict. The [parity checker](code/parity.py) includes a case requiring two parity changes. These experiments leave the asymptotic estimates to the proofs.

## Submissions and review

The [tracker](https://erdosproblemaday.com/problem/287) acknowledged these partial submissions on 22 December 2026. The log records receipts, with external review pending for the latest submission.

| Topic | Submitted revision | Receipt |
| --- | --- | --- |
| Disjoint pairs | [d99c9fd](https://github.com/davidautentico/erdos_problems_from_jaen/tree/d99c9fdd107eba2b83c7e0e07a92a4e8a4e4acf5/problems/287) | `3xf8tz` |
| Small primes and squares | [6a2c6c0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/6a2c6c008877bbf4d84810daf5349983e1d201c9/problems/287) | `dfgw77` |
| Switches and pruning | [1464d01](https://github.com/davidautentico/erdos_problems_from_jaen/tree/1464d0114fcc4165dc6e775ff979b7288b8d0ec2/problems/287) | `subdqu` |
| Mandatory omissions | [e236c99](https://github.com/davidautentico/erdos_problems_from_jaen/tree/e236c9992753f496bf0f59224e5abdd227da878b/problems/287) | `gvuukt` |
| Prime rows | [9165635](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9165635e8c7fefa70f0f6bc66913c3f20f9ba4eb/problems/287) | `3m5wn5` |
| Dilations | [dcfecd5](https://github.com/davidautentico/erdos_problems_from_jaen/tree/dcfecd50d4be66b640be0e6b8dd0843fe20cae5c/problems/287) | `mq5wph` |
| Simultaneous repairs | [bb87ec2](https://github.com/davidautentico/erdos_problems_from_jaen/tree/bb87ec27647aecf912617259eed375a12e554d77/problems/287) | `ses2v3` |
| Mixed parity | [84849ec](https://github.com/davidautentico/erdos_problems_from_jaen/tree/84849eccae61b3443ff7a8eb2100bd348d193eb8/problems/287) | `ushd5s` |
| Sparse repairs | [443ffe0](https://github.com/davidautentico/erdos_problems_from_jaen/tree/443ffe0a80501f6af2ca00649e20460d43f05aa6/problems/287) | `wcphz3` |

## Contribute

Start with the [remaining obstruction](proofs/sparse-repair.md#9-remaining-obstruction). For each short row segment left after the removal procedure, enumerate the choices that give the required residue. Propagate those choices across adjacent rows and compare the result with exhaustive enumeration. The $M=42259$ example is a useful test of whether the method detects conflicting choices.
