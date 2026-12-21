# An explicit finite-size bound for Erdős problem 302

David Rosa · Research note, 21 December 2026

Developed with OpenAI Codex (GPT-6). Preliminary, no human verification claimed.

Let $f(N)$ be the largest size of a subset of $[1,N]$ containing no
distinct $a,b,c$ with $1/a=1/b+1/c$. All logs are natural unless marked.
Let $f_R$ impose only the triples below with $v\le R$.

**Theorem.** There is a real $\alpha$ such that for every integer $N\ge2$,
with $n=\lceil\log_2 N\rceil$,
$$
 |f(N)/N-\alpha|\le e^{300} n^{-1/150}.
$$
For every integer $r\ge1$, uniformly in $N\ge2$,
$$
 0\le (f_{2^r}(N)-f(N))/N\le e^{230}r^{-0.0069}.
$$

[Khanukov](https://github.com/khanukov/erdos302/tree/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density)
already gives existence, a variational formula and a uniform truncation error
$O((\log R)^{-1/1000})$. [Çıracıoğlu](https://github.com/erenciracioglu-dotcom/erdos-302-limit-exists)
formalizes existence and uses separate scales. We combine separate weighted
counts by summing an integrable power of the dilation scale. A second
short sieve makes the finite-size estimate independent of the primorial.
The constants are deliberately large. The value in a simpler form or a
useful narrow numerical interval remains open.

## Elementary estimates

Write $P(x)=\prod_{p\le x}(1-1/p)^{-1}$. For $x\ge2$,
$$
 \log x\le P(x)\le e^{6}\log x,\qquad
 \sum_{p\le x}\log p/(p-1)\le 6\log x.
$$
The lower bound follows from the harmonic sum. For the last bound,
the primes in $(2^{i-1},2^i]$ divide the central binomial coefficient
of order $2^i$, so their log sum is at most $2^i\log 2$.
For $i\ge2$ their contribution is at most $2\log 2$, and the first
interval contributes $\log 2$. Thus the total is at most $4\log x$.
Changing the Euler factors from exponent 1 to $1+1/\log x$ costs at
most 4 in the logarithm by differentiation. The new product is bounded
by $1+\log x$ by integral comparison, proving the claim.

Set $D=1.12$, $q=0.655$. Write $\Omega_x$ for the number of prime
factors up to $x$ counted with multiplicity. For $m\ge1$,
$$
 N^{-1}\sum_{a\le N}D^{\Omega_{2^m}(a)}
 \le\prod_{p\le2^m}\frac{1-1/p}{1-D/p}
 \le e^5 m^{D-1}.
$$
Expand each factor on integers as
$1+\sum_{h\ge1}(D^h-D^{h-1})1_{p^h\mid a}$ and use divisibility
probability at most the reciprocal. In the log product the linear terms
are bounded by $(D-1)\log P(2^m)$ and the rest by
$D^2\sum_{l\ge2}l^{-2}/(1-D/2)<3$.

## Short sieve

For an integer $m\ge1$ take either one uniform integer $d$ in $[1,2^m]$
or two independent uniform integers $u,v$ there. Then
$$
 E q^{3\Omega_{2^m}(d)}\le e^{100}m^{-B},\quad
 E q^{2\Omega_{2^m}(uv(u+v))}\le e^{100}m^{-A},
$$
where $B=1-q^3-0.0005$, $A=3(1-q^2)-0.0005$.

For $m<e^{50}$ use the trivial bound 1. Otherwise let
$z=2^{m/(1000\log m)}$ and independently activate each prime up to
$z$ with probability $w=1-q^3$ or $1-q^2$, respectively.
The probability that no active prime divides the argument bounds the
expectation above, since repeated factors can only decrease the weight.
In the model with uniform independent residues across primes the bad
probabilities are $b_p=w/p$ or $w(3/p-2/p^2)$, by the three lines
through the origin. Their sum is at most $3\log P(z)\le4\log m$.
The product of good probabilities is at most
$e^6(\log z)^{-a}$ where $a=w$ or $3w$, since
$\log P(z)-\sum_{p\le z}1/p\le\sum_{l\ge2}1/(l(l-1))=1$.

Here are details of the comparison, also used below. For events indexed
by primes up to $z$, with the same residue description in each model,
take the even integer $H=2\lceil50\log m\rceil$.
The Bonferroni sums of orders $H-1,H$ bracket the avoidance probability.
In the independent model their difference is at most
$(4e\log m/H)^H\le m^{-100}$. In the box model each intersection
of order at most $H$ differs from its independent value by at most
$2z^H/2^m$, by the Chinese remainder theorem and the incomplete last
period in each coordinate. There are at most $2z^H$ terms (distinct
squarefree products). The error is at most $4z^{2H}/2^m\le m^{-100}$.
Finally $a\log(1000\log m/\log 2)\le 90+0.0005\log m$
by maximizing over $\log m$, since $a\le 2$. This proves both estimates.

## Removing large triples

Each triple ordered $a<b<c$ has the form
$$
 (a,b,c)=d(uv,u(u+v),v(u+v)),\qquad 1\le u<v,\quad (u,v)=1.
$$
Indeed reduce $b/c=u/v$ and use integrality of $bc/(b+c)$.
Put $j=\lfloor\log_2 v\rfloor$, $k=n-2j$. Then $d\le2^k$,
and $k\ge1$ since $c>v^2$. For the tail take $j\ge r$.

First delete all vertices $t$ with $\Omega_{2^{j+1}}(t)>D\log j$
for any such $j$. Group $j$ in $[L,2L)$ for $L=r,2r,4r,\ldots$.
By the moment estimate at $m=2L$ the fraction deleted is at most
$$
 \sum_L e^5(2L)^{D-1} L^{-D\log D}
 \le e^{12}r^{-0.0069},
$$
since $D\log D-D+1>0.00692$.

For a surviving triple put $h=\min(k,j+1)$. By complete additivity,
$$
 3\Omega_{2^h}(d)+2\Omega_{2^{j+1}}(uv(u+v))\le3D\log j.
$$
The bound for $d$ with cutoff $2^h$ holds also on $[1,2^k]$ with
right side $e^{100}h^{-B}$, by the same sieve with a longer box.
Weight the whole box of side lengths $2^k,2^{j+1},2^{j+1}$ by
$q$ to the left-hand exponent. Each surviving triple contributes at
least $q^{3D\log j}$. Dropping coprimality and order only increases
the sum. Dividing by $N$, the count at scale $j$ is at most
$$
 8 e^{200} j^{-C}h^{-B},\qquad C=A+3D\log q.
$$
Here $0<B<0.72$, $C>0$, $B+C>1.0092$.
For $k\ge j$ the sum of the powers is at most $112r^{-0.0092}$
by integral comparison. For $k<j$ we have $j>n/3$ and each $k$
appears once, so the sum is at most
$(n/3)^{-C} n^{1-B}/(1-B)\le12r^{-0.0092}$ when nonempty.
Delete one vertex per remaining triple. This proves the second bound.

## Passing to the full density

Fix $R=2^r$. Write each vertex uniquely as $st$ where $s$ has
only primes $\le2R$ and $t$ has none of them. Every truncated triple
has a common $t$, and dividing by it preserves the parameters $u,v$.
Let $b_s$ be the increment of the truncated maximum on the smooth
numbers up to $s$ upon adding $s$. Thus $b_s\in\{0,1\}$.
Writing $U(y)$ for the count of eligible $t\le y$ gives
$$
 f_R(N)/N=\sum_s b_s U(N/s)/N,\qquad
 \alpha_R=P(2R)^{-1}\sum_s b_s/s
$$
over smooth $s$. The latter is the limit by periodicity and domination
by $1/s$ with finite sum $P(2R)$. Hence $\alpha=\inf_r\alpha_{2^r}$
is the limit of $f(N)/N$ by monotonicity and uniform truncation.

For a direct rate assume $n\ge e^{40000}$ and put
$r=\lfloor n^{0.99}\rfloor$. For $s\le\sqrt N$, apply the same
Bonferroni comparison to all primes through $z=2^{r+1}$ with
activation probability 1, $m=n$ and box length $\lfloor N/s\rfloor$.
Indeed $\log P(z)\le4\log n$ and
$2H(r+1)\le n/4$ since $n^{0.01}\ge 1000\log n$ in this range.
Including rounding, $|U(N/s)/(N/s)-1/P(z)|\le 4n^{-100}$.
The total absolute discrepancy here is at most $4P(z)n^{-100}$.

Both mass functions $U(N/s)/N$ and $1/(sP(z))$ sum to 1.
For the latter the expectation of $\log s$ is
$\sum_{p\le z}\log p/(p-1)\le6\log z$ by geometric series.
Thus its mass above $\sqrt N$ is at most $12\log z/\log N$.
The first tail mass differs by at most the small-range discrepancy.
Consequently
$$
 |f_R(N)/N-\alpha_R|\le8P(z)n^{-100}+24\log z/\log N.
$$
Adding twice the uniform truncation bound proves the first assertion
since $0.99\cdot0.0069>1/150$. For smaller $n$ its right side exceeds 1.

## A rational series with a specified precision

For $i\ge0$ put $M_i=2^{2^{90000+150i}}$. For $M=M_i$ let $E$ be
the set of triples in the parameterization above with $c\le M$,
regarded as three-element sets. Put $T=2^{M+1}$ and define
$$
 Z_i=\sum_{F\subseteq E}(-1)^{|F|}
 T^{|\bigcup F|}(1+T)^{M-|\bigcup F|},\qquad
 x_i=\lfloor\log_T Z_i\rfloor/M.
$$
Then
$$
 \alpha=x_0+\sum_{i\ge0}(x_{i+1}-x_i),\qquad
 |\alpha-x_i|<2^{-i-2}.
$$
Indeed, expand by inclusion-exclusion over contained triples. Each
admissible subset $S$ contributes $T^{|S|}$ and the others cancel.
Thus $T^{f(M)}\le Z_i\le 2^M T^{f(M)}<T^{f(M)+1}$.
Apply the theorem and $e^{300}2^{-600}<1/4$. The series converges
absolutely by the triangle inequality. This is a finite arithmetic
recipe per precision, with prohibitive cost. It encodes the finite
extremal problems and does not reveal the optimizing structure.
