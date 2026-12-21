# Uniqueness and order of prime deletions in Erdős 307

David Rosa · Partial result · 21 December 2026

[Problem 307](https://www.erdosproblems.com/307) asks whether two finite sets of primes can have reciprocal sums with product one. Call the product of the primes in their union a solution support. We allow a fresh partition after every deletion, with no restriction on how many primes change sides.

**Theorem.** Join two solution supports by a directed edge from N to Np whenever p is prime. The graph is a rooted forest oriented away from its roots. A support admits at most one successful prime deletion. On any directed path, the order of the added primes is determined by their set alone. The number of added primes ≤ X is O_ε(X^(1/2+ε)) for every ε>0, uniformly in the path. In particular their reciprocal sum converges even along an infinite path.

This does not guarantee a successful deletion. An unconditional rule producing one at every solution would prove nonexistence by descent.

## A larger graph

Write D(n)=Σ n/r over prime divisors r of squarefree n. If A,B are the products of the two sets, the reciprocal sums D(A)/A and D(B)/B are in lowest terms, by reduction modulo each prime divisor. Hence D(A)=B, D(B)=A and gcd(A,B)=1. In particular N=AB is squarefree and D(N)=A²+B². This classical reduction and the necessary square tests appear in [Bonfioli, v1.78.4](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex).

We prove the theorem on the larger graph of squarefree N admitting positive A,B with AB=N and D(N)=A²+B². Here A,B are unique up to order by their product and sum of squares. Equality A=B would force N=1, which fails. Equivalently both D(N)±2N are squares, since their roots have the same parity and give A,B by half-sum and half-difference. No converse to the original problem is needed.

## An obstruction to consecutive edges

Suppose N=AB and Np=CF are vertices, with A>B and C>F. The identity D(Np)=pD(N)+N gives

    (BC−AF)(AC−BF) = AB(C²+F²)−CF(A²+B²) = N².

Both factors are positive since AC>BF. Let g=gcd(A,C) gcd(B,F) and h=gcd(A,F) gcd(B,C). Each old prime occurs exactly once in each partition, so gh=N. For a prime dividing g, the second factor is a unit modulo that prime and the first is divisible by it. The roles reverse for primes dividing h. Thus

    BC−AF = g²,       AC−BF = h²,
    (A+B)(C−F) = g²+h²,       (A−B)(C+F) = h²−g².

As g,h are coprime, no prime congruent to 3 modulo 4 divides the sum of their squares (otherwise −1 is a square modulo that prime). Hence both A+B and C−F avoid all such primes.

The larger vertex CF must be even. Otherwise A,B,C,F are all odd, and the two factors of N² would both be even. Since CF is squarefree and even, C−F is odd, hence 1 modulo 4. If CF has an outgoing edge as well, then C+F likewise avoids primes congruent to 3 modulo 4 and is 1 modulo 4. Thus C is odd and F is even. Also 3 divides CF, since otherwise C and F are equal or opposite modulo 3. So every internal vertex is divisible by 6 and its larger factor is odd.

## Uniqueness of deletion

For each odd prime r dividing N, D(N) ≡ N/r modulo r is a nonzero square, by D(N)=A²+B². Applying the same test to Np shows that p is a quadratic residue modulo every such r.

For odd p, N must be even. In that case D(N) and D(Np) are both 5 modulo 8, since the even factor of each vertex is twice an odd number. Hence 5 ≡ 5p+N modulo 8 and

    p ≡ 1−N (mod 8),    in particular p ≡ 3 (mod 4).

If a vertex admits deletion of two different odd primes p,r, each must be a square modulo the other. Quadratic reciprocity forbids this since both are 3 modulo 4.

If a vertex 2M admits deletion of 2, M is odd, D(M) ≡ 2 modulo 8 and 5 ≡ 2D(M)+M modulo 8. Therefore M ≡ 1 modulo 8. If an odd p could also be deleted, the odd-prime rule applied with N=2M/p gives p ≡ 1−2/p modulo 8. As p is its own inverse, p ≡ 3 modulo 8. But 2 must be a square modulo p from the edge adding 2, a contradiction.

Thus indegree is at most one. Every backward path terminates by strict decrease of positive integers. An undirected cycle would give its largest vertex two incoming edges, proving the forest claim.

## Paths

Only the first edge can add 2. For any two odd primes on a path, the later prime is a square modulo the earlier one. The reverse symbol is negative by reciprocity. Hence the primes themselves encode the order, regardless of the initial support. Successive odd additions alternate between 3 and 7 modulo 8, since multiplication by 3 modulo 4 interchanges 2 and 6 modulo 8 for an even squarefree support.

For completeness use [Heath-Brown's quadratic large sieve, Theorem 1 as reproduced here](https://arxiv.org/pdf/2505.09637#page=3). For coefficients supported on odd squarefree n≤X it bounds

    Σ*_{m≤X} |Σ_{n≤X} a_n (n/m)|² ≪_ε X^(1+2ε) Σ |a_n|²,

where m is odd squarefree and the symbol is Jacobi. Split the odd additions ≤X in path order into two halves of sizes j and k differing by at most one. Take coefficients one on the second half and zero elsewhere. The first half alone contributes jk², so jk ≪_ε X^(1+2ε) if k>0. This proves the claimed count. Dyadic summation with ε=1/4 gives convergence with tail O(X^(−1/4)). The reciprocal sum of the entire support thus stays bounded along any path from a fixed root.

The proposed results concern comparisons of different supports. They do not assume any finite search bound. OpenAI Codex (GPT-6) developed the argument. No personal verification by David Rosa is claimed.

## Two refinements

An edge adding 2 forms a component of exactly two vertices. Indeed its odd source cannot have a predecessor and can only add 2. Its target cannot be divisible by 3 since 2 is a nonsquare modulo 3, so cannot be internal.

There is also a restriction for larger deletions. Among the blocks that can be removed from a fixed vertex while leaving another vertex, those made of an odd number of odd primes (and no 2) are pairwise intersecting. To see this, write the edge between nested supports as N and Nt with such a block t. The identity D(Nt)=tD(N)+ND(t) and oddness of D(t) exclude odd N by parity. For even N, reduction modulo 4 gives 1 ≡ t+2 modulo 4, so t ≡ 3 modulo 4. As before t is a square modulo each odd prime of N. Two disjoint removable blocks of this type would therefore have both mutual Jacobi symbols equal to one, contradicting quadratic reciprocity.

A second GPT-6 agent reviewed the argument. From [the code directory](../code/), run `python3 test_support.py` for local tests. The checks do not certify the existence of any vertices.
