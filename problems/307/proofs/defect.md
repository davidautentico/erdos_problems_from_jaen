# One exact derivative equation and three exceptional primes in Erdős 307

David Rosa · 21 December 2026 · partial result

For squarefree n write s(n)=Σ_{p|n prime}1/p and D(n)=ns(n). In [Erdős 307](https://www.erdosproblems.com/307), reducing the two reciprocal sums gives disjoint prime sets with products A,B and D(A)=B, D(B)=A. Indeed D(n) is coprime to n. Conversely these equations suffice.

For coprime squarefree A,B the condition D(AB)=A²+B² makes

    (D(A)−B)/A = (A−D(B))/B = t

an integer by coprimality. This is [Bonfioli's pair form, prop:pairform](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex). The desired value is zero. We study what happens when the **first quotient is exactly zero** but integrality of the second is relaxed at very few primes.

## Theorem

For every ε>0 and either choice of sign there are infinitely many coprime squarefree A>B>1 such that

* D(A)=B and 0 < ±(D(B)/A−1) < ε;
* the reduced denominator of (A−D(B))/B has at most three prime factors;
* s(AB)>2, but no divisor of AB, including AB itself, is the support of a solution, even allowing arbitrary repartition.

We can require B/A arbitrarily close to one and all primes arbitrarily large. This proves two-sided accumulation with one exact equation and a restriction on the denominator of the other defect. It does **not** give a nonzero t on the integer locus, nor exclude zero there. Bonfioli gives numerical near misses in the discussion after prop:window. Here all assertions are asymptotic and unconditional.

## 1. Constructing a finite base

Let X be the first prime at which the reciprocal sum of the consecutive primes starting at a sufficiently large prime reaches one. Send that starting prime to infinity. Omit X and, if necessary, the preceding prime so the count is even. The deficit from one is positive and O(1/X) by the prime number theorem.

For the positive sign set w=0 and for the negative sign set w=X^(−8/5). If the deficit is smaller than w, first remove two more primes near X. Append pairs of primes in [X²,2X²] until the deficit is in [w,w+2/X²]. This can be done by stopping as soon as the upper endpoint is reached or crossed downwards. Each pair contributes between 1/X² and 2/X², so O(X) primes suffice. Call the product a and put c=D(a). Then a is odd, c even, gcd(a,c)=1 and log(ac)=O(X log X). Write d=1−s(a)>0.

We construct b from primes not dividing ac. By Mertens' estimate the primes in [X^(11/10),X^(16/5)] have reciprocal sum tending to log(32/11)>1. Removing divisors of ac costs O(X log X / X^(11/10))=o(1). Stop just before reaching 2−s(a). The remaining gap is at most X^(−11/10). Put H=X^(18/5). If the gap is less than 10/H, remove the last selected prime, whose reciprocal is at least X^(−16/5). Now add primes from [H,2H] until the gap δ is in [10/H,11/H]. Each step is at most 1/H, and O(H X^(−11/10)) primes suffice. The prime number theorem supplies enough even after avoiding ac.

Finally add h=15 or 16 primes, choosing the parity to make the total count in b odd. Choose each reciprocal between

    (δ+0.1/H)/h   and   (δ+0.2/H)/h.

These intervals for the primes lie inside [H,2H] with length bounded below by an absolute positive multiple of H. Thus there are enough fresh choices. With e=s(ab)−2 we obtain

    0.1/H < e < 0.2/H,      s(a)s(b)−1 = (1−d)e−d².

The latter quantity tends to zero with the prescribed sign, since d=O(X^(−2)) for the positive case and d ~ X^(−8/5) for the negative case. Every base prime is indispensable for mass two, with margin at least 0.3/H. Moreover ab itself cannot solve the problem under any partition. Both products would be odd, so each would have an odd number of prime factors by the derivative equations, whereas ab has an odd total count.

## 2. Closing the first equation

Fix this base. Set A=ap and B=a+cp=bu. Impose

    (cD(b)−ab)p ≡ −aD(b)    (mod b²).

Both coefficient and right side are units modulo b. This reduced progression ensures b divides B and uD(b)≡ap modulo b, hence gcd(u,b)=1 and D(B)≡A modulo b once u is squarefree. Also B is odd and coprime to ac, and p cannot divide B for p>a.

The sieve lemma below gives infinitely many such primes p with u squarefree, having at most three prime factors, all tending to infinity. Then D(A)=B, and the denominator claim follows by cancellation of b. We have

    D(B)/A = (s(a)+1/p)(s(b)+s(u)) → s(a)s(b).

Choose X first and then p large enough to retain the strict sign and tolerance. Also B/A=s(a)+1/p<1 eventually.

Any subset missing a base prime has mass below two for large p. For those retaining the base, each partition restricts to one of finitely many base partitions. None has reciprocal product one, including empty-side cases. The new terms have total mass tending to zero, so the positive minimum distance from one over those finitely many products persists up to a factor of two. This proves the last assertion.

## 3. Sieve lemma

Here are details to avoid assuming simultaneous primality of two linear forms. For fixed a,b,c as above and p in the indicated progression, take primes Z<p≤2Z. Sift u=(a+cp)/b. For squarefree j coprime to 2abc the condition j|u places p in a single reduced class modulo b²j by CRT. No prime dividing 2abc can divide u. The density is g(j)=1/φ(j) relative to the main term M=(Li(2Z)−Li(Z))/φ(b²).

Use the classical Bombieri–Vinogradov theorem and the [Jurkat–Richert linear sieve](https://www.math.columbia.edu/~avizeff/additive/talk_18.pdf). Set D₀=Z^0.49, z=D₀^(1/4), y=D₀^(2/3). Write V(z)=∏_{r<z}(1−g(r)) over eligible primes. Mertens gives dimension one and V(z) of order 1/log z. The lower sieve gives at least

    M V(z) ( f(4) + o(1) )

terms free of primes below z. For each eligible prime z≤r<y the upper sieve at level D₀/r bounds the sifted terms divisible by r by

    M g(r) V(z) ( F(log(D₀/r)/log z) + o(1) )

plus the remainder sum. The estimates are uniform on the compact sieve parameter range [4/3,3]. All remainder sums together are o(MV(z)) by Bombieri–Vinogradov for moduli b²j≤b²Q D₀ with Q fixed. In the upper estimates j=rj' with all prime factors of j' below z, hence no multiplicity from the outer r. For clarity, in the cited version (pp. 5–6), fix the sieve error parameter η>0 first. Mertens gives the required product bound with factor 1+η after omitting a fixed finite set of small primes from the dimension condition. Its product Q depends on η and the fixed base. The resulting level multiplier Q in the remainder sums and b² are absorbed by the exponent slack. Using actual sequence sizes instead of M or M g(r) changes each remainder sum by at most the corresponding size error times ∏_{ℓ<z}(1+g(ℓ)) ≪ log z (eligible primes). Bombieri–Vinogradov with arbitrarily large logarithmic saving absorbs this extra factor as well. Let Z tend to infinity before sending η to zero.

Give each sifted term weight

    1 − (5/4) Σ_{z≤r<y, r|u prime} (1−log r/log y).

The total weight divided by MV(z) is bounded below, up to o(1), by

    f(4) − (5/4) ∫_{1/4}^{2/3} (1−3t/2) F(4−4t) dt/t
    = (2 exp(γ)/4) [log 3 − (5/4)(log(8/3) − (1/2)log(9/4))] > 0.

Here we used prime partial summation, f(4)=2 exp(γ) log(3)/4 and F(s)=2 exp(γ)/s on [1,3]. Terms with a repeated prime contribute at most O(Z/z+√Z) to the upper bound on weight, by counting integers u=O(Z) divisible by some r² with r≥z. For squarefree u with at least four factors the sum in the weight is at least 4−log u/log y ≥ 4−3/(2·0.49)−o(1)>4/5. Thus positive weight remains on squarefree u with at most three factors. Their least prime is at least z. This finishes the proof.

OpenAI Codex (GPT-6) developed this proof. No personal verification by David Rosa is claimed.

## 4. On the exact integer locus

For comparison, let E be the squarefree N such that D(N)−2N and D(N)+2N are both integer squares. Counting **all** integer defects together gives, for some absolute c₀>0,

    # {N in E : N≤X} ≪ √X exp(−c₀ √(log X log log X)).

In particular Σ_{N in E} 1/√N converges.

Indeed E is equivalently the set where D(N)²−4N² is a square. In this direction the roots of x²−D(N)x+N² are positive integers by parity, and coprime since gcd(N,D(N))=1. Their product is square so they are squares A²,B². Hence AB=N and D(N)=A²+B², giving both individual squares and the common integer t above. The converse follows by multiplication. See also the splitting criterion credited to Bado in Bonfioli's prop:ladder.

We extend the [two-interval argument](descent.md) to all t. First count A,B≤Y with t fixed, writing L=1+log₂ Y. We have

    (s(A)−t)(s(B)+t)=1,    s(A)−t=B/A,    s(B)+t=A/B.

Both shifted sums are positive, at most 2L by adding them, so |t|≤2L. Each A determines B. If A=ap for a prime p, put c=D(a)−ta. Since B=a+cp, for every d|B the congruence

    (cD(d)−da)p ≡ −aD(d)  modulo d²

still holds: dA=dD(B)+tdB ≡ BD(d) modulo d². As the right side is a unit modulo d, p belongs to at most one class. The argument works with sides swapped and t negated, without any sign condition on c.

Let H=exp(√(log Y log log Y)) and h=H^(1/4)/(4L). For sufficiently large Y we have h>2L. For U=H or H/h, the count having p≥U and some d|B in [h,U/h] is

    ≪ Σ_{a≤Y/U} Σ_{h≤d≤U/h} (Y/(ad²)+1) ≪ YL/h.

Suppose p≥H and the first count misses the pair. Then B≥A/(2L)>H/h. The product b₀ of its primes below h is less than h, since otherwise a partial product lands in [h,h²] within the first interval. Hence B has a prime above H/h. Apply the second count with sides exchanged. If missed again, the small part a₀ of A is likewise below h, and all other primes on either side exceed H/h².

Deleting the two nonempty tails changes either shifted sum by at most Lh²/H. Since both original shifted sums are at least 1/(2L), the truncated sums stay positive. Their product is strictly below one, giving

    1/h² < 1/(a₀b₀) ≤ 1−(s(a₀)−t)(s(b₀)+t) ≤ 4L²h²/H,

impossible by the choice of h. The case A with no prime ≥H costs ≪ Y exp(−c₁ √(log Y log log Y)) for some c₁>0 by the Rankin estimate in [descent.md](descent.md#consequences). Summing over O(L) values of t only costs a logarithm. Finally AB≤X implies A,B≤√(2X(1+log₂ X)) by the sum of the ratios. Using this as Y and decreasing the constant proves the bound. Convergence follows by dyadic summation.

A second GPT-6 agent reviewed the argument adversarially. From [the code directory](../code/), run `python3 test_defect.py` for local checks on small examples. They do not generate the asymptotic base.
