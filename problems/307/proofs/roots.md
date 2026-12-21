# A limitation of local tests for descent in Erdős 307

David Rosa · Partial result · 21 December 2026

For a squarefree positive integer n put s(n)=Σ_{p|n}1/p over primes and D(n)=n s(n). [Problem 307](https://www.erdosproblems.com/307) asks whether two finite prime sets have reciprocal sums with product one. Coprimality of D(n) and n and uniqueness of reduced fractions make this equivalent to disjoint supports with products A,B satisfying D(A)=B and D(B)=A.

Any solution support N=AB passes two tests:

1. s(N)≥2 by AM–GM.
2. N/r is a square modulo each prime r dividing N, since D(N)=A²+B².

These tests concern the union and allow arbitrary repartition after deletion. We show that even combining them with strong congruences from the individual equations cannot force a first deletion.

## Theorem

Fix integers m≥2 and k≥1, a real ε>0 and any lower threshold for the primes. For arbitrarily large numbers of prime factors there are coprime squarefree A,B with N=AB and a divisor R of N such that

* N/R has exactly 26 prime factors;
* D(A)≡B and D(B)≡A modulo m R^k;
* |D(A)/B−1| and |D(B)/A−1| are both less than ε;
* N passes both tests above and 1<s(A)s(B)<1+ε;
* every proper divisor of N fails at least one of the two tests;
* no partition of N is an exact solution.

All primes can be taken 1 modulo lcm(4,m) and above any prescribed threshold. The strict inequality s(A)s(B)>1 excludes the constructed partition. The result strengthens the fixed-modulus comparison in [Bonfioli, Proposition nolocal](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) in the coprime-to-m branch. It leaves out the exact equations and the congruences at a bounded number of primes. It does not show that genuine roots exist.

## A local tool

Let r≥29 be a prime, r≡1 modulo 4. For n≥13 units modulo r^k with individually prescribed Legendre signs, one can prescribe their product U and their sum of inverses S arbitrarily, provided U is a unit with the product sign.

We will use six pairs of equal signs, not necessarily the same sign across pairs. There are at least six disjoint such pairs since n≥13. Assign all slots except six pairs arbitrarily with their signs, reserving one unpaired slot to correct the product to U. That correction has the required sign. In each pair use x,x^(-1), preserving the product. For either sign, x+x^(-1) takes at least (r−1)/4 values modulo r since each fiber has at most two elements. Fix the first pair with x≠±1 modulo r. By Cauchy–Davenport the five remaining value sets have full sumset since 5(r−1)/4−4≥r for r≥29. Lift all choices, keeping the assigned product exact, and adjust the first pair by Hensel lifting since 1−x^(−2) is a unit. This proves the tool for r≥29.

## Step 1. A base with compulsory primes

Set L=lcm(4,m) and T=26. All primes used will be 1 modulo L and larger than 29 and the prescribed threshold. Take T distinct anchor primes and a further prime which is a quadratic nonresidue at every anchor. Choose the anchors mutually quadratic residues. These choices follow successively by CRT and Dirichlet's theorem. Make the total initial mass less than 1/4 by taking them large.

Continue with all sufficiently large primes in the progression 1 modulo the product of L and all anchors. Thus the cofactor of each anchor is a nonsquare at that anchor. Stop at the first prime X bringing the sum to at least 2. Such X exists by divergence of reciprocal primes in a fixed reduced progression. The start of this progression can be delayed arbitrarily with anchors fixed. Omit X and its immediate predecessor Y in the progression and denote the current product by R₀. Write δ=2−s(R₀), so 1/X<δ≤1/X+1/Y. Partition R₀ by assigning primes in increasing order to the side with smaller current sum. The final imbalance is O(1/X). Indeed at the beginning of the progression it is at most 1/4. The side behind must catch up or pass the other, since the progression supplies more than one unit of mass. At that step the new imbalance is at most the last term. This invariant persists as long as successive primes have ratio at most two, by the update d→|d−1/r|. These ratios hold throughout the progression for sufficiently late starts by the prime number theorem in the fixed progression. Its term just before Y is asymptotic to X.

Add h₁ and h₂ more progression primes to the two sides respectively, where each hᵢ in [L+1,2L] is chosen so that each side has 1−13 primes modulo L after addition. Put h=h₁+h₂. Choose all h of their reciprocals in the interval

    ((1+1/(4h))δ/h, (1+1/(2h))δ/h).

This is possible by the prime number theorem in the same progression, since h has finitely many possible values, δ tends to zero and the interval for the primes has fixed positive relative length for each h. All these primes exceed X since h≥10 and δ≤3/X for large X. The completed base R=ab satisfies

    δ/(4h) < s(R)−2 < δ/(2h) < 1/r for every prime r|R.

The imbalance remains O(1/X) after the additions. Thus s(a)s(b)=(s(R)²−(s(a)−s(b))²)/4 exceeds one for large X and tends to one.

## Step 2. Prescribing the missing primes locally

Append t=T=26 primes, thirteen per side, with products U,V respectively. Since every prime is 1 modulo L and each final count is 1 modulo L, this ensures the derivative equations modulo m.

For every prime r|R prescribe the Legendre signs modulo r of the t new primes. Their product sign must equal the sign of R/r at r. At the first t anchors prescribe a single negative sign in the corresponding slot, all others positive. This works by the nonsquare cofactor property. Elsewhere distribute the required sign arbitrarily.

We now solve the two congruences modulo r^k. For r|a, prescribe U with the required sign for the first group and prescribe its reciprocal sum S=0. Set

    V = D(a) U / b,       W = (a U / V − D(b))/b

in this residue ring, where W is the desired reciprocal sum for the second group. All divisors here are units. The sign of D(a)/b equals that of R/r since D(a)≡a/r modulo r. Thus V has exactly the required second sign. The local tool realizes both groups. The formulas give

    U(D(a)+aS)=bV,       V(D(b)+bW)=aU.

For r|b interchange the two sides. CRT combines these prescriptions with the class 1 modulo L for each slot.

## Step 3. Completing all square tests

Throughout this step require each new prime to exceed t divided by the smaller of 1/X and the minimum positive margin 1/r−(s(R)−2) over primes r|R. This is a fixed threshold for each base.

For each slot multiply its signs over the old primes. The number of slots with negative product is even because the product over r|R of the signs of R/r is +1 by quadratic reciprocity (all primes are 1 modulo 4). Pair up the negative slots. Between new primes prescribe mutual nonresidues for the paired slots and mutual residues for all other pairs. Reserve one slot from each group for last. Realize all but those two new primes in order, adding conditions modulo earlier new primes by CRT and using Dirichlet's theorem. Reciprocity makes all reverse signs correct. For the last two primes x,y, let A₀,B₀ be the products already assigned so A=A₀x and B=B₀y. All conditions except the mutual sign now specify fixed reduced residue classes. For fixed 0<η<1, choose x in [Z,(1+η)Z] and y in [λZ,(1+η)λZ] where λ=A₀/B₀. Each prime list has size ≫ Z/log Z by the prime number theorem for fixed progressions (constants may depend on all prior choices). Both mutual signs occur even after excluding every pair that could realize a solution on any partition. Indeed, for a fixed y and a fixed partition of the labeled slots and base primes into two nonempty groups, the product of reciprocal sums strictly decreases with x. Hence at most one x gives equality. There are finitely many partitions, say J, independent of Z. Excluding the diagonal as well costs at most (J+1)(#y) pairs.

If one sign were absent among the remaining pairs, the absolute value of the full double character sum would be at least (#x−2J−2)(#y) and thus at least (#x)(#y)/2 for large Z. By Cauchy–Schwarz, taking coefficients supported with value one on the y list, the [Heath-Brown quadratic large sieve, equation (10)](https://arxiv.org/pdf/2505.09637#page=3) would give

    (#x)(#y)²/4 ≤ Σ_x |Σ_y (y/x)|² ≪ Z^(3/2) (#y),

using parameter 1/4 and both ranges O(Z). This contradicts the list sizes. Hence distinct primes can be chosen with the required sign and A/B between 1/(1+η) and 1+η. Take η=1/X before sending Z to infinity for each fixed base. Since s(A),s(B) tend to one, both claimed relative errors tend to zero.

This makes every new cofactor a square modulo its prime, while the row products already ensure the old tests.

The imposed threshold keeps the added reciprocal mass below 1/X and below every base margin. Then s(A)s(B) still tends to one from above. Deleting any base prime now leaves mass below two, even retaining all new primes. If only new primes are deleted, the anchor corresponding to any missing slot loses its unique negative sign among the new primes. Its cofactor becomes a nonsquare. This exhausts all proper divisors and proves the theorem.

OpenAI Codex (GPT-6) developed this construction. No personal verification by David Rosa is claimed.

A second GPT-6 agent reviewed the proof adversarially. From [the code directory](../code/), run `python3 test_roots.py` for finite checks of the local tool. These checks do not instantiate the asymptotic construction.
