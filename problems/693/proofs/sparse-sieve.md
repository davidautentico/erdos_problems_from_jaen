# A sieve for sparse windows with a prescribed cofactor

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

## 1. Statement

Let $n$ tend to infinity through integers, $L=\log n$, $R=\log L$ and $H=\lceil L^C\rceil$. Fix
$$
C>2,\qquad C\le B<2C-1,\qquad
E=\max\{C-1,\ \min(C,4C-2B)\}.
$$
Fix $0<\tau<1$. For every integer $2H-2\le q\le 2L^B$ and $x\in S_q=[qn,(q+1)n)\cap\mathbb Z$ let $N(x)$ count distinct integers in $x+1,\ldots,x+H$ having a divisor strictly between $n$ and $2n$. We prove
$$
\#\{x\in S_q:N(x)\le L^{E-\tau}\}\le \exp(O(R^A)) \tag{1}
$$
for a fixed finite $A=A(B,C,\tau)$. The estimate is uniform in $q$. In particular, if $B\le3C/2$ we can use $E=C$. There are at most $\exp(O(R^A))=n^{o(1)}$ starts without a hit in the **entire** range $[n,nL^B]$. Indeed summing costs only a polylogarithmic factor and smaller $q$ have a deterministic hit by [§1 of the prime-cofactor note](log-tilt.md).

For the uniform measure on $S_q$ put $m=\mathbb E N$ and weight starts proportionally to $e^{-tN}$, writing $\Pr_t$ for the resulting probability. For each fixed $\epsilon>0$ the consequence is
$$
\Pr_t(N\le L^{E-\tau})\le n^{-\epsilon+o(1)}
\quad\text{uniformly for }0\le tm\le(1-\epsilon)L. \tag{2}
$$
Thus the contribution to tilted variance from pairs having at least one such sparse member is $o(m^2/L)$ in the same range. This controls actual distinct hits. We do not obtain the whole variance here.

The main idea is to select a dense set of positions using divisibility by products of small primes. In a fixed residue class for those primes the set of positions is fixed. An additive large sieve on the positions and a larger sieve on the starts now work together. We give both estimates directly. For background on these methods see [Harper's sieve notes](https://warwick.ac.uk/fac/sci/maths/people/staff/harper/elementarymethodsnotes2.pdf) and [Green and Harper](https://arxiv.org/abs/1311.6176). We make no priority claim.

## 2. Scales and a set of positions

Choose a real $D$ with
$$
C/2\le D<C-1,\qquad D>B-C,\qquad
\max(C-1,2C-2D)> E-\tau/4.
$$
This is possible by taking $D$ just above $\max(C/2,B-C)$, using $C>2$ and $B<2C-1$. Put $P=L^D$ and $U=q/P$. Thus $L^{C-D+o(1)}\le U\le L^{B-D+o(1)}$ with $0<C-D\le B-D<C$. Choose a small constant $\kappa>0$ so that
$$
10\kappa<\min(\tau,C-D-1).
$$
All $o(1)$ terms in exponents of $L$ below are uniform for these parameters. We will choose $A>1$ sufficiently large.

Set
$$
l=\left\lfloor\frac{\log U}{A\log R}\right\rfloor,\qquad
u=U^{1/l},\qquad \mathcal B=\{p\text{ prime}:u<p\le2u\},\qquad
Q=\prod_{p\in\mathcal B}p .
$$
Here $l\asymp R/\log R$, $u=R^A(1+o(1))$, and $Q\le\exp(O(R^A))$ by the prime number theorem. The products of $l$ distinct primes in $\mathcal B$ lie in $[U,2^lU]$. Even products of $l+1$ such primes are at most $L^{B-D+o(1)}=o(H)$. We use these facts uniformly in every possible residue class of $x$ modulo $Q$.

For $1\le i\le H$ let $w_i$ be the number of primes in $\mathcal B$ dividing $x+i$. Put $e_j=\sum_{|J|=j}\prod_{p\in J}1/p$, where $J$ ranges over subsets of $\mathcal B$. Counting multiples gives
$$
\sum_i\binom{w_i}j=(1+o(1))He_j\qquad(j=l,l+1).
$$
Each modulus costs an additive error at most one, a uniform relative $o(1)$ since all these moduli are $o(H)$. Also
$$
e_l\ge \left(\frac{|\mathcal B|}{2ul}\right)^l\ge L^{-C/A-o(1)},
\qquad
(l+1)e_{l+1}\le e_l\sum_{p\in\mathcal B}1/p=o(e_l).
$$
For the first bound $|\mathcal B|\gg u/\log u$, $l\log u=\log U$, and $l\le(C/A+o(1))R/\log R$. For $w_i\ge l+1$, $\binom{w_i}l\le(l+1)\binom{w_i}{l+1}$. Hence $(1+o(1))He_l$ positions have **exactly** $l$ such factors.

Partition the product range into $O(l)$ intervals of ratio at most $11/10$. For at least one interval $[T,1.1T]$ the set $I$ of positions with exactly $l$ factors and product $b_i$ in that interval satisfies
$$
|I|\ge H L^{-\kappa}
$$
by choosing $A$ so large that $C/A<\kappa/2$. Choose one such bin deterministically for each residue class modulo $Q$. Both the bin and $I$ are fixed within that class.

Let $P'=q/T=L^{D+o(1)}$ and $\mathcal P=\{p\text{ prime}:0.7P'<p\le0.8P'\}$. This set is disjoint from $\mathcal B$, with $|\mathcal P|\asymp P'/R$. If $i\in I$ and $p\in\mathcal P$ divides $x+i$, then $p b_i\mid x+i$ and
$$
0.7q<pb_i\le0.88q.
$$
For $x\in S_q$ we have $qn<x+i<(q+2)n$, so $n<(x+i)/(pb_i)<2n$ for large $n$. Every such position is a hit.

## 3. Large sieve on positions

For $J\subseteq[1,H]\cap\mathbb Z$ put $c_p(a;J)=\#\{i\in J:i\equiv a\pmod p\}$. We need
$$
\sum_{p\in\mathcal P} p\sum_{a\bmod p}(c_p(a;J)-|J|/p)^2
\ll (H+(P')^2\log(2P'))|J|. \tag{3}
$$
By finite Fourier orthogonality the left side equals the sum of $|\sum_{i\in J}\exp(2\pi i bi/p)|^2$ over $p\in\mathcal P$ and $1\le b<p$. The fractions have circular separation at least $1/(P')^2$. The Gram matrix of their exponential vectors on $1,\ldots,H$ has diagonal $H$ and off-diagonal absolute row sums $O((P')^2\log(2P'))$ by the same geometric and harmonic sums as in [the prime-cofactor note](log-tilt.md). This bounds its operator norm, hence also the squared operator norm of the matrix of vectors, giving (3).

For each prime put
$$
\mathcal D_p=\{a\bmod p:c_p(a;I)<|I|/(2p)\}.
$$
By (3),
$$
\sum_{p\in\mathcal P}\frac{|\mathcal D_p|}{p}\ll
\frac{H+(P')^2\log(2P')}{|I|}
\le L^{2D-C+\kappa+o(1)}.
$$
The average of $|\mathcal D_p|$ over $\mathcal P$ therefore satisfies the same last bound with a changed $o(1)$ since $P'/|\mathcal P|=O(R)$. Discard the $o(|\mathcal P|)$ primes with $|\mathcal D_p|>K=L^{2D-C+2\kappa}$.

## 4. Distinct hits and multiplicity

Suppose $N(x)\le L^{E-\tau}$. Let $J\subseteq I$ be its hit positions in $I$. Then
$$
Z=\sum_{p\in\mathcal P} c_p(-x;I)=\sum_{p\in\mathcal P} c_p(-x;J)
$$
by the divisibility implication. We prove $Z=o(|I|/R)$ by one of two bounds.

If $C-1\ge2C-2D$, use the fact that each $x+i\le n^{1+o(1)}$ has at most $O(L/R)$ prime factors in $\mathcal P$. This gives $Z\ll L^{E-\tau+1}/R=o(|I|/R)$ by the choice of $D$ and $\kappa$.

Otherwise (3) and Cauchy–Schwarz with weights $p$ give
$$
Z\le |J|\sum_{p\in\mathcal P}\frac1p+
O\left(\sqrt{\left(\sum_{p\in\mathcal P}\frac1p\right)
(H+(P')^2\log(2P'))|J|}\right).
$$
The first term is $O(|J|/R)$. The second is at most $L^{D+(E-\tau)/2+o(1)}=o(|I|/R)$ since $2C-2D>E-\tau/4$ in this case. This estimate holds for every $J$, including the one depending on $x$.

Consequently, for each sparse start, all but $o(|\mathcal P|)$ primes have $-x\bmod p\in\mathcal D_p$. Every exception would contribute at least $|I|/(2P')$ to $Z$.

## 5. Larger sieve on starts

Within the fixed class modulo $Q$, let $F$ be the number of sparse starts. If $F>0$, summing the last conclusion over starts shows that a proportion $1-o(1)$ of primes have at least $F/2$ starts in the prescribed classes, with $|\mathcal D_p|\le K$. If $F\ge8K$, Cauchy–Schwarz gives at least $F^2/(8K)$ ordered pairs of distinct starts congruent modulo each such prime. The sum over these pairs and primes, weighted by $\log p$, is at least a constant times $F^2 P'/K$. But a fixed nonzero difference has magnitude below $n$, hence contributes at most $L$. This is impossible since
$$
P'/K=L^{C-D-2\kappa+o(1)}\gg L^{1+\kappa}.
$$
Thus $F<8K$. Summing over the $Q$ residue classes proves (1).

Finally, Jensen gives $\mathbb E e^{-tN}\ge e^{-tm}$ and proves (2). For independent tilted starts the probability of at least one sparse member is at most twice (2). The squared difference is at most $H^2$, and $m\ge1-o(1)$, proving the variance contribution asserted in §1.

## 6. The loss of location

The two sieves count solutions of congruence restrictions. If one uses only the surrogate condition that there be no multiple of any integer in $(0.7q,0.88q]$ in the next $H$ positions, a bound uniform over **all translated blocks** of length $n$ cannot give a probability below $1/n$. At the start 0 that condition holds since $H<0.7q$. More generally it holds at every integer $0\le x<0.7q-H$. These are outside $S_q$. This is a limitation on location-independent bounds for the surrogate, not an actual gap in the required range. The proof of (1) leaves a small exceptional set whose location relative to $qn$ is uncontrolled. The remaining step would need to distinguish starts near $qn$ from this short initial segment.
