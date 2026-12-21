# Removing primes in Erdős 307: how many completions can remain?

David Rosa · Partial result · 21 December 2026

[Problem 307](https://www.erdosproblems.com/307) asks whether two finite sets of primes can have reciprocal sums whose product is one. Let A,B denote the products of the sets, and D(n)=n Σ_{r|n prime} 1/r on squarefree integers, with D(1)=0. Since D(n) is a unit modulo n, uniqueness of reduced fractions gives

    D(A)=B,    D(B)=A,    gcd(A,B)=1.

Conversely these equations suffice. Neither side can be 1 or prime. We count ordered solutions with both members at most X, writing P(A) for the largest prime divisor.

**Theorem.** For 2 ≤ H ≤ X, the number with P(A) ≥ H is

    O(X (1+log X)^2 H^(−1/4)).

Consequently

* for fixed integer k≥2 the count with at most k primes on at least one side is O_k(X^(1−1/(4k)) (1+log X)^2), even with no restriction on the other side;
* the unrestricted count is O(X exp(−c √(log X log log X))) for an absolute c>0 and sufficiently large X.

These estimates concern the count of pairs themselves. The first gives a power saving for arbitrarily large fixed k. The second strengthens the [earlier reciprocal convergence result](cycles.md). Neither excludes isolated solutions.

## The descent and its obstruction

Write A=ap for a prime p, and c=D(a)>0. Then

    B=a+cp,    cD(B)=aB−a².

For b dividing B let G(b)=ab−cD(b). The exact recurrence is

    G(1)=a,    G(br)=rG(b)−cb,    G(B)=a²

for a new prime r dividing B/b. Every G(b)>0 by monotonicity of D(b)/b. If B=bq with q prime then

    q G(b)=a²+cb.

Thus a,b determine q and then p. This is the Frame Rule of [Bonfioli, v1.78.4](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex), with the same determinant. Removing primes does not preserve the original equation. Even the determinant G(b) need not decrease on removal under positivity alone. For example take a=3·5·7·11·13·17·19·23·29. Then 0<G(2)=3126677317<G(1)=3234846615. This example is not a cycle and does not disprove monotonicity under the full cycle hypotheses.

For B=bqr with q,r distinct primes we instead get

    (G(b)q−cb)(G(b)r−cb)=G(b)a²+c²b².

Indeed expand using G(bqr)=a². Both factors are positive by the recurrence. This is the Euler divisor trick of Bonfioli with the roles interchanged. For fixed a,b there are at most τ(G(b)a²+c²b²) choices of the ordered tails, where τ counts positive divisors. The argument is positive and O(X^4(1+log X)^2) when a,b ≤ X. Hence the number of choices is O_ε(X^ε) by the classical divisor bound. Each determines at most one p.

## A congruence for a whole divisor

If d divides B, write B=de. Then A=eD(d)+dD(e), so

    (cD(d)−da)p ≡ −aD(d) (mod d²).

This follows by multiplying A by d and using B=a+cp. The right side is coprime to d. Thus the coefficient must be invertible modulo d² for a solution, leaving only one class of p. In particular two distinct completions of the same a have

    gcd(B₁,B₂)² dividing p₁−p₂.

This restricts repeated extensions but gives no contradiction for a unique one.

## Counting proof

Put L=1+log₂ X (base two), h=H^(1/4)/(2L). If h≤1 the result follows from uniqueness of B given A. Assume h>1.

For any U≥h², solutions with a prime p≥U dividing A and a divisor d of B in [h,U/h] number at most

    Σ_{a≤X/U} Σ_{h≤d≤U/h} (X/(a d²)+1) ≪ XL/h.

Here we used the single residue class above, allowing all integers p in the upper bound. This applies also with the sides exchanged.

Use U=H. If not counted, B has no divisor in [h,H/h]. The product b₀ of its primes below h is less than h, since otherwise the first partial product reaching h is below h² ≤ H/h. All other primes exceed H/h. There is at least one such prime since B=a+cp>H.

Now exchange sides and use U=H/h. If still not counted, A has no divisor in [h,H/h²]. Again the product a₀ of its primes below h is less than h because h² ≤ H/h². The other primes exceed H/h².

Write s(n)=D(n)/n. Both tails are nonempty. The positive rational gap satisfies

    1/h² < 1/(a₀ b₀) ≤ 1−s(a₀)s(b₀) ≤ 2 L² h²/H.

Indeed each full sum is at most L and each omitted sum is at most Lh²/H. This contradicts 2L²h⁴ < H. Thus the two counts cover all solutions. The asymmetric second interval is necessary because the guaranteed large prime on B can be smaller than H.

## Consequences

If A has at most k primes, partition A into intervals (T/2,T] for T=X,X/2,... . Use H=(T/2)^(1/k) and apply the theorem with X replaced by kT since B=D(A)≤kT. Sum the geometric series, counting the bounded range H<2 separately, and allow either orientation.

For the unrestricted estimate take Z=log X and H=exp(√(Z log Z)). It remains to count H-smooth A. For δ=(log Z)/(4 log H), Rankin's elementary inequality gives

    # {H-smooth A≤X} ≤ X^(1−δ) ∏_{r≤H prime} (1−r^(δ−1))^(−1).

The logarithm of the product is O(Z^(1/4) log log H) by the prime reciprocal sum estimate, since r^δ ≤ Z^(1/4) and δ<1/2 for large X. This is o(δZ), giving the claim. Each A has only one possible partner.

The proposed contribution is the two applications of the whole-divisor congruence at different scales and the resulting counting theorem. No prior finite exclusions or numerical assumptions enter the proof. OpenAI Codex (GPT-6) developed the argument. No personal verification by David Rosa is claimed.

A second GPT-6 agent reviewed the argument adversarially. From [the code directory](../code/), run `python3 test_descent.py` for finite local checks, including the example above.

## Strict descent in one orientation

In fact every hypothetical solution admits a choice of side for which removing **any** prime factor of any b dividing B strictly decreases G(b) throughout the divisor lattice of B.

Let p,q be the least primes of A,B respectively. Set t=p(B/A)² and u=q(A/B)². As tu=pq, either t≤q or u≤p. Exchange sides if necessary so t≤q and set a=A/p as above. Then

    cB/a² = t−B/A < q.

For br dividing B with r prime, squarefreeness and the closing equation give

    G(b)/(cb) = a/c−s(b) = a²/(cB)+s(B/b) > 1/q+1/r ≥ 1/(r−1).

The last step uses r≥q≥2. Hence G(br)−G(b)=(r−1)G(b)−cb>0. This proves strict descent upon deletion. In particular every proper nontrivial divisor has a<G(b)<a². The same orientation also bounds every single step by G(br)/G(b)>r²/(q+r)≥r/2.

The endpoint is G(1)=a, not a smaller solution. Indeed s(a)s(b)<1 throughout. Strict descent of the determinant alone therefore gives no infinite descent of cycles.
