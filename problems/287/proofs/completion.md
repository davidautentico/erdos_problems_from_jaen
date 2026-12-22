# Which modular tests can share denominators in Erdős #287?

David Rosa · 22 December 2026 · A partial result

For a finite set of positive integers write $s(A)=\sum_{n\in A}1/n$.
Call a rational $p$-integral if its reduced denominator is prime to $p$.
Write $v_p$ for the exponent of $p$ and use natural logs.

## A completion theorem

Let $M$ be a sufficiently large integer, $m=\lceil M/3\rceil$,
$I=[m,M]\cap\mathbb Z$ and $Y=M^{2/3}/100$. Take **any** collection
$P$ of primes at most $Y$. For each $p\in P$ put
$e_p=\lfloor\log_p Y\rfloor$, $Q_p=p^{e_p+1}$ and define
$H_p=I\cap Q_p\mathbb Z$, $H=\bigcup H_p$. These sets $H_p$ are
disjoint since $Y^2>M$. Prescribe the included sites $B\subseteq H$.
Require that no two sites of $H\setminus B$ be consecutive and that
$\{m,M\}\cap(H\setminus B)=\varnothing$.

Then the following conditions are equivalent.

1. For each $p\in P$, $p^{e_p}s(B\cap H_p)$ is $p$-integral.
2. There is $A\subseteq I$ containing both endpoints, with
   $A\cap H=B$, successive gaps at most two and $s(A)$ $p$-integral
   for every $p\in P$.
3. Such an $A$ exists with $1<s(A)<1+2/M$.

The threshold is uniform in $P$ and the prescription. Thus testing all
the lower modular digits jointly for denominator cancellation adds **no obstruction** to these high
power tests on this interval, even with this tolerance on the real sum.
The strict inequality in (3) matters. The proof deliberately leaves
larger primes uncontrolled. It gives no counterexample to #287.

Clearly (3) implies (2). Multiplying by $p^{e_p}$ clears the $p$-part
of every term outside $H_p$, giving (2) implies (1).

## Proof of sufficiency

Assume (1). We will leave all sites outside $H$ included initially.
For each $q=p^a\le Y$, $p\in P$, $a\ge1$, reserve a set $R_q$ of
even interior sites $n=qj$ with the following properties.

* $p\nmid j$. For $r\in P$ other than $p$, $r^{v_r(n)}<q$.
* Neither neighbour of $n$ belongs to $H$.
* The subset sums of $j^{-1}\bmod p$ for these sites fill
  $\mathbb F_p$, counting sites separately.

The first property puts the sites outside $H$ and makes the reserves
disjoint, since the largest prime power from $P$ dividing $n$ is $q$.
Here and below we use the elementary fact that $p-1$ nonzero elements
of $\mathbb F_p$, with repetition allowed, suffice. Adding each new
element as an option enlarges the subset sums unless they already fill
the group, since nonzero translation has a single orbit.

### Neighbours of high powers

Put $J=M/q$. Uniformly for $q\le Y$, the number of $j$ with
$qj\in I$ and $qj\pm1\in H$ is $o(J)$. It is $o(J/\log M)$ when
$q\le M^{0.31}$. To see this, note that only primes $r\le\sqrt M$
contribute, since $Q_r\ge r^2$, and
$\sum_r 1/Q_r=O(Y^{-1/2})$ by splitting at $\sqrt Y$ and comparing
with the tail of $\sum n^{-2}$.

For $r\le U=M^{1/3}\sqrt{\log M}$, each sign contributes at most
$J/Q_r+1$ solutions by coprimality (none for $r=p$). The total is
$O(J/\sqrt Y+U/\log U)$ by the prime number theorem. For $r>U$ we
have $qj\pm1=b r^2$ with $1\le b\le M/U^2$. For fixed $b$ the
congruence for $r$ modulo $q$ has at most four roots. Indeed $b$ must
be a unit and the ratio of two roots squares to one. The factors
$x-1,x+1$ have gcd dividing two, giving at most two roots for odd
prime powers and at most four for powers of two. This costs
$O((M/U^2)(1+\sqrt M/q))$ over both signs since $r\le\sqrt M$.
The stated bounds follow from $J\ge100M^{1/3}$.

### Building small reserves

For $q\le M^{0.31}$ take $j=dr$ with $d=1$ for $p=2$ and $d=2$
otherwise, and $r$ prime in $(J/(2d),3J/(4d))$. Such primes exceed
$Y$ for large $M$. The prime number theorem gives $\gg J/\log M$
choices, uniformly. After the neighbour test there are more than
$p-1$ available. Reserve just $p-1$.

For $q>M^{0.31}$ take $J/2<j<3J/4$, odd for $p=2$, and even
and prime to $p$ otherwise. This gives $\rho J/4+O(1)$ possibilities,
with $\rho=1/2$ or $(1-1/p)/2$, respectively. Exclude all $j$
divisible by any prime power $t\ge q$. For $t$ a power of an odd
prime different from $p$, the cost is at most $\rho J/(4t)+O(1)$
by counting multiples with the same parity and coprimality restrictions.
Powers of $p$ cost nothing. Powers of two when $p$ is odd cost
$O(J/q+\log J)$ in total. The number of prime powers up to $J$ is
$o(J)$, and the sum of reciprocals of prime powers $r^a\ge q$ with $a\ge 2$ tends to zero by
convergence. For primes, Mertens' estimate gives

$$
\sum_{q\le r\le J,\ r\ \mathrm{prime}}1/r
\le \log(0.69/0.31)+o(1)<0.81
$$

since $J\le M^{0.69}$, also valid for an empty range. After the
neighbour test we still have at least $J/100$ choices, since
$0.19/12>0.01$. All meet the first two reserve requirements.

Each residue mod $p$ occurs at most $1+J/p$ times. Thus at least
$\min(J,p)/200$ distinct units occur. For $p\ge10^6$ this exceeds
$2\lceil\sqrt p\rceil$, since $J\ge1000\sqrt p$ by $q\le Y$.
Take $2h$ choices distinct modulo $p$, $h=\lceil\sqrt p\rceil$.
The [Dias da Silva–Hamidoune restricted sum theorem](https://www.sciencedirect.com/science/article/pii/S0195669813000991)
applied to their inverses gives at least $\min(p,h^2+1)=p$ sums of
$h$ distinct elements. For smaller primes take $p-1$ choices as before,
possible uniformly for large $M$.

Write $R=\bigcup R_q$. In particular

$$
|R|\le O(M^{0.62})+3\sqrt Y\,\pi(Y)
+O(\sqrt Y\log Y\cdot\sqrt Y)+O(10^6\log M)
<0.01M/\log M.
$$

Here the first term covers small $q$, the second covers prime $q$,
the third bounds higher powers and the last covers bounded primes.
Indeed $3Y^{3/2}/\log Y\sim0.0045M/\log M$.
Also $|H|\ll M/\sqrt Y$ by the reciprocal estimate.

### Achieving the real and modular constraints

Set aside $\lfloor M/(5\log M)\rfloor$ primes in $(M/2,M)$ outside
$H$ with neither neighbour in $H\cup R$. This is possible by the
prime number theorem and the bounds just proved. Call this pool $F$.

Starting from $(I\setminus H)\cup B$, delete even interior sites
outside $H\cup R$ with neither neighbour in $H\cup F$, stopping
when the sum first falls to or below $1+0.1/\log M$. This is possible.
The initial sum is $\log 3+o(1)$, and deleting all available evens
would leave $\frac12\log 3+o(1)$ since only $o(M)$ evens are protected.
The overshoot is at most $3/M$. All these changes preserve (1).

Now visit all $q=p^a$ in descending order. For the current sum $s$,
$qs$ is $p$-integral, initially by (1) at the highest digit for $p$,
and thereafter by the preceding digit and the reserve ordering.
Delete a subset of $R_q$ whose inverse sum modulo $p$ equals $qs$
modulo $p$. This makes $(q/p)s_{\rm new}$ $p$-integral. No later
deletion at a smaller power can undo this, because its $p$-part is
strictly below $q$. The final sum is $p$-integral for every $p\in P$.
At most $3|R|/M$ has been subtracted, so the sum still exceeds one.

Finally remove primes of $F$ one at a time until the next removal
would give a sum at most one. Their total mass exceeds $0.1/\log M$
and each term is strictly below $2/M$. They are units at every
tested prime. All new omissions before this last step were even and
avoided neighbours in $H$. The pool consists of odd primes with both
neighbours protected throughout. This proves (3).

## A family with actual shared multiples

Take every prime in $(\sqrt M,Y]$ and also those in
$[M^{1/3}/20,M^{1/3}/10]$ whose cubes divide neither endpoint.
For the first group $H_p$ is empty. For the second, $p^2\le Y<p^3$
and the high sites are $bp^3$ with $1\le b\le8000$. Prescribe
$B=\varnothing$. For sufficiently large $M$ there are no adjacent
high sites. Otherwise $b x^3-d y^3=1$ with $1\le b,d\le8000$.
For each fixed pair with $d/b$ not a rational cube this is an
irreducible cubic form, so [Thue's theorem](https://mathworld.wolfram.com/ThueEquation.html)
gives only finitely many solutions. If $d/b=(u/v)^3$, then
$(vx)^3-(uy)^3=v^3/b$, impossible for unbounded positive $x,y$
by the increasing gaps between cubes. Only finitely many forms occur.

Hence (3) holds unconditionally for this growing family. Distinct
primes of the smaller group have common multiples in $I$ since their
product is $O(M^{2/3})$. In fact their odd common multiples in $I$ survive in $A$.
They are composite and outside $H$, since a smaller-group cube together
with another such prime would give a product at least
$M^{4/3}/20^4>M$. Odd multiples exist because twice the product is
$o(M)$. At most a bounded number of primes are lost at the endpoints. This example tests simultaneous cancellation at
shared sites without any assumption about the solvability of #287.
