# Varying the protecting primes in the lifting problem for Erdős #287

David Rosa · Partial result

## Result

Let $M$ be a sufficiently large integer, $m=\lceil M/3\rceil$,
$I=[m,M]\cap\mathbb Z$, $L=\log M$. For any fixed $a>1$ put
$$
F=L^a,\qquad V=M/F,\qquad U=M/F^{12},\qquad
D=\operatorname{lcm}(1,\ldots,\lfloor V\rfloor).
$$
A high site is an integer in $I$ not dividing $D$. It has a unique
prime-power part above $V$, since $V^2>M$. A part is the maximal
power of a prime dividing the site. By a high row we mean
the sites with the same underlying prime, as in the
[row reduction](rows.md). Fix arbitrary included and omitted bits
on the high sites, subject only to retaining the endpoints and
never omitting two consecutive integers. Write $A_0$ for the
assigned inclusions together with all other, nonhigh sites, and
$\sigma(A)=\sum_{n\in A}1/n$.

**Theorem.** There is an integer $D_*\mid D$ depending only on
$M,a$, divisible by the lcm through $U$, such that
$$
\log(D/D_*)\ll_a M\exp(-c_a L/\log L),\qquad c_a>0.
\tag{1}
$$
For **every** assignment above, every point of
$$
(\sigma(A_0)+D_*^{-1}\mathbb Z)\cap[0.99,1.01]
\tag{2}
$$
is attainable with all the assigned bits unchanged, both endpoints
retained and successive gaps at most two. This includes one if
$D_*\sigma(A_0)$ is integral.

The log of the step denominator is thus $(1+o(1))V$, compared with
$(1+o(1))U$ in the [earlier grid construction](mandatory.md) for
omissions supported on primes above $V$. No modular hypothesis on
the high sites is needed for (2).

**Local obstruction.** Suppose $D\sigma(A_0)$ is integral but
equality to one cannot be attained with those bits. Then for some
prime power $U<q\le V$, writing $J=M/q$, at least $\delta_a J$
**distinct high rows** have an omitted odd site next to a multiple
of $q$ between $0.35M$ and $0.48M$. The corresponding high
prime-power parts are at most $M/H$, where
$$
H=L^\theta,\qquad \theta=\min(a/12,(a-1)/11),\qquad \delta_a>0.
$$
Moreover one can take $q$ at a prime where
$\sigma(A_0)$ needs a higher power in its denominator than the
grid constructed for those bits supplies.

For $a=12b$, $b>1$, this strengthens the earlier lower bound
of order $K^6$ to order $J\ge K^{12}$, $K=L^b$, at the obstructed
level. If the high-row relaxation is feasible but no exact set exists
with these endpoints, first reconstruct the removable long rows as
in [Section 4 of the row proof](rows.md#4-a-sufficient-condition-for-exact-lifting).
Then all these blocking rows are exceptional there. Indeed the
reconstruction keeps the relevant odd sites included, and the band
has room for their neighbours. A single level has at most $2J$
neighbours even before any restrictions, so this lower bound has
optimal order for counting distinct rows at that level.

## 1. Many alternative corrections at one level

We start with the grid construction through $U$ and postpone its
final enlargement. In [Sections 1–4 of the grid proof](mandatory.md)
use $F$ for the parameter called $K$ there. Its argument applies
to high sites arising from proper powers too, by the square
exclusions and the count of forbidden initial dilations in
[Section 4 of the row proof](rows.md). To spell out the change,
multiples of proper powers above $V$ cost $O(F\sqrt M)$ sites,
negligible even after summing over the polylogarithmically many
starting positions. In later rectangles, insist that the two
protecting primes divide the respective neighbours exactly once.
Excluding one additional class per column and sign loses $O(F^5+1)$
of order $F^6$ rows. A neighbour with such a prime divisor above
$F$ to exponent one cannot have a prime-power part above $M/F$.
These protections can cover all high sites simultaneously.

This gives an interval of deletion weights on the grid with
denominator the lcm through $U$, of width at least
$\gg F^{13.5}/(M\log F)$, using $o(M)$ even interior sites.
Before the final enlargement both ends of this interval are $o(1)$.

Now take a prime power $q=p^f\in(U,V]$, so $F\le J=M/q<F^{12}$.
We seek an even-site correction at $q$, with cofactors $j$ prime
to $p$. All their prime-power parts are automatically below $U$.
The construction below shows that we can make this correction
unless a positive fraction of the $J$ possible cofactors is
obstructed.

### The choices

Set $e=1$ for $p=2$, and $e=2$ otherwise. We use sites
$$
qj=q e d x s.
$$
In the following prime selections omit $p$. Distinguish the
following variables.

* Choose ordered distinct protecting primes $u,v$ in
  $[H^{1.01},H^{1.01+\lambda}]$, $W=uv$, for a sufficiently
  small fixed $0<\lambda<0.01$.
* Choose a prime dilation $d$ in
  $[J H^{0.95}/F,J H/F]$, different from $u,v$.
* Take prime columns $s$ in $[H^{2.30},H^{2.40}]$, excluding $d$.
  Split this range into intervals $[S,1.01 S)$, truncating the last.
  Within each interval and each class modulo $W$, group the primes
  in disjoint packets of $t$ primes, discarding the remainder.
  Here $t$ is a sufficiently large constant depending only on $a$.
  Fix each partition in advance, independently of the high bits.

For a packet with common class $s_0$ put
$R=0.38J/(edS)$. The rows are the odd integers $R<x<1.05R$ with
$$
q e d x s_0\equiv1\pmod u,\qquad
q e d x s_0\equiv-1\pmod v .
$$
This is a progression of step $2W$ with $\asymp R/W$ terms. We have
$$
F H^{-3.40}\ll R\ll F H^{-3.25},\qquad W\le H^{2.04}.
$$
Every site lies strictly between $0.35M$ and $0.48M$. The two
neighbours are divisible by $u,v$ respectively. This choice of
class, instead of always using the class of one, supplies enough
different columns to count a positive proportion of the cofactors.

### Cleaning each rectangle

Divide the progression into four quarters by number of terms.
Discard any $x$ divisible by $p$. This retains at least a fraction
$2/3-o(1)$ in every quarter, and $1-1/p-o(1)$ or more if $p$ is
large. Discard also $x$ divisible by any prime in the packet, at
cost $o(R/W)$. The products $xs$ in a rectangle are now distinct.

Insist that on each side the designated protecting prime occurs
exactly once and no other prime from the protecting interval occurs.
Here one can use the entire interval, even if $p$ or $d$ was
excluded from the choices. Divisibility by $u^2$ or $v^2$ on the
designated side excludes one index class modulo $u$ or $v$ for each
column. The opposite protecting prime cannot divide that neighbour.
For any other prime $r$ in this interval the progression excludes
at most one index class modulo $r$ per sign and column, since if
$r\mid qed s$ the neighbour is a unit. The total additional fraction
lost from any original quarter is at most
$$
2t\log((1.01+\lambda)/1.01)+o(1)
$$
by Mertens' theorem. Rounding costs $O_t(H^{1.02})=o(R/W)$.
Choose $\lambda$ small after $t$. Each remaining neighbour has
no prime-power part above $M/H$, by the same exact-divisibility
argument used for the initial levels.

### Incidence count

Sum the original progression lengths over all rectangles. Up to
fixed factors this gives
$$
\sum_{u,v}\frac{J}{uv}\sum_d\frac1d
   \sum_{s\ \mathrm{in\ packets}}\frac1s\asymp_a J. \tag{3}
$$
Indeed, the sum of reciprocal primes in each of the protecting
and column intervals tends to a positive constant. The diagonal
loss for ordered pairs tends to zero. The reciprocal sum for
dilations has a uniform positive lower bound because
$0\le \log(J/F)/\log H\le11a/\theta$.
Discarding at most $tW$ columns per interval costs
$O_t(W\log H/H^{2.30})=o(1)$ in reciprocal sum. The prime
exclusions cost $o(1)$ as well.

Fix a site after cleaning. The two neighbours determine $u,v$
uniquely. The cofactor $j\le F^{12}$ has only $O_a(1)$ prime
divisors at least $H^{0.95}$, hence only $O_a(1)$ choices for
$d,s$. These fix the packet and $x$. This bounds multiplicity
across **all** the alternatives, even when a cofactor repeats.

Each high row can touch at most one site among all these multiples
of $q$. Write its first prime power above $V$ as $Q$. Two hits
$qj+\epsilon=hQ$ and $qj'+\epsilon'=h'Q$, with signs $\pm1$,
give $q\mid h'\epsilon-h\epsilon'$ where $h,h'\le F$.
Since $q>U>2F$, the hits coincide.

Consequently, for any fixed sufficiently small $\xi>0$, if fewer
than $\delta_a J$ high rows block sites after cleaning, some
rectangle loses at most $\xi R/W$ additional rows $x$ on discarding
every row with a blocked site. Here $\delta_a$ can be chosen
sufficiently small after $\xi$ by (3) and bounded multiplicity.
A site is blocked if a neighbour is a prescribed hole. We may
instead count every high neighbour as a blocker for a uniform
construction independent of the assignment.

## 2. A surviving rectangle covers the required digit

Choose $0<\rho<1/100$ small enough that
$(1-4\rho)(a-3.40\theta)>1$, possible since
$a-3.40\theta>1$. Choose $t$ large enough that
$H^{2.30\lfloor t/2\rfloor}>10F$ eventually. Fix $\lambda,\xi$
so small that all losses other than multiples of $p$ together
cost less than $\rho$ of each original quarter. The last three
quarters then supply more than twice as many sites as the first,
since the proportion excluded by $p$ is the same up to $o(1)$
in each quarter.

Use the surviving first quarter for residues. As in the
[quiet-row proof](mandatory.md#3-covering-the-digit), the relevant
subset sums modulo $p$ have weights $1/(xs)$ up to a common unit.
For $p\le 2/\rho$ there are more than $p-1$ nonzero weights,
which suffice by repeated translation in the prime group.

Otherwise take $1\le h<p$ and let $a_{xs}$ be the centred residue
of $h/(xs)$ modulo $p$. Call a row quiet if at least three quarters
of its columns have $|a_{xs}|<p/(4\max s)$. In such a row the
integers $s a_{xs}$ for those columns are equal, being congruent
and smaller than $p/4$ in magnitude. Their value $b_x$ satisfies
$$
x b_x=h+k_xp,\qquad |k_x|\le 2R .
$$
Two quiet rows share at least $\lfloor t/2\rfloor$ such columns.
Those primes divide the difference of the two $k_x$, so their
product forces equality. All quiet $x$ thus divide one nonzero
integer of magnitude at most $(2R+1)M$.

If fewer than a fraction $\rho$ of the original first quarter are
surviving nonquiet rows, the fraction quiet exceeds $1-3\rho$ for
large $M$. The quarter length is $\gg F H^{-5.44}\gg L^{1+c}$
for some $c>0$. Thus a block of $B=\lceil L\rceil$ consecutive
progression indices contains at least $(1-4\rho)B$ quiet rows.
Their lcm has logarithm at least
$$
(1-4\rho)B\log R-\log(B!)\gg_a L\log L.
$$
Indeed every term is coprime to the step $2W$, so for each prime
power $r$ the excess multiplicity above one among terms divisible
by $r$ is at most $\lfloor B/r\rfloor$. This proves the factorial
bound. The lcm is too large to divide the displayed common integer.

We conclude uniformly in the frequency that
$$
\sum_{x,s}(a_{xs}/p)^2\gg_a (R/W)H^{-4.80}
\gg_a F H^{-10.24}\gg L^{1+c'}
$$
for some $c'>0$ by the choice of $\theta$. The sum is over
surviving first-quarter sites. With independent fair inclusion bits
the modulus of each nontrivial Fourier coefficient is at most
the exponential of minus twice this energy by the cosine bound.
Their total is $o(1)$ since $p\le M$. Fourier inversion gives
every residue.

## 3. Counting the levels that may fail

For the uniform version mark $q\in(U,V]$ bad if at least
$\delta_a J$ distinct high rows touch the cleaned sites, without
checking whether the neighbours are actually omitted. For the
assignment-specific version count only rows with omitted neighbours.
Either way we bound the number of bad levels by
$$
O_a(M\exp(-c_a L/\log L)). \tag{4}
$$
This is where having a positive fraction in (3) matters.

At most $O(F\sqrt M)$ multiples of proper prime powers above
$V$ occur through $M$. Each of their two neighbours has at most
one **prime** divisor above $U$. Thus we may pay separately for
all prime levels touching such a multiple, and for all proper
prime-power levels $q$ themselves, at a total cost
$O(F\sqrt M+\sqrt M\log M)$.

Group the remaining $q$ by dyadic intervals $Y\le J<2Y$.
On some one side $\epsilon=\pm1$ there are at least
$\delta_a Y/2$ distinct $1\le j\le2Y$ with
$$
qj+\epsilon=h r,\qquad h\le F,\quad r>V\text{ prime}.
$$
Every such integer avoids **all** prime divisors in
$(L^{13a},L^A]$ for any fixed $A>13a$ once $M$ is sufficiently
large. This avoids counting representations of the cofactors $h$.

Choose $A$ sufficiently large depending on $a,\delta_a$ and set
$k=\lfloor L/(100A\log L)\rfloor$. Fix $k$ distinct indices
$j_i\le2Y$ and one sign. For each prime $l$ in the sieve interval
there are $k$ distinct excluded residues of $q$, since $l>2Y$.
Apply the [arithmetic large sieve, Theorem 0.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
in $[1,M]$ with limit $Z=M^{1/3}$. Its denominator is the sum
over squarefree $n\le Z$ supported in the sieve interval of
$\prod_{l\mid n} k/(l-k)$. Without truncation the product is at
least
$$
\exp\left(k\sum_l1/l\right)
=\exp\big(k(\log(A/(13a))+o(1))\big).
$$
Under its normalized weights the expected $\log n$ is
$k\sum_l(\log l)/l\le(1+o(1))L/100$. Thus at least half the
weight survives truncation. The number of possible $q$ for this
tuple is $\ll M(26a/A)^k$ with an absolute implied constant.

Count ordered tuples. Each bad $q$ in the group contributes at
least $(\delta_a Y/4)^k$ tuples since $k=o(Y)$, and there are at
most $2(2Y)^k$ tuples with signs. Choosing $A$ so that
$208a/(A\delta_a)<1/2$ gives (4) after summing $O_a(\log L)$
groups. The constants are asymptotic and can be very small.

## 4. Joining the digits and locating the obstruction

Start from the lcm through $U$. For each prime, stop increasing
its exponent just before the first bad power above $U$, or include
all powers through $V$ if none is bad. Call the resulting modulus
$D_*$ for uniform blocking, and $D_A$ for blocking by actual holes.
Both divide $D$ and $D_*\mid D_A$. Each bad level can lose at
most $L$ in log modulus, giving (1) from (4) with a smaller $c_a$.

Visit the retained levels in increasing order for either convention.
If the modulus before visiting $q=p^f$ is $E$, its $p$-part is
$p^{f-1}$. Each new site $qj$ divides $Ep$ but not $E$, with
$Ep/(qj)$ a fixed unit times $1/(xs)$ modulo $p$. Thus the sites
are disjoint across levels. From a covered interval $[z,w]$ of
deletion weights of step $1/E$, the first quarter of total mass
$\mu$ covers every finer point in $[z+\mu,w]$ by subtracting
the subset with the desired residue. The loss is $O_a(F/M)$,
smaller than the initial width. The last three quarters extend the
right endpoint by their full weight, adding each site separately.
They more than restore the width since there are more than twice
as many sites and all weights are between $2/M$ and $3/M$.

Every level uses $O_a(F H^{-5.25})$ sites, by the upper bound on
$R/W$. Thus even $V$ levels use $o(M)$ sites. Finally add unused
even interior sites in $(m,M/2)$ dividing the lcm through $U$ and
not neighbouring a hole. These have mass
$\tfrac12\log(3/2)+o(1)$ by the [grid proof](mandatory.md#4-joining-the-levels).
All deletions are even, avoid neighbours of holes and preserve every
high bit. As $\sigma(A_0)=\log 3+o(1)$, subtracting the covered
weights proves (2) for both moduli.

If $D\sigma(A_0)$ is integral and equality is unattainable, then
$D_A\sigma(A_0)$ is nonintegral. Some prime in the reduced
denominator therefore needs a higher power than in $D_A$. Its
first skipped power was marked bad for actual holes, which proves
the local obstruction.

## 5. What the estimate does not control

The missing log modulus in (1) is smaller than $M/\log^N M$
for every fixed $N$. But one missing prime can already matter.
A nonzero residue at that prime cannot be corrected on the
particular translated grid. The bound (4) counts exceptional
levels over $q$ and cannot exclude a specified level. At a fixed
$q$ the argument in Section 3 would have to control values
$qj\pm1$ as $j$ varies only up to a power of $\log M$. Its
sieving primes are larger than this entire interval. Each one
then rules out at most one $j$, possibly none. The averaging in
$q$ is essential to that argument.

Even exact lifting for these endpoints would still require a
passing high assignment to construct a counterexample. Conversely,
the argument gives no contradiction in the high tests for every
maximum in the finite range left by [Peng's preprint](https://hexagonmath.org/pdf/2612.00039v1).
This work does not decide #287.
