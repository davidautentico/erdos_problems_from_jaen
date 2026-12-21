# Testing the zero defect by simultaneous prime removals

David Rosa · Partial result for [Erdős 307](https://www.erdosproblems.com/307) · 21 December 2026

Write D(n)=Σ_{p|n prime} n/p for squarefree n and s(n)=D(n)/n. We ask if s(A)s(B)=1 can hold for positive squarefree A,B. Since D(n) is coprime to n, uniqueness of reduced fractions then gives D(A)=B, D(B)=A and gcd(A,B)=1.

Let k=ω(A)≥ω(B), with ω counting distinct primes. Assume k≥16 and B≤kA. Neither condition loses a solution: B/A=s(A)≤k/2, and the sum of the first 30 prime reciprocals is below two, whereas the disjoint union has mass at least two by AM–GM.

For each prime p dividing A put

    a_p=A/p,     c_p=D(a_p).

Consider the following test using only the other side and the derivative of the smaller product obtained by deletion:

    D(B) ≡ pB (mod c_p).                                      (T_p)

**Three tests.** Choose any three distinct primes dividing A outside its largest three prime factors. The reciprocal product is one if and only if all three tests pass. In particular any six passing tests anywhere on A suffice, by using their smallest three.

**Two tests with an exact first equation.** If D(A)=B, any two tests outside the largest prime of A suffice. Thus a failed return can pass at most two tests anywhere on A.

**One test on the square conditions.** Suppose, without assuming the first derivative equation, that gcd(A,B)=1 and D(AB)=A²+B². Then for *any* p dividing A except possibly the largest two, the single test T_p is equivalent to the reciprocal product being one. For each such p even the gcd

    gcd(c_p,D(B)−pB)

has a gap: it equals c_p for a solution, and otherwise is at most k(k+1)p².

The statements distinguish zero defect from nonzero defect. They do not prove that the tests always fail. The hypotheses on the square conditions correspond to a specified split: for squarefree N with D(N)±2N both squares, half the sum and half the difference of the nonnegative square roots give the unique split N=AB up to order. Then A/B+B/A=s(AB)≤k, and the same mass argument forces k≥16.

## Dependence and independence

If D(A)=B is already assumed, the residual from [the exact tail equation](uniform.md) for B=bu is

    c_p bD(u)−(a_p b−c_p D(b))u+a_p² = c_p (D(B)−A).

Thus the exact equalities obtained this way all carry the same error. Without assuming either derivative equation, let E=D(A)D(B)−AB. The product rule gives

    pD(A)−A=p² c_p,
    E = D(A)(D(B)−pB)+p²c_p B.

Since gcd(D(A),c_p)=gcd(a_p,c_p)=1, we have the exact identity

    gcd(E,c_p)=gcd(D(B)−pB,c_p).

In particular T_p means exactly that c_p divides E. Also gcd(c_p,c_q) divides p−q for distinct p,q, by subtracting the first displayed identities and using coprimality with D(A). This small overlap allows the moduli to force E=0.

## Proof of the three-test assertion

Write p<q<r for the chosen primes. The least common multiple of c_p,c_q,c_r is at least their product divided by their three pairwise gcds, by prime valuations. Let R be the product left after removing p,q,r and the largest three primes from A, and let m be the least prime of R. For i=p,q,r we have c_i≥A/(im), from the summand for m. Therefore

    lcm(c_p,c_q,c_r) ≥ A³ / (m³ p q r (q−p)(r−p)(r−q))
                     ≥ A³ / (m³ p q r⁴)
                     ≥ A² R / m³.

The last step uses that the largest three primes have product at least r³. Since R has k−6 factors each at least m, we have R/m³ ≥ 2^(k−9). For k≥16 a stronger bound follows by discarding three factors each at least m: the remaining k−9 distinct factors have product at least (k−8)!, exceeding k³ at k=16 and thereafter by induction. But

    |E| = AB |s(A)s(B)−1| ≤ k³ A².

Hence three passing tests force E=0. Conversely E=0 implies every test.

## Proof of the two-test assertion

If D(A)=B, then T_p is equivalent to c_p dividing D(B)−A since pB−A=p²c_p. Take p<q outside the largest prime. Let R be the product left after removing p,q and the largest prime from A, and let m be its least prime. As before,

    lcm(c_p,c_q) ≥ A²/(m² p q (q−p)) ≥ A R/m².

Now R/m²≥2^(k−5)>k². But |D(B)−A|≤k²A, so both tests force D(B)=A. Among any three passing tests at least two avoid the largest prime.

## Proof of the one-test assertion

On the stated square conditions, the product rule and coprimality give the common integer

    t=(D(A)−B)/A=(A−D(B))/B.

This is [Bonfioli's pair form](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex). Since t=s(A)−B/A and B/A≤k, we have |t|≤k. Modulo c_p we have A≡pD(A) and B≡(1−pt)D(A). Consequently

    D(B)−pB ≡ t(p²+pt−1) D(A)  (mod c_p).

If t≠0 the integer t(p²+pt−1) is nonzero, since the parenthesis is −1 modulo p. Its magnitude is at most k(k+1)p². This gives the asserted gcd bound. For a prime outside the largest two, there is a summand of c_p containing both larger primes and k−4 further primes, so c_p≥p² 2^(k−4)>k(k+1)p² for k≥16. This proves the equivalence.

In fact the residue (D(B)−pB)D(A)^(−1) modulo c_p determines t. The polynomial f(v)=v(p²+pv−1) has distinct integer values: for two arguments its divided difference is −1 modulo p, hence nonzero. Its values on [−k,k] lie in an interval of length at most 2k(k+1)p²<c_p. In the zero test one may even replace c_p by any divisor exceeding k(k+1)p². This is a modular characterization, not a claim of faster computation than direct evaluation.

## Scope and related work

[Ye and Tao, section on one or three more primes](https://github.com/yeezy888/erdos307-lean/blob/v1.0.0/paper/Ye_Tao_Erdos307_EN.tex) also combine deletion moduli by bounding their gcd. Their equation labelled twotest uses moduli nv−D(n) and tests the completion of a different fixed pair of cores. Here the moduli are D(A/p) and the residual tested is E. The common integer itself and the underlying cycle identities are prior work. Priority for these particular criteria has not been independently established.

OpenAI Codex (GPT-6) developed this proof. No personal verification by David Rosa is claimed.

## Finite checks and a limitation

One test alone under the general hypotheses can give a false positive. Take A the product of the first fifteen primes and 59, and B=99965003648631465521. Here B is prime and B≤16A. For p=11 we have c_p=5236262095880695813 and 11B−1=210c_p. Thus T_11 holds, although D(B)=1 differs from A. This example does not meet the square conditions.

From [the code directory](../code/), run `python3 test_simultaneous.py`. It verifies primality by factoring B−1 and checking the Lucas criterion, checks the pair and triple bounds for this A, and exercises the polynomial with formal integer inputs. These latter inputs do not assert the existence of a pair on the square conditions. A second GPT-6 agent reviewed the mathematical criteria adversarially.
