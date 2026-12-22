# How far can a change of cutoff propagate in Erdős #287?

David Rosa · Partial result

## 1. Scope

For integers $2\le m<M$ put $I=[m,M]\cap\mathbb Z$,
$D(x)=\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)$ and $D=D(M)$.
Allow sets $A\subset I$ containing both endpoints and missing no
two consecutive integers. For a rational $z$ with $Dz$ integral,
write $\sigma(A)=\sum_{n\in A}1/n$. Fix a final cutoff
$$
 D(\sqrt M)\mid B\mid D .
$$
We want to decide if some allowed set satisfies
$$
 B(\sigma(A)-z)\in\mathbb Z. \tag{1}
$$
This is necessary for equality to $z$. In #287 we take $z=1$.
Even the strongest test here, $B=D(\sqrt M)$, can leave a
nonintegral sum. The estimates below use no assertion about
prime pairs or the eventual answer to #287.

The decision procedure lowers different prime exponents at different
times. It branches only when there are too few clear sites, apart
from higher powers that must be taken first. It can stop with a
guarantee that **every** refinement of the remaining residue works.

For a prime power $d=p^i$ dividing $D$ but not $B$, its stratum
consists of the sites $dj\in I$ with $p\nmid j$. Its height is
$H_d=M/d$. These strata are disjoint because $d>\sqrt M$.

**Theorem.** For $m\le M/2$ the procedure in Section 5 decides
(1). Uniformly over targets, cutoffs, branches including unsuccessful
ones, and $1\le X\le\sqrt M$, the strata explicitly tested on
one branch satisfy
$$
 \sum_{d\ \mathrm{tested},\ H_d\ge X} H_d
       \le M^{1+o(1)}X^{-1/3}. \tag{2}
$$
In particular at heights at least $M^\alpha$, for fixed
$0<\alpha<1/2$, the number of powers tested is at most
$M^{1-4\alpha/3+o(1)}$. The holes on those strata can be specified
by at most $M^{1-2\alpha/3+o(1)}$ bits along the branch.
These are bounds on the part requiring explicit choices. They
do not bound the number of branches by a polynomial or charge
the work of scanning for the next deficient stratum.

Section 7 sharpens the count over **all** heights. A refined
version tests at most $(1+o(1))(M-m)\log\log M/\log M$
sites per path. The leading constant is necessary for the
guarantee covering all remaining refinements.

Every hypothetical counterexample with $M$ large has
$m\le M/e+1\le M/2$ by the integral bound on the harmonic sum.
So the theorem covers all those spans, without fixing their start
at $\lceil M/3\rceil$.

## 2. A single move and a persistent obstruction

At a current cutoff $B\mid E\mid D$, replace $B$ by $E$ in (1)
and include all divisors of $E$ in $I$ provisionally. Restoring
them preserves the test and the gap condition. For $p\mid E/B$
put $q=p^{v_p(E)}$. On moving to $E/p$, precisely the sites in
the stratum of $q$ become variable. Indeed $j\le M/q<\sqrt M$
there. For a passing assignment $A$ the children are obtained by
omitting a subset of the interior $qj$ whose two neighbours are
present, subject to
$$
 \sum_{qj\ \mathrm{newly\ omitted}}j^{-1}
 \equiv (E/q)^{-1} E(\sigma(A)-z)\pmod p. \tag{3}
$$
The sites are separated by at least three. Multiplication by
$E$ proves the formula, including the carry from higher powers.
Every child has a unique parent by restoring this stratum.
This works for empty strata too.

On an untouched stratum $r$, fix any list of interior candidates.
Count those with both neighbours present and divide by $H_r$
to get $c_r$. The same conclusions hold for the linear score
$l_r$ that instead sums the two inclusion bits minus one
per candidate, with the same divisor. In the
[weighted test](residue-components.md#5-leaving-the-shorter-strata-to-the-exact-test)
the list additionally requires $P^+(j)>\log M$, with $P^+$
the largest prime factor and $P^+(1)=1$.

Both scores decrease weakly from parent to child. Thus the maximum
of any fixed nonnegatively weighted sum on untouched levels can
only decrease when retesting, even with arbitrary changes of
assignment. For $c_r$, if transferred levels had total probability
weight $w<1$, the normalized restriction has new maximum at most
the old maximum divided by $1-w$, by nonnegativity. This last
claim need not follow for signed scores.

If $r,q>2\sqrt M$, at most one hit $rj+\epsilon=qh$ with
$\epsilon=\pm1$ is possible. Two hits give
$r\mid h'\epsilon-h\epsilon'$ with $h,h'\le\sqrt M$, forcing
equality of signs, cofactors and sites. Thus a surviving parent
loses at most one unit of unnormalized clearance per such level.
The best parent may have no child.

## 3. Moving the worst level

Take $m=3239$, $M=9715$, $z=1$ and initially $E=D/607$.
Play the clearance game on just $883,331,467$ with the largest
prime factor restriction above. For each probability weighting
maximize the weighted score over passing assignments, then minimize
over weights. The initial minimum is $883/M$, attained uniquely
by concentrating on 883. After moving 883 the minimum on the two
remaining levels is $3\cdot467/M$. Yet **both** remaining
individual maxima have fallen, even though neither level touches
the newly tested stratum.

Here is the calculation. The inclusion sets of cofactors solving
the zero equation at 607 and their unnormalized clear counts are

| Included at 607 | 883 | 331 | 467 |
| --- | ---: | ---: | ---: |
| none | 0 | 7 | 3 |
| 6, 7, 8, 10, 13 | 0 | 8 | 4 |
| 7, 8, 11, 14, 16 | 1 | 7 | 3 |
| 7, 9, 11, 13, 14, 15, 16 | 1 | 7 | 3 |

The last two rows alone prove uniqueness of the minimizing weight,
since $7\cdot331$ and $3\cdot467$ both exceed 883. The only
solution at 883 omits the entire stratum. Its site $9713=11\cdot883$
forces $9712=16\cdot607$ present, eliminating the first two
parents. The two lost contacts are $3641=11\cdot331$ and
$6071=13\cdot467$. They now need 3642 and 6070 respectively,
both forced absent. The three pairs listed here are all the
adjacencies among these four rows.

Moving both remaining levels still works. Of the 3162 and 36
solutions of the individual equations at 331 and 467, respectively
1581 and 12 include the required contact. Thus exactly
$2\cdot1581\cdot12=37944$ assignments pass with all four rows.
A candidate blocked for deletion can be precisely the inclusion
needed by the actual residue test. The example uses a selected
subsystem in the previously checked range. At the square-root cutoff the span fails.
The primes 6637 and 3319 have cofactor lists $1$ and $1,2$,
so the zero equations force consecutive omissions 6637 and 6638.

## 4. A bound for the omitted cofactors

Write $L=\log M$, $R=\max_{1\le t\le3M^2}\tau(t)$, where $\tau$
counts positive divisors. Use the threshold
$$
 b(H)=\left\lceil100\left(R+L+(RH\sqrt L)^{2/3}\right)\right\rceil .
$$
Here $R=M^{o(1)}$. Indeed for any $\eta>0$ the divisor factor
$e+1$ is at most $p^{\eta e}$ for $p\ge2^{1/\eta}$, and for
each smaller prime a constant multiplier suffices.

**Lemma.** Take $N\ge b(H)$ distinct positive $j\le H\le\sqrt M$
coprime to a prime $p$. For any power $2\le P=p^k\le M$,
subset sums of $1/j$ modulo $P$ realize every residue, including
zero by a nonempty subset.

At a nonzero frequency $1\le t<P$, take centred representatives
$a_j$ of $t/j$ modulo $P$. If $\sum(a_j/P)^2\le2L$, at least
$N/2$ of the indices satisfy $|a_j|\le2P\sqrt{L/N}$. Then
$$
 j a_j=t+sP,\qquad |s|\le 1+2H\sqrt{L/N}.
$$
Each right side is nonzero of absolute value at most $3M^2$ for
the counted indices and has at most $R$ possible divisors $j$.
Thus $N/2\le R(3+4H\sqrt{L/N})$, impossible by the threshold.
This also treats frequencies divisible by $p$.

Choose subset bits independently and fairly. Each nonconstant
Fourier coefficient of their sum has modulus
$\prod_j |\cos(\pi a_j/P)|\le\exp(-2\sum(a_j/P)^2)<M^{-4}$.
Fourier inversion gives each residue probability at least
$(1-M^{-3})/P>2^{-N}$. This proves the lemma.

Choose an inclusion-maximal solution of (1) if any exists.
In a stratum $d=p^i$, put $P=d/p^{v_p(B)}$. Its omitted
cofactors cannot have a nonempty zero subsum modulo $P$.
Otherwise restore the corresponding sites. The change to
$B\sigma$ is integral since $B/p^{v_p(B)}$ is divisible by each
cofactor and is a unit modulo $P$. The gap constraint is preserved.
Consequently the number of omissions is less than $b(H_d)$.
This argument uses the **final** cutoff. An immediately removable
zero modulo $p$ could change a later carry.

## 5. The decision tree

Begin at $E=D$ with every site present. Always scan the untested
strata, those dividing $E$ but not $B$. Here use **all** interior
sites of each stratum with both neighbours present. Call a stratum
deficient if the count is less than $1000 b(H_d)$.

* If any stratum is deficient, select one, say the smallest $d$.
  Test it and all untested higher powers of its prime in descending
  order, by (3). Branch on the possible deletions at each power,
  discarding any deletion set with a nonempty zero subsum for
  the final modulus $P$ of Section 4. Keep previously tested bits
  unchanged on each branch. Resume scanning after the whole group.
* With no deficiency, accept. A node with no passing children at
  a required test rejects. Acceptance at any leaf suffices.

Completeness follows by projecting an inclusion-maximal solution
onto the tested bits, restoring all other sites. Restored sites
divide the current cutoff. Section 4 ensures this branch survives.
A failed attempt to extend one particular parent says nothing about
the other parents.

For soundness at an accepting leaf, flag each listed site independently
with probability $1/3$, retaining it only if neither neighbour was
flagged. Within any one stratum the indicators are independent by
spacing, each with expectation at least $4/27$. The probability
of retaining fewer than $b(H_d)$ sites there is at most
$\exp(-1000b(H_d)\cdot4/(27\cdot8))$ by the half-mean Chernoff
bound. The sum over at most $M$ strata is below one. Fix such a
simultaneous choice. Visit all remaining powers in descending order.
The retained sites stay clear and the lemma with modulus $p$ supplies
(3) for every carry. This works unchanged for every target $z'$
with $E(z'-z)$ integral at the leaf. The same reserve works for
them all. These probabilistic choices can also be found by finite
enumeration.

For a finite implementation one may accept earlier whenever
pairwise nonadjacent clear lists with full coverage modulo each
$p$ have actually been found. Even branching at an arbitrary
untested level when this shortcut fails gives an exact decision,
though (2) uses the stated deficiency rule.

## 6. Counting all the transfers on a path

Let $T(X)$ be the sum in (2) on any path, charging a whole
selected group even if its last attempted test fails. The
disjoint strata give $T(1)=O(M)$ for $m\le M/2$. Indeed for $H_d\ge 20$
there are $\gg H_d$ sites by counting cofactors in $(H_d/2,H_d]$
coprime to the base prime. Smaller heights contribute $O(M)$
even paying for every integer $d\le M$.

Fix $0<\theta<1/2$. For any fixed $\delta>0$ we claim uniformly
for $X\ge M^\delta$ that
$$
 T(X)\ll_{\theta,\delta} M^{o(1)} X^{-\theta/3} T(X^\theta). \tag{4}
$$
Consider a group selected at $d=p^i$ with $H=H_d\ge X$.
All the higher powers charged along with it have total height
at most $H$. There are $\gg_{\theta,\delta} H$ indices $H/2<j<3H/4$,
$p\nmid j$, for which **each** of $dj-1,dj+1$ is divisible by
a prime between $H^\theta$ and $H^\phi$ for some fixed
$\theta<\phi<1/2$.

Indeed choose distinct primes $s,t$ in that range other than $p$,
one per sign. The Chinese remainder theorem and exclusion of
multiples of $p$ give $\gg H/(st)$ indices since $st=o(H)$.
The reciprocal prime sum tends to $\log(\phi/\theta)>0$ by
Mertens' theorem. The multiplicity per index is bounded in
terms of $\delta,\theta$ since both neighbours are at most
$M\le H^{1/\delta}$. This gives the count with a constant allowed
to depend also on $\delta$ in (4).

Only $o(H)$ of these sites are clear by deficiency and the bound
on $b(H)$. Charge each of the others to one already tested
neighbouring hole. Its stratum $d'$ exceeds $\sqrt M$ and is
coprime to the indicated prime on that side. To see the latter,
discard indices with any square of a prime in the range dividing
either neighbour. This costs
$O(\sum_s(H/s^2+1))=o(H)$, by the two progressions for each
$s\ne p$. A first power in the range is too small to be $d'$.
Hence the hole cofactor is greater than $H^\theta$, and
$H_{d'}>X^\theta$.

Over the entire path each hole receives at most two charges,
because different selected strata have disjoint sites and
previously chosen holes stay fixed. Section 4 bounds omissions
in an earlier successful test by
$$
 b(H_{d'})\le M^{o(1)}H_{d'}^{2/3}
 \le M^{o(1)}X^{-\theta/3}H_{d'} .
$$
Summing proves (4). In particular charging higher powers along
with a selected power never requires deficiency at those powers.

For $X\ge M^\gamma$ with fixed $\gamma>0$, iterate (4) a fixed
$k$ times with $\delta=\gamma\theta^k$. This gives
$$
 T(X)\le M^{1+o(1)}
 X^{-(\theta+\theta^2+\cdots+\theta^k)/3}.
$$
Take $\theta$ sufficiently close to $1/2$ and then $k$ sufficiently
large for any desired error in the exponent. Below $M^\gamma$
use $T(1)=O(M)$ and choose $\gamma$ arbitrarily small. This proves
(2) uniformly. Dividing by $X$ bounds the number of tested powers.
Recording each such power and its omitted sites costs
$O(\log M)$ bits per entry. The total number of holes there is
at most $M^{o(1)}X^{-1/3}T(X)$, proving the bit bound for the
chosen assignments, with a failure marker if needed.

## 7. A sharp bound including short strata

Here is a version that also controls heights below every fixed
power of $M$. Use this refinement of the rule in Section 5.
Put $V=2^{\lceil\sqrt{\lceil\log_2 M\rceil}\rceil}$, so
$\log V\asymp\sqrt L$. At a stratum with $N$ clear interior
sites use any of four lists

* all $N$ sites,
* those with $P^+(j)>L$,
* those with at least two distinct prime divisors of $j$ in
  $(U^{30},U^{40}]$, one list each for $U=L,V$. Call these
  sites rich at scale $U$.

A list of size $n$ passes if $n\ge1000L$ and at every nonzero
frequency modulo the base prime $p$, the $\lceil n/20\rceil$
smallest squared centred phases $(a_j/p)^2$ in it have sum
greater than $2L$. Declare a stratum deficient if and only if **no**
list passes. As before, test higher powers of its prime first,
even those that pass. All these comparisons are finite, and one may use
the first passing list. At termination use the flags of Section 5.
The probability of retaining fewer than $n/20$ sites is at most
$\exp(-4n/(27\cdot8))$, so a simultaneous outcome exists.
The retained sets give full residue coverage by the Fourier
argument of Section 4. The first list passes if $N\ge1000 b(H)$
by that section, so (2) still holds.

**Total cost theorem.** Assume $m\le M/2$ and write $u=\log L$. For any fixed
$\epsilon>0$, there is $c_\epsilon>0$ such that on every
path of the refined tree
$$
 T(L^{1+\epsilon})\ll_\epsilon M\exp(-c_\epsilon\sqrt L). \tag{5}
$$
Consequently the number of sites in tested strata is at most
$$
 (1+o(1))(M-m)\frac{\log\log M}{\log M}. \tag{6}
$$
The leading constant is best possible for a terminal certificate
that works for every refinement at the leaf, with $B=D(\sqrt M)$.
For $z=1$ all but $o(Mu/L)$ of the tested sites lie in strata
where the zero equation alone has only the all-omitted solution. The result concerns path
size. There may be many paths.

### Very long lists

Fix $U=L$ or $U=V$ and take $H\ge U^{1200}$. All richness
in this paragraph refers to this scale. We need the following uniform estimate
for $U^{120}\le Y\le\sqrt M$. Among rich $y\le Y$ coprime to a
prime $t$, for any nonzero frequency $c$ modulo any power
$2\le P$ of $t$ at most $M$, only $o(Y/U^6)$ have centred
residue of $c/y$ of size at most $P/(4U^{40})$.

Here are details extending the
[rich-site count](sparse-repair.md#how-many-rich-sites-can-be-missing)
to this whole range. Write $y=xs$ with $s$ a prime of the rich
interval and a different such prime dividing $x$. In a dyadic
piece $S\le s<2S$ starting at $U^{30}$, for fixed $x$ all
counted columns $s$ give the same integer $b_x=s a_{xs}$ by
congruence and size. Thus $xb_x=c+k_xP$ with $|k_x|\le 2Y$,
taking $1\le c<P$. Columns from different $k_x$ intersect in
$O(L)$ primes since they divide the nonzero difference.
Those $x$ with fewer than $S/U^8$ columns cost at most $Y/U^8$
pairs. Among the others there are fewer than $\lceil4U^8\rceil$
different $k_x$, since that many representatives would have
union size at least $4S-O(U^{17})>2S$. For each value, $x$
is divisible by a prime above $U^{30}$ dividing the same nonzero
integer $c+k_xP$ of logarithmic size $O(L)$. This gives
$O(LY/(SU^{30}))$ choices of $x$ per value. Count at most
$2S$ columns each and sum over $O(\log U)$ pieces to get the estimate.

As a result any rich list of size at least $Y/U^6$ passes the
phase test at height $Y$. Even the smallest twentieth contributes
$\gg Y/U^{86}\gg L$ at every nonzero frequency. The same
calculation with the final prime-power modulus, followed by
Fourier inversion as in Section 4, shows that fewer than $Y/U^6$
rich holes can have been chosen there on a continuing branch.

For any selected $d$ with $H\ge U^{1200}$, there are $\gg H$
indices $H/2<j<3H/4$ coprime to its base prime where **each**
of $j,dj-1,dj+1$ has four distinct exponent-one prime factors
in the rich interval. Indeed count twelve ordered distinct
primes, four per expression, excluding the base prime. The CRT
gives one class modulo their product, of size at most $U^{480}$,
and excluding multiples of the base prime still leaves a constant
times $H$ divided by that product. Mertens gives $\gg H$
representations since the reciprocal sum tends to $\log(4/3)$.
The second moment summed over $j$ is $O(H)$ by grouping pairs
of representations according to their coincidence patterns.
Each consistent system uses at most 24 primes, product at most
$U^{960}$, and the same reciprocal sums bound each pattern.
Cauchy–Schwarz gives the distinct count. Discarding any square
on any of the three expressions costs $o(H)$ indices by the
progression count $O(H/s^2+1)$ per prime and expression.

By failure of the rich list at $d$, all but $o(H)$ of these
indices can be charged to earlier holes. The four primes on
the blocking side all divide the cofactor by exact divisibility
and $d'>\sqrt M$, so that hole is rich with height $Y>U^{120}$.
As in (4), each hole is used at most twice. Summing $Y/U^6$
over all earlier strata costs $O(M/U^6)$ by $T(1)=O(M)$.
Thus $T(U^{1200})\ll M/U^6$. In particular use $U=V$ for
(5). We also use the positive proportion of blocked sites with
$U=L$ in the intermediate range below.

### Intermediate heights

We can suppose $0<\epsilon<1$. For a selected $d$ at height
$L^{1+\epsilon}\le H<L^{1200}$, there are $\gg_\epsilon H$
interior sites with $P^+(j)>L$ and $p\nmid j$ before blocking.
Count multiples in $(H/2,3H/4)$ of primes different from $p$
between $H^{1/(1+\epsilon)}$ and $H^{1/(1+\epsilon/2)}$.
Each count after excluding multiples of $p$ is bounded below by
a constant times $H$ divided by that prime. The reciprocal sum
has a positive limit and multiplicity is bounded.

Only $o_\epsilon(H)$ of those sites are clear. Indeed the
[small-phase bound (3)](parity.md#2-a-sharp-density-threshold-for-modular-reciprocal-sums)
with exponents $1+\epsilon,1200$ bounds the exceptional count
by $o(H)$ at each frequency. If a positive fraction were clear,
even the smallest twentieth in the second list would have energy
$\gg H^{1-2\eta}\gg L$ for the $\eta$ chosen there. Thus the
second list would pass.

For $L^{1200}\le H<V^{1200}$ we have the same conclusion about
the number of blocked sites from the rich list at scale $L$.
Throughout $L^{1+\epsilon}\le H<V^{1200}$ charge $\gg_\epsilon H$
sites as before. If at least half the charges go to strata with
heights at least $V^{1200}$, their
total cost is already bounded by the preceding estimate, counting
each hole at most twice. Otherwise one sign has $\gg_\epsilon H$
indices with
$$
 dj\pm1=h r,\qquad h<V^{1200},\qquad r>M/V^{1200}
$$
where $r$ is a prime power. Cases involving a proper power on
the right cost $O(\sqrt M V^{1201})$ in total charges by counting
their multiples, since there are $O(\sqrt M L)$ such powers.
If at least half the indicated hits use proper powers, this pays
for the whole group.

We recall the sieve count from
[the dilation proof](dilations.md#3-counting-the-levels-that-may-fail)
for the remaining cases. Group by $Z\le H<2Z$ dyadically.
At least $\delta Z$ distinct $j\le2Z$ now give hits with
prime $r$ for some fixed $\delta>0$ depending on $\epsilon$.
For any fixed $A>1201$, every such $dj\pm1$ avoids primes
in $(V^{1201},V^A]$ for sufficiently large $M$. Fix the sign
and $k=\lfloor L/(100 A\log V)\rfloor$ distinct indices.
Every sieve prime $s$ excludes $k$ distinct classes of $d$.
The [arithmetic large sieve, Theorem 0.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
through $M^{1/3}$ bounds the count of $d\le M$ by
$O(M(2402/A)^k)$. Indeed the full squarefree denominator has
product $\prod_s(1+k/(s-k))\ge\exp(k(\log(A/1201)+o(1)))$,
and its normalized weights have mean log modulus
$\sum_s k(\log s)/s\le(1+o(1))L/100$, so truncation retains
at least half. Each selected $d$ supplies at least
$(\delta Z/2)^k$ ordered tuples since $k=o(Z)$, out of at most
$2(2Z)^k$ with signs. Choosing $A$ sufficiently large gives
$O(M e^{-k})$ such $d$ per group. To pay for their heights,
apply the same sieve on $1\le d\le M/Z$ with limit $(M/Z)^{1/3}$
instead. Since $\log(M/Z)\sim L$ uniformly, the truncation
argument is unchanged and the count improves to $O((M/Z)e^{-k})$.
Paying at most $4Z$ per group of powers selected at one $d$
and summing $O(\log V)$ dyadic ranges gives
$O(M\exp(-c_\epsilon\sqrt L))$ after decreasing $c_\epsilon$.
This proves (5), including the collateral higher powers.

### Short heights and sharpness

For $m\le M/2$ and any fixed $c>0$, sites at powers above $M/L^c$ number
$$
 (c+o(1))(M-m)u/L .
$$
Here we count all such strata without a restriction from $B$.
Proper powers contribute $O(\sqrt M L^{c+1})$. Prime strata
contribute $(M-m)\sum_{M/L^c<p\le M}1/p+O(M/L)$, giving the
claim by partial summation from the prime number theorem.
Apply this with $c=1+\epsilon$, add (5) and let $\epsilon$
decrease to zero to prove (6).

For $B=D(\sqrt M)$ every prime $M/L^{1-\epsilon}<p\le M$
must be tested at any leaf guaranteeing every refinement
$E(z'-z)\in\mathbb Z$. Otherwise this prime divides $E$ and
the targets $z'=z+i/p$ require all $p$ residues, while even
unrestricted inclusion gives at most $2^{L^{1-\epsilon}}<p$
possibilities. This proves sharpness by the same count from
below. Such certificates exist, for example by taking as target
the full sum. For $z=1$ the only possible inclusion set on each
of these prime rows is empty. Clearing the cofactor denominators
in any nonempty sum gives a positive integer at most
$\lceil L^{1-\epsilon}\rceil!\,(1+L^{1-\epsilon})<p$.
The intervening height band contains at most
$(2\epsilon+o(1))(M-m)u/L$ sites, proving the last assertion.

### Number of nodes

For a fixed deterministic order the refined tree has at most
$2^{(1+o(1))(M-m)u/L}$ nodes, and at most $2^{o(Mu/L)}$ for
$z=1$. Indeed encode a path by the inclusion bits at each
successful move, in a fixed site order. Omit the bits whenever
only one child survives. The choices and their lengths are
then recoverable from the preceding state and the depth
(at most $M$), even for empty strata. The length bounds follow
from (6) and the all-omitted rows for $z=1$. Rejected subsets
within a move need no child nodes. Even counting up to
$2^{\sqrt M}$ trial subsets per move does not change these
exponents. This counts search choices and makes no claim about
bit complexity of the numerical comparisons.

## 8. What would be needed for equality

The tree decides a congruence. For instance on $[2,4]$ with
$B=2$ the allowed set $\{2,4\}$ has sum $3/4$, so it passes at
$z=5/4$, beyond the full sum $13/12$. More generally one must still check the remaining
small prime powers and the size of the sum after passing (1).

There is an earlier sufficient stopping test for equality itself.
For $m=\lceil M/3\rceil$, $0.99\le z\le1.01$, fixed $a>1$
and sufficiently large $M$, put $K=L^a$, $W=M/K^{12}$.
Fix $1<b\le a$. If $D(M/K)\mid E\mid D(M/L^b)$ and every power $d>W$ dividing $E$
has at least $H_d/\sqrt{\log L}$ clear interior sites with
$P^+(j)>L$ and $p\nmid j$, the
[mixed-parity construction, Section 4](parity.md#4-simultaneous-selection-without-adjacent-deletions)
attains $z$ exactly from this passing assignment. In that proof take
the prescribed holes to be the tested holes, all with part above
$M/K$. The remaining lists are disjoint, and the same isolated
flags protect the low construction. All those heights are at least $L^b$ as needed for the
small-phase estimate.

The difficulty is that (2) allows even a whole branch to require
moves past the protected range. For example, at a polynomial
height $H$ a single blocked level needs order $H$ neighbouring
holes. The bound from (2) and Section 4 allows up to
$M^{1+o(1)}H^{-2\theta/3}$ holes at heights above $H^\theta$.
Even at $H$ near $\sqrt M$ this allowance exceeds $H$. Moreover
the finite example shows why worsening clearance need not end
in rejection. There is no uniform exclusion of all spans in
the range between the finite checks and
[Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1).

## 9. Reproduction

Run `python3 -B problems/287/code/cutoffs.py` from the repository
root with Python 3.10 or later. The [checker](../code/cutoffs.py)
enumerates inclusion sets in Section 3 and combines multiplicities
at the clause endpoints for all 24 test orders. It checks (3)
against direct inclusion counts. For $5\le M\le15$ and every
$m$, it compares a pruned tree to direct gap paths at
$B=D(\sqrt M)$ for attainable residues, their successors and
selected boundary residues. It uses the finite shortcut of Section 5,
keeping only sites with no other free site adjacent as the trial
reserve. There are 3342 comparisons, 1539 positive, 35257 digit
comparisons and 581 discarded choices with a zero subsum.
These tests do not establish the asymptotic bounds.
