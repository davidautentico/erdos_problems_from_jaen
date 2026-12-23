# False answers to joint requests despite moment data

David Rosa · Partial result for Erdős #287 · 23 December 2026

For a prime $p>\sqrt M$, the multiples $jp$ selected in a unit
fraction representation of one with maximum $M$ must have
$\sum 1/j=0\bmod p$. Requests to include specified multiples
can arise from the gap constraint. We give **both directions of
error** for integer parity tables on actual intervals of cofactors.
Both families have first denominator asymptotic to one quarter
of the maximum. The examples concern the information in a row
test alone. We do not assert that neighbors in other rows
actually force the requests.

Use the [test and notation in §1 of the moment note](moments.md).
In particular both classes must count every subset of size at most
$r$ and every complement of such a subset, with multiplicity.
Require the totals, reflections and every deletion edge through
depth $d$. Include all the signed equations (M). In fact we
will prescribe many more moments of **each class separately**.

* On short rows with no nonempty zero subset, there are strictly
  positive integer tables agreeing with the true counts entrywise
  modulo a growing power of $p$. Even all moments at every node
  can give a false positive for inclusion.
* On longer rows where every request works, there are integer
  tables rejecting a request of size $d$ and accepting all other
  prescriptions of at most $d$ inclusion or exclusion bits at zero. Both classes have
  the correct power moments modulo $p$ through degree $p-2$ at
  every node.

Both conclusions hold for every fixed positive depth and also
for depths tending to infinity in the ranges below. Neither
table is a family of actual subsets. The errors rule out
deducing the indicated answers from these data alone.

## 1. Transport and rounding

Take $p$ odd, $n=|J|<p$, $1\le d<n$ and a set $B$ of $d$ deleted
sites. Write $m=n-d$, $V=v(J\setminus B)$. Assume $m$ is even. A pair of integer vectors at $B$ of totals
$2^{m-1}$ each, invariant under $x\mapsto V-x$, extends uniquely
to all nodes at depth at most $d$ with the required totals,
reflections and edge equations. For now allow negative entries.

Here are details, including bounds. At a deepest node $A$ exchange
$i\in A$ for $j\notin A$, obtaining $C=A-i+j$. With $U=E+O$ and
$D=E-O$, the transport is
$$
 U_C=(1+\tau_{w_j})^{-1}(1+\tau_{w_i})U_A,\qquad
 D_C=\left(\sum_{s=0}^{k-1}\tau_{sw_j}\right)D_A,\qquad
 1\le k<p,\quad kw_j=w_i.
$$
The plus inverse is $\tfrac12\sum_{s=0}^{p-1}(-1)^s\tau_{sw_j}$.
Its input here consists of two translates, so each output entry
is integral by reduction of the numerator modulo two. The second
formula inverts $1-\tau_{w_j}$ on total-zero vectors after
multiplication by $1-\tau_{w_i}$. The inverses on these spaces
commute, so transport is independent of the path, including
upward steps to shallower nodes. Equivalently one can divide
at $B$ by the true products $K_B^\pm$ on the respective spaces
and apply the products at the destination. The resulting kernels
are invariant under negation by uniqueness and reflection at $B$.
This gives all reflections since reflecting each signed factor
introduces a minus sign. The totals follow from the formulas.

At a common parent the two recurrences coincide modulo two.
The difference operator there has only constant vectors in its
kernel, and a constant of total zero modulo two vanishes since
$p$ is odd. Hence $U_C\equiv D_C\bmod2$ by induction from $B$,
giving integer classes everywhere. Each exchange on either $U$
or $D$ has sup norm at most $p$, and any deepest node takes at
most $d$ exchanges. Checking the mandatory bounds just at these
nodes suffices since a mandatory parent subset has a mandatory
child preimage.

If both classes agree with truth modulo $P=p^k$ at $B$, this
persists everywhere. The only division in the displayed formulas
is by two, a unit modulo $P$. If instead the two discrepancies
are constant vectors modulo $p$ at $B$, they remain constant
vectors at every node. Thus all power moments through degree
$p-2$ agree modulo $p$ since $\sum_x x^h=0$ in the field for
$0\le h<p-1$, including the constant monomial.

**Rounding rule.** Suppose each class at $B$ has a real reference
profile invariant under reflection with total $2^{m-1}$. Specify
an invariant vector of desired residues modulo $P$ with that
total modulo $P$. We may force one nontrivial reflected pair to
stay zero if both profile and residues vanish there. Round all
nonfixed pairs to the nearest allowed values, equally on the two
sites. Adjust the unique fixed point to give the exact total.
It has the desired residue automatically. This changes every
entry by at most $pP$. We will always keep the fixed point free.

## 2. Short rows admitting every request in the test

Write $X$ for an auxiliary large integer, $L=\log X$, and $b$
for the least index with at least $X$ distinct rational reciprocal
subset sums on $[1,b]$. Write $W=b/L$. By the
[entropy estimates](rows.md#1-entropy-estimates-and-short-rows),
$W\to\infty$ and $W\ll\log L$. Fix $0<\delta<1$ and take
$1\le d,k$ with $d+k\le (1-\delta)W/4$.
Put $N=\lfloor(1-\delta)b\rfloor$ and let $J=[C,N]$ with
$C=\lceil N/4\rceil$ or one more so that $m=n-d$ is even.
Take primes $X/(2b)<p<X/b$. These are the cofactors of multiples
of $p$ in $[(C-1)p+1,Np+1]$ with $p>\sqrt{Np+1}$ for large $X$.
All but $X^{1-\delta+o(1)}$ of these primes have no nonempty
zero subset by the [short-row estimate](rows.md#1-entropy-estimates-and-short-rows).
The prime number theorem supplies asymptotically many remaining
primes, as the band has order $X/(bL)$ primes.

Take $r\le m/4$. At any chosen $B$ use the uniform reference
profile $2^{m-1}/p$ for each class and round to the true counts
modulo $P=p^k$. The reference transports uniformly to all deepest
nodes. The actual error in either class is at most
$2p^{d+1}P$ by §1. Its log is at most
$((1-\delta)/4+o(1))b$, whereas the log mean is
$(\tfrac34(1-\delta)\log2+o(1))b$. The total mandatory contribution at
a deepest node is at most
$2\sum_{s\le m/4}\binom ms\le 2(4/3)^m3^{m/4}$,
by evaluation at $1/3$. Its exponential base is less than two
and $\log p=o(m)$. Thus both classes strictly exceed every lower
bound everywhere at depth $d$. Positivity and the bounds propagate
upwards. This proves the first assertion, even if prescriptions
may specify exclusions too. In truth every prescription containing
at least one inclusion fails at zero.

**Sharp precision to leading order.** More generally, keep these
short rows and $r\le m/4$ but take any $1\le d=o(W)$, with the
same parity adjustment. The least positive exponent $k$ for
which giving all power moments of each class modulo $p^k$
forces the correct answer to even one specified nonempty
all-inclusion request of size at most $d$ is
$$
 (1+o(1))\frac{n\log 2}{\log p}.
$$
Indeed, for any fixed $0<\epsilon<1$ and
$k\log p\le(1-\epsilon)n\log2$, the log rounding error is at
most $(1-\epsilon)n\log2+o(n)$ since $(d+1)\log p=o(n)$.
Thus the same construction still accepts every request.
Conversely all moments recover every entry modulo $p^k$
by Vandermonde on $0,\ldots,p-1$. Once $p^k>2^{m-1}$ the
class totals force equality at all deepest nodes, hence
everywhere. Rounding $k$ to an integer costs relatively $o(1)$
since $n/\log p\to\infty$.

## 3. Longer rows and a prescribed hole

Use $L,b,W$ as in §2. Take $H=cb$ with the fixed constant $c$
sufficiently large for the [interval mixing lemma](rows.md#2-a-deletion-resistant-interval-of-cofactors)
and $c\ge10$. Let
$$
 1\le d\le W,\qquad 0\le r\le L/(4\log W).
$$
Put $s=\lfloor d/3\rfloor$ and choose a power of two $j$ so
that $H\le N=(2(s+d)-1)j<2H$. Use
$$
 B=\{(2\ell-1)j:s<\ell\le s+d\},\qquad Q=\prod_{\ell=s+1}^{s+d}(2\ell-1).
$$
Choose a prime $q$ with $2(s+d)<q<4(s+d)$ by Bertrand's postulate.
Let $C$ be a multiple of $q$ within $2q$ of $N/4$, with parity
opposite to $d$. We will use one of the two intervals $J=[C,N]$
and $J=[C+2,N]$. In either case $B$ consists of exactly the odd
multiples of $j$ in $J$. Indeed $N/(4j)-2s$ is $-1/4,1/4$ or
$3/4$, and $j\gg L$ while $q=O(\log L)$. Both have even $m=n-d$
and start below $0.51H$ for large $X$. They occur in
$[(\min J-1)p+1,Np+1]$, with no endpoint in the row, first
denominator below $(Np+1)/e$ and $p>\sqrt{Np+1}$ for large $X$.

**Choice of prime.** Take $X/(2H)<p<X/H$. The interval mixing
lemma above with parameter $X$ applies since $p>X/L^2$ for large
$X$. The exception count $O(X\exp(-T/20))$ there is $o(X/(HL))$
since $T$ exceeds every fixed power of $\log L$. Both rows contain
$[0.51H,0.94H]$ and the deletion budget $\lfloor\sqrt T\rfloor$
exceeds $d$. Consequently every residue occurs after any $d$ or
fewer deletions. This gives true feasibility of all requests.

We can additionally ensure in both rows that $x_0=-v(B)$ and
$x_1=V-x_0=v(J)$ are distinct and have zero mandatory counts
at $B$. Exclude primes dividing the numerator of the positive
rational sum $v(J)+v(B)$ before modular reduction. Also exclude,
for every $S\subseteq J\setminus B$ with $|S|\le r$, primes
dividing the numerators of $v(B)+v(S)$ or $v(J)-v(S)$.
Both are positive, and these exclusions suffice by reflection.
For each proper $T'\subsetneq B$ exclude also the primes dividing
the numerators of $v(B\setminus T')$ or $v(J)+v(T')$. These
$O(2^d)=X^{o(1)}$ positive sums ensure that no other target
$-v(T')$ at $B$ coincides with either hole.
Each numerator has log size $O(N\log N)$ even using $N!$ as
denominator. The number of sums to check is at most
$X^{1/4+o(1)}$,
by bounding the binomial sum using $(eN/r)^r$ for positive $r$ at its maximum allowed value.
These exclusions are negligible compared to $X/(HL)$. Fix a
remaining prime. Only the choice of interval remains.

**Two frequencies.** Write $a_0=-Qj/2$ in the field and
$y_0=x_0-V/2$. Distances of phases below are measured modulo
one, interpreting field elements divided by $p$ in $\mathbb R/\mathbb Z$.
The phase $a_0y_0/p$ changes between the two intervals, up to sign,
by the reduction of
$$
 \frac{Qj}4\left(\frac1C+\frac1{C+1}\right)
$$
divided by $p$. This rational number before reduction is nonintegral
because $q\mid C$ and $q\nmid Qj(2C+1)$. Write it as $A/F$
using $F=C(C+1)$, with $A=Qj(2C+1)/4$. Here $F\nmid A$ and
$A=X^{o(1)}$. If $z$ is its field representative then
$Fz=A+hp$ for an integer $h$ not divisible by $F$. Thus the
phase change has distance at least $1/(2F)$ from integers.
To get separation from **half** integers as well, note that
$q\nmid A$ implies $q\nmid h$, so $2h/F$ is not integral.
The distance from $\tfrac12\mathbb Z$ is at least $1/(4F)$
for large $X$.

Choose the interval where $a_0 y_0/p$ has distance
$\rho\ge1/(8F)$ from $1/4+\tfrac12\mathbb Z$. Take the least
positive odd $u$ with $u\rho\ge1/8$. Then $u=O(F)$ and
$u\rho\le3/8$ since $\rho\le1/4$ and the step is $2\rho$
when $\rho<1/8$. With $a=u a_0$ it follows that
$$
 z_0=\cos(2\pi a y_0/p),\qquad |z_0|\ge1/\sqrt2.
$$

For $z=\cos(2\pi a(x-V/2)/p)$ use the same reference for each
class at $B$, with $\mu=2^{m-1}/p$,
$$
 f(x)=\mu\left(1-\frac{3z/z_0-(z/z_0)^3}{2}\right)
     =\frac{\mu}{2}(1-z/z_0)^2(2+z/z_0).
$$
The mean is $\mu$ since the only nonconstant frequencies are
$\pm a,\pm3a$. The profile vanishes exactly at $x_0,x_1$.
Elsewhere the difference of the two cosines has magnitude at
least $2\sin^2(\pi/p)$ by the difference formula, so
$f(x)\gg\mu/p^4$ since $|z/z_0|\le\sqrt2$.

**Transport away from the target.** At either frequency
$t=a,3a$ write $t=-Dj/2$ with $D=uQ$ or $3uQ$, both odd and
$X^{o(1)}$. For $i\in B$, $Dj/i$ is an odd integer, giving
$$
 |1+\exp(2\pi\mathrm i\, t w_i/p)|\ll Dj/p .
$$
Indeed $tw_i$ is represented by $(p-Dj/i)/2$.
For $i\in J\setminus B$ this magnitude is at least $1/N$ for large
$X$. To see this, write $2i z=-Dj+hp$ with $z$ the representative
of $tw_i$. If $h=i$, then $Dj/i=p-2z$ is odd, forcing $i$ to
have the same power of two as $j$ and hence $i\in B$. Otherwise
$|2z-p|\ge(p-Dj)/i$ and use $2|\cos(\pi z/p)|\ge2|2z-p|/p$.

Each exchange from $B$ towards another deepest node can pair a
different removed member of $B$ with a new site outside $B$.
The plus multiplier has magnitude $O(DjN/p)=X^{-1+o(1)}$
at both frequencies. The reference has zero signed part and
bounded coefficients in units of $\mu$. Thus at every other
deepest node each class is $\mu(1+o(1))$ uniformly.

**Integer realization.** At $B$ prescribe residues modulo $p$
for each class by subtracting its true value at $x_0$ from every
entry of that class. These residues are invariant under reflection
because $m$ is even, have the right total modulo $p$, and vanish
at both target positions. Use the rounding rule with the target
pair kept zero. By §1 all required moments agree through $p-2$,
and each class is within $2p^{d+2}$ of its reference throughout
the deepest nodes. Since $m\ge 3cb/4-O(d)$,
$$
 2p^{d+2}+2\sum_{s\le r}\binom ms=o(\mu/p^4)
$$
by $d\le W$, $\log p\le L$, $c\ge10$ and the preceding binomial
bound. All mandatory inequalities therefore hold, with strict
positivity except at the two intended holes. At depth $d-1$
each node has a deepest child different from $B$, giving strict
positivity there and upwards. This proves the second assertion.

## 4. A finite check at 449

Take $p=449$, first denominator $10p+1$, maximum $48p+1$,
$J=[11,48]$, $d=r=2$ and $B=\{16,48\}$. The request to include
both sites has 76,522,965 even and 76,527,038 odd completions
at residue 187. Use the profile of §3 with $a=-24$, then round
as there. Both classes now vanish at 187 and its reflection 407.
Of the 2,889 prescriptions at zero through depth two, all work
in truth and just this one fails in the proposed table.

Run the [checker](../code/moment_holes.py) from the repository root

~~~sh
python3 -B problems/287/code/moment_holes.py
~~~

Floating point only proposes the initial counts. The verifier
uses integer arithmetic to recover every table from its root,
check all 742 nodes and 1,444 edges, compare with true counts
and verify constant discrepancies modulo 449 for both classes.
This last check gives the moments through degree 447 by §1.
The smallest positive proposed class entry is 19,627 in the
recorded run. This example does not rely on the asymptotic
estimates in §3.

The row constraints tested here do not enforce a global choice of
denominators with gaps at most two. In particular these examples
do not decide #287.
