# How many simultaneous requests must a prime row support?

David Rosa · Partial result for Erdős #287

## 1. Statement

If distinct denominators greater than one sum reciprocally to one,
must two successive denominators differ by at least three?
We study necessary conditions for a representation with every gap
at most two. We prove a bound on the order of the local inclusion
tests needed to decide those conditions and give sharp examples.

* In a connected component with cycle rank $r\ge1$ after propagation,
  it suffices to test requests of size at most $r$. Section 3 gives
  a refined bound specific to each row and counts the candidate clauses.
* For **each** $r=2,3,4,5$ there is a subsystem of actual prime equations
  with right sides zero and actual gap clauses for which order $r-1$
  passes and order $r$ fails. Each subsystem becomes feasible on deletion
  of any one of its clauses or any one of its rows.
* At rank three, every remaining edge can take either direction in a solution of
  the pair test. Even iterating the operation of fixing all directions
  logically forced by the pair test gives no progress. The central row
  has precisely eight minimal forbidden sets, all triples.

These are selected subsystems. We give all multiples in the interval
to each selected prime, impose no endpoints, and use only specified
consecutive pairs. Other clauses can yield earlier contradictions.
The examples are within the [known finite range](mandatory.md).
They give no new bound on a possible counterexample.

## 2. Requests and their Boolean clauses

Take an integer interval $[m,M]$ with $m\ge2$. For a prime
$p>M^{11/20}$ a representation contained in this interval must satisfy
$$
 \sum_{m\le jp\le M} x_{jp}/j=0\pmod p ,
$$
where $x_n$ indicates inclusion. Multiply the reciprocal sum by $p$
and reduce modulo $p$, using $p^2>M$. Different such rows are disjoint.
For consecutive sites $u,v$ within the span of a representation we
need $x_u\lor x_v$ if every gap is at most two. We use pairs whose
sites belong to the selected rows. The graph has rows for vertices and
one edge for each such clause. Parallel edges are allowed.

A row **supports** a set of requests if it has a solution containing
all requested sites as well as all already required sites, called pins.
Reject a row with no solution. Remove any clause already covered by
a pin. If one endpoint of a remaining edge is unsupported, pin the
opposite endpoint and repeat. At termination either there is a
contradiction or each incidence is individually supported. One may
also pin every site present in all solutions of its row during this
procedure. The proofs below need only support of each single request.

Orient each remaining edge to the endpoint asked to cover it. A row
must support all its incoming requests together. This gives an exact
test since witnesses can be chosen independently once all directions
are specified. Support is closed under taking subsets.

A minimal forbidden set is an unsupported set of incident sites
whose proper subsets are all supported. Give each edge a Boolean
direction variable. For every minimal forbidden set, choose one
requesting edge for each site of the set, in all possible ways.
Forbid these edges all pointing inwards together, with one disjunction
of the outward directions for each choice. This expansion handles two
edges requesting the same site. The **order $k$ test** keeps the clauses
from forbidden sets of size at most $k$. At order two this is 2-SAT.
We measure order after the initial propagation, before deducing any
further pins from Boolean implications.

## 3. Localizing the higher order tests

Work in one connected component $G$ with $r=|E|-|V|+1$.
A tree passes by orientation away from a root. Suppose $r\ge1$.

**Balancing lemma.** For any collection of the Boolean clauses above,
if there is a satisfying orientation there is one with positive
indegree at every vertex.

Indeed, start at a vertex of indegree zero. Some vertex reachable
from it has indegree at least two. Otherwise no edge could enter
the reachable set from outside, since every other reachable vertex
already receives an edge on a path from the start. No edge leaves
it either. By connectivity it is the entire graph, contradicting
$|E|\ge |V|$. Reverse a shortest directed path to a vertex of indegree
at least two. The initial and internal vertices now receive just
one edge each, and the final one loses a request. No clause can fail,
since all have size at least two and forbid only simultaneous incoming
directions at one vertex. Repeat to remove all zero indegrees.

Thus the sum of the excesses of indegrees over one is $r-1$.
Every vertex receives at most $r$ edges. In particular balancing an
orientation passing order $r$ gives an exact solution.

**Local bound.** Delete vertex $v$. For every tree component $T$ of
$G-v$ let $t_T$ count its edges to $v$ in $G$. Write $b_v$ for
the total number of edges from $v$ to the remaining components of
$G-v$. Put
$$
 P_v(X)=(1+X)^{b_v}\prod_T ((1+X)^{t_T}-X^{t_T}).
$$
It is sufficient to keep only clauses whose specified incoming edges
at $v$ leave out at least one attachment of each $T$. Across the
component at most
$$
 \sum_v\sum_{j=3}^{\deg P_v}[X^j]P_v(X)
$$
candidate clauses of size at least three need consideration before
checking repeated sites and actual support.

To see this, each tree needs at least one edge from $v$ to give
all its vertices positive indegree. Apply the balancing lemma to
the clauses kept. All discarded ones hold automatically afterwards.
The positive-degree coefficients of the polynomial count precisely
the possible incoming edge sets by size in orientations with positive
indegrees, ignoring support. Indeed orient a tree away from a
chosen incoming attachment, and in each other component orient a
cycle consistently and a spanning forest outwards from that cycle.
Direct all other attachments as prescribed and any unused internal
edges arbitrarily. This proves sufficiency as well as necessity for
a nonempty incoming set.

In particular
$$
 \deg P_v=\deg_G(v)-\#\{T\}
          =r-\sum_{C\text{ component of }G-v}\max(0,r(C)-1).
$$
The second equality follows by counting edges and vertices.
Failure first at order $r\ge3$ requires a vertex whose removal
leaves at most one cycle per component. Otherwise the local bound
would already give exactness at order $r-1$.

For a separate bound on branching, fix directions for
$\max(0,r-2)$ edges outside a spanning tree and pin their requested
sites. Propagate again. The remaining graph has total cycle rank
at most two, since deleting edges cannot increase total cycle rank.
Hence at most $2^{\max(0,r-2)}$ branches with pair tests suffice.
One can also branch on any edge set meeting all but at most two
literals of each retained higher order clause, then use 2-SAT.
This last assertion concerns the Boolean clauses as constructed,
without recalculating minimal forbidden sets. These are upper bounds.
For example the [cactus algorithm](residue-components.md#3-exact-combination-of-local-choices)
can solve the examples below directly.

## 4. The certificates

The full lists for ranks three to five are in [forbidden.txt](../code/forbidden.txt).
Each block starts with $r,m,M,p$, where $p$ is the central prime.
The next $r$ lines are the groups of core edges in traversal order.
Each remaining entry in the block gives an auxiliary clause.
An entry $t$ means the consecutive pair $(|t|,|t|+\operatorname{sgn}t)$.
In an auxiliary clause the second site is unsupported even without
pins and thereby forces the first. Each site's prime is its unique
prime factor exceeding $M^{11/20}$. Rank two uses the
[earlier certificate](residue-components.md#4-a-zero-residue-obstruction-with-two-cycles).

| Rank | Interval | Central prime | Core rows | Auxiliary rows | Core edges | Pin clauses | Unused adjacencies between selected rows |
|---:|:---|---:|---:|---:|---:|---:|---:|
|2|90131–279402|11159|5|8|6|8|1|
|3|14422–40062|1439|13|52|15|54|1|
|4|12207–36619|1373|23|100|26|101|14|
|5|12199–36595|1373|39|152|43|156|52|

After pinning, every core row except the center has exactly two
distinct incident sites. It supports each and forbids their pair.
The following table gives the entire remaining test at the center,
in cofactor units. Its minimal forbidden sets are **exactly** the
sets containing one entry from each displayed group and nothing else.

| Rank | Center pins | Groups in order | Passing orientations at orders $2,\ldots,r$ |
|---:|:---|:---|:---|
|2|25|{19}, {21}|0|
|3|14, 24, 27|{11,21}, {13,19}, {20,26}|180, 0|
|4|9, 12, 19|{25}, {23}, {17}, {21}|320, 320, 0|
|5|9, 19|{25}, {23}, {17}, {26}, {21}|7200, 7200, 7200, 0|

For example, at 1439 the available cofactors are $11,\ldots,27$.
After the three pins, project the zero solutions to the six tested
cofactors. The maximal projections are precisely the unions of any
two of the three groups. Thus even a request for four sites can
succeed while a request for three fails. At 1373 both intervals give
the same cofactors $9,\ldots,26$. Requiring cofactor 12 in addition
to 9 and 19 changes the four-site test on $\{17,21,23,25\}$ from
possible to impossible.

### Why these patterns give minimal contradictions

At ranks two and three each group is a cycle through the center,
otherwise disjoint from the other cycles. It must send at least one
edge into the center, by counting edges against internal vertices.
Either end is possible by cyclic orientation. At rank two both ends
ask for the same site. At rank three the two ends ask for different
sites. The three cycle lengths are $3,4,8$. A cycle of length $d$
has two consistent cyclic orientations and $d-1$ ways to send both
ends to the center, choosing the internal vertex of indegree zero.
Thus $(3+1)(4+1)(8+1)=180$ orientations pass the pair test.
Reversing every cyclic orientation gives opposite choices on every
edge. Thus the pair test forces no individual direction.

The pair-test separation at rank three also holds with **every**
adjacency among these 65 rows restored. The sole extra clause is
$(37415,37416)$. Its first site is an existing contact of row 1069.
The new contact $37416=24\cdot1559$ is supported with either
old contact of row 1559. Therefore one may direct the extra edge
to 1559 while using either cyclic orientation on each cycle. One
may also direct it to 1069 when the cycle already requests 37415.
There is still no forced core direction and exact feasibility
still fails. This enlarged system has cycle rank four after pinning.
Minimality is claimed only with the extra clause omitted.

At ranks four and five each group consists of a cycle attached by a
path to the center. At the attachment row both cycle ends use the
same site. At least one demands that site, so the first path edge
must point away from the cycle. Every subsequent path edge points
onwards by the pair conflicts. The cycle lengths are $3,3,4,3$ and
$3,3,4,9,8$ respectively, giving the table by the same count.
At all four ranks all groups make requests, so the full test fails.
The order-one test at rank two imposes no restrictions after pinning.

Deleting a core edge frees its group from making any request on
the center. For a broken cycle direct its remaining edges away from
the attachment or center, directing any path towards the attachment.
For a broken path direct both portions towards the break, with the
cycle oriented consistently. Other groups can send one request each.
If a pin clause is deleted, the corresponding row now supports both
contacts if off center, or some entire transversal if central. These
are finite support checks given below. A row accepting both contacts
can absorb its group's obligation. On a cycle direct both routes
from the attachment or center to that row. If it is the attachment
itself use a cyclic orientation. Direct any path towards the cycle.
If the absorbing row is internal to the path, orient the cycle
consistently and both parts of the path towards the row. Hence each
individual clause is indispensable. Dropping a row equation frees
its sites, so one can drop an incident clause, solve the rest and
then include the whole freed row. This also proves row minimality.

### Reproducing the arithmetic

Run from the repository root with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B problems/287/code/forbidden.py
~~~

For prime $q$, let $J$ be the available cofactor interval and
$D=\operatorname{lcm}(J)$. For required cofactors $U$ split
$J\setminus U$ into two halves. Enumerate the subset sums of $D/j$
modulo $q$ on each half, starting each list with zero and adjoining
its translate by the next weight. Check whether a sum from each
list together gives $-\sum_{j\in U}D/j$ modulo $q$. This is exact
since $q\nmid D$. The [checker](../code/forbidden.py) builds the
rows by sieving, checks the pin implications, enumerates all minimal
forbidden sets and checks the graph structure. It enumerates
orientations separately in each group and combines their requests
at the center. For each broken group it tests for an orientation
requesting nothing from the center. For each removed pin it uses a
second computation with modular inverses and a bit set of attainable
residues to check the required new support. As a separate check on Section 3, it
compares the predicted incoming sets with exhaustive orientations
at 5,105 vertices of connected loopless multigraphs on two to four
vertices with positive cycle rank and at most seven edges.

The rank-three example excludes a representation of one with gaps
at most two, minimum at least 14422 and maximum from 39554 to 40062.
Indeed the used sites run from 14913 to 39554, and integration gives
$\min A\le1+\max A/e<14913$ using $e>2.7$. At ranks four and five
the used sites run from 12356 to 36429. The corresponding exclusion
requires the minimum to lie between $m$ and 12356 and the maximum
between 36429 and $M$ in the respective table rows.

## 5. A restriction on extending these examples

Consider a cycle of length $d$ with edges $a_i p_i,b_i p_{i+1}$
where $b_i p_{i+1}=a_i p_i+\epsilon_i$, $\epsilon_i=\pm1$,
$p_{d+1}=p_1$ and all cofactors at most $H$. Starting at $(1,1,0)$
update
$$
 (A,B,C)\longmapsto(a_i A,b_i B,a_i C+\epsilon_i B).
$$
At the end $(B-A)p_1=C$ with $|C|\le d H^{d-1}$. If
$M>d H^d$ and the **row heights** $M/p_i$ are at most $H$,
then $p_1\ge M/H>dH^{d-1}$, so necessarily $A=B$ and $C=0$.
In any cycle with $A\ne B$ the cofactors and signs alone determine
$p_1$. The last cycle at rank
three and the last two at rank five have $A\ne B$. All four cycles
at rank four have $A=B$. Requiring the affine identities therefore
does not by itself make the pair test sufficient.

Even for cycles satisfying the identities, a fixed list of bounded
row heights cannot supply live requests indefinitely. If every
height is at most the integer $H$, put $D=\operatorname{lcm}(1,\ldots,H)$.
For $M>HD\sum_{j\le H}1/j$, every row prime exceeds
$D\sum_{j\le H}1/j$, forcing every selected site absent by positivity
and divisibility. This is the [mandatory omission bound](mandatory.md).
Any contradiction then already appears in propagation.

We have no construction producing either an initial contradiction
or an inconsistent component for every possible span in the gap
between the finite checks and [Peng's eventual bound](https://hexagonmath.org/pdf/2612.00039v1).
The order bound alone gives no such existence result.
