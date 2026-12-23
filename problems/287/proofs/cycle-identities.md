# Reciprocal identities and the number of short cycles in Erdős #287

David Rosa · Partial result · 23 December 2026

## 1. Statement

In a representation of one by distinct unit fractions with denominators
in $[2,M]$, let $x_n$ indicate inclusion of $n$. At every prime
$p>\sqrt M$ one needs
$$
 \sum_{j\le M/p}x_{jp}/j=0\pmod p.
$$
This follows by multiplying the sum by $p$. Consecutive sites within
the span must satisfy $x_n\lor x_{n+1}$ if all gaps are at most two.

Use natural logarithms and write $L=\log M$, $u=\log L$, $H=L u^2$.
For large $M$ let $G$ have as vertices the primes $M/H\le p\le M$.
Join distinct primes $p,q$ whenever
$$
 1\le ap,bq\le M,\qquad bq=ap+\epsilon,\quad \epsilon=\pm1. \tag{1}
$$
This includes more edges than needed, independently of the starting
point or any pins. There are no parallel edges for large $M$.
Two distinct solutions for a pair would give a nontrivial equality
$ip=jq$ with coefficients of absolute value at most $2H$ by adding
or subtracting, impossible. Each incidence has its own site, which
may also be used by one other edge.

**Theorem.** Fix an integer $t\ge1$ and $0<\eta<1$. For a sufficiently
small constant $c=c(t,\eta)>0$ set $D=\lfloor cu/\log u\rfloor$.

1. There are $O_{t,\eta}(M/L^{t+2-\eta})$ primes belonging to the
   following configurations on at most $D$ vertices. Start with a
   tree having at most $2t+1$ leaves and at least two vertices.
   Add $t$ distinct vertices each joined to two distinct vertices of
   the tree. The pairs can coincide. Extra edges are allowed.
2. In particular at $t=1$ the number of primes on cycles of length
   at most $D$ is $O_\eta(M/L^{3-\eta})$. At $t=2$ the number in
   connected subgraphs of minimum degree two, cycle rank two and
   size at most $D$ is $O_\eta(M/L^{4-\eta})$.
3. Except at $O_{t,\eta}(M/L^{t+2-\eta})$ centers, every ball of radius
   $\lfloor D/(500t^2)\rfloor$ has cycle rank less than $200t^2$.
   Here a ball means the induced graph on vertices within the stated
   graph distance, and cycle rank in a connected graph is $|E|-|V|+1$.

The proof below also bounds the number of labeled occurrences of
the trees with their specified additional incidences, summed over
the shapes in part 1. We do not count arbitrary choices of extra edges.

These estimates concern the entire graph before applying any zero
residues. They apply also to arbitrary subgraphs. The
[fixed-row reduction, Sections 7–8](closure.md#7-a-shorter-cutoff-at-the-entropy-scale)
for $2\le m\le M/2$ leaves, apart from rows with $o(M/L^N)$ sites for every fixed $N$,
prime heights at most $C b$ with $b\ll L u$. Hence $G$ covers that
part for sufficiently large $M$. One may enumerate the exceptional
rows first, requiring inclusion across every edge left uncovered by
them. The theorem controls the remaining local graphs uniformly over
those choices. In particular the [order bound](forbidden.md#3-localizing-the-higher-order-tests)
applies after propagation to a whole component contained in a good ball. A large
component can have much higher rank than any of its small balls.

## 2. Reciprocal identities

Traverse a simple cycle, writing (1) as
$b_i p_{i+1}=a_i p_i+\epsilon_i$. Assume its affine return is
the identity. This is automatic for length $d\le D$ by
[the return calculation](forbidden.md#5-a-restriction-on-extending-these-examples),
since $M>dH^d$. Put $s_1=1$, $s_{i+1}=a_i s_i/b_i$. These positive
rational slopes return to $s_1$. With $\lambda_i=a_i s_i=b_i s_{i+1}$
and $z_i=p_i/s_i$ we have
$$
 z_{i+1}-z_i=\epsilon_i/\lambda_i,\qquad
 \sum_i\epsilon_i/\lambda_i=0. \tag{2}
$$
Conversely, return of the slopes and the signed identity give the
identity affine map. The same normalization works along a tree, and
then on every further edge whose fundamental cycle has identity return.

Here are short-cycle restrictions for the guaranteed part of a span.
Take $M\ge200$ and all sites at least $m\ge M/e+1$. The upper bound
on the minimum of any representation ending at $M$ follows by
integration. For $d\le4$ the ratio of largest to smallest $\lambda_i$
is at most
$$
 (M/m)(1+1/m)^4<3
$$
since the ratio between successive $z_i$ in either direction is at
most $1+1/m$. The following formulas only require the identity
return and the stated site bounds.

**Triangles.** Two signs agree. The slope of the remaining edge is
the harmonic combination $(1/\lambda+1/\mu)^{-1}$ of the other
two. At their common row $p$, name the two sites $ap,cp$ so that
the neighbors are $ap-1,cp+1$. Put $a=gA,c=gB$ with $(A,B)=1$.
The remaining edge, in increasing order, is exactly
$$
 \frac{B(ap-1)}{A+B},\qquad \frac{A(cp+1)}{A+B}. \tag{3}
$$
Indeed in units of $s_p$ the remaining slope is $ac/(a+c)$.
The ratios to $a$ and $c$ scale the two neighboring sites to (3).
Thus $A+B$ divides both neighbors, and a repeated site occurs
precisely when $A=B=1$. The latter case gives the two halves of
the neighbors. Also $A/B$ and $B/A$ are at most $M/m-1$ by
comparing the two neighbors with the corresponding sites in (3).

**Quadrilaterals.** There must be two signs of each kind by the
ratio bound. Opposite slopes cannot be equal. In fact if they
are both $\lambda$, each intermediate edge has slope
$\lambda h/k$ in lowest relative terms. Its cofactor at each
end is divisible by $h$, so $h=1$ by consecutiveness. If the
equal opposite slopes have the same sign, (2) forces the two
integers $k$ to sum to two. If they have opposite signs the
other slopes agree too, and applying the divisibility argument
with the roles exchanged gives equality throughout. But equal
slopes on adjacent edges mean the same site, and adjacent opposite
signs there would repeat a gap edge. Thus equality throughout
is impossible.

Consequently any repeated site comes from adjacent equal slopes
of the same sign. There can be only one such repetition, since
two disjoint equal pairs of equal-sign slopes would by (2) give
equality throughout. If the repeated site is $x$, start by going
from $x$ to $x-1$ and end by going from $x+1$ to $x$. The two
intermediate edges have increasing order. In units of the repeated
slope, the reciprocals of their slopes add to two. They are
$(h+k)/h,(h-k)/h$ for coprime integers $h,k$ with $0<|k|<h$.
The first intermediate edge starts at $y$, the other ends at $w$,
where
$$
 y=\frac{h(x-1)}{h+k},\qquad w=\frac{h(x+1)}{h-k},\qquad
 y+1=\frac{hx+k}{h+k},\qquad w-1=\frac{hx+k}{h-k}. \tag{4}
$$
In particular $h+k\mid x-1$, $h-k\mid x+1$, and the opposite
row prime divides both quotients on the right. With no repeated
site all four slopes are distinct. These restrictions give
necessary arithmetic tests. They do not assert primality.

## 3. Closing a path

Fix the coefficients and signs of a tree as in part 1, with $h$
vertices, and consider a designated pair of its vertices $x,y$,
using their prime values as names. Along the path we obtain
$$
 B y=A x+C,\qquad 1\le A,B\le H^{h-1},\qquad |C|\le hH^{h-1}.
$$
Use the products of outgoing and incoming cofactors for $A,B$,
without canceling. We have $C\ne0$, since the large primes $x,y$
are distinct. A closing prime $q$ requires
$$
 ax+\epsilon=bq,\qquad cy+\delta=dq.
$$
Eliminating $x,y$ modulo $q$ gives $acC-Ac\epsilon+Ba\delta=0$
modulo $q$. Its absolute value is smaller than $q$ since
$h+t\le D$ and $H^{O(D)}=M^{o(1)}$. Thus
$$
 (Ca-A\epsilon)(Cc+B\delta)=-AB\epsilon\delta. \tag{5}
$$
This is the factorization form of the return identity. There are
at most $8\tau(AB)$ choices of $a,c$ and the signs, by choosing
a signed divisor, where $\tau$ counts positive divisors. Across
$t$ closing primes the number is at most
$$
 8^t\prod_{\text{tree edges }e}
       \tau(a_e)^t\tau(b_e)^t . \tag{6}
$$
We will not enumerate $b,d$. Once the tree values and these choices
are given, $ax+\epsilon\le M$ has at most one possible prime divisor
$q\ge M/H$. We still gain a sieve condition for each closing prime.

## 4. Counting the prime conditions

Write $n=h+t\le D$. Choose a dyadic $K$ with
$K/2<\max_{\rm tree}M/p\le K$ and designate a root attaining
the maximum. Thus all tree cofactors are at most $K\le2H$ and
the root prime is at most $2M/K$. Fix all tree labels and the
choices counted in (6). Discard choices with no prime realization.
Let $N$ count the integer solutions of the labeled tree equations
with all values in $[1,M]$ and root at most $2M/K$. Here the values
can coincide and need not be prime.

These solutions are an interval of consecutive integer parameters
$z$, with values $P_v z+Q_v$ at the vertices. Indeed, each vertex
is rational affine in the root. Integrality gives a congruence
in the root or no restriction, and the intersection gives a
progression since it is nonempty. The step divides the product
of the incoming cofactors on the whole rooted tree, with edges
directed away from the root. Choose the root intercept between
zero and the step minus one. The path formulas give positive
integer slopes and absolute intercepts all bounded by $H^{O(n)}$.
Starting from a prime realization and decreasing $z$ by steps of
one preserves the upper bounds, and the initial values are at
least $M/H$. Therefore $N\ge M/H^{O(n)}=M^{1-o(1)}$.

Use the $h$ tree forms and one additional form $ax+\epsilon$
for each closing prime. The $n$ forms are pairwise nonproportional.
Otherwise two values in a prime realization would have a ratio
of slopes with numerator and denominator at most $H^{O(n)}$,
whereas they are multiples of **distinct** primes at least $M/H$
with cofactors at most $H$. This is impossible by divisibility.
All determinants and slopes have absolute value at most
$H^{O(n)}$. Thus for
$$
 W=H^{C_0 n}<\ell\le Z=M^{1/(100n)}
$$
with a large enough absolute $C_0$, every prime $\ell$ gives
$n$ distinct forbidden classes of $z$. The forms have no such
prime divisor in a realization.

By the [arithmetic large sieve, Theorem 2.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/LargeSieve1.pdf#page=2)
with limit $M^{1/3}$, the number of surviving parameters is
$$
 \ll N(C n^2 u/L)^n. \tag{7}
$$
For details, the denominator sums the products of $n/(\ell-n)$
over squarefree products of the sieving primes up to the limit.
The unrestricted product is
$\prod_\ell(1-n/\ell)^{-1}\ge(\prod_\ell(1-1/\ell)^{-1})^n
\ge(c_1\log Z/\log W)^n$ by Mertens' product theorem.
Under these normalized weights the mean log of the squarefree
product is at most $n(\log Z+O(1))$ by the prime sum
$\sum_{\ell\le Z}(\log\ell)/\ell=\log Z+O(1)$.
At least half the weight survives truncation. The numerator
is $O(N+M^{2/3})=O(N)$. This proves (7) uniformly, using
$\log W=O(nu)$.

## 5. Averaging the divisor costs

We must sum $N$ with the weight in (6) over all labels of a
fixed tree. A worst-case estimate of every divisor count would
restrict how fast $n$ can grow. Instead use the positive operator
on $\{1,\ldots,M\}$ given by
$$
 Tf(x)=\sum_{ax+\epsilon=by}\tau(a)^t\tau(b)^t f(y)
$$
with both signs, $1\le a,b\le K$, $1\le y\le M$. We may drop
the restriction on the size of the two sites. For any fixed
$1<s<\infty$ its norm on $\ell^s$ is at most
$$
 K(C_{s,t}\log(2K))^{C_{s,t}}. \tag{8}
$$

Indeed for fixed $x$, summing just $\tau(b)^j$ over these
terms costs at most
$$
 2\sum_{b\le K}\tau(b)^j(K/b+1)\ll_j K(\log(2K))^{C_j}
$$
for fixed positive $j$. For each sign $x$ must be a unit modulo
$b$ and $a$ is in one class. For the last estimate round $j$
up to an integer $J$ and use $\tau(b)^J\le d_{2^J}(b)$, where
$d_k$ counts ordered factorizations into $k$ positive factors.
For a prime power, encode the $J$ chosen divisor exponents by
counting at each level which of them reach that level, grouping
the levels by these $2^J$ possible subsets. These counts recover
the exponents. Multiplicativity and the harmonic sum prove the
estimate. Interchanging $x,y$ gives the corresponding bound with
$\tau(a)^j$ for fixed $y$. Apply Hölder to the sum paired with
$g(x)$, putting $\tau(a)^t f(y)$ in exponent $s$ and
$\tau(b)^t g(x)$ in conjugate exponent $s'$. This proves (8).

Use normalized counting measure on the $M$ integers. The norm
bound is unchanged. Choose a fixed integer $P$ so large that
$(2t+1)/P<\eta/4$. Send the function one from each rooted leaf
in exponent $P$. To cross an edge apply $T$. To combine branches
multiply functions, using Hölder. The exponent at a subtree
with $j$ rooted leaves is $P/j$, so only finitely many exponents
greater than one are used. At the root include the indicator
$x\le2M/K$. Pairing with that indicator gains
$O(K^{-1+\eta/4})$ in the normalized sum. Returning to counting
measure, the sum of weighted integer solutions is bounded by
$$
 M K^{h-2+\eta/4}(C_{t,\eta}\log(2K))^{C_{t,\eta}h}. \tag{9}
$$
Every labeled solution is included, since the positive operator
allows all labels, including the ones from prime realizations.

Multiply (9) by (7) with its factor $N$ removed, and by $8^t$.
There are at most $n^{O_t(n)}$ shape, pair, order and root choices,
including a possible marked vertex. There are $O(u)$ dyadic
choices. Using $K\le 2L u^2$, $h\ge2$ and $n=h+t$, the sum
through $D$ is at most
$$
 \frac{M}{L^{2+t-\eta/4}}\exp(O_{t,\eta}(D\log u)).
$$
Choosing $c(t,\eta)$ small proves part 1.

## 6. Consequences for small neighborhoods

A cycle becomes a path on deleting one vertex. A connected
minimum-degree-two graph of rank two consists of two cycles
sharing one vertex, two disjoint cycles joined by a path, or
three internally disjoint paths with common endpoints. This
follows by summing degrees minus two and suppressing degree-two
vertices. In the first two cases delete one vertex on each cycle
away from the junctions. In the third case delete an internal
vertex on each of two paths of length at least two, possible
by simplicity. This gives a tree with at most four leaves and
proves part 2.

For part 3, suppose the ball about $v$ of radius
$R=\lfloor D/(500t^2)\rfloor$ has rank at least $r=200t^2$.
Take $r$ edges outside a breadth-first tree and the tree paths
from their endpoints back to $v$. This gives a connected graph
of rank $r$ on at most $1+2rR\le D$ vertices for large $M$.
Only $v$ might have degree one.

Take a spanning tree of this graph with the maximum number
$\ell$ of leaves. It has at most $\ell-2$ branching vertices.
Every endpoint of an edge outside this tree lies within tree
distance two of a leaf or branching vertex. Otherwise starting at
that endpoint on the tree path to the other, the first two vertices
after the start have degree two in the tree. Insert the edge and
delete the edge between these two vertices. If the other endpoint
was the second vertex this creates one leaf. Otherwise it creates
two leaves and loses at most one. Both cases contradict maximality.

Suppressing degree-two vertices leaves at most $2\ell-3$ edges,
each contributing at most four suppressed vertices within the
specified distance. Thus fewer than $10\ell$ vertices are possible
endpoints, and $r<50\ell^2$ by simplicity. Hence $\ell>2t$.
Among leaves other than $v$, at least half can be removed so that
each removed leaf has two neighbors left. To see this, keep all
internal tree vertices. For each nontrivial component of the graph
induced by these candidate leaves take a spanning tree and remove
the larger color class. Each removed vertex has a retained leaf
neighbor in addition to its tree parent. Isolated candidates can
all be removed since they had degree at least two and their other
neighbors are retained. Keep just $t$ removals.

The rest of the spanning tree is connected. Restrict it to the
minimal subtree joining $v$ and two retained neighbors of each
removed vertex. This has at most $2t+1$ leaves. Part 1 now counts
the possible centers, proving part 3.

### Locating small contradictions, even in a large component

At $t=2$ mark every edge of $G$ on a connected subgraph of
minimum degree two, rank two and at most $D$ vertices. By the
occurrence bound in Sections 5–6 the number of marked edges is
$O_\eta(M/L^{4-\eta})$. The extra factor $O(D)$ for the edges
of each occurrence is absorbed in the same exponential allowance
in Section 5, decreasing $c$ if needed. These edges can be found
by enumerating bounded-length connected patterns.

Fix row pins and propagate impossible single requests to exhaustion
as in the [request test](forbidden.md#2-requests-and-their-boolean-clauses).
Assume no contradiction has yet occurred. Any inclusion-minimal
infeasible family of remaining edges whose vertices have diameter
at most $R=\lfloor(D-1)/4\rfloor$ **in the ambient graph $G$**
uses only marked edges. In particular, if the subsystem on the
marked edges passes, any remaining contradiction must extend over
a greater distance.

Indeed the family is connected by independence of disjoint rows.
A leaf could always accept its one request, so the minimum degree
is at least two. The rank is at least two since a tree or a
unicyclic component can be oriented with indegree at most one.
Fix any edge $vw$ of the family. Take a breadth-first tree in
the ambient ball of radius $R$ about $v$. It contains $vw$ and
an edge from $v$ to another neighbor in the family. Each of these
two branches touches a family edge outside the tree. Take a
deepest family vertex of that branch. It has no family vertex
as a child, and at most one parent, so at least one incident
family edge is outside the tree.

Choose two distinct edges outside the tree that together touch
both branches. If one edge touches both, choose any second family
edge outside the tree, which exists by rank. Taking just these
two edges and the tree paths from their endpoints to $v$ gives
a subgraph of rank two and size at most $1+4R$. It contains $vw$.
Every leaf of the path union acquires a further edge and $v$
has at least two children. This proves the claim. The marking
does not depend on the pins. It detects a region containing all
such minimal families, without requiring that the family itself
have small size or small intrinsic diameter.

The local conclusion cannot become a global test from the graph
argument alone. In the abstract orientation problem take two cycles
of length greater than $D$ sharing one vertex, use distinct contacts
and let each row accept any one request but no pair. All balls of
radius $R$ are trees and there are no marked edges. There are more
edges than vertices, so the system fails. This only tests the
logical inference. It gives no realization by prime rows.

## 7. Two independent requests from quadrilaterals

At $m=10700$, $M=32100$, use the [checker](../code/cycle_identities.py)
with the convention of the [earlier examples](forbidden.md#4-the-certificates).
Select all multiples of each chosen prime in the interval, without
endpoint constraints. The two quadrilaterals are given by (4) with
$$
 (x,h,k)=(15829,11,1),\qquad (29977,25,-1).
$$
Their respective central sites are $11\cdot1439$ and $31\cdot967$.
The remaining two core clauses are $(30219,30220)$ and
$(24175,24176)$. Use the 28 pin clauses listed in the checker.
Their second sites are individually impossible, forcing their
first sites. Each of the nine core rows supports either of its
two distinct incident sites separately and forbids their pair.

Each cycle must send a request to its repeated site, since the
three other rows can cover at most three of its four edges.
This excludes $30219=21\cdot1439$ and $24175=25\cdot967$.
The row at 1511 must therefore accept both 20 and 16 in cofactor
units, impossible with pins 12 and 14. The selected 38 clauses
are minimal under single deletions. The two further adjacencies
among the 37 primes are omitted from this minimality claim.
The used sites range from 12009 through 31911. As
$32100/e+1<12009$, this excludes representations with gaps
at most two, minimum at least 10700 and maximum between 31911
and 32100. This interval is inside the [finite check](mandatory.md).

Run from the repository root with Python 3.10 or later.

~~~sh
python3 -B problems/287/code/cycle_identities.py
~~~

The checker verifies the rows with cleared denominators and
independently tests every clause deletion by modular bitsets and
branching. It also checks (3)–(5) on identity cycles in the four
previous examples and this one. In a separate experiment it builds
the graph on heights at most $H_0$ using sites at least $0.37M$,
enumerates triangles and quadrilaterals once each from their
smallest prime, and tests the formulas at every closure. Here
$M>4H_0^4$ forces identity return.

| $M$ | $H_0$ | Edges | Triangles, no repeat | Triangles, repeat | Quadrilaterals, no repeat | Quadrilaterals, repeat |
|---:|---:|---:|---:|---:|---:|---:|
|1000000|20|36653|121|1561|286|308|
|4000000|30|160713|834|7330|2148|1928|

As a check on marking, use a size limit of five vertices in these
same finite graphs. In table order the checker finds 774 and 5987
connected minimum-degree-two subgraphs of rank two, marking 2612
and 17566 distinct edges. It unions pairs of intersecting cycles
from the table, checks size and rank, and deduplicates edge sets.
This suffices at size five. Two disjoint cycles would use six
vertices, cycles sharing one vertex must both be triangles, and
the three path lengths in the remaining case can only be
$(1,2,2),(1,2,3)$ or $(2,2,2)$ up to order. The shortest path
paired with each of the others gives the required cycles.

These are finite counts only. The estimates in Section 1 are upper
bounds. Even a very small exceptional set may contain a contradiction.
Conversely, an absence of short contradictory configurations does
not decide a component with long cycles. In particular we lack a
lower bound forcing an obstruction for each maximum between the
finite checks and [Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1).
This work leaves #287 open.
