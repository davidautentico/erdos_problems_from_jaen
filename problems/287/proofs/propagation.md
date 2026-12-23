# How far can incompatible inclusion requests propagate?

David Rosa · Partial result for Erdős #287 · 23 December 2026

## 1. The setting and result

A representation of one by distinct unit fractions with denominators
in $[2,M]$ must satisfy, for each prime $p>\sqrt M$,
$$
 \sum_{j\le M/p} x_{jp}/j=0\pmod p ,
$$
where $x_n$ indicates inclusion. Multiply the reciprocal sum by $p$
to see this. To keep all gaps at most two, every pair of consecutive
sites between the first and last denominators needs at least one
inclusion. A **row** consists of the multiples of one such prime in
the working interval. A **pin** requires a site to be included.

A row supports a request for some sites if it has a modular solution
including them and the pins. If it supports $ap$ and $bp$ separately
but never together, requiring $ap$ excludes $bp$. A gap clause at
$bp$ then requires the site across that clause. Define the **distance**
of this incompatible pair to be the minimum size of the symmetric
difference between a solution containing $ap$ and one containing $bp$.
Additional pins are allowed in defining the pair, as long as both
single requests remain supported.

Use $L=\log M$, $u=\log L$, $H=L u^2$ and let $G$ have the primes
$$
 M/H\le p\le 2M/L
$$
as vertices. Join two if they have consecutive multiples in $[1,M]$.
For large $M$ these are disjoint rows with a simple graph, as in
[the short cycle note](cycle-identities.md#1-statement). The omitted
shorter rows of height $M/p<L/2$ have only the empty solution at
zero for large $M$, by the [mandatory omission bound](mandatory.md)
and $\log\operatorname{lcm}(1,\ldots,n)\sim n$. Their clauses can
impose pins. At the other end, the [fixed-row reduction](closure.md#7-a-shorter-cutoff-at-the-entropy-scale)
for $2\le m\le M/2$ leaves only $o(M/L^A)$ sites outside the
height bound $H$ for every fixed $A$, which can be handled first.
Those steps are context for using $G$. The counts below hold directly
in this graph before any pins or residues are specified.

**Theorem.** Call a vertex marked if two distinct incident cofactors
$a,b$ occur together among at most five distinct positive integers
at most $H$ whose reciprocals have a signed sum of zero. Either
sign is allowed at each term. Also mark a vertex if two distinct
incident cofactors have gcd exceeding $H^{1/22}$.

* Every incompatible pair of incident sites of distance at most
  five lies in a marked row, uniformly in the chosen pins. The
  number of marked primes is $O_\eta(M/L^{2+1/22-\eta})$ for each
  $\eta>0$.
* For every fixed positive integer $N$, take
  $R=\lfloor c_N u/\log u\rfloor$ with $c_N>0$ sufficiently small.
  Except at $O_N(M/L^N)$ centers, the entire radius-$R$ ball in
  $G$ has fewer than $400N^2+176N+2$ marked vertices and cycle
  rank less than $200N^2$.
* In particular, on any simple path transmitting requests
  through incompatible pairs and avoiding those exceptional
  centers, at most
  $O_N(1+\text{length}/R)$ rows can have distance at most five.
  Section 5 gives the corresponding alternative for long
  contradictions using higher order forbidden sets.

The distance counts changes **within a row**. At finite $M$ a six-site change
could be a rational identity or could change the rational sum.
We give a 55-row path where every pair of witnesses for opposing
requests has different rational sums. We cannot exclude paths
of this latter kind in general.

## 2. A projection bound for signed unit fractions

Let $\mathcal P(H)$ consist of the **ordered pairs** of distinct
integers $a,b\le H$ in the two marking tests. We prove
$$
 |\mathcal P(H)|\le H^{2-1/22+o(1)}. \tag{1}
$$
This is a projection estimate. The distinction from counting full
tuples matters at five terms. For related relative gcd methods
and bounds for sums with variable numerators see Bloom and
Kuperberg, [Odd moments and adding fractions, Section 2](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/plms.70068).
Here the signs are fixed in each count. We give the proof in full.

If witnesses differ at $d\le5$ sites, those sites include both
contacts. Subtract the two equations. Clearing the product of the
$d$ cofactors gives a multiple of $p$ of absolute value at most
$dH^{d-1}<p$ for sufficiently large $M$. Thus the difference
vanishes over the rationals. This proves the first implication.
More generally, if the rational sums differ at a change of size
$d$, then $p\le dH^{d-1}$, so $d\ge(1-o(1))L/u$.

Consider a signed equation
$\sum_{i=1}^d \epsilon_i/j_i=0$ on distinct positive integers
$j_i\le H$, with $3\le d\le5$. No nonempty proper subsum vanishes,
since two disjoint vanishing parts would each need at least three
terms. For each prime $\ell$ and each level $k\ge1$ attained by
some denominator, put one factor $\ell$ into the variable $g_S$
for $S=\{i:\ell^k\mid j_i\}$. This gives
$$
 j_i=\prod_{S\ni i} g_S,\qquad
 D=\operatorname{lcm}(j_1,\ldots,j_d)=\prod_S g_S,\qquad
 \prod_S g_S^{|S|}\le H^d.
$$
No singleton factor exceeds one. A prime with a unique highest
valuation would leave just one nonzero term after multiplication
by $D$ and reduction modulo that prime. Write $B$ for the product
of pair factors and $C$ for the product of factors on at least
three indices. Then $B^2 C^3\le H^d$. We repeatedly use that
a bounded number of positive integers of product at most $X$
can be listed in $O(X(1+\log X)^{O(1)})$ ways, by harmonic summation.

For three terms the product bound alone gives $H^{3/2+o(1)}$.
For four, omit the largest of the six pair factors when listing
the data. The product remaining is at most $B^{5/6}C\le H^{5/3}$.
The equation after clearing $D$ is linear in the omitted variable,
with nonzero coefficient at any solution by the proper subsum
property. Hence the variable is recovered.

For five terms put the two contacts first. The pairs with
$\gcd(j_1,j_2)>H^{1/22}$ cost at most
$\sum_{d'>H^{1/22}}(H/d')^2\ll H^{2-1/22}$, regardless of any
identity. Otherwise $g=g_{\{1,2\}}\le H^{1/22}$. Omit the two
largest factors $x,y$ among the other nine pair factors, with
index sets $S,T$. The product left for listing is at most
$$
 g(B/g)^{7/9}C\le g^{2/9}H^{35/18}\le H^{2-1/22}. \tag{2}
$$

To recover both variables, write the cleared equation as
$Axy+Bx+Cy+E=0$, reusing $B,C$ locally for coefficients.
The coefficient $A$ is nonzero at any solution, by the nonempty
proper subsum outside $S\cup T$. Also $BC-AE\ne0$.
For disjoint pairs, $E=0$ and $Bx,Cy$ are nonzero subsums.
For overlapping pairs write $z$ for the signed reciprocal at
their common index, $v,w$ for those at the two other indices
in the union. At a solution
$$
 (BC-AE)xy/D^2=vw+z(z+v+w)=(z+v)(z+w)\ne0.
$$
Thus $(Ax+C)(Ay+B)=BC-AE$ gives at most $H^{o(1)}$ possibilities
by the elementary divisor bound, since all coefficients are
polynomially bounded in $H$. This uses the nonzero determinant
only for data admitting a solution. Summing over the bounded
choices of signs, omitted factors and orderings proves (1).

## 3. Counting trees with designated pairs

Fix $r\ge1$ and $\eta>0$. Consider trees with $n$ distinct
prime vertices embedded in $G$, $3\le n\le c u/\log u$.
Designate $r$ pairwise nonadjacent vertices and, at each, two
incident tree edges. Require their cofactors there to belong
as a pair to $\mathcal P(H)$. For sufficiently small
$c=c(r,\eta)>0$, the total number of these occurrences,
including all shapes and designations, is
$$
 O_{r,\eta}\big(M/L^{2+r/44-\eta}\big). \tag{3}
$$
We count directed cofactor labels on each tree edge
$ax+\epsilon=by$ from parent $x$ to child $y$, with
$a,b\le H$ and $\epsilon=\pm1$.

### Integer labels before sieving

First count integer realizations with row variables in
$[M/(2H),2M/L]$, retaining the upper bound $M$ on the sites.
There are $O(M/L)$ root choices. At a given parent $x$, fixing
$b$ and a sign leaves at most $O(u^2)$ choices for $a$:
one residue class modulo $b$ since $x$ must be a unit, and
$a\le 4u^2 b+1$ by the bounds on $y/x$. Thus an ordinary edge
has $O(Hu^2)$ choices.

For $\theta>0$ small and fixed, temporarily restrict each site
to have at most $H^\theta$ divisors up to $H$. Now a specified
$a$ and sign at $x$ leave at most $H^\theta$ choices for $b$.
At a designated vertex with two specified child edges we pay
$O(|\mathcal P(H)|H^{2\theta})$ choices for both, including signs.
For one parent and one child edge, call a cofactor popular if
it has more than $H^{1-1/44}$ partners in $\mathcal P(H)$.
By (1) at most $H^{1-1/44+o(1)}$ cofactors are popular.
If the incoming cofactor at the designated vertex is popular,
restrict $b$ on its parent edge to this set and use the fixed-$b$
estimate. Otherwise, when the child edge is reached, restrict
its outgoing cofactor to at most $H^{1-1/44}$ choices and use
the divisor restriction. In either case, after separating the
two cases in advance we save a factor at least
$H^{1/44-2\theta-o(1)}$ per designated vertex relative to the
ordinary bound. Nonadjacency ensures no edge is charged twice.

To remove the temporary restriction let $d_H(z)$ count divisors
of $z$ up to $H$. For fixed integer $k$,
$$
 \sum_{z\le M} d_H(z)^k
 \le M\sum_{b_1,\ldots,b_k\le H}1/\operatorname{lcm}(b_1,\ldots,b_k)
 \ll_k M(\log(2H))^{O_k(1)} .
$$
Indeed, adjoining arbitrary exponents at primes $\ell\le H$
gives an Euler product with factors
$\sum_{e\ge0}((e+1)^k-e^k)/\ell^e=1+O_k(1/\ell)$.
For any fixed $J$ the number of sites violating the restriction
is $O_{\theta,J}(M H^{-J})$ by taking $k$ sufficiently large.
Choose a bad edge first. A bad site fixes its neighbor up to
sign and there are at most $H^2$ cofactor labels for the two
sites. Extend outwards from that edge by the ordinary bound.
The cost per shape is $O_{\theta,J}(n M H^{2-J}(C_1Hu^2)^{n-2})$.
Choosing $J>r+6$ absorbs this cost. The resulting integer bound
per shape, allowing all cofactor labels, is
$$
 \ll_{r,\theta} (M/L)(C_2 H u^2)^{n-1}
         H^{-r/44+2r\theta+o(1)}. \tag{4}
$$
The exceptional-site estimate is used only in this integer count.
We sieve the **whole** parameter interval for each label.

### Passage to prime values

Fix labels admitting a prime realization. Integer realizations form
an interval of integer parameters, with the $n$ variables affine
forms in that parameter. Indeed the tree equations give rational
affine expressions in the root. The integrality conditions intersect
in one progression whose step divides the product of the child
cofactors. All slopes are positive, and slopes and absolute
intercepts are at most $H^{O(n)}$ when the root intercept is in
the first period. The interval has length at least $M/H^{O(n)}$:
from a prime realization decrease the parameter, using the slack
between $M/H$ and $M/(2H)$. The upper site bounds persist.
Two forms cannot be proportional since the ratio of their small
integer slopes cannot equal the ratio of distinct primes at least $M/H$.

Apply the [arithmetic large sieve, Theorem 2.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/LargeSieve1.pdf#page=2)
as in [the cycle estimate, Section 4](cycle-identities.md#4-counting-the-prime-conditions).
For completeness take primes between $H^{C_3 n}$ and
$M^{1/(100n)}$, choosing $C_3$ to exceed the bounds on slopes and
determinants in the exponent. Each gives $n$ distinct forbidden
classes. At sieve limit $M^{1/3}$ the numerator is at most a
constant times the number of integer parameters. The unrestricted
denominator product is $\prod_\ell(1-n/\ell)^{-1}$ over these
primes, at least $(c_0 L/(n^2u))^n$ by Mertens' theorem.
The mean log of the squarefree product under the normalized
weights is $n\sum_\ell(\log\ell)/\ell\le L/100+O(n)$, so at
least half the weight survives truncation. Thus (4) can be
multiplied by $(C_4 n^2u/L)^n$ after summing the separate sieves.

All shape and designation choices together cost $n^{O_r(n)}$.
As $H=Lu^2$, the resulting bound summed through the specified
length is
$$
 \ll_{r,\theta} M L^{-2-r/44+2r\theta+o(1)}
                \exp(O_r(c u)).
$$
Take $\theta$ sufficiently small, then $c$ small. This proves (3).
For a single marked vertex use the three-vertex tree rooted at
that vertex. Both edges are child edges, so the saving in (4)
is $H^{-1/22+2\theta+o(1)}$ in place of the displayed saving.
This proves the global marked-prime bound.

## 4. Few marked vertices in a ball

Apply [the cycle theorem, part 3](cycle-identities.md#1-statement)
with $t=N$ and $\eta=1/2$. Its graph includes $G$. A ball in
$G$ is contained in the corresponding ambient ball, and cycle
rank cannot increase on taking a subgraph. Except for
$O_N(M/L^N)$ centers, the radius-$R$ ball has rank less than
$200N^2$ if $c_N$ is small enough.

Take a breadth-first tree of the ball. At most $400N^2$ vertices
touch an edge outside the tree. Temporarily disregard the boundary
by applying this argument with radius $R+1$, decreasing $c_N$.
All the neighbors of any vertex at distance at most $R$ are then
inside the larger ball. If at least $400N^2+176N+2$ vertices of
the original ball are marked, we can select $r=88N$ of them
incident only to tree edges, all of the same depth parity.
Take their designated pairs and all tree paths from the center
to the endpoints of those pairs. This gives a tree of size at
most $1+2r(R+1)$ with nonadjacent designations, including the
center as a vertex. Choose $c_N$ to fit (3) with $\eta=1/2$.
The number of possible centers is at most the occurrence bound
times the number of choices of a vertex in the tree. This is
$O_N(M/L^N)$, as $r/44=2N$. This proves the ball estimate.
Partitioning a simple path into consecutive pieces of at most
$R$ edges gives the stated path consequence.

## 5. What can replace a long sequence of pair conflicts?

First propagate pins as in the
[forbidden-set test](forbidden.md#2-requests-and-their-boolean-clauses).
Assume each individual incident request is now possible. The
support family in each row is closed under taking subsets.
On the distinct contact sites of the row join sites lying
together in some inclusion-minimal unsupported set. Requests
in different components can be tested independently. Indeed
any unsupported union would contain a minimal unsupported set,
which lies in just one component. This concerns inclusion
requests only. A single witness for an accepted union can be
chosen in the original row. Two edges at the same site always
use the same component.

At an internal row of a path with just two incident edges, if
both requests can be met together, both edges can be covered
there. Otherwise the sites are distinct and the row transmits
a forced inclusion along the path in either direction. A whole
chain of such incompatible internal rows is equivalent to requiring at least
one of its two outer end sites. Necessity follows by propagation.
For sufficiency start at an included end and let each internal
row cover the next edge, which requires only one site per row.
This elimination assumes the internal rows have no other
obligations beyond their pins and the indicated edges.

For the next argument use the original prime vertices, before
any splitting. Take an inclusion-minimal infeasible family of
remaining edges. It is connected, and it has minimum degree at
least two since a leaf could accept its single request. Moreover
each incidence belongs to a minimal unsupported set of the
requests incident to that vertex in the family. To see this,
solve after dropping its edge, directing each other edge to
a covering endpoint. Adding the missing incidence to the
incoming requests at this vertex must fail, or the family is
feasible. A minimal failure must involve the new site.

For any such minimal unsupported set $F$, and any two of its
sites $a,b$, pin $F\setminus\{a,b\}$ in that row. The two
requests are now separately possible and jointly impossible.
Thus at an unmarked row *every* such conditional pair has
distance at least six. A degree-two row has exactly the ordinary
pair conflict. These statements require no assumptions about
how the earlier pins were obtained.

Here is a quantitative alternative. Fix a center in the family
outside the exceptional set in Section 4. Suppose some vertex
of the family is at distance at least $R$ from it in the family.
Then for some $c'_N>0$, for all large $M$, one of the following
holds.

* There is a path with at least $\lfloor\sqrt R\rfloor$ consecutive
  degree-two rows, each transmitting a forced request at distance
  at least six.
* The family contains at least $2^{c'_N\sqrt R}$ distinct vertices.

In fact take the breadth-first tree in the family to depth $R$.
Its ball is a subgraph of the good ambient ball. Exclude levels
containing a marked vertex or the endpoint of a nontree edge
within the ball. Only $O_N(1)$ levels are excluded. There is a
run of $\gg_N R$ consecutive unexcluded levels among levels
$1,\ldots,R-1$. Every vertex there has a parent and at least
one child, and all its incident edges are accounted for. If
there is no path as in the first alternative, each block of
$\lfloor\sqrt R\rfloor$ successive levels in the run at least
doubles the population from its first level to the level
immediately after the block. Indeed each starting vertex with
just one descendant there would have a chain of only children
throughout the block. Descendants from different starts are
disjoint. This proves the alternative. If there are no pair
conflicts anywhere in the family, each unexcluded level doubles
the population and the bound improves to $2^{\Omega_N(R)}$.

## 6. A zero-target path with 55 rows

Use the interval $[56878,157995]$ and selected gap clauses only.
All multiples of each chosen prime in the interval are available.
There are no endpoint requirements. The [data](../code/propagation.txt)
start with $m,M,k$. The next $k=55$ lines list pairs $(a_i,b_i)$
of sites in successive rows. There is an edge between $b_i$ and
$a_{i+1}$. The first and last outside sites are $a_1=155275$
and $b_{55}=121417$. At each such $x$ use the three edges
$$
 (x-1,x),\quad (x,x+1),\quad ((x-1)/2,(x+1)/2).
$$
Each remaining signed entry $t$ gives the clause
$(|t|,|t|+\operatorname{sgn}t)$, with second site unsupported
in its auxiliary row. Use the unique prime factor above
$M^{11/20}$ for each site.

The 259 pin clauses use 255 auxiliary rows. Of the clauses,
258 use a row having only the empty solution. The remaining
one, $(126937,126938)$, uses an unsupported site of row 9067
and pins an outer triangle row. All pins on the path itself
come from rows having only the empty solution.
After pinning, the 55 path rows and four outer triangle rows
each have two distinct contact sites, individually supported
and jointly impossible. Of the 60 core edges,
two at each path end can be covered by the same site. Each
triangle forces its
repeated site since otherwise each outside row must take its
full site and cannot take its half. The first triangle thus
forces $a_1$, then $a_2$, and so on through $a_{55}$. The
second triangle forces $b_{55}$, a contradiction.

All 319 selected clauses are indispensable. Removing a path
edge lets the two forced sequences stop on opposite sides
of the break. Removing a triangle edge releases its repeated
site, so that the other triangle alone can send its sequence
through the path. Deleting any pin clause lets its receiving
row support both contacts, checked directly. On the path this
absorbs the two sequences. On an outer triangle row it lets
that row include both the full and half sites, releasing the
repeated site. The other 65 physical adjacencies among the
selected rows are omitted from this minimality assertion.

The used sites range from 58746 to 157814. Since
$157995/e+1<58746$, integration shows the certificate excludes
representations of one with gaps at most two, minimum at least
56878 and maximum from 157814 to 157995. This lies inside the
[previously checked range](mandatory.md).

### Reproduction

Run with Python 3.10 or later, from the repository root.

~~~sh
python3 -B problems/287/code/propagation.py
~~~

The [checker](../code/propagation.py) verifies the pin implications,
the pair conflicts and the effect of deleting each pin. For each
row it also fixes one contact present and the other absent, then
reverses those choices. With $D$ the lcm of all available cofactors,
split the other free sites in half and combine subset sums of
$D/j$ by residues modulo the row prime. Keeping every matching
mask and the exact sum enumerates all witnesses on each side.

| Minimum distance on the path | 6 | 7 | 8 | 9 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| Rows | 23 | 17 | 7 | 4 | 3 | 1 |

In all 430 pairs of opposing witnesses over the path the two
rational sums differ. This is also true at the four outer rows.
As a separate finite check on (1), through cofactor 60 there are
31, 185 and 882 signed identities of lengths three, four and five
respectively, counting up to term order and overall sign. They
cover 598 unordered pairs. The checker enumerates both sides and
tests the relative factors and the nonzero determinant for every
choice of two omitted pair factors at length five.

## 7. Limitation

At six terms the elementary product estimate used in (2) loses
its saving. Even when $g_{\{1,2\}}=1$ and all higher factors
are one, omitting two of fourteen remaining pair factors in the
same estimate leaves the exponent $3\cdot12/14>2$. This is a
limitation of the estimate. More importantly, a modular conflict
may have no equal-rational-sum exchange at all. The finite path
exhibits this at every step. Even bounds for all fixed lengths of
rational identities would leave changes of order $L/u$ or larger.

The counting results constrain one way in which a contradiction
can propagate. They supply neither a contradiction for every
remaining maximum nor a high assignment giving a counterexample.
In particular they do not close the gap between the finite checks
and [Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1).
