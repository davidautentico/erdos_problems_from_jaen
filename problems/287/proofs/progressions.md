# Blocking a progression and lifting the high congruence in Erdős #287

David Rosa · Partial result

## 1. Statement

Write $D(x)=\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)$,
$L=\log M$, $I=[m,M]\cap\mathbb Z$ and $S=\sum_{n\in I}1/n$.
Call a subset of $I$ allowed if it contains both endpoints and
has no two consecutive omissions. Write $\sigma$ for its reciprocal
sum. Put
$$
 B=D(M^{11/20}).
$$

**Theorem.** For all sufficiently large $M$, uniformly for
$2\le m\le M/2$ and rational $z$, the following tests are equivalent

* some allowed sum satisfies $B(\sigma-z)\in\mathbb Z$,
* some allowed sum satisfies $D(\sqrt M)(\sigma-z)\in\mathbb Z$.

In fact if the first test passes it passes the second for
**every** target in $z+B^{-1}\mathbb Z$.

**Exact lifting.** Fix $\delta>0$. If
$$
 \delta M\le m\le 0.37M,\qquad
 S/2+\delta\le z\le S-\delta,
$$
the tests are also equivalent to attaining $z$ exactly, for $M$
sufficiently large in terms of $\delta$. If the first test passes, every
point of its coset in this interval is attained. The
assertion includes the target one for $m=\lceil M/3\rceil$.
More generally it applies at one whenever $m/M$ stays in a
compact subinterval of $(e^{-2},e^{-1})$.

Section 9 also preserves prescribed bits on the shortest strata
and gives a bound for the loss at both ends of the range.

These are sufficiency statements for a necessary test. The proof
can change the original assignment. It supplies neither a passing
assignment for one nor an exclusion on the unknown finite range
of #287. Nonintegral examples of the hypothesis exist for every
span, by starting with the full sum and taking targets in its coset.

The two new estimates concern concentration in a **single**
progression. A large sieve bound for the exceptional progressions
at smaller heights lets us use only two divisors of product below
the list length in the final progression. For small prime powers
we use a sequence of nested dilations, with a different scale of
protection at each stage.

## 2. Selecting strata

Suppose the first test passes. Take an inclusion-maximal allowed
solution. The stratum of a prime power $d=p^i$ with
$d\mid D(M)$ and $d\nmid B$ consists of sites $dj\in I$ with
$p\nmid j$. Its height is $H=M/d$. All such $d$ exceed $\sqrt M$,
so the strata are disjoint. We use only the following facts about
the holes (omitted sites) in this solution.

1. For $P=d/p^{v_p(B)}$ the omitted cofactors have no nonempty
   subset with reciprocal sum zero modulo $P$. Indeed restoring
   one would preserve the test, since each $j$ divides
   $B/p^{v_p(B)}$, which is a unit modulo $P$.
2. There are at most $M^{o(1)}H^{2/3}$ holes in the stratum,
   uniformly, by the [divisor bound](cutoffs.md#4-a-bound-for-the-omitted-cofactors).
3. Call an integer rich if it has two distinct prime divisors
   in $(L^{30},L^{40}]$. For $H\ge L^{120}$ any set of at
   least $H/L^6$ rich cofactors at this stratum covers all
   residues modulo $p$ by reciprocal subset sums. This is the
   [rich list estimate](cutoffs.md#very-long-lists) at scale $L$.
   We also use this coverage for strata down to $\sqrt M$.

Initially freeze no strata. A site is clear if it is interior and
neither neighbour is a hole in a frozen stratum. Repeatedly select
any unfrozen stratum above the cutoff of $B$ of height
$H<L^{1200}$ or having fewer than $H/L^5$ clear sites with rich
cofactor. Freeze it and all higher powers of its prime still
available. Frozen bits are those of the maximal solution throughout.
Stop when there is no such stratum. Write
$$
 T(X)=\sum_{d\ \mathrm{frozen},\ M/d\ge X}M/d.
$$
We have $T(1)=O(M)$ since for $H\ge20$ the stratum contains
$\gg H$ sites, by counting $H/2<j\le H$ coprime to $p$, and
smaller heights cost at most 20 per power. A selected power of
height $H$ pays for at most $2H$ including its higher powers.
In bounding $T(X)$ we need charge only selections of height at
least $X$.

Restore all holes outside the frozen strata to form $A_0$. Put
$E=D(M)/\prod_{p^i\ \mathrm{frozen}}p$, including each power once.
The restored sites divide $E$ by upward closure, and $B\mid E$.
Thus $E(\sigma(A_0)-z)$ is integral. For clarity, the first test
alone already implies $D(M)z$ integral.

## 3. Exception estimate for many progressions

The following estimates are uniform for every possible selection
order. Below $k\ge2$ is a fixed integer, $0.69\le\beta<1$ is fixed,
$L^{C_0}\le X\le\sqrt M$, $R=X^\beta$, with $C_0$ sufficiently
large depending on $k,\beta$. Constants in powers of $L$ may
also depend on these parameters.

Except for selections whose total height is
$$
 \ll L^{C}\left(MX^{-k}+R^{4k}X^{1-k}\right), \tag{1}
$$
each selection with $H\ge X$ has $\gg H/L^4$ different sites
$dj$ with rich $j$, $p\nmid j$, $H/2<j<3H/4$, satisfying
$$
 s\mid dj-1,\quad t\mid dj+1,\qquad
 R<s\le2R,\quad 2R<t\le4R,
$$
for primes $s,t$ occurring to exponent one on their respective sides.

### Counting representations

Split $H$ into ranges $Y\le H<1.05Y$ starting at $X$. Use
$0.55Y<j<0.7Y$. If the base prime $p\le L^{10}$, exclude
multiples of $p$ in advance, working separately for each such
$p$. Otherwise use the entire interval and exclude multiples
of $p$ at the end. In each case keep only rich $j$, obtaining
a fixed set $J$ of size $\gg Y$. Indeed, count pairs of distinct
prime divisors in the rich interval, excluding the small base
prime if present. The reciprocal prime sum tends to $\log(4/3)$.
The first moment is $\gg Y$ by progression counting and the
second moment $O(Y)$ by summing over coincidences with at most
four primes of product at most $L^{160}$. All statements follow
also within one progression with step $st$ coprime to these primes
and to any small base prime if $Y\ge R^2 L^{200}$. In that case
replace $Y$ in both moments by $Y/(st)$. The restriction excluding
multiples of the small base prime costs at most half up to rounding.

Thus for $Y\ge R^2 L^{200}$ the CRT already gives
$\gg Y/(\log R)^2$ representations $(s,t,j)$ for every $d$,
discarding the possible prime dividing $d$ from the prime lists.
For $Y<R^2 L^{200}$ we prove the same lower bound with exceptions.

### Centring in each prime

For each pair let $f_{st}(d)$ count $j\in J$ satisfying the two
divisibilities, as a function of $d\bmod st$. Work first with
independent uniform residues $d_s,d_t$ at all the indicated primes.
The mean of $f_{st}$ is
$\#\{j\in J:(j,st)=1\}/(st)\gg Y/R^2$.
The sum of the means is $\gg Y/(\log R)^2$.
Let $g_{st}$ be $f_{st}$ minus its two one-variable conditional
means plus the mean. It has mean zero in each variable separately.

For $d_s\ne0$ we have
$\mathbb E[f_{st}\mid d_s]\ge 0.65\,\mathbb E f_{st}$ for large $M$. To see this, put
$\mu=\log(4/3)$ and let $v$ be the length of our interval
times $1-1/p$ if a small prime was excluded, or just its length
otherwise. The global count of rich $j$ is at most
$(\mu^2/2+o(1))v$ by counting pairs. In any fixed class
modulo $s$ it is at least
$$
 (\mu^2/2-3\mu^3/6+o(1))v/s
$$
by counting pairs and subtracting three times the count of triples.
Indeed $\binom a2-3\binom a3\le1_{a\ge2}$, and the rounding
errors are negligible since $Y/s\gg X^{1-\beta}\gg L^{200}$
by choice of $C_0$. Multiples of $t$ in this class cost at most
$Y/(st)+1=o(Y/s)$. Each surviving $j$ contributes $1/t$.
The ratio bound follows since $1-\mu>0.65$. The other variable
works identically. For a prime power $d$ at most one prime in
the lists divides $d$, costing $o(1)$ of the total mean.
Consequently if the representation count is less than a tenth
of its mean then
$$
 |G(d)|\gg Y/(\log R)^2,\qquad G=\sum_{s,t}g_{st}.
$$

### Higher moments and spacing

In the independent model $\mathbb E |G|^{2k}\ll L^{C}Y^k$.
Indeed $|g_{st}|\ll 1+Y/R^2\ll L^{200}$ by the progression
count in $j$, and its conditional absolute first moment given
either variable is $O(Y/R^2)$ even for the zero class. The latter
follows by the triangle inequality and the upper count
$(Y/s+1)/t$ or its analogue.

Expand the moment. Draw a bipartite multigraph on the primes
in a term, with one edge per factor. A vertex occurring once
kills the term by separate centring. Otherwise there are $v'\le2k$
vertices and $c\le v'/2$ connected components. Keep a spanning
forest, bounding the other factors absolutely by $O(L^{200})$.
Integrating the leaves one at a time bounds the expectation
by $L^{O_k(1)}(Y/R^2)^{v'-c}$. There are $O_k(R^{v'})$
labellings per pattern. Since $Y/R^2\le L^{200}$, the total
per pattern is at most $L^{O_k(1)} Y^{v'/2}$, as required.

In the Fourier expansion of $G^k$ the distinct frequencies
modulo one have denominators at most $(8R^2)^k$. Collect equal
frequencies before applying Parseval. The sum of squares of the
coefficients is the independent moment just estimated, by CRT
over a full period. The spacing is at least $(8R^2)^{-2k}$.
The elementary dual large sieve with a logarithmic loss gives
$$
 \sum_{1\le d\le M/Y}|G(d)|^{2k}
 \ll L^{C}(M/Y+R^{4k})Y^k.
$$
Indeed expand the square and use the geometric sum bound
$1/\|\alpha-\alpha'\|$ off the diagonal. Its row sum is
$O_k(R^{4k}L)$ by spacing, and $2|ab|\le |a|^2+|b|^2$ suffices.

Divide by the $2k$-th power of the threshold, multiply by $O(Y)$
for the height, and sum over the $O(L)$ ranges and at most
$1+L^{10}$ choices for the small-prime exclusion. Since $Y\ge X$
this gives (1). For all nonexceptional selections each $j$
accounts for at most $O(L^2)$ representations by the sizes of
$dj\pm1$. Exclude multiples of a larger base prime at a cost of
$O(Y/L^{10}+1)$ indices. Discard squares of the indicated primes
on either side at a cost of $O(Y/R+R)=o(Y/L^4)$ indices, by
summing the two progression counts. This proves Section 3.

## 4. Tail bounds and the single progression

For every nonexceptional selection counted in Section 3,
$\gg H/L^4$ different sites must have a frozen hole next to
them, by the selection rule. Assign one such hole to each.
The prime $s$ or $t$ on that side is below $\sqrt M$ and occurs
exactly once, so it divides the hole cofactor. Thus its height
$Y'$ exceeds $R$. Across all selections a hole receives at most
two charges. We always pay for the higher powers with their
selected power.

### Polynomial heights

For fixed $0<a\le0.12$, take $X=M^a$, $\beta=0.9$, $k=2$.
The cost (1) is at most $M^{1-2a+o(1)}$, since $8\beta a+a<1$.
By Section 2 the earlier holes cost at most
$M^{o(1)}X^{-0.3}T(X^{0.9})$. Hence
$$
 T(M^a)\le M^{1-2a+o(1)}+M^{-0.3a+o(1)}T(M^{0.9a}).
$$
A fixed number of iterations gives $T(M^a)\le M^{1-2a+o(1)}$.
Indeed the accumulated terminal saving after $n$ iterations
is $3a(1-0.9^n)$ and each exception term saves at least $2a$.

For $0<a\le0.24$ instead take primes in the two intervals at
$R=M^{\theta a}$ with fixed $0<\theta<1/2$. Only the direct
CRT case of Section 3 occurs. Charge as above and use the
preceding bound at $\theta a$. Letting $\theta$ approach $1/2$
gives
$$
 T(M^a)\le M^{1-7a/6+o(1)}. \tag{2}
$$
This exponent is used below also for varying $a$ on any compact
subinterval of $(0,0.24]$. Monotonicity and a finite mesh give
uniformity with arbitrarily small exponent loss.

For the high congruence we can do better using two higher
moments. Say that $s$ is a saving at $x$ when
$T(M^x)\le M^{1-s+o(1)}$. If $y/x\in[0.69,1)$ and $s$ is a
saving at $y$, (1) with $X=M^x,R=M^y$ and the same charge prove
a saving at $x$ of
$$
 \min(kx,\ 1+(k-1)x-4ky,\ s+y/3). \tag{4}
$$
With $k=4$, $y=0.93x$ we get saving $4x$ for every fixed
$0<x\le0.0606$. Indeed $15.88x<1$ and the accumulated saving
from iterating the last term tends to
$0.93x/(3(1-0.93))>4x$. As before finitely many iterations
suffice, since $0.93(4+1/3)>4$. The following are exact
decimal lower bounds. The last line uses only the direct CRT
with $2y<x$, so just the last term is needed.

| $x$ | $y$ | $k$ | saving at $y$ | saving at $x$ |
| ---: | ---: | ---: | ---: | ---: |
| 0.078 | 0.0606 | 4 | 0.2424 | 0.2626 |
| 0.1124 | 0.078 | 3 | 0.2626 | 0.2886 |
| 0.2249 | 0.1124 | CRT | 0.2886 | 0.326 |

Now take **one** prime power $q$ above $\sqrt M$ dividing $B$,
with $H=M/q\ge M^{0.45}$. At $R=M^{0.2249}$ the direct
CRT case gives $\gg H/L^4$ rich interior sites as before, with
cofactor coprime to the base prime. Each frozen stratum hitting
one has height above $R$. By the table there are at most
$$
 T(R)/R\le M^{1-0.326-0.2249+o(1)}=M^{0.4491+o(1)}
$$
such strata. Each meets at most one site per sign, since
$qj\pm1$ divisible by $d'$ fixes $j$ modulo $d'>\sqrt M$.
So at least $H/L^5$ of the sites are clear for all large $M$.
This conclusion is uniform over the individual progression.

### A second bound for the smaller scales

We will need an arbitrarily large fixed power saving over a
shorter range. Here are specific constants sufficient for the
construction. For $\nu=1/2000$ and some absolute $C$,
$$
 T(X)\ll M L^C X^{-160}\qquad(1\le X\le M^\nu). \tag{3}
$$
Take $k=200$, $\beta=0.9995$ in (1). For $L^{C_0}\le X\le M^\nu$
the exception cost is $\ll L^C M X^{-200}$ since
$(800\beta+1)\nu<1$.

At any earlier stratum of height $R\le Y'\le X^{1.2}$,
fewer than $Y'X^{-0.15}$ holes have a cofactor divisible by a
prime in $(R,4R]$. Suppose there are $N\ge Y'X^{-0.15}$.
At some nonzero frequency modulo its final modulus $P$ the
energy must be at most $2L$, since otherwise Fourier inversion
as in [the divisor bound](cutoffs.md#4-a-bound-for-the-omitted-cofactors)
gives a nonempty zero subsum. Here $N\gg L$. As there, at
least half the $j$ divide one of $O(1+Y'\sqrt{L/N})$ nonzero
integers of log size $O(L)$. Each such integer has $O(L)$
prime divisors in the indicated range, each accounting for at
most $Y'/R$ cofactors. This would give
$$
 N/2\ll (1+Y'\sqrt{L/N})LY'/R,
$$
impossible since the ratio of the right side to $N$ is
$O(L^{3/2} X^{0.6+0.225-\beta})$. Increase $C_0$ if needed.

If $X^{1.2}\le M^\nu$, charge the larger heights trivially
by $T(X^{1.2})$. Otherwise $X>M^{\nu/1.2}$ and the divisor
bound gives at most $Y'X^{-0.15}$ holes even at all larger
heights. Thus
$$
 T(X)\ll L^C M X^{-200}
 + L^4 X^{-0.15}T(X^\beta)
 + L^4\mathbf 1_{X^{1.2}\le M^\nu}T(X^{1.2}).
$$
Multiply by $X^{160}$ and use the supremum of $U^{160}T(U)$
on $[1,M^\nu]$. The coefficients on this supremum are
$O(L^4(X^{-0.07}+X^{-32}))$, together below $1/2$ by the choice
of $C_0$. Below $L^{C_0}$ the trivial bound suffices at the
cost of another fixed power of $L$. This proves (3).

## 5. The square-root congruence

Every prime power $q>\sqrt M$ dividing $E$ has at least $H_q/L^5$
clear rich sites, where $H_q=M/q\ge L^{1200}$. This follows
from the stopping rule above $B$ and from Section 4 for $q\mid B$.
In this and subsequent uses take the exact power at the site, so
the cofactor is coprime to its base prime.

Flag these sites independently with probability $10^{-6}$ and
retain only isolated flags, those with neither neighbour flagged.
Within a stratum the indicators are independent by spacing,
with probability at least $10^{-6}(1-10^{-6})^2$ each. Chernoff
and a union bound give simultaneously at least $10H_q/L^6$
retained sites at each power. Starting at $A_0$, take these
powers in descending order. For $q=p^i$ the current modulus $F$
has $p$-part $q$. Delete a subset of the reserve to make
$F(\sigma-z)$ zero modulo $p$ by the rich list estimate, then
divide $F$ by $p$. Indeed $F/(qj)$ is a fixed unit times $1/j$
modulo $p$. All retained sites are clear and mutually nonadjacent.
This ends at $D(\sqrt M)$ and works for any target in the stated
coset. The reverse implication follows by divisibility.

## 6. Exact lifting and a nested choice of dilations

For the rest assume the conditions for exact lifting. Return to
$A_0$ before the deletions of Section 5. We construct an interval
of deletion masses on the grid $E^{-1}\mathbb Z$. The small
levels need protection even when an exceptional set of holes
could contain every neighbour of one fixed construction.

Put $\eta=10^{-5}$, $K_0=L^A$ with $A$ a sufficiently large
fixed constant, $K_{i+1}=K_i^2$, and stop at the last $i=b$
with $K_i^9<M^\eta$. Put $N=\lceil K_0^{40}\rceil$ and
$T_0=K_0^9$. We need odd squarefree integers
$$
 M/N<w_0<1.01M/N,\qquad w_{i+1}\mid w_i,\qquad
 0.9 K_i^{40}<M/w_i<2K_i^{41}.
$$
Every prime in $w_i$ will be greater than $K_i^{18}$ and less
than $\sqrt M$. The additional requirements are as follows.

1. For the initial construction of
   [the mandatory omission proof, Section 1](mandatory.md#1-a-common-dilation-for-the-initial-levels)
   at scale $N$, avoid at the neighbours of every starting site
   and of one member of **each** list after dilation by $w_0$
   all prime-power parts above $M/K_0^{100}$. Include both
   residue and extra width lists. Here and below a part is a
   maximal power of one prime dividing a site.
2. For every $i$ and every positive integer $n\le 2K_i^{41}$,
   neither neighbour of $w_i n$ may be a frozen hole of height
   at least $K_i$.

### Sampling

Choose independently primes $r_i\in(K_i^{40},K_i^{41}]$ for
$i<b$, and two more primes $a_1,a_2$ in
$(M^{0.30},M^{0.31}]$, with probabilities proportional to their
reciprocals. Write $a=a_1a_2\prod_{i<b}r_i$. Choose a last prime
$\ell$ uniformly in $(M/(Na),1.01M/(Na))$. Put
$w_i=a_1a_2\ell\prod_{i\le j<b}r_j$. The bounds follow from
$\prod_{j<i}K_j=K_i/K_0$, the bounds on $w_0$, and
$K_b\le M^{\eta/9}$. In particular $M^{0.37}<\ell<M^{0.41}$
for large $M$. The only possible repetition, $a_1=a_2$, has
probability $o(1)$ and is discarded.

Any particular $w_0$ has probability at most $L^{C_1}N/M$ for
an absolute $C_1$ independent of $A$. Indeed the normalizing
prime sums are bounded below by an absolute positive constant
by Mertens, there are $O(\log L)$ factors, and the final choice
costs $O(LNa/M)$ by the prime number theorem. The disjoint
size ranges determine the factors up to the order of $a_1,a_2$.
A particular $w_i$ thus has probability at most
$O(L^{C_1}K_i^{41}/M)$, by the number of possible prefixes
$w_0/w_i\le (K_i/K_0)^{41}$.

For requirement 2, at most $2T(K_i)$ possible dilations fail
for a given $n$. By (3) and $K_i<M^\nu$ the total probability
of failure is
$$
 \ll L^{C+C_1}\sum_{i\le b} K_i^{82-160}=o(1).
$$
Take $A$ large enough in this inequality. For requirement 1
the proper powers cost $o(1)$ even after summing over all $N$
possible sites. There are $O(\sqrt M L K_0^{100})$ multiples
through $M$, so use the point probability for $w_0$.

### The initial prime sieve

For the remaining prime exclusions condition on $a$. For any
fixed $h$ distinct candidates $n_i$ of the initial construction,
the probability that each has a neighbour with a prime above
$M/K_0^{100}$ is at most $L^{-h+o(1)}$. We give the details
because the last factor is itself required to be prime.

Fix signs and write $a\ell n_i\pm1=c_i p_i$ with
$c_i\le K_0^{100}$. The congruences, if consistent, put $\ell$
in one class modulo $C'=\operatorname{lcm}_i c_i$, since
$\gcd(an_i,c_i)=1$. Parametrize by $\ell=\ell_0+C't$.
Sieve the $h+1$ integral linear forms giving $\ell,p_1,\ldots,p_h$.
Their roots are distinct modulo primes above $L^{C_2}$ not
dividing $a$ for a sufficiently large fixed $C_2$. Indeed
$C',n_i,c_i$ are bounded by fixed powers of $L$, and
$n_i(\pm1)-n_j(\pm1)$ for distinct candidates is nonzero.
The extra root $\ell=0$ cannot be a root of a neighbour.

Write $Z=M/(NaC')$, with $\log Z\asymp L$ uniformly. The
[arithmetic large sieve, Theorem 0.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
with limit $Z^{1/3}$ gives $O(ZL^{-(h+1)+o(1)})$ survivors.
For the denominator use just the indicated sieve primes up to
$Z^{1/(100(h+1))}$. The Euler product of $1+(h+1)/(s-h-1)$
there is $L^{h+1+o(1)}$ by Mertens, even after excluding
divisors of $a$ (increase $C_2>2$). Its normalized weights
have expected log modulus at most $(1+o(1))\log Z/100$,
so at least half the weight survives truncation. All sought
prime values are larger than the sieving primes. Divide by the
number $\gg M/(NaL)$ of choices for $\ell$. Finally
$\sum_{c_i\le K_0^{100}}1/C'=L^{o(1)}$, by bounding its Euler
product by $\prod_{s\le K_0^{100}}\sum_{e\ge0}(e+1)^h/s^e$
over primes. This proves the probability estimate.

Use $h=1$ for the $O((\log N)^{0.65})$ starting sites and
$h=h_0>14A+1$ for each of the $O(K_0^{13.5})$ lists of
$h_0$ choices, as constructed in the cited proof. A union bound
establishes both requirements simultaneously.

## 7. Preparing sites for the grid

Use the initial construction just protected. Its hypotheses on
size are precisely $N=\lceil K_0^{40}\rceil$, $T_0=K_0^9$.
It supplies a deletion interval of step $1/(w_0D(T_0))$ and
width $\gg K_0^{13.5}/(M\log K_0)$, using even sites between
$0.39M$ and $0.48M$. Both endpoints are $o(1)$ in mass.
The initial modulus divides $D(\sqrt M)$ by the factor sizes
and coprimality. Each site avoids all frozen holes at its
neighbours by the two requirements.

From this modulus up to $E$ visit the prime powers dividing $E$
in increasing order, skipping those already dividing the
current modulus $F$. When $q=p^f$ is visited multiply $F$ by
$p$. We prepare sites dividing $Fp$ but not $F$, so different
steps have disjoint sites. All are interior divisors of $E$.
At a site $qj$ of this kind the scaled residue $Fp/(qj)$ is
a fixed unit times $1/j$ modulo $p$.

### The range $T_0<q\le M^\eta$

Use the unique stage $K_i^9<q\le K_i^{18}$, and write $K=K_i$,
$w=w_i$, $J=M/(wq)$. Thus $J\ge0.9K^{22}$. Use
[Sections 2–3 of the mandatory omission proof](mandatory.md#2-a-protected-rectangle-at-every-later-prime-power)
at scale $M/w$ and multiply sites by $w$. Concretely, choose
distinct primes $u,v\in(2K,4K)$ different from $p$, put
$W=uv$, and take the columns $s_l=1+2lW$, $1000\le l\le1099$,
omitting multiples of $p$. As there, choose $d_0$ coprime to
$pW$ of parity even for odd $p$, odd otherwise, with parts
at most $10K^2$ and
$$
 0.38J/(K^8(1+2000W))<d_0<0.39J/(K^8(1+2000W)).
$$
The construction by successive prime divisions applies since
$J\ge K^{12}$ and $K\gg L$. Use the even sites $wqd_0 x s_l$
with odd $K^8<x<1.05K^8$ coprime to $p$, now imposing
$$
 wqd_0 x\equiv1\pmod u,\qquad
 wqd_0 x\equiv-1\pmod v .
$$
These sites lie strictly between $0.38M$ and $0.48M$.
The new factor $w$ is a unit at both protecting primes.
Discard also rows where either forced prime divides its
neighbour twice for some column. Each condition costs
$O(K^6/K+1)$ rows by counting one further class along the
progression of step $2W$.

Thus neither neighbour can have a part above $M/K$ by exact
divisibility. Requirement 2 covers every other frozen hole.
The original collision and part exclusions still cost $o(K^6)$
rows since the step and the bounds on $x,d_0,s_l$ are unchanged.
All parts of $d_0xs_l$ are below $q$, and all factors of $w$
are above $q$ and divide $w_0$, so the sites indeed divide
$Fp$ but not $F$. Counters for the scaled residues gain just
a common unit. The cited quiet-row proof gives all residues
using the first quarter of rows and uses the other three quarters
for width. It tolerates a further one percent loss per quarter
as verified in the [mixed-parity proof](parity.md#4-simultaneous-selection-without-adjacent-deletions).
In particular its block length $\lceil K\rceil$ and the
$\gg K^2$ energy bound still suffice with $p\le M$.

### The range $M^\eta<q\le\sqrt M$

Write $q=M^x$, $H=M/q$, $\eta<x\le1/2$. We claim there are
$\gg H$ clear even sites $qj$ in $(M/2,3M/4)$ with $p\nmid j$
and every part of $j$ strictly below $q$. Constants here can
depend on $\eta$.

Prescribe a prime divisor of each neighbour in
$(M^{0.47x},M^{0.48x}]$. Also prescribe $l=\lceil4/x\rceil$
distinct prime divisors of $j$ in
$$
 (M^{(1-2x+0.01x)/l},M^{(1-2x+0.02x)/l}].
$$
Take all primes distinct and different from $p$. The intervals
have reciprocal prime sums bounded below uniformly, by Mertens
and compactness, with $l$ bounded. The combined modulus is at
most $M^{1-1.02x}=HM^{-0.02x}$. CRT, the required parity of
$j$ and exclusion of multiples of $p$ give $\gg H$ representations
after summing. The count is uniform even for $p=2$, when $j$
must be odd. Each integer has boundedly many prime factors in
these ranges since their lower exponents have a positive minimum,
so there are $\gg H$ indices. Remove indices with square
divisibility in any indicated range at its respective expression
by summing $O(H/s^2+1)$ over the possible primes $s\ne p$,
costing $o(H)$ since the upper bounds are at most $M^{0.48x}$.
The prescribed factors of $j$ are individually below $q$, and
the remaining cofactor is below $M^{0.99x}$. Exact divisibility
proves the part condition.

As in Section 4 any neighbouring frozen hole has height above
$R=M^{0.47x}$. Each stratum hits at most $2(H/d'+1)$ indices
where $d'$ is its power, by counting the two progressions
(the same base prime cannot hit). The total loss is at most
$$
 2H T(R)/M+2T(R)/R=o(H),
$$
since $(13/6)0.47>1$ in (2). This proves the claim.

Even if just half the list survives, we can use at most
$C_3\sqrt p$ sites for all residues and another
$\lceil10C_3\sqrt p\rceil$ for width for a fixed $C_3$.
Indeed each residue of $j$ occurs at most $1+H/p$ times,
and $H\ge q\ge p$. For sufficiently large $p$ there are thus
more than $2\lceil\sqrt p\rceil$ distinct residues. Use the
restricted sum theorem as in
[the switch proof, Section 1](switches.md#1-extending-an-interval-on-a-lattice).
For the remaining bounded primes use $p-1$ nonzero weights,
increasing $C_3$ to cover them. The reserves fit since
$H/\sqrt p\ge M^{1/4}$.

### Above the square root

Here use the clear rich lists of Section 5. Exclude first all
sites bordering an initial site. For $H_q<K_0^{100}$ there
are no such contacts by requirement 1. Otherwise even the loss
of $2N$ sites leaves at least $H_q/(2L^5)$ choices. Flag as
in Section 5. Keep $\lceil H_q/L^6\rceil$ isolated flags
for residues and $\lceil 2/\delta\rceil$ times that many others for width.
These suffice by the rich list estimate, with room in the
Chernoff bound even after the initial exclusions, since the
mean divided by $H_q/L^6$ tends to infinity.

At each medium rectangle discard any row next to any flag.
The probability per row is at most $200\cdot10^{-6}$ and
each row shares possible neighbouring flags with at most
200 others. Colour within a quarter in 201 colours and apply
Hoeffding within colours as in the mixed-parity proof, for
failure probability $\exp(-\Omega(K_i^6))$ of losing over
one percent. At a level of the second range discard sites next
to any flag. Their loss indicators within one level are independent
by spacing, with probability at most $2\cdot10^{-6}$, so half
survive except with probability $\exp(-\Omega(H))$. All failure
probabilities sum to $o(1)$ over at most $M$ powers. Fix
a successful outcome. All prepared sites are now mutually
nonadjacent, since below the square root we used only even sites
(including the square-root level itself if present). They are also
clear of frozen holes.

## 8. Width and final mass

A group of total mass $h$ covering the next digit moves a
covered interval $[a,b]$ of step $1/F$ to $[a+h,b]$ on the
finer grid. Subtract the subset with the correct residue.
Each extra weight on that grid can then be added individually
to extend the right endpoint by its weight, provided it is
below the remaining width. We verify the available widths.

* The first range uses $O(K_i^6)$ sites per step. The extra
  quarters more than compensate the mass cost with net width
  $\gg K_i^6/M$ by the quarter counts and the location of
  the sites. The initial width suffices at stage zero. At each
  later stage, the primes from $K_i^9/2$ to $K_i^9$ in the
  previous stage supplied $\gg K_i^{12}/(M\log K_i)$ width,
  since $K_{i-1}=\sqrt{K_i}$. At most $O(\log L)$ of those
  primes were preincluded in $w_0$.
* For the second range the cost is $O(\sqrt p/M)$ with net
  width gain $\gg\sqrt p/M$. For levels through $2M^\eta$
  even the primes in $(M^\eta/2,M^\eta]$ supply ample width.
  For larger $q$ the primes in $(q/2,q)$ give
  $\gg q^{3/2}/(M\log q)$, allowing for the same skips.
* At the start of the final range this gives width
  $\gg M^{3/4}/(M L)$. The cost per step is $O(\sqrt M/M)$.
  The reserve of $\lceil2/\delta\rceil$ times the size of the
  residue group more than restores it since weights are between
  $1/M$ and $1/(\delta M)$.

All steps have ample slack for adding the first extra weight.
The total site count is $o(M)$. Indeed the first range and
initial sites cost $O(N+M^\eta M^{6\eta/9})$, the second
$O(M^{3/4})$, and the last $O_\delta(M/L^6)$ by disjointness
and the stratum size argument of Section 2. Thus the endpoints
of the final deletion interval are $o(1)$ and its width exceeds
$1/(\delta M)$.

Only $o(M)$ sites belong to frozen strata. Those of height below
$K_0$ cost $o(M)$ by the prime reciprocal sum above $M/K_0$ and
the $O(\sqrt M L K_0)$ bound for proper powers. The others cost
$o(M)$ by (3). Thus $\sigma(A_0)=S+o(1)$. Now add every unused
even interior divisor of $E$ except neighbours of any frozen hole
or prepared site. The excluded positions cost $o(1)$ in mass
and the new weights sum to $S/2+o(1)$ by alternating series.
Each is on the grid and smaller than its width. Consequently the
covered interval includes $\sigma(A_0)-z$, which is on that grid
and between $\delta+o(1)$ and $S/2-\delta+o(1)$. The corresponding
deletions give the asserted equality.

## 9. Keeping the short rows and approaching the endpoint sums

One can keep the short choices fixed and reduce the loss at the
endpoints to a negative power of the logarithm.

**Corollary.** Fix $a\ge1$, put $U=L^a$, and prescribe arbitrary
bits at all sites with a part above $M/U^{1200}$. Take
$\delta M\le m\le0.37M$ for fixed $\delta>0$. Suppose some
allowed set with these bits passes the $B$ test at $z$. Let
$s_-,s_+$ be the minimum and maximum reciprocal sums over all
allowed sets with just these bits prescribed, **without** any
congruence. For sufficiently large $M$ every point of
$$
 (z+B^{-1}\mathbb Z)\cap
 [s_-+U^{-5},\ s_+-U^{-5}]
$$
is attained with the prescribed bits.

To prove this choose the maximal solution in Section 2 subject
to keeping the prescribed bits. For large $M$ the prescribed
strata all lie above the cutoff of $B$. Freeze them first.
The zero-subsum restriction is needed only in the remaining
strata. Use $U$ in place of $L$ in the definition of richness,
selection thresholds, size of retained lists and polynomial
losses in Sections 2–5. The rich estimate in
[the cutoff proof](cutoffs.md#very-long-lists) applies verbatim
at this scale. Its column argument needs $U\ge L$ and the prime
reciprocal sum on $(U^{30},U^{40}]$, and the energy for
$H\ge U^{120}$ is $\gg H/U^{86}\gg L$. The estimates (1)–(3)
hold with losses $U^C$ in place of $L^C$. The progression counts
there need only $Y/s\gg U^{200}$, or $Y/(st)\gg U^{200}$
in the direct case. Take $X\ge U^{C_0}$ with $C_0$ so large
that $X^\beta>U^{1200}$. Thus the charged holes in these estimates
are always in unprescribed strata. The supremum proof of (3)
uses the trivial bound below $U^{C_0}$ as before. In the dilation
construction continue to use $K_0=L^A$, increasing $A$ after $a$
so $K_0>U^{1200}$, $T(K_0)\ll M/U^{10}$ and the probability
bound in requirement 2 still tends to zero. The initial prime
sieve still uses $L$ and the same choice $h_0>14A+1$.

We claim that the frozen strata **outside** the prescription cost
$O(M/U^{10})$ sites. Selections of height at least
$K_0$ cost at most $2T(K_0)$ including their higher powers,
so (3) suffices for them.
For a selection of height $U^{1200}\le H<K_0$ the two-prime
count of Section 3 in the full interval gives $\gg H$ rich
interior sites before blocking, excluding the base prime. Thus
$\gg H$ sites touch earlier holes. As usual the selected height
pays for all its higher powers. If at least half the contacts
go to heights at least $K_0$, the bound on $T(K_0)$ pays for
these selections, since each hole is used at most twice.

Otherwise one sign has $\gg H$ hits $dj\pm1=h r$ with
$h<K_0$ and $r>M/K_0$ a prime power. Hits on proper powers
cost $O(K_0\sqrt M L)$ in total, so we may pay for all selections
where they make up at least half these hits. For the rest,
group by $Y\le H<2Y$ dyadically. At least $cY$ distinct
$j\le2Y$ give hits with prime $r$, for some fixed $c>0$.
Each $dj\pm1$ in this list avoids primes in
$(L^{A+1},L^{A'}]$ for any fixed $A'>A+1$ and large $M$.

Here is the short sieve argument, as in the
[dilation count](dilations.md#3-counting-the-levels-that-may-fail).
Fix a sign and $k=\lceil L^{1/2}\rceil$ distinct indices.
The sieve primes exclude $k$ distinct classes of $d$ each.
With limit $M^{1/3}$ the arithmetic large sieve bounds their
survivors up to $M$ by $O(M(2(A+1)/A')^k)$. Indeed the full
denominator product is at least
$\exp(k(\log(A'/(A+1))+o(1)))$, and under its normalized
weights the expected log modulus is $O(k A'\log L)=o(L)$.
Each selected $d$ supplies at least $(cY/2)^k$ ordered tuples
out of $2(2Y)^k$ including signs. Take $A'$ so large that
$8(A+1)/(cA')<1/2$. This gives $O(M2^{-k})$ choices per
range. Even paying $O(K_0)$ per choice and summing the ranges
proves the claim.

The prepared sites in Sections 6–8 now cost $O_\delta(M/U^6)$
in total, the levels above $\sqrt M$ using $\lceil H_q/U^6\rceil$
residue sites and the corresponding extra sites. The initial and
lower ranges still cost a fixed power of $M$ less than one.
The Chernoff estimates apply with $H_q\ge U^{1200}$, and the
initial exclusion of $2N$ sites for $H_q\ge K_0^{100}$ is
negligible compared with $H_q/U^5$. Thus the prepared deletion
interval has both ends $O_\delta(U^{-6})$ and sufficient width.

The maximum $s_+$ simply restores all unprescribed sites. Hence
$0\le s_+-\sigma(A_0)\ll_\delta U^{-10}$. To enlarge the
deletion interval take a minimizing set for $s_-$ and use as
extra deletions its missing unprescribed sites, excluding all
sites in or next to unprescribed frozen sites or prepared sites.
The remaining deletions are pairwise nonadjacent, respect prescribed
holes because the minimizer does, and are at divisors of $E$.
Their mass is $s_+-s_-+O_\delta(U^{-6})$. Each can be added
individually by the width bound. This proves the corollary since
the errors are $o(U^{-5})$.

## 10. Checks and limits

Run `python3 -B problems/287/code/progressions.py` from the
repository root. The [checker](../code/progressions.py) verifies
the exponent arithmetic using fractions. On a model with prime
lists $3,5$ and $7,11$ it compares the separately centred counts
over independent residues with direct averaging along one period
of 1155 integers, including the fourth, sixth and eighth moments.
These are checks of the calculation, not numerical bounds for
large $M$.

The qualification on $M$ matters. Take $m=2$, $M=8$ and
$z=119/120$. The set $2,3,5,6,8$ has sum $53/40$, so
$B=6$ passes. None of the 13 allowed sets passes with
$D(\sqrt M)=2$. The target lies within the mass margins even
with $\delta=1/100$.

The original single-progression experiment was more demanding
than the proof requires. For $M=h^2$ take all prime powers
$h<q=p^i\le9h/8$ and $H/2<j<3H/4$ with $H=M/q$ and $p\nmid j$.
For each sign multiply the primes below $h$ occurring exactly
once in $qj\pm1$. A joint hit requires **both** products to exceed
$H^{19/25}$. The last two columns give a progression attaining
the smallest hit fraction and that fraction, reduced.

| $h$ | Powers | Indices | Joint hits | $q$ | Minimum |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | 2 | 30 | 4 | 67 | 2/15 |
| 128 | 3 | 91 | 13 | 131 | 3/31 |
| 256 | 7 | 423 | 56 | 281 | 2/29 |
| 512 | 9 | 1074 | 142 | 557 | 10/117 |
| 1024 | 18 | 4361 | 617 | 1091 | 29/240 |
| 2048 | 36 | 17149 | 2615 | 2281 | 5/46 |
| 4096 | 60 | 57852 | 9280 | 4159 | 138/1009 |

These counts do not prove a uniform positive density. Instead
Section 4 controls the number of possible blocking strata,
so much smaller divisors suffice.

For #287 the unresolved question includes whether the exact
high test can pass at one in a span outside the checked range.
The test still couples consecutive sites in distinct short
rows. Our estimates on the propagation of longer rows do not
force a contradictory pair or component there. Section 9 still
leaves two small intervals at the ends of the attainable range.
The theorem is asymptotic and gives no numerical bridge between the
[finite certificate](mandatory.md#finite-certificate) and
[Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1).
