# Sparsity of individual members of hypothetical Erdős–Barbeau pairs

David Rosa · 21 December 2026 · partial result for [Erdős 307](https://www.erdosproblems.com/307)

Let S(P) be the sum of reciprocals of a finite set of primes. The question asks whether S(P)S(Q)=1 is possible. Let C be the set of all integers occurring as the product of either set in any such solution.

**Theorem 1.** For some absolute c > 0,

    # {n in C : n ≤ x} ≪ x exp(−c (log x)^(1/4)).

In particular the sum of 1/n over C converges, by summing on dyadic intervals. This counts individual members, a stronger sparsity assertion than counting the products of both members together. It does not imply finiteness or nonexistence.

Write D(n)=n Σ v_p(n)/p for the arithmetic derivative, including D(1)=0. We use D(uv)=uD(v)+vD(u). For A=∏P, the numerator D(A) is nonzero modulo every p dividing A. Comparing reduced fractions gives D(A)=B=∏Q and D(B)=A, with gcd(A,B)=1. Thus either member determines its partner uniquely. This reduction is classical, see [Bonfioli, v1.78.4](https://github.com/ElVec1o/erdos307), Rigidity.

### A counting lemma

Write L=log X and take X sufficiently large. Here log is natural and log₂ X = (log X)/(log 2). For H>0 and 2 ≤ y ≤ X, put δ=1/(2 log y). The count of n ≤ X whose part composed of primes ≤ y (including multiplicities) exceeds H is

    ≤ X H^(−δ) ∏_{p≤y} (1−p^(δ−1))^(−1) ≪ X H^(−δ) (log(2y))^K

for an absolute K. Indeed sum X/d over all y-smooth d > H and insert (d/H)^δ. For the last estimate p^δ ≤ √e < 2, so the log of the product is O(Σ_{p≤y} 1/p) = O(log log(3y)) by Mertens' estimate.

### A compulsory intermediate prime outside a sparse exceptional set

Count pairs with both members ≤ X. Put

    t = L^(1/4),  y = exp(t),  z = exp(t²),  w = z⁴.

Discard pairs if either member has y-smooth part greater than z^(1/4), or has no prime above w. The first exception costs ≪ X exp(−c t) by the lemma. For the second, count members ≤ √X trivially and apply the lemma with y replaced by w and H=√X to the rest. This costs ≪ √X + X exp(−t²/16) L^K. Uniqueness of partners justifies discarding pairs by counting either member.

Suppose neither member has a prime in (y,z]. Write a,b for their y-smooth parts and s(n)=D(n)/n. Then s(a)s(b)<1 since both tails are nonempty. The denominator divides ab, so

    1 − s(a)s(b) ≥ 1/(ab) ≥ z^(−1/2).

Each tail adds at most (log₂ X)/z to its sum and each full sum is ≤ log₂ X. Thus the same gap is at most 2(log₂ X)²/z, a contradiction for large X.

### Counting the remaining pairs

Orient each pair so q in (y,z] divides B and p>w divides A. Write A=dp. From D(B)=A we have B/q ≡ A mod q, hence

    d + p D(d) = B ≡ qdp (mod q²).

Since q does not divide d, the coefficient D(d)−qd must be invertible modulo q. Thus p lies in one residue class modulo q² for fixed d,q. With d ≤ X/w the number of possibilities, even allowing composite p, is at most X/(dq²)+1. Summing over d and q bounds the number of pairs by

    O(X(1+L)/y + Xz/w) ≪ X exp(−c t).

Finally any member ≤ x has partner ≤ x log₂ x. Use X=x log₂ x, count at most two members per pair and absorb the logarithm by decreasing c. This proves Theorem 1.

## A second result on the two necessary square conditions

For a solution m=AB satisfies D(m) ± 2m = (A ± B)². Bonfioli's Theorem A9 and cor:a9rate treat the squarefree case. We give an independent argument covering **all** integers.

**Theorem 2.** Up to X, apart from O(X exp(−c √log X)) exceptions, the integers for which D(m)−2m is a square are precisely r^(2r) p for primes r,p (possibly equal). For D(m)+2m the entire count is O(X exp(−c √log X)). Zero is allowed as a square. Thus on squarefree integers the latter estimate holds for either sign.

Put Y=exp(√L). The counting lemma with H=√X, together with the trivial count below √X, disposes of integers with no prime above Y. Those divisible by the square of a prime above Y number O(X/Y). Write the rest as m=ap with p>Y prime. Then

    D(m) ± 2m = a + Cp,     C = D(a) ± 2a.

If C=0 the sign must be minus and we need a square a and s(a)=2. Reduction of Σ v_r(a)/r=2 modulo each r after clearing denominators shows r divides v_r(a). For odd r the quotient must be even. The positive integer quotients sum to two and only the prime 2 can have an odd quotient. Thus a=r^(2r) for a single prime r. Conversely all these products give a square by the product rule.

Suppose C≠0. Fix a ≤ X/Y and put T=X/a, R=T^(1/3). Take the primes ℓ in (R,2R] not dividing C. Their number J is ≫ R/log R by the prime number theorem, since |C| ≤ X(2+log₂ X) has O(L) prime divisors and T≥Y. For an integer n let f_ℓ(n) indicate that a+Cn is a square modulo ℓ, including zero, minus the mean (ℓ+1)/(2ℓ). This bounded periodic function sums to zero over a period. If a+Cn is a square then Σ f_ℓ(n) ≥ J/3 for large X. For distinct primes the product of the functions has mean zero over their product period by CRT. Squaring and summing over 1 ≤ n ≤ T therefore bounds the number of successes by

    9 J^(−2) (JT + 4 J² R²) ≪ T^(2/3) log T.

Here each diagonal contributes at most T and only an incomplete period remains off diagonal. Summing over a ≤ X/Y gives O(X log X / Y^(1/3)), as required.

### Scope and provenance

The proofs use no finite exclusion results and no numerical hypothesis. The new steps proposed here are the combination of a gap in the prime factors with the partner congruence, and the large-prime reduction of the square tests including the zero coefficient families. The underlying congruence follows from the local law in [Bonfioli's paper](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex). The square test uses a standard second moment. Priority has not been independently established.

OpenAI Codex (GPT-6) developed the proofs and computational checks. No personal verification by David Rosa is asserted.

A second GPT-6 agent reviewed both arguments adversarially. From [the code directory](../code/), run `python3 test_cycles.py` for the finite consistency checks.
