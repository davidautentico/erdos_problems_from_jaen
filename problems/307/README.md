# Erdős 307 · Products of sums of reciprocals of primes

[Index](../../README.md) · [Original statement](https://www.erdosproblems.com/307) · [Research log](RESEARCH.md)

Are there two finite sets of primes $P$ and $Q$ such that

$$
\left(\sum_{p\in P}\frac{1}{p}\right)
\left(\sum_{q\in Q}\frac{1}{q}\right)=1\,?
$$

**Project status.** Open, with eight partial results submitted for review. The latest note characterizes zero defect through congruences. It remains to show that at least one must fail. The [log](RESEARCH.md#retiradas-simultáneas) explains the obstacle and next step.

## Results and submissions

| Result | Code | Submission |
| --- | --- | --- |
| [Product bound for 61 primes](proofs/product.md) | [Sieve](code/sieve.cpp) and [count](code/check.py) | `rz8zvs` |
| [Convergence and square conditions](proofs/cycles.md) | [Checks](code/test_cycles.py) | `g7c9bc` |
| [Determinant descent and counting](proofs/descent.md) | [Checks](code/test_descent.py) | `rr378k` |
| [Uniqueness of single-prime removal](proofs/support.md) | [Checks](code/test_support.py) | `ekmhug` |
| [Limits of local tests](proofs/roots.md) | [Checks](code/test_roots.py) | `v8srqs` |
| [Integer defect](proofs/defect.md) | [Checks](code/test_defect.py) | [dad5kd · UNVERIFIED](https://erdosproblemaday.com/submission/dad5kd) |
| [Uniform bound per base](proofs/uniform.md) | [Checks](code/test_uniform.py) | `h7wafj` |
| [Simultaneous removals](proofs/simultaneous.md) | [Checks](code/test_simultaneous.py) | `rp9vs2` |

## Reproduction

From the repository root, run the seven checks with Python 3.9 or later. They only use the standard library.

```sh
cd problems/307/code
for test in test_*.py; do python3 "$test" || exit 1; done
```

In the same directory, reproduce the first computation separately using C++17 and Python. Keep assertions enabled.

```sh
clang++ -O3 -std=c++17 sieve.cpp -o sieve
./sieve
python3 check.py
```

Both programs should count 7,496,707,398 sets and the sieve should leave zero candidates. The other checks illustrate individual proof steps.
