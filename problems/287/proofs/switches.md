# A grid of reciprocal sums from simultaneous switches

David Rosa · Partial result for Erdős #287

The [extension with prescribed omissions](pruning.md) explains how
to remove blocked sites and which prime divisors still survive.

## Result

Let $M$ be a sufficiently large composite integer. Put
$m=\lceil M/3\rceil$, $I=[m,M]\cap\mathbb Z$, $X=\sqrt M$,
$Y=10^{-6}M^{2/3}$ and $L(t)=\operatorname{lcm}(1,\ldots,\lfloor t\rfloor)$.
Let $P$ consist of the primes in $(X,1.02X]$, and put

$$
D=L(Y)/\prod_{p\in P}p,\qquad s(A)=\sum_{n\in A}1/n.
$$

There is a set $A_0\subseteq I$ and a family of disjoint switches
(deletions of one or two sites of $A_0$) with the following properties.

* Every combination retains both endpoints and has gaps at most two.
  Every resulting sum has reduced denominator coprime to every prime
  in $P$ and every prime above $M/2$.
* Every switch changes the sum by an element of $D^{-1}\mathbb Z$.
  **Every** point of $s(A_0)+D^{-1}\mathbb Z$ in $[0.99,1.01]$ is
  attained. This grid misses one.

In particular there are sums on both sides of one at positive distance
less than $\exp(-cM^{2/3})$ for some absolute $c>0$, since
$\log D=Y+o(Y)$ by the prime number theorem. These are near misses.
An exponentially small real error cannot replace exact equality in #287.

The two-site step genuinely crosses a prime constraint. For a prime
$p>X$ and $j+k=p$,

$$
\frac1{pj}+\frac1{pk}=\frac1{jk}.
$$

Deleting either site alone breaks integrality at $p$ if it held before.
Deleting both preserves it and changes a smaller prime-power digit.
We use such pairs throughout a band of levels, even though a proof
seeking only real approximation might use different reserves.

## 1. Extending an interval on a lattice

Measure a switch by its positive weight, the mass deleted. Suppose
subset sums already cover every point of $E^{-1}\mathbb Z$ from $a$
to $b$, inclusive, with both endpoints on the grid. A further weight
on this grid no larger than $b-a$ extends the right endpoint by its
weight. More generally, to pass to $1/(Er)$ for a prime $r$, suppose
we have a group of new weights on that finer grid, of total $h\le b-a$,
whose subset sums multiplied by $Er$ cover the residues modulo $r$.
Then every finer point in $[a+h,b]$ is attainable. Subtract a subset
with the desired residue and use the old interval. The same proof
works for composite refinement ratios when the residues are covered.

For every level $q=r^a$ to be added below, the current $E$ has
$r$-part $q/r$. We will supply a residue group of at most
$1000\sqrt r$ weights and another $\lceil10000\sqrt r\rceil$ unused
weights on the finer grid, each weight between $1/M$ and $6/M$.
Thus width at least $6000\sqrt r/M$ suffices, and after adding the
extra weights individually the width increases by at least
$4000\sqrt r/M$. To add the first extra weight we require also
$6/M$ of slack, which we keep throughout.

A list of $r-1$ nonzero residues always suffices for the group,
since each translation by a nonzero residue grows an incomplete
subset-sum set. Use this for $r<10^6$. Otherwise it suffices to have
$2h_r$ distinct nonzero residues, $h_r=\lceil\sqrt r\rceil$, by the
[Dias da Silva–Hamidoune theorem](https://www.sciencedirect.com/science/article/pii/S0195669813000991)
on restricted sums, since $h_r^2+1\ge r$.

## 2. Starting the grid

Write $z=(\log M)/10$, $T=100\log M$. Start from $L(z)$ and multiply
by successive primes in $(z,T]$ until the product $E_0$ first reaches
$Mz^5$. This is possible by the prime number theorem, and
$E_0\mid L(T)$. Put $W=E_0/M$, so $z^5\le W\le 1000z^6$.

Here we construct an interval of width $\gg z^{0.65}/M$ on the
$1/E_0$ grid using only single even sites strictly between $M/3$
and $M/2$. Let $B=z^{0.65}$, $R=(W/B)^{1/6}$, so $B=o(R)$ and
$R=o(z)$. Take twelve distinct primes in $[R,1.001R]$. Form seven
products $b_0,\ldots,b_6$ of six consecutive primes in this ordered
list, shifting the window one place at a time. For each product use
all the weights

$$
b_i l/E_0,\qquad 2.2B\le l\le 2.4B,\quad l\text{ odd}.
$$

These are reciprocals of even integers in the stated interval.
Indeed $b_i l\mid L(z)$, since $l<R$, and
$2.2W\le b_i l<2.5W$. The integers are distinct by the prime factors
above $2.4B$.

For clarity, work in integer units of $1/E_0$. The subset sums of
the odd $l$ contain an interval of consecutive integers of length
$\gg B^2$. If there are $n$ such terms, taking $h=\lfloor n/2\rfloor$
gives all sums of one parity from the smallest to the largest with
span $2h(n-h)$. Indeed sums of $h$ distinct indices in a consecutive
list have no gaps, by incrementing any movable index one step.
Taking $h+1$ gives the other parity, with endpoints shifted by $O(B)$.

Thus each block gives a full interval with step $b_i$ and length
$\gg B^2 b_i$. Combine the blocks successively. If the preceding
step is $g=\gcd(b_0,\ldots,b_{i-1})$, the new step is
$g'=\gcd(g,b_i)$ and $g/g'$ is one departing prime. Use the first
$g/g'$ consecutive values of the new block interval, which represent
all multiples of $g'$ modulo $g$. Their span is $O(R b_i)$.
The translated old intervals therefore cover all multiples of $g'$
in their common range, losing at most that span and two endpoint
steps. As $R=o(B^2)$ and there are six joins, a length $\gg B^2 W/B$
remains at step one. Dividing by $E_0$ proves the assertion.

## 3. The first prime-power levels

Add in increasing order every prime power $q=r^a\le Y$ that does
not divide $E_0$ and has $r\notin P$, multiplying $E$ by $r$ at
each step. This ends at $D$. For $q\le T$ write
$F=E_0 r^{a-v_r(E_0)}$, $V=F/M$. Then
$z^5\le V\le 10^6 z^7$. Use single sites $n=F/w$, where $w$ is a
product of ten different primes other than $r$ in

$$
[(2.2V)^{1/10},(2.3V)^{1/10}].
$$

All are odd primes below $z$ for large $M$, so $w\mid E_0$.
These sites are even, in $(M/3,M/2)$ and have exact $r$-part $q$.
There are $\gg V/(\log V)^{10}$ distinct choices by the prime number
theorem. The scaled weight $Er/n$ modulo $r$ is a fixed unit times
$w$, since $F\mid Er$ and the $r$-parts agree. Each residue occurs
at most $1+3V/r$ times. Thus there are $\gg r/(\log V)^{10}$
distinct residues. For $r\ge (\log V)^{24}$ this suffices for the
distinct-residue rule, with ample extra sites. For smaller $r$ use
the following detail to keep the size bound of Section 1.

When $10^6\le r<(\log V)^{24}$, the prime number theorem in
arithmetic progressions in the Siegel–Walfisz range gives primes
in the displayed interval in every nonzero class modulo $r$.
Fix nine factors and vary the tenth, avoiding the fixed factors.
This gives all nonzero residues with multiplicities tending to
infinity uniformly. For $r<10^6$ use the repetition rule.

## 4. Intermediate single sites

For $T<q\le X^{0.52}$ put $J=M/q$. We need even sites $qj$
with $r\nmid j$ and all prime powers dividing $j$ strictly below
$q$. We construct many $j$ in $(0.42J,0.46J)$.

Put $d=1$ for $r=2$, $d=2$ otherwise, and
$S=0.43J/(d q^{1.7})$. We have $S>q^{1.1}$ for large $M$ since
$M\ge q^{2/0.52}$. Divide $S$ successively by distinct primes
in $(q/2,q)$ other than $r$ until the remainder $s$ first becomes
at most $q^{1.1}$. There is enough product by the prime number
theorem, as $q>100\log M$. We have $q^{0.1}<s\le q^{1.1}$.
Take two distinct additional primes in $[\sqrt s,1.001\sqrt s]$
other than $r$. Let $f$ be $d$ times these primes times the primes
used as divisors. Finally take $j=fuv$ with two distinct primes
$u,v\ne r$ in $[q^{0.85},1.001q^{0.85}]$. The three prime ranges
are disjoint for large $M$. This gives the required parity, size
and prime powers.

There are $\gg q^{1.7}/\log^2 q$ distinct products $uv$ in an
interval of length at most $2q^{1.7}$, so $\gg r/\log^2 q$
distinct residues of $j$ modulo $r$. For $r\ge(\log q)^6$ this
suffices, since $Er/(qj)$ is a fixed unit times $1/j$ modulo $r$.
For smaller $r\ge10^6$ use Siegel–Walfisz on the variable prime $v$
as before. The counts also supply all extra weights.

## 5. Two-site switches across the prime rows

For $X^{0.52}<q\le X/100$ choose one even $j=tq$ in
$(0.38X,0.43X)$ with $r\nmid t$.
The interval for $t$ has length at least five, enough for two consecutive even integers,
or an odd integer when $r=2$. Then $t<q$.

We show that $\gg X/\log^2 X$ primes $p\in(X,1.02X]$ have
$k=p-j$ with all prime powers dividing $k$ strictly below $q$.
Put $H=\max(X/q,\log^4 X)$. For each prime $d\in(H,2H]$ other
than $r$ count primes $p\equiv j\pmod d$. This is a reduced class
as $t<H$. The [Bombieri–Vinogradov theorem](https://kskedlaya.org/18.785/bombieri.pdf)
gives a total $\gg X/(\log X\log H)$ with multiplicity.
Indeed $2H\le 2X^{0.48}$, the sum of $1/(d-1)$ is $\gg1/\log H$,
and the error summed over moduli can be taken $O(X/\log^4 X)$.
We use the prime-count version. The cited weighted version implies
it by partial summation, since prime powers of exponent at least
two contribute at most $O(\sqrt X\log^2 X)$ per modulus and all
moduli in these applications are at most $X^{0.49}$.
Discard occurrences with $d^2\mid k$ at cost $O(X/H+H)$ by counting
integers. Each remaining $k$ has $d<q$, $k/d<q$ and $d\nmid k/d$,
as required. Multiplicity is at most $\log X/\log H$, giving the
claim.

Use pairs $pj,pk$. The former is even below $M/2$ and above $M/3$,
the latter odd in $(M/2,M)$. Both are composite. We have
$\gcd(j,k)=1$, so $jk\mid Er$ with exact $r$-part $q$.
Distinct pairs throughout this step are disjoint. A site has only
one prime factor above $X$, and its cofactor on the lower side has
largest prime-power divisor $q$. On the upper side $p$ and $k$
recover $j$. For fixed $q$ the scaled weight $Er/(jk)$ is a fixed
unit times $1/k$ modulo $r$. Every residue of $k$ occurs at most
$1+X/r$ times, giving $\gg r/\log^2 X$ distinct units. If $r$ is
smaller than $(\log X)^6$ but at least $10^6$, apply the same
Bombieri–Vinogradov argument with the additional condition
$p\equiv c\pmod r$ for any nonzero $c$. The moduli $rd$ are still
below $X^{0.49}$ for large $X$. Use $H=\max(X/q,\log^{12}X)$
in this case and error $O(X/\log^{12}X)$. The main term before
removing multiplicities is $\gg X/(r\log X\log H)$, still larger
than the square-divisor cost. Here $k\equiv c\pmod r$. This proves
the residue and extra-weight requirements also for these levels.

## 6. The top levels and the total width

For $X/100<q\le Y$ in the list, use $qj$ with
$0.42J<j<0.46J$, $J=M/q$, taking odd $j$ if $r=2$ and even $j$
otherwise, always $r\nmid j$. Discard $j$ divisible by any prime
in $P$ or any prime power at least $q$. This leaves at least
$J/100$ choices. Indeed the parity and coprimality conditions give
at least $0.04J/3-O(1)$, and if $J\ge X/100$ the discarded
divisors lie in $[X/100,100X]$, containing $O(X/\log X)$ prime
powers with at most $10000$ multiples each. If $J<X/100$ there
is nothing to discard. Thus at least $\min(J,r)/200$ distinct
residues occur, since each has at most $1+J/r$ representatives.
As $J\ge10^9\sqrt r$, Section 1 applies with room for the extras.

Every single site introduced at a refinement step divides the new
modulus but not the old one. This separates these sites from each
other across steps and from the starting block. None contains a
prime of $P$, so there is no overlap with the two-site switches.

The starting width dominates $\sqrt T/M$. At $q>2T$ the earlier
prime levels between $q/2$ and $q$ alone would give width
$\gg q^{3/2}/(M\log q)$, even after excluding $P$.
Indeed $P$ removes at most $0.03X/\log X$ primes when $q>X$,
whereas the interval contains asymptotically $q/(2\log q)$.
For $q\le2T$ the starting width suffices. This verifies all width
requirements inductively.

The total number of sites used so far is $o(M)$ by
$\sum_{r^a\le Y}\sqrt r\ll Y^{3/2}/\log Y$ and the starting
block size. Their total mass is $o(1)$. Now add as individual
switches all remaining even sites in $(m,M/2-1)$ dividing $D$.
Each extends the interval by its full weight. The resulting interval
on the grid starts at $o(1)$ and ends above $0.115$ for large $M$.

Here are details of the last bound. All even sites in that interval
have mass $\frac12\log(3/2)+o(1)$. Excluding multiples of primes in
$P$ costs $o(1)$. Proper prime powers above $Y$ also cost $o(1)$
by convergence of their reciprocal sum. For each prime $s>Y$
the even multiples have mass $\log(3/2)/(2s)+O(1/M)$ by harmonic
summation. Mertens' estimate gives $\sum_{Y<s\le M}1/s=\log(3/2)+o(1)$.
Subtracting these upper bounds leaves at least
$\tfrac12\log(3/2)(1-\log(3/2))+o(1)>0.115$.

## 7. A legal starting set and the exact obstruction

Start with $I$ minus all primes above $M/2$. For each $p\in P$
clear its residue by deleting a subset of even multiples $pj$ in
$(0.34M,0.36M)$. There are $\gg X$ distinct cofactor inverses
modulo $p$, enough by Section 1. These sites meet no switch.
The rows are disjoint since $p>X$. Clearing the sum of inverse
cofactors suffices as $p^2>M$. The total deleted mass including the
large primes is $o(1)$, so the resulting $A_0$ has
$s(A_0)=\log 3+o(1)$. All switches are present. The omissions below
$M/2$ are even and above $M/2$ odd. They stay separated across the
boundary too, since the final enlargement stops below $M/2-1$
and the earlier lower switches are bounded away from $M/2$.
All sites used are interior and $M$ is composite.

Subtracting the interval of attainable weights proves the grid
claim. It cannot contain one: choose a prime $s\in(M/3,0.4M)$.
Both $s,2s$ belong to $A_0$, contributing $3/(2s)$, and there are
no other multiples. As $s>Y$, the grid shift cannot cancel this
prime.

More generally, on any starting set supporting these same switches
with all combinations legal and with $0.01<s(A_0)-1<0.11$, exact
attainment by the switches is equivalent to $Ds(A_0)\in\mathbb Z$
for large $M$. This follows from the same interval and the common
denominator of all weights. The same implication holds for a thinned
family if the retained subset sums still cover the required grid
interval.

### Why the full switch family cannot work for equality

In fact at least $\gg M/\log M$ distinct single-site switches of
the full family cannot even remain free in **any** starting set with
$Ds(A_0)$ integral. Here free means present and deletable without
violating the gap bound while keeping both endpoints.

Take primes $s$ in $(0.37M,0.39M)$ for which $s-1\mid D$.
As $s>Y$, integrality of $Ds(A_0)$ forces both $s$ and $2s$ absent:
the nonempty cofactor sums $1,1/2,3/2$ are nonzero modulo $s$.
Thus $s-1$ must stay included. It is an even site in the final
enlargement interval dividing $D$. It is a single-site switch in
the full family, either introduced earlier or in the enlargement.
The paired sites and the initial row corrections all contain primes
of $P$, so cannot account for this site.

To count such $s$, sum over primes $M^{0.36}<d<M^{0.44}$ with
$s\equiv1\pmod d$. Bombieri–Vinogradov and Mertens' estimate give
$\gg M/\log M$ incidences since the reciprocal sum tends to
$\log(0.44/0.36)>0$. Each $s$ contributes at most twice. Remove
$d^2\mid s-1$ at cost $O(M^{0.64}+M^{0.44})$ by counting integers.
The remaining $s-1=dv$ have $v<M^{0.64}<Y$ with $d\nmid v$, so
$s-1\mid L(Y)$. Finally the Brun–Titchmarsh inequality bounds the
number of these primes $s$ with $s\equiv1\pmod p$ for any $p\in P$
by $O(M/\log^2 M)$ in total, since $\sum_{p\in P}1/(p-1)\ll1/\log M$.
This proves the assertion.

The obstruction concerns the full family. Its count alone does
not preclude replacing blocked sites or thinning the family.
Simultaneous control of the remaining prime-power rows and a
sufficient grid of legal switches is unresolved.
