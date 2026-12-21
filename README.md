# A product bound for Erdős problem 307

David Rosa · 21 December 2026 · computer-assisted partial result

[Problem](https://www.erdosproblems.com/307). Do finite sets of primes P,Q exist with S(P)S(Q)=1, where S denotes the sum of reciprocals?

**Claim.** Put M = 283# (product of the first 61 primes). At support size 61, the product of the support exceeds 10M. Consequently, assuming the computer-assisted exclusion of sizes below 61 in [Bonfioli, v1.78.4](https://github.com/ElVec1o/erdos307) (prop:level60closed and preceding results), each side has product greater than 2.50 × 10^59. This improves the stated 5.89 × 10^58 bound. The existence question remains open.

## Proof

Write A,B for the products of P,Q. The numerator of S(P) over A is a unit modulo each p in P, by reduction termwise. Likewise for Q. Uniqueness of reduced fractions gives S(P)=B/A and S(Q)=A/B, and the sets are disjoint. Thus for U their union and N=AB,
 
    sum_{p in U} N/p = A²+B².

In particular N/p is a nonzero square modulo p for every p in U. We use this necessary condition only at retained primes among the first 61. The contribution here is the bounded-product enumeration using simultaneous quadratic character tests. The reciprocal reduction and square conditions are not claimed as new.

Compile and run from this directory (leave assertions enabled).

    clang++ -O3 -std=c++17 sieve.cpp -o sieve
    ./sieve
    python3 check.py

The C++ search returns zero survivors. Here is why it covers the claim. Index primes from zero. A node fixes a prefix and completes it by the next k consecutive primes starting at index i. Test this completion. Every other extension omits a first index j in that block. Its child fixes the block through j-1 and starts at j+1, replacing p[j] by p[i+k] in the completion. This partitions the remaining choices and strictly increases the product.

The integer budget is an upper bound on 10M times 10^14 divided by the completion product. It starts exact and is updated by multiplying by the removed prime, dividing by the inserted prime and rounding up. Below 10^14 no extension qualifies. Descending j makes all subsequent budgets no larger. Rounding can add tests only. Budgets never increase, so all arithmetic for the update fits in 64 bits (primes below 5000). A bounds assertion checks availability of the next prime at every visited node. Counters do not control the traversal.

Bit j of mask[i] indicates a nonsquare modulo p[j], counting zero as square. XOR over the completion including its prefix gives the character of N/p[j] when p[j] is present, by multiplicativity and the zero convention. The presence mask loses exactly the omitted original primes since inserted indices are at least 61. Thus every qualifying solution triggers a survivor line.

Finally order A ≤ B. For 61 primes S(U) ≤ S(first 61) < 2.01, so B/A < 1.11 by monotonicity of x+1/x for x ≥ 1. Hence A² > 10M/1.11 > (2.50 × 10^59)². For m ≥ 62 primes, B/A ≤ S(U) ≤ m/2, so A² ≥ 2 times the m-th primorial divided by m. This increases and already suffices at 62.

The Python cross-check counts supports before the character test by independently choosing k deletions and k additions. Every added prime is at most 2830 since each replacement ratio exceeds one. Sorted pools let the best remaining completion bound each branch. The exact count can be smaller than the rounded search count.

AI disclosure. OpenAI Codex (GPT-6) developed and ran the argument and code. No personal verification by David Rosa is asserted.

Both programs count 7,496,707,398 supports at the stated precision. The final C++ output is

    7496707398 visited, 0 survivors

A separate GPT-6 agent reviewed the argument and code adversarially.

See also [Sparsity of individual members and unrestricted square conditions](cycles.md), an independent partial result for arbitrary support size.

[Removing primes and counting completions](descent.md) gives a power saving for every fixed bound on the number of primes on one side.

[Uniqueness and order of prime deletions](support.md) studies descent with arbitrary repartition of the remaining primes.

[Limits of local tests for descent](roots.md) constructs arbitrarily precise nonsolutions for which no proper divisor passes both necessary tests.

[The integer defect](defect.md) treats one exact equation and counts the supports satisfying both square conditions across all integer defects.

[Uniform bounds for exact completions](uniform.md) controls the number of tails per base in arbitrary intervals.

[Simultaneous prime removals](simultaneous.md) gives three congruence criteria for testing the zero defect under different hypotheses.
