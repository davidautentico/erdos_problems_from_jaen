# A uniform short-interval bound for exact completions in Erdős 307

David Rosa · Partial result · 21 December 2026

[Problem 307](https://www.erdosproblems.com/307) asks whether two finite sets of primes have reciprocal sums with product one. For a squarefree n put s(n)=Σ_{r|n prime}1/r and D(n)=n s(n). Since D(n) is coprime to n, comparing reduced fractions shows the sets must be disjoint, with products A,B satisfying D(A)=B and D(B)=A. Conversely these equations suffice.

**Theorem.** Fix any coprime squarefree a>1 and b≥1. Count exact solutions

    A=ap,    B=bu,    p prime,

where u is in an arbitrary real interval of length H≥1 and has at most J distinct prime factors, J an integer ≥1. The count is

    at most 27√(HJ),

independent of a,b and the location of the interval. The prime p need not be the largest. In particular for 1≤u≤U and U sufficiently large the bound is O(√(U log U / log log U)), uniformly in the base and with no restriction on the number of primes.

This is a bound per prescribed base. It cannot be summed over unrestricted bases without losses, and it allows isolated solutions. For comparison [Ye and Tao, preprint of 20 December 2026](https://zenodo.org/records/25437792) report a global O_ε(X^(8/9+ε)) count with A,B≤X. Their section on fixed sums, differences and short intervals motivates our use of dense divisors, following work of Yu and [Phillips](https://github.com/duggiephresh/erdos-307/blob/8684231efa43390e5974866c1242655557e4d03b/two-cycles/WINDOW.md). For the translated line D(n)=n+c their estimate includes a term depending on |c|. Here the coefficients of a different line vary together. We use its extra modulus and the first equation to remove all dependence on the coefficients.

**Stronger form.** Let a,b,c be any positive integers with gcd(a,cb)=1. The very same bound holds for the number of positive squarefree u in the interval with ω(u)≤J satisfying just

    cb D(u) = (ab−cD(b))u−a².

No primality of a complementary factor is needed. The specialization c=D(a) for squarefree a>1 includes the exactness equation of [Bonfioli, prop:oneprime](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) with a prescribed divisor b on the other side. For the general statement D(n)=n Σ v_r(n)/r counts multiplicities if n is not squarefree.

## 1. Spacing from the exact equation

Write M=cb, G=ab−cD(b). For a cycle take c=D(a)>0. Then

    bu=a+cp,                 M D(u)=Gu−a².                         (1)

For a cycle the first identity is the product rule and the second follows by multiplying D(bu)=ap by c. Now allow arbitrary c as in the stronger form and put B=bu. From the second identity alone reduce modulo c to get bu≡a modulo c. Thus p=(bu−a)/c is an integer. The product rule gives cD(bu)=a(bu−a), hence D(B)=ap. Thus p≥0 and p=0 only if bu=1 (then a=1). In particular u determines p. Also gcd(a,M)=1 and (1) implies gcd(G,M)=gcd(u,M)=1. In particular b is squarefree, as a repeated prime would divide both D(b) and G as well as M. Thus all possible u occupy one class modulo M.

For every squarefree d|u, the identity D(u)≡(u/d)D(d) modulo d gives

    M D(d)(u/d) ≡ −a²  (mod d).

Since gcd(M D(d),d)=1, this fixes u modulo d². Combining with the previous class leaves at most

    1+H/(M d²)                                                (2)

possibilities for u divisible by d in any interval of length H. This argument counts arbitrary divisors of the tail, independently of their primality pattern.

## 2. A gap alternative with varying coefficients

Starting at E=1, process the prime factors r of u in increasing order. Adjoin r to E if r≤2MJE, and stop at the first failure. Put F=u/E. If F>1 then

    (GE−M D(E))F = a²+ME D(F),       ME s(F)<1/2.

The coefficient on the left is a positive integer, so F<2a². This inequality holds also for F=1. The divisors of E have the following property: for every real 1≤v≤E there is a divisor d in [v,2MJv]. Indeed this holds at 1. When adjoining r to the previous product E₀, use the old property for v≤E₀, take r for E₀<v≤r, and otherwise apply the old property to v/r and multiply the answer by r.

## 3. Removing the coefficient dependence

If H≤J, the trivial H+1 bound suffices. Otherwise put

    v=√(H/J)/M.

If v≤1, use (2) with d=1 to get 1+H/M≤2√(HJ). If v>1 and E≥v, choose a divisor as above. Summing (2) over all integers d in [v,2MJv] gives at most

    2MJv + 2H/(Mv) = 4√(HJ),

since Σ_{d≥v} d^(−2) ≤ 2/v.

It remains to count E<v. Here u<2a²v, so the progression modulo M alone gives at most

    1+2a²v/M = 1+2(a/M)² √(H/J)                              (3)

possibilities. We need a bound on a/M, which need not hold for arbitrary coefficients of an affine derivative equation.

If p≥a/c then B=a+cp≤2cp and s(B)=ap/B≥a/(2c). Consequently

    a/M ≤ 2(s(b)+s(u))/b ≤ 3√J.

Indeed s(b)≤b/2 by counting prime divisors. Also s(u)≤Σ_{i=1}^J 1/(i+1)≤log(J+1)≤√J. Thus (3) costs at most 19√(HJ) whenever this case occurs.

If p<a/c then B<2a and p≤2s(B)≤b+2 log(J+1). The class of u modulo M fixes p modulo b² by bu=a+cp. Hence at most 1+(b+2 log(J+1))/b²≤4√J such p occur. The three costs total at most 27√(HJ). This finishes the proof. The unrestricted corollary follows from u≥(ω(u)+1)! and Stirling's estimate.

## 4. What prevents a contradiction

For u>1 let r be its least prime. Equation (1) gives

    G = M s(u) + a²/u ≤ MJ/r + a²/u.

In particular any sequence with MJ/r → 0 and a²/u → 0 is impossible, even with varying base. The gap argument iterates the same integer obstruction on all initial segments. It does not force both terms below one in sum for an arbitrary cycle. For a single survivor of (2) there is still no smaller cycle.

OpenAI Codex (GPT-6) developed this proof. No personal verification by David Rosa is claimed.


A second GPT-6 agent reviewed both versions of the theorem adversarially. From [the code directory](../code/), run `python3 test_uniform.py` for exact checks with bu≤100000 and a≤50, including several solutions of the generalized equation for a=b=c=1. These are not cycles. For example D(6)=5=6−1, whereas c=1 differs from D(1)=0. The numerical checks are independent of the proof.
