# Mandatory omissions and simultaneous prime-power corrections

David Rosa · Partial result for Erdős #287

## The test and what is left

Let $s(A)=\sum_{a\in A}1/a$, $L(t)=\operatorname{lcm}(1,\ldots,\lfloor t\rfloor)$,
$H_j=\sum_{i=1}^j1/i$. For a prime $p\le M$ set $j=\lfloor M/p\rfloor$.
If $p>L(j)H_j$, **all** its multiples through $M$ must be absent
from any representation of one. Indeed $j<p$. Multiply by $p$ and
reduce modulo $p$. Clearing $L(j)$ gives a nonnegative integer at most
$L(j)H_j$, positive if any multiple occurs, and divisible by $p$.
This also holds for any sum integral at $p$.

In particular this excludes all multiples of primes above
$2M/\log M$ for sufficiently large $M$, since $\log L(j)\sim j$.
Every representation ending at $M$ begins at or below $M/e+1$ by
integration. So an adjacent pair of excluded sites in $[M/e+1,M]$
suffices to prove a gap of at least three, with no restriction on
the actual starting denominator. The [finite check](../code/mandatory.py)
uses only exact inequalities.

The following result addresses what happens **if adjacency does not
already settle the test**. Its interval has prescribed endpoints.
It gives no interval-by-interval proof of the existence of adjacent
excluded sites.

### Theorem

Fix $a\ge1$. For a sufficiently large integer $M$ put

$$
K=(\log M)^a,\quad U=M/K^{12},\quad D=L(U),\quad
m=\lceil M/3\rceil,\quad I=[m,M]\cap\mathbb Z.
$$

Prescribe any subset $H$ of the sites of $I$ divisible by a prime
larger than $M/K$. Assume $H$ contains neither endpoint nor two
consecutive sites. Write $A_0=I\setminus H$. There are disjoint
single-site deletions from $A_0$, every combination of which keeps
the endpoints and successive gaps at most two, with attainable sums
containing **every point** of

$$
(s(A_0)+D^{-1}\mathbb Z)\cap[0.99,1.01].
$$

Every deletion is at a divisor of $D$. The grid misses one. In fact
every sum on it has reduced denominator $b$ with
$\log b\ge(1-o(1))M/K$.

Consequently, for any subset of primes above $2M/\log M$ and
at most $M$, requiring the reduced denominator to avoid all these
primes is compatible with the specified endpoints, gaps at most two,
and a strictly positive error on either chosen side of one below
$\exp(-M/(2\log^{12} M))$ **if and only if** the union of their
multiples in $I$ misses the endpoints and contains no adjacent pair.
Take $a=1$ and use $\log D\sim U$. This applies, for example, to
all primes above $M/2$ for composite $M$. The full mandatory set
need not satisfy the hypotheses.

The grid also specifies exactly which smaller prime constraints can
be imposed by these deletions. Write $v_p$ for prime valuation. Test
any collection $P$ of primes at most $U$, and set
$F=\prod_{p\in P}p^{v_p(D)}$. A necessary condition for simultaneous
integrality is that $Ds(A_0)$ be integral at each $p\in P$. Subject
to this condition, among grid points indexed by $s(A_0)-t/D$ it
suffices to take one residue class of $t$ modulo $F$, by CRT.
Thus if $F/D<0.01$ the required simultaneous integrality is attainable
within $F/D$ of one on either side. The condition accounts for
higher powers of small primes that are not cleared by $D$.

## Proof of the grid

We refine intervals of subset sums as in [the switch proof, Section 1](switches.md).
All deletions here are even interior sites, avoiding neighbours of $H$.
In particular they can be used independently. A site dividing $D$
cannot itself belong to $H$. We give the details for keeping the
neighbours available, which is the main issue at this cutoff.

### 1. A common dilation for the initial levels

Put $N=\lceil K^{40}\rceil$, $T=K^9$. We first obtain an interval
of subset sums on the grid of step $1/(w L(T))$ with width

$$
\gg T^{3/2}/(M\log T),
$$

using a single integer $M/N<w<1.01M/N$ and sites $wn$ with
$0.39N<n<0.47N$ even. In particular $wL(T)\mid D$, since each
prime-power part is at most $wT<U$.

Here is the sparse selection needed before dilation. Use Sections
2–4 of the [switch proof](switches.md) at scale $N$, stopping at
$T<N^{0.26}$, with no prime band removed. The seven starting blocks
have $O((\log N)^{0.65})$ sites. Fix an integer $h_0>14a+1$.
At each subsequent level, assign a separate list of $h_0$ candidate
sites to every member of the residue group and to **each extra site
used to increase the interval width**. All lists are pairwise disjoint.
Within each residue-group list the candidates have the same scaled
residue at that level. The candidates in a width list need no prescribed
residue. The following counts ensure that we can form both kinds of list.

* At the small levels in Section 3, writing $V$ as there, discard
  residue classes with fewer than $h_0$ choices. This loses at most
  $h_0 r=o(V/\log^{10}V)$ products since $r\le100\log N$ and
  $V\ge((\log N)/10)^5$. The distinct-residue bound from the
  maximum multiplicity consequently still applies. In the small
  modulus range Siegel–Walfisz gives unbounded multiplicity directly.
* At the levels in Section 4 the same argument loses at most
  $h_0 r=o(q^{1.7}/\log^2 q)$. In both ranges there are far more
  than $h_0\cdot11002\sqrt r$ sites, including for the bounded
  primes using the repetition rule. After allocating at most
  $1000\sqrt r$ residue-group lists, we can therefore form
  $\lceil10000\sqrt r\rceil$ width lists from unused sites.
  Lists at different levels are disjoint because each candidate
  divides the new modulus but does not divide the preceding one.

Thus there are $O(T^{3/2})$ lists of size $h_0$. Choosing any one
from each list maintains the width induction of that proof. The
prime levels between $T/2$ and $T$ supply the claimed width before
scaling with $N$ in place of $M$. Each site is in the stated interior
band by the numerical ranges of Sections 2–4.

We claim that for $h=1$ or $h_0$, given distinct $n_i$ in this band,
a uniform integer $w$ in the dilation interval satisfies

$$
\Pr(\text{each }wn_i\text{ has a neighbour in }H)
\le(\log M)^{-h+o(1)}.
$$

All multiplicity bounds hold for each fixed list size.

Indeed write $wn_i+\epsilon_i=b_i l_i$ with signs $\epsilon_i$,
$1\le b_i\le K$, and primes $l_i>M/K$. For fixed signs and
cofactors, compatibility requires $(n_i,b_i)=1$ and puts $w$ in
a single class modulo $B=\operatorname{lcm}_i b_i$. Parametrize it
as $w=w_0+Bt$. The $h$ integral linear forms giving $l_i$ have
distinct roots modulo every prime above $(\log M)^{C_a}$ for a
sufficiently large constant depending also on $h$. This follows
from the nonzero determinants $n_i\epsilon_j-n_j\epsilon_i$ and
the polynomial bounds in $\log M$ on $N,B$.

Apply the [arithmetic large sieve](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/arithmetic%20large%20sieve%20intro.pdf)
to the interval of $t$ of length $Z\asymp M/(NB)$, with sieve
limit $Q=Z^{1/3}$. Its bound is $O((Z+Q^2)/G)$, with
$G=\sum_{d\le Q}\mu^2(d)\prod_{l\mid d}h/(l-h)$ where the product uses
prime divisors and the sum is restricted to integers with all prime
factors above $(\log M)^{C_a}$. For a direct lower bound restrict
to primes below $Q^{1/(10h)}$ as well. The full Euler product is
$(\log M)^{h-o(1)}$ by Mertens. Under its normalized weights
the expected $\log d$ is $\sum h(\log l)/l\le(1/10+o(1))\log Q$,
so at least half the weight has $d\le Q$. Finally
$\sum_{b_i\le K}1/B\le\prod_{l\le K}\sum_{e\ge0}(e+1)^h/l^e
=(\log M)^{o(1)}$ by the prime reciprocal estimate. This proves
the probability bound after summing and normalizing.

A union bound protects every starting site and at least one candidate
in every list of either kind. Choose one protected candidate from
each list. Scaling all reciprocal sums by $1/w$ proves the
initial interval assertion. Its width dominates $K^6/M$.

### 2. A protected rectangle at every later prime power

Visit the remaining prime powers $q=p^e\le U$ in increasing order,
skipping any already dividing the current modulus $E$, initially
$w L(T)$. Each visit multiplies $E$ by $p$, and $q>T$. We construct
a residue group of $O(K^6)$ sites $qj$ between $0.35M$ and $0.48M$
such that $p\nmid j$ and every prime power dividing $j$ is below
$q$. Hence $qj\mid Ep$ but $qj\nmid E$. The scaled weights
$Ep/(qj)$ modulo $p$ are a fixed unit times $1/j$.

Write $J=M/q\ge K^{12}$ and $R=K^8$. Choose two different primes
$u,v$ in $(2K,4K)$ different from $p$, and put $W=uv$.
The columns are
$s_i=1+2iW$ for $1000\le i\le1099$, dropping those divisible by
$p$. At least 50 remain. Put $S=1+2000W$.

Choose $d$ of parity even for odd $p$ and odd for $p=2$, coprime
to $pW$, in
$$
0.38 J/(RS)<d<0.39 J/(RS),
$$
with every prime-power part at most $10K^2$. To construct it,
start with $0.385J/(RS)$ divided by the required parity factor
(2 or 1). While the remainder exceeds $K^2$, divide by successive
distinct primes between $5K$ and $9K$ other than $p$. Their
product suffices since its logarithm is $(4+o(1))K>\log M$.
The final remainder lies between $K/10$ and $K^2$ for large $M$
(the initial value is $\gg K^2$). Approximate it within relative
error $0.005$ by the product of two distinct primes near its square
root, avoiding $p$, by the prime number theorem. Multiply these
and all used divisors by the parity factor to get $d$.

Use rows $x$ in $(R,1.05R)$ subject to
$$
qdx\equiv1\pmod u,\qquad qdx\equiv-1\pmod v,\qquad
x\text{ odd},\quad p\nmid x.
$$
This gives $\asymp K^6$ rows by CRT. For $j=dxs_i$ the two
neighbours of $qj$ have factors $u,v$ respectively, so cannot be
in $H$ since $u,v>K$. The parity and size conditions hold.

We can discard $o(K^6)$ rows so all products are distinct and
all prime powers in $j$ are below $q$. Indeed
$\gcd(s_i,s_{i'})\mid |i-i'|$ for distinct columns. A collision
would force $x$ divisible by $s_{i'}/\gcd(s_i,s_{i'})\gg K^2$,
coprime to $2W$, which costs $O(K^4+1)$ rows per column pair.
Each prime-power part of $ds_i$ is $O(K^4)$. If a part reaches
$q>K^9$ after including $x$, a prime dividing $ds_i$ must divide
$x$ to a power of size $\gg K^5$. There are $O(\log M)$ candidate
primes per column and $O(K^3)$ such multiples each even without
the congruences, which suffices since $\log M\le K$.

### 3. Covering the digit

This is a composite-row adaptation of the quiet-row argument of
[Pengcheng Chen, Lemma 7.1](https://hexagonmath.org/pdf/2611.01291v1).
Use all retained rows in the first quarter of the original
progression of odd $x$ satisfying the two congruences, reserving
the other three quarters for width.

Fix $0<h<p$ and absorb the common unit $d^{-1}$ into the frequency.
Write $a_{xi}$ for the centered residue of $h/(xs_i)$ modulo $p$.
Call a row quiet if at least three quarters of its columns satisfy
$|a_{xi}|<p/(4\max_i s_i)$. For these columns $s_i a_{xi}$ are
equal as integers, since they are congruent and in $(-p/4,p/4)$.
Call the common value $b_x$. Then
$$
xb_x=h+k_x p,\qquad |k_x|\le 2R.
$$
Two quiet rows share at least 25 quiet columns, so their $k_x$
agree modulo the lcm of these columns. Already five distinct
columns have lcm $\gg K^{10}$ by the pairwise gcd bound.
Thus all quiet rows have the same $k_x=k$.

Fewer than 90 percent of this quarter can be quiet. The original
progression of odd $x$ with the two congruences has step $2W$.
Within the first quarter at least a fraction $2/3-o(1)$ remain after excluding multiples
of $p$ and the discarded rows. Thus if 90 percent of the retained rows there
were quiet, at least a fraction $0.60-o(1)$ of the original
positions in that quarter would be quiet. Some block of $B=\lceil K\rceil$
consecutive positions would contain at least $B/4$ quiet rows.

Their lcm divides the nonzero integer $h+kp$, of absolute value at
most $(2R+1)M$. But the lcm is at least their product divided by
$B!$. Indeed, for each prime power $l^b$ dividing some row, at most
$1+\lfloor B/l^b\rfloor$ rows in the block are divisible by it
because the step is coprime to every row. Summing the excess over
one proves the factorial bound prime by prime. Hence the log lcm
is at least $(B/4)\log R-\log(B!)\ge(1+o(1))K\log K$, exceeding
$\log((2R+1)M)$.

Consequently $\sum_{x,i}(a_{xi}/p)^2\gg K^6/K^4=K^2$.
Choose each site independently with probability $1/2$.
The Fourier coefficient of its subset sum distribution at any
nonzero frequency has modulus
$\prod_{x,i}|\cos(\pi a_{xi}/p)|\le\exp(-2\sum(a_{xi}/p)^2)$.
The total of these moduli is at most $M\exp(-cK^2)=o(1)$.
Fourier inversion gives positive probability at every residue.


### 4. Joining the levels

The remaining three quarters supply at least twice as many sites as the residue group. In fact
their size ratio tends to three, uniformly in $p$, by counting
positions in arithmetic progressions.

If the current grid interval is $[a_0,b_0]$ of step $1/E$ and the
residue group has total weight $\eta$, every point of step $1/(Ep)$
in $[a_0+\eta,b_0]$ is attainable by subtracting a subset of the
required residue first. The loss is $O(K^6/M)$, smaller than the
initial width by a factor tending to zero. Each extra site can now
extend the right endpoint by its own weight since it lies on the
finer grid and has weight smaller than the remaining width.
All sites have weights between $2/M$ and $3/M$, so the extra sites
more than restore the width. There is no overlap between steps,
since each site divides the new modulus but not its predecessor.

Only $O(U K^6)+O(N)=o(M)$ sites have been used. Now include
as optional deletions every unused even interior divisor of $D$
in $(m,M/2)$ not neighbouring $H$. This supplies mass
$\tfrac12\log(3/2)+o(1)$. Indeed multiples of primes above $U$
number at most $M\sum_{U<p\le M}1/p=o(M)$ by Mertens. Proper
prime powers above $U$ cost $o(M)$ by convergence of the reciprocal
sum over them. Also $|H|=o(M)$ by the same prime bound. Each new
site extends the interval by its full weight. Since
$s(A_0)=\log 3+o(1)$ and the left endpoint of the weight interval
is $o(1)$, subtraction gives the claimed range.

### 5. The residual obstruction

Every prime $l$ in $(M/K^2,M/K]$ has all its multiples from $I$
present in $A_0$, since none can carry a second prime above $M/K$.
Their cofactors form a nonempty interval in $[1,K^2]$.
For any such interval the reciprocal sum has positive numerator
after clearing $L(K^2)$, of log size $O(K^2)$ by the prime number
theorem. Thus over all $O(K^4)$ possible intervals only
$O(K^6/\log M)$ primes in the band can divide their corresponding
numerator. Every other prime in the band survives in the reduced
denominator by multiplying by $l$ and reducing modulo $l$.
It remains there after every grid shift since $l>U$. The prime
number theorem now gives the lower bound on $\log b$.

This obstruction applies to the constructed starting set. It
does not exclude revising other prime rows before refining the
grid. In particular no exact equality or general disproof of #287
follows.

## Finite certificate

Run `python3 -B problems/287/code/mandatory.py`. The finite computation
is independent of the asymptotic construction. It is a replayable
illustration, well below the largest reported range.

Through 65536 the program assigns to each multiple of $p$ its last
valid maximum under the monotone $L(j)H_j$ test. A pair $z,z+1$
covers maxima from $z+1$ through the minimum of the two expiries
and $\lfloor 27(z-1)/10\rfloor$, using $e>2.7$. Thus one sweep of
right endpoints suffices. A separate stricter sweep requires
$p>2M/\log M$, certified using
$\log M\ge\lfloor\log_2 n\rfloor\log 2$
for each site $n\le M$ and $\log2>0.69$ (the first two terms of
$2\operatorname{arctanh}(1/3)$ suffice). The last miss of the
stricter sweep is 157. For the fifteen misses of the lcm sweep,
all at most 37, the program exhausts paths of steps one and two
ending at the given maximum, clearing $L(M)$ and pruning only
by positivity and the full remaining reciprocal sum.

For each $16\le b<256$ one pair $2q,2q+1$ with $q,2q+1$ prime
covers $2^b\le M<2^{b+1}$. The checker uses the left endpoint
for the span's upper inclusion and the right endpoint for the
lower inclusion, cutoff and lcm inequalities. Through $b=39$
it uses trial division. Thereafter [the certificate](../code/mandatory.txt)
gives $b,k,a'$ with $q=k2^s+1$, $k$ odd, $0<k<2^s$, where
$s=b-19$ for $b<60$ and $s=b-26$ otherwise. The congruence
$(a')^{(q-1)/2}\equiv-1\pmod q$ implies that the order of $a'$
at each prime divisor of $q$ is divisible by $2^s$, so each
divisor that is prime exceeds $\sqrt q$. For $2q+1$, the checker
verifies $2^{2q}\equiv1$ and excludes the factor 3. Thus at each
prime divisor the order of 2 is divisible by $q$, and the divisor
exceeds $\sqrt{2q+1}$. These are proofs of primality. Search filters
play no role in verification.
