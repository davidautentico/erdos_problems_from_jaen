# Erdős 307 · Products of sums of reciprocals of primes

[Problem index](../../README.md) · [Original statement](https://www.erdosproblems.com/307) · [Research log](RESEARCH.md) · [Proofs](proofs/) · [Code](code/)

[Results](#what-the-results-tell-us) · [Reproduction](#reproduction) · [Submissions and review](#results-and-submissions) · [Contribute](#contribute)

## Statement

Are there two finite sets of primes $P$ and $Q$ such that

$$
\left(\sum_{p\in P}\frac{1}{p}\right)
\left(\sum_{q\in Q}\frac{1}{q}\right)=1\,?
$$

**Open.** The eight notes below restrict possible solutions and give equivalent tests. The central question is whether any pair passes all the required tests.

## What the results tell us

Write $A$ and $B$ for the products of the primes in $P$ and $Q$. For squarefree $n$, put $D(n)=\sum_{p\mid n} n/p$, summing over primes. The fraction $D(n)/n$ is in lowest terms. A solution therefore has disjoint prime sets and satisfies both $D(A)=B$ and $D(B)=A$.

- **Size.** The [61-prime computation](proofs/product.md) shows that if the union $P\cup Q$ has 61 primes, then $AB$ exceeds ten times the product of the first 61 primes. Assuming [Bonfioli’s exclusion of smaller unions](https://github.com/ElVec1o/erdos307), each side has product greater than $2.50\times10^{59}$.
- **Counting.** Fix coprime squarefree $a>1$ and $b\ge1$. For $A=ap$ with $p$ prime and $B=bu$, the [uniform bound](proofs/uniform.md) allows at most $27\sqrt{HJ}$ solutions when $u$ lies in an interval of length $H\ge1$ and has at most $J\ge1$ distinct prime factors. This still allows isolated solutions.
- **Testing equality.** Label the side with more primes $A$ (either side in a tie). Write $k$ for its number of prime factors. The [simultaneous removal argument](proofs/simultaneous.md) assumes $k\ge16$ and $B\le kA$, both necessary for a solution. Choose any three distinct primes $p\mid A$ outside its three largest prime factors. The product is one exactly when all three congruences $D(B)\equiv pB\pmod{D(A/p)}$ hold. If $D(A)=B$ is already known, two tests outside the largest prime suffice.

## Results and submissions

| Result | Code | Submission |
| --- | --- | --- |
| [Product bound for 61 primes](proofs/product.md) | [Sieve](code/sieve.cpp) and [count](code/check.py) | `rz8zvs` |
| [Convergence and square conditions](proofs/cycles.md) | [Checks](code/test_cycles.py) | `g7c9bc` |
| [Determinant descent and counting](proofs/descent.md) | [Checks](code/test_descent.py) | `rr378k` |
| [Uniqueness of single-prime removal](proofs/support.md) | [Checks](code/test_support.py) | `ekmhug` |
| [Limits of local tests](proofs/roots.md) | [Checks](code/test_roots.py) | `v8srqs` |
| [Near misses with one exact equation](proofs/defect.md) | [Checks](code/test_defect.py) | [dad5kd · UNVERIFIED](https://erdosproblemaday.com/submission/dad5kd) |
| [Uniform bound per base](proofs/uniform.md) | [Checks](code/test_uniform.py) | `h7wafj` |
| [Simultaneous removals](proofs/simultaneous.md) | [Checks](code/test_simultaneous.py) | `rp9vs2` |

The submission column records receipts from Erdős Problem a Day. Its [AI review of the defect note](https://erdosproblemaday.com/submission/dad5kd) checked the finite examples but left two analytic steps unverified. The note studies near misses with one equation exact. It leaves the existence of an exact pair open.

## Reproduction

From the repository root, try the [congruence checks](code/test_simultaneous.py) with Python 3.9 or later. They use only the standard library.

```sh
python3 problems/307/code/test_simultaneous.py
```

The example prints `Non-solution, passing primes: [11]`. It shows how one test can pass for a pair that fails the product equation. The final line should read `Pair, triple and residue checks passed.`

### All seven Python checks

From the repository root, run all seven scripts in the code directory.

```sh
cd problems/307/code
for test in test_*.py; do python3 "$test" || exit 1; done
```

### Separate 61-prime computation

In the same directory, reproduce the first computation separately using C++17 and Python. Keep assertions enabled.

```sh
clang++ -O3 -std=c++17 sieve.cpp -o sieve
./sieve
python3 check.py
```

Both programs should count 7,496,707,398 sets and the sieve should leave zero candidates. The other checks illustrate individual proof steps.

## Contribute

- Check the weighted linear sieve and its error terms in the [defect note](proofs/defect.md), or independently verify the convergence of the sum of inverse square roots.
- Look for a prime divisor of $D(A/p)$ at which a required congruence must fail. Check whether the proposed obstruction already follows from coprimality when $D(A)=B$.

The [research log](RESEARCH.md#retiradas-simultáneas) records earlier attempts in Spanish and the latest review in English.
