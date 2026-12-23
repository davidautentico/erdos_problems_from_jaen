# Integer representation counts across deletions

David Rosa · Partial result for Erdős #287 · 23 December 2026

## 1. What the equations determine

Suppose distinct denominators from $m$ through $M$, including
both endpoints, sum reciprocally to one. For a prime
$\sqrt M<p\le M$ let
$J=[\lceil m/p\rceil,\lfloor M/p\rfloor]\cap\mathbb Z$.
Multiplication by $p$ and reduction modulo $p$ show that the
included multiples $jp$ must have $\sum_j 1/j=0$ in $\mathbb F_p$.
Gaps of at most two require at least one inclusion in each
adjacent pair. In particular a forced omission can impose a
request on another row. We ask how far the equations for
counts can certify joint requests in one such row.

Assume $p$ odd. Write $w_j=1/j$ in $\mathbb F_p$,
$v(T)=\sum_{j\in T}w_j$, $V_A=v(J\setminus A)$, $n=|J|$.
For deletions $A\subseteq J$, let $K_A(x)$ count subsets of
$J\setminus A$ with sum $x$. To prescribe **exactly**
$T\subseteq A$ included on $A$ one needs $K_A(-v(T))>0$.

Through depth $d$ the test uses nonnegative integers $N_A(x)$
for $|A|\le d$, with
$$
 \sum_x N_A(x)=2^{n-|A|},\qquad N_A(0)\ge1,\qquad
 N_A(x)=N_A(V_A-x),
$$
$$
 N_A(x)=N_{A+j}(x)+N_{A+j}(x-w_j) \tag{1}
$$
on every available edge, where $A+j=A\cup\{j\}$ for $j\notin A$.
The optional **short-sum test of order $r$** requires
$N_A(v(U))>0$ whenever $U\subseteq J\setminus A$ and $|U|\le r$.
This tests occupancy. A lower bound counting all such $U$ at
once would be stronger. The real and rational versions change
only the domain of the counts.

**Parametrization.** Every family satisfying mass, reflection
and (1) is uniquely of the form
$$
 N_A=K_A*g,\qquad g(z)=g(-z),\qquad \sum_z g(z)=1, \tag{2}
$$
where $*$ is cyclic convolution. The function $g$ can have
negative entries. Integral counts give integral $g$ and conversely.
In fact integrality at the root suffices.

To see this, each factor $D_h f(x)=f(x)+f(x-h)$ is invertible
for $h\ne0$, with
$$
 2D_h^{-1}f(x)=\sum_{i=0}^{p-1}(-1)^i f(x-ih).
$$
Adjacent terms cancel on applying $D_h$. The inverses commute.
Apply all $n$ inverses to $N_\varnothing$ to get $g$, even when
the test stops early. Each step halves the mass and changes
the reflection parameter from $V$ to $V-h$ by uniqueness.
Each alternating sum is even on integer input of even total
mass. Thus integrality survives until the final mass one.
Since $K_A$ is the product of the remaining factors applied to
the unit mass at zero, (2) follows in both directions. The
true family has $g=\delta_0$. To verify positivity it suffices
to check the deepest nodes, with occupancy of zero propagating
upwards as well.

## 2. A forced equality at a missing residue

Let $f=N_A$, and suppose the undeleted sites supply weights
$h_i=2^i w$ for $0\le i<k$, with the children available.
Write $g_i$ for the child count after deleting the site of
weight $h_i$. Suppose
$$
 V_A=2x-(2^k+1)w. \tag{3}
$$
Then the following identity holds even over the reals.
$$
 k f(x)=\sum_{i=0}^{k-1}\bigl(g_i(x)+g_i(x-3h_i)\bigr). \tag{4}
$$
Indeed, for $h=h_i$,
$$
 g_i(x-3h)-g_i(x-h)=f(x-2h)-f(x-h).
$$
The sum on the right telescopes to $f(x-2^k w)-f(x-w)=0$
by reflection. Use (1) at $x$ to finish. Thus a zero of $f$
forces all the additional child zeros $x-3h_i$ and their
reflections. Any one positive term suffices to rule it out.

**The test at 1409.** Take $m=2$, $M=18p+1$, $p=1409$,
$B=\{13,17\}$, $x=-v(B)=121$, $v(J)=208$.
This gives the same row $[1,18]$ as $M=18p$, with neither
endpoint in the row. The inclusion test here is unpinned.
The [earlier Boolean example](deletions.md#an-explicit-false-conflict-with-full-coverage)
uses no holes off the supersets of $B$, two holes $121,208$
at $B$ and four at each $B+j$, obtained by keeping both
and translating both by $-w_j$. Here $V_B=329=242-17w_{16}$.
Apply (4) with $k=4$ and sites $16,8,4,2$. A zero at $121$
requires **eight more zeros** across those four children,
at $121-3w_j$ and $208+2w_j$. They are distinct from the
original four in each child.

Consequently the specified Boolean family has no lift even
to nonnegative real counts. More strongly, at $B+16$,
$$
 121-3w_{16}=385=w_7+w_9+w_{15}.
$$
The order-three short-sum test with (1) and reflection forces
joint inclusion to be feasible, regardless of the other holes.

**Sharpness for these tests over the rationals.** With order two
there is a rational solution with precisely the enlarged list of
holes. The [certificate](../code/counts.txt) lists $a_0,\ldots,a_{704}$.
Set $a_{-i}=a_i$, $D=\sum_{z\in\mathbb F_p}a_z=
24012945795695494795253332989$, and $g=a/D$.
The [checker](../code/counts.py) forms $D N_A$ using (2)
and exact integer additions. It checks all 988 nodes and
2,772 edges. All 7,177 prescriptions succeed for the true counts.
Exactly the 33 requiring both 13 and 17 fail for the rational
counts. For discovery I projected approximate Fourier coefficients
onto the zero constraints and corrected violated inequalities.
I then rounded free coordinates in the original basis and solved
the remaining equalities exactly. Only the integer certificate
is needed for verification. This leaves integer feasibility with
the order-two test and the enlarged hole list undecided.

## 3. Integer errors in both directions

Here are two instances through depth three with the order-three
short-sum test. In both, use the integral kernel
$$
 g=\delta_s+\delta_{-s}-\delta_0.
$$
Thus the proposed count is $K_A(x-s)+K_A(x+s)-K_A(x)$.
The examples concern the row test alone. They lie inside the
[finite exclusion range](mandatory.md#finite-certificate).

**A feasible pair rejected.** Let $p=331$, $m=2p$, $M=17p+1$,
$J=[2,17]$, $s=154$. Cofactor 2 is the first endpoint and is
required. Ask for 9 and 14 as well. At $B=\{2,9,14\}$ we have
$-v(B)=241$ and the true count is 34. One witness uses the
additional cofactors $3,4,10,11$. The proposed count is zero.
In fact the only proposed holes anywhere are $30,41,241,252$
at $B$. Each has a shortest representation of size four.
All true supports are full. Of 4,993 prescriptions just this
one is rejected. There are 697 nodes and 1,936 edges.

**An impossible pair accepted.** Let $p=23$, $m=100$, $M=330$,
$J=[5,14]$, $s=2$. In the row for 137 only cofactors 1 and 2
are available and no nonempty sum vanishes. Hence 137 is
omitted and 138 must be included to avoid adjacent omissions.
This pins cofactor 6 in the row for 23. Each of 7 and 8 works
with the pin, witnessed by $\{5,6,7,9\}$ and $\{6,8,13\}$.
But the only zero subsets containing 7 and 8 are
$\{7,8,10,11,14\}$ and $\{5,7,8,11,13,14\}$.
At $\{6,7,8\}$ the required residue is 6. The actual count is
zero and the proposed count is two. All proposed counts are
positive at all 176 nodes, with 460 edges. The true counts
have twelve zeros across the nodes and reject five of 1,161
prescriptions.

For reproducibility, run the checker from §2. Starting with
$\delta_0$ or $g$, process cofactors in order. Always take
the branch applying $D_{w_j}$. When the depth permits, also
take the branch skipping that factor. This constructs both
tables by induction
on the processed prefix. The checker verifies the conditions
at every node, all edges and every prescription. The two
examples show why integral positivity alone cannot certify
the answer even with one mandatory pin and exact total mass.

**A stronger test.** Count every subset of size at most $r$ and
every complement of one, insisting on at least their combined
multiplicity at each residue. Here $n-3>2r$ for $r\le3$, so
the two classes are disjoint. At 331 order two still passes.
At order three exactly two entries fail, both after deleting
$4,6,11$. The counts at 0 and 43 are each four where at least
five are needed. At 23 order two already detects 29 deficits.
At 23 order three counts all subsets at the deepest nodes
since seven sites remain. Equal mass fixes those nodes, then
(1) determines the table.

At 331 **half-integers suffice** to keep the very same false
answer even with order-three multiplicities. Take
$$
 g=\tfrac12(\delta_{85}+\delta_{-85}+\delta_{154}+\delta_{-154})
   -\delta_0.
$$
The checker verifies precisely the same four holes at $B$ and
no others. It compares twice the counts to twice the lower
bounds at every node. Here $N_B(1)=5/2$. This gives a concrete
obstruction to any argument using just these linear constraints
over the reals.

**Optimal integer alternatives at 331.** Allowing the other
holes to change, even integer counts pass the stronger test and
reject the feasible pair. The least possible $\sum_z |g(z)|$
for this error under the order-three multiplicity test at depth
three is **nine**. There are exactly two minimizing kernels.
Put $P_s=\delta_s+\delta_{-s}$, so $P_0=2\delta_0$. They are
$$
 g=\delta_0+P_a+P_b-P_c-P_d,
 \qquad (a,b,c,d)\in
 \{(38,116,77,105),(38,144,77,104)\}.
$$
The first has just the holes 41 and 241 at $B$. The second
has those two and 103 and 179 there. Both are positive everywhere
else. All prescriptions other than including the three sites
of $B$ succeed.

Here is the finite proof of minimality and completeness. For an
integer kernel in (2), let $r$ and $t$ count its positive and
negative sign pairs away from zero, with multiplicity. Its norm
is $2(r+t)+|1-2(r-t)|$, equal to $4r-1$ if $r>t$ and
$4t+1$ otherwise. Thus norm at most nine implies $r,t\le2$.
Pad each list to two with zeros and sort within each list.
This gives the above form including the correct coefficient
at zero, by mass.

The [enumerator](../code/weight_bound.py) groups the negative
lists by $(K_B*(P_c+P_d))(241)$ and matches positive lists for
which this equals $34+(K_B*(P_a+P_b))(241)$. There are 1,426,939
candidate quadruples, including possible cancellations. Each line
$i,j,k,x$ in the [filter](../code/weight_bound.txt) specifies
one necessary inequality at $A=\{i,j,k\}$ and residue $x$.
Compute the short and complementary lower bound from scratch
and compare it with
$$
 K_A(x)+\sum_{s=a,b}(K_A(x-s)+K_A(x+s))
       -\sum_{s=c,d}(K_A(x-s)+K_A(x+s)),
$$
counting both list entries even if equal. For example, at
$A=\{4,6,11\}$ and $x=0$ the true count is 32 and the
lower bound is five, leaving slack 27. These 83 inequalities
leave just the two quadruples above. The enumerator then checks
both against every condition at every node. The discovery order
of the inequalities is immaterial. In particular no integral
kernel of norm at most nine preserves precisely the four holes
of the half-integer example.

## 4. Recovering a row from counts at zero

For an **integer** family it can suffice to know a few low
bits of the true zero counts at other nodes. Take a collection
$\mathcal C$ of measured nodes, and form the binary matrix
$$
 L_{A,i}=K_A(i)+K_A(-i)\pmod 2,\qquad
 A\in\mathcal C,\quad 1\le i\le (p-1)/2.
$$
If this has full column rank and $N_A(0)=K_A(0)\pmod {2^b}$
on $\mathcal C$, then every entry at every node equals the
true count modulo $2^b$. Indeed, eliminating $g(0)$ by mass
in (2) gives the measurement differences as a matrix times
$(g(i))_{i>0}$ with entries $K_A(i)+K_A(-i)-2K_A(0)$.
An odd square minor is invertible modulo $2^b$. Therefore
$g=\delta_0\bmod 2^b$. If even one available node has
$\max_x K_A(x)<2^b$, then $N_A\ge K_A$ there by nonnegativity.
Equal mass forces equality there, and invertibility in (2)
forces equality everywhere.

At 1409 choose **any** pair and measure the 800 triples
that do not contain the whole pair. Binary elimination gives
rank 704 for each of the 153 choices. The true peak after
deleting $\{1,4,13\}$ is 28. Five low bits of the measured
zero counts determine the whole table. For the specific pair
13 and 17, three low bits already force a positive answer
because the true joint count is $44\equiv4\pmod8$.
If exact counts are available at the root and the two
singletons, an even simpler argument works for this pair.
Inclusion-exclusion gives $180-87-92+N_B(0)\ge2$.
All these measurements supply additional information.
The rank computation itself uses the actual subset sums.

## 5. Ambiguity of multiplicities in large rows

Here is a different limitation, even if all the prescriptions
at zero are measured exactly. Use $L=\log M$, $u=\log L$,
and let $b$ be the first initial interval length at which the
logarithm of the number of distinct rational reciprocal subset
sums reaches $L$. Put $H=cb$ for the large fixed constant
from the [interval mixing lemma](rows.md#2-a-deletion-resistant-interval-of-cofactors),
$T=\exp(\gamma b/L)$ as there and $d=\lfloor\sqrt T\rfloor$.
Take
$$
 M/(1.1H)\le p\le M/H,\qquad 2\le m\le 0.46M.
$$
Outside the lemma's $O(M\exp(-T/20))$ exceptional primes,
there are at least $\exp(\lfloor e^{T/3}\rfloor)$ distinct
integer tables for large $M$, all matching the exact counts
of **every prescription** through depth $d$. Every entry is
positive. Distinct tables differ somewhere at each node.

Indeed, $J$ contains the mixing interval. Its other sites
only convolve the resulting distribution with a probability
measure. Thus uniformly through depth $d$,
$$
 K_A(x)=\frac{2^{n-|A|}}p(1+O(e^{-T})).
$$
The cited estimates give $b\ll Lu$, $T<L^{1/4}$, and $T$
exceeds every fixed power of $u$. In particular $p>M/L^2$
eventually, as required by the lemma with exponent two.

Put $k=\lfloor e^{T/3}\rfloor$. For each choice $S$ of $k$
nonzero sign pairs $\{z,-z\}$ let $a_S$ be their union's
indicator. Record $(K_A*a_S)(-v(U))$ for every $U\subseteq A$,
$|A|\le d$. There are at most $(d+1)(2n)^d=\exp(o(T))$
coordinates since $\log n=O(u)$. Each is an integer between
zero and $2^n$. Thus the logarithm of the number of records
is $\le\exp(o(T))=o(k)$. Meanwhile
$\binom{(p-1)/2}{k}\ge ((p-1)/(2k))^k$, so one record
has at least $\exp(k)$ preimages.

Fix one such preimage $S_0$. For every other preimage and
for $S_0$ itself take $g=\delta_0+a_S-a_{S_0}$. These have
mass one, symmetry and integer entries. They preserve all
recorded prescription counts relative to the true table by
linearity. The relative error from the uniform mean at any
entry is $O((1+4k)e^{-T})=o(1)$ by the preceding estimate
and the sum of absolute coefficients. This gives positivity.
Invertibility of the factors in (2) separates the tables at
every node. This proves ambiguity of the count vectors only.
The prescription answers here agree by construction.

## 6. Recording subset sizes

The preceding ambiguity disappears if one records exact
cardinalities, even at depth one. Let $F_A(x,z)$ be a polynomial
of degree at most $n-|A|$ whose coefficient of $z^j$ counts
size-$j$ subsets giving residue $x$. Require its constant
coefficient to be $[x=0]$ and impose
$$
 F_\varnothing(x,z)=F_{\{i\}}(x,z)+z F_{\{i\}}(x-w_i,z)
 \quad(i\in J).
$$
Require also the root size totals $\sum_x F_\varnothing(x,z)
=(1+z)^n$. These conditions uniquely determine all the
polynomials at these two levels even with complex coefficients.

Indeed put $\zeta=\exp(2\pi i/p)$ and transform in $x$ with
weights $\zeta^{hx}$. At any $h\ne0$ the transformed root is
divisible by each $1+z\zeta^{h w_i}$. These $n$ factors have
distinct roots since the cofactors are distinct modulo $p$.
Degree and constant term force the transformed root to be
their product. The required totals give the same conclusion
at frequency zero. The children follow by division and
Fourier inversion recovers exactly the true counts. One can
also run this argument at any node with all its children.

**A tradeoff with short counts.** Suppose only sizes modulo
$q\ge1$ are recorded through depth $1\le d\le n$, using the
same edge equations modulo $z^q-1$. Require nonnegativity and
the true totals by size class at each node, given by summing
the appropriate binomial coefficients. For an integer $r\ge0$,
require the contribution of every subset of size at most $r$
or with complement of size at most $r$, counted once if both
apply. Use their actual residues and sizes modulo $q$.
Then all tables are determined if
$$
 q+2r+d\ge n. \tag{5}
$$
In particular at 331, $d=r=3$, recording sizes modulo seven
suffices, whereas modulus one admits the false answers above.

To prove this, take a parent at depth $d-1$, with $m'=n-d+1$
remaining sites. Subtract the mandatory counts. At the parent
the remaining sizes belong to
$[r+1,m'-r-1]$, containing at most $q$ integers by (5).
Thus the residual classes specify exact sizes. Any class with
no such size has zero residual total, hence zero residual
entries. The same holds at the children, where the residual
interval ends one step earlier. Restore all mandatory counts
at their exact sizes. This yields polynomials with the right
size totals and constant coefficients.

In the parent edge equation the mandatory child contributions
give exactly the mandatory parent entries at the extreme
sizes. Indeed, removing the distinguished site from any
parent subset of size at most $r$ or with at most $r$ missing
sites leaves a child subset satisfying the same alternative.
The unknown child sizes, even after shifting by one, stay
inside the parent residual interval. So the difference of the
two sides is supported on that interval and vanishes modulo
$z^q-1$. Its exponents have distinct residues, hence the
ordinary polynomial identity holds. This also covers empty
intervals. The Fourier argument applies at every such parent,
and addition up the remaining edges finishes the proof.

This recovers the answer using more information per residue.
It supplies no uniform estimate for the actual zero coefficients
as $p$ and $J$ vary.

## 7. Scope

The dyadic identity settles the specified lift at 1409.
The two signed kernels exhibit opposite errors for other
rows. The large-row argument leaves the support full and
does not extend either error to arbitrary depth. A uniform
argument controlling adjacent omissions throughout the
remaining range of maxima is still missing. These results
neither prove nor refute #287.
