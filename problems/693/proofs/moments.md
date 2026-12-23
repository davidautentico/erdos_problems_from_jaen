# A divisor moment and a finite-sample obstruction

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

These checks concern a proposed route to an upper bound for [#693](../README.md). Neither check supplies a counterexample to the conjecture.

## 1. The unrestricted divisor moment

Use the definitions in [S. Roy, Zenodo 23051607](https://doi.org/10.5281/zenodo.23051607), Definitions 7–8. For positive integers $a$ let $L(a)$ count pairs of divisors $u,v$ with $u<v\le2u$. Then for real $X\to\infty$,

$$
S_2(X)=\sum_{a\le X}\frac{L(a)^2}{a}\asymp (\log X)^{14}.
$$

In particular the divisor pairs in this sum have no restriction involving $n$.

**Upper bound.** A summand expanded into two ordered pairs lists four divisors $d_1,d_2,d_3,d_4$ of $a$. Associate an integer $v_S$ to each of the 16 subsets of $\{1,2,3,4\}$, initially one. For each prime $p$ and each $1\le j\le v_p(a)$, multiply the variable indexed by $\{i:p^j\mid d_i\}$ by $p$. Their product recovers $a$ and the product over $S\ni i$ recovers $d_i$. Thus this encoding is injective, including the empty subset variable.

Discard the restrictions on possible encodings except the two ratio conditions and $1\le v_S\le X$. Fix all variables other than $v_{\{2\}}$ and $v_{\{4\}}$. The first ratio condition confines $v_{\{2\}}$ to some interval $(y,2y]$, independent of $v_{\{4\}}$. The second does the same for $v_{\{4\}}$. Each harmonic sum over such an interval is bounded absolutely. The other fourteen contribute at most $(1+\log X)^{14}$.

**Lower bound.** First,

$$
\sum_{a\le X}\frac{\tau(a)^4}{a}\gg (\log X)^{16}
$$

where $\tau$ counts divisors. Indeed take squarefree products of primes at most $Y=X^{1/64}$ with weights $16^{\omega(a)}/a$, where $\omega$ counts distinct prime factors. Without a size restriction their total weight is
$\prod_{p\le Y}(1+16/p)\asymp (\log Y)^{16}$ by Mertens' theorem. In the corresponding probability measure the mean of $\log a$ is
$\sum_{p\le Y}16\log p/(p+16)\le16\log Y+O(1)$ by Mertens' first theorem. Markov's inequality retains at least half the mass below $X$ for large $X$. On squarefree integers the weights equal $\tau(a)^4/a$.

Place the divisors of $a\le X$ in $J=1+\lfloor\log X/\log 2\rfloor$ half-open dyadic bins. Each unordered pair in one bin contributes to $L$. By Cauchy–Schwarz,

$$
2L(a)\ge \tau(a)^2/J-\tau(a).
$$

For $\tau(a)\ge2J$ we get $L(a)\ge\tau(a)^2/(4J)$. Smaller divisor counts contribute at most $(2J)^4(1+\log X)$ to the fourth-moment sum. Removing them and dividing by $16J^2$ proves the lower bound.

Thus at $X=n^k$ for fixed $k$, the estimate attributed to Ford in Theorem 9 of that preprint cannot hold with these definitions. Its Conjecture 2 with an unspecified power of $\log n$ holds at this scale simply by allowing a sufficiently large exponent. In particular $H S_2(n^k)$ cannot be a small error compared with $H\delta(n)$ for any positive length $H$ and density $\delta(n)\le1$. An estimate by this error term cannot justify the exponential saving in sections 4–6.

## 2. Why replacing the dependency graph alone does not work

Fix an integer $k\ge2$. Choose a starting integer $t$ uniformly from a consecutive block of $M\asymp n^k$ integers. Let $E_d$ be the event that one of $t+1,\ldots,t+H$ is divisible by $d$, for integers $n<d<2n$ and an integer length $1\le H=n^{o(1)}$. Consider any subset of these events and **any** graph on them in which every independent set consists of mutually independent events. This property follows from the usual dependency graph requirement of independence between collections with no edges across them.

Write $Z$ for the number of occurring events, $\mu=\mathbb E Z$ and $\Delta$ for the sum of joint probabilities over unordered edges. For large $n$,

$$
\Delta\ge \tfrac12(\mu^2/k-\mu).
$$

Indeed $0<\Pr(E_d)\le H/d+H/M\le2H/n$ by counting residues. An independent set of $k+1$ events would have intersection probability positive and at most $(2H/n)^{k+1}<1/M$. This contradicts the smallest positive probability in the finite sample space.

For each outcome the subgraph induced by its $Z$ occurring events has independence number at most $k$. By Turán's theorem on its complement it has at least $(Z^2/k-Z)/2$ edges. Taking expectations gives the inequality. In particular when $\mu\to\infty$, an upper estimate of the form $\exp(-\mu+\Delta)$ is vacuous even with the most favorable valid graph. This reasoning requires mutual independence of edgeless families. Pairwise independence alone does not imply the needed product formula. In fact the pairwise reading of Theorem 15 fails even on four equiprobable outcomes $000,011,101,110$. The events that the respective bits equal one are pairwise independent, so the empty graph would give $\Delta=0$, but the probability of no event is $1/4>\exp(-3/2)$.

Even on a full common period the proposed lcm test in Lemma 16 fails. Take $H=1$ and distinct even $d,e$ in the window. Their lcm exceeds $2n$ because neither divides the other, yet their joint probability is $\gcd(d,e)/(de)>1/(de)$. Using only primes would restore mutual independence on a full period, but the finite-sample argument above applies again in the polynomial range.

The obstruction is specific to this probability space and graph bound. A proof might exploit signed error cancellation or conditional estimates for restricted patterns without demanding exact independence.
