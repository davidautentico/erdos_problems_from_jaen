# Simultaneous repairs of blocked denominators in Erdős #287

David Rosa · Partial result

## 1. Statement

Let $M$ be sufficiently large, $m=\lceil M/3\rceil$,
$I=[m,M]\cap\mathbb Z$, $L=\log M$. Fix $a\ge12$ and write
$$
F=L^a,\quad V=M/F,\quad U=M/F^{12},\quad
D=\operatorname{lcm}(1,\ldots,\lfloor V\rfloor).
$$
Write $\sigma(A)=\sum_{n\in A}1/n$. Call the nondivisors of $D$
in $I$ high sites. Group them into rows by the unique prime whose
power in the site exceeds $V$, as in the [row proof](rows.md).
For each row take any nonempty family of possible subsets of that
row. Require that **every** combination across rows preserves the
endpoints and avoids adjacent omissions when all nonhigh sites are
included.

For example, start from any feasible solution of the high tests
$D\sigma(A)\in\mathbb Z$ with the endpoints and gaps at most two.
For each adjacent pair of high sites designate one currently
included endpoint of the pair to stay included. In each row allow
all modular solutions preserving its designations and the endpoints
of $I$. This gives the required product of families. It allows
changes of both parities. The modular tests separate by rows
because the terms outside a row are integral at its prime after
multiplication by $D$.

A level is a prime power $U<q\le V$, and $J=M/q$. A request
at level $q=p^f$ asks to include a high neighbour of an even multiple
$qj$ strictly between $0.35M$ and $0.48M$, where

* $p\nmid j$ and $j$ has a prime divisor in $[J^{0.94},J^{0.945}]$,
* the maximal power of the high prime dividing the neighbour is
  at most $M/J^{0.01}$.

Call a request impossible if its site is absent in every choice
of that row. Each level requests at most one site per high row.
Indeed if $qj+\epsilon=hQ$ and $qj'+\epsilon'=h'Q$ where $Q$ is
the first power of the row prime above $V$ and $\epsilon,\epsilon'$
are signs, then $q\mid h'\epsilon-h\epsilon'$. Since $h,h'\le F$
and $q>2F$, the hits coincide.

Consider any set of levels $\mathcal S$. For each dyadic group
$Y\le J<2Y$, $Y=2^iF$ for $i\ge0$, call a row difficult if
**more than** $B_Y=\lceil Y^{1/4}\rceil$ choices from its family
are needed to cover all its individually possible requests from
$\mathcal S$ in that group. Covering means that each requested
site occurs in at least one of the choices.

**Theorem.** For some $\delta>0$ the following holds. Suppose each
level in $\mathcal S$ has at most $\delta J$ impossible requests.
Then either

1. there is a single choice of the high bits such that **every**
   $q=p^f\in\mathcal S$ has even multiples $qj$ in the indicated
   band with both neighbours present, $p\nmid j$, and subset sums
   of $1/j$ covering $\mathbb F_p$, or
2. in one dyadic group there are more than $M^{1/5}$ levels of
   $\mathcal S$ and more than $M^{1/5}$ difficult rows. In fact
   they contain a bipartite graph of possible requests of minimum
   degree $\gg Y$ on the level side and $\gg Y^{1/4}$ on the row
   side.

In particular any collection of at most $M^{1/5}$ such levels
can be repaired simultaneously. Also, a high row contains at most
$F$ sites, so choosing one witness per possible site always suffices
when $Y\ge F^4$. Only groups with $Y<F^4$ can give alternative 2.
The theorem does not require the families to come
from modular solutions. This matters because the full high tests
are themselves eventually obstructed under
[Peng's estimates](https://hexagonmath.org/pdf/2612.00039v1).

**Consequence for equality.** With all levels as $\mathcal S$, if
the families pass the high tests then alternative 1 gives a set
summing to one. Thus in the absence of exact completion, for
**every** feasible designation of high pairs, either a level has
more than $\delta J$ impossible requests or the large conflict
graph in alternative 2 exists. Impossibility here is relative to
the chosen families. It need not persist under a new designation.

To prove this consequence, start with the chosen high bits and all
other sites included. Visit $q=p^f$ in decreasing order. With the
current denominator dividing the current modulus $E$, initially
$D$, its $p$-part in $E$ is $q$. Delete some available multiples
$qj$ to make $E$ times the sum zero modulo $p$, then replace $E$
by $E/p$. Indeed $j\le F^{12}<U$, $p\nmid j$, and the weights
after scaling are a fixed unit times $1/j$. No site can belong to
two such corrections because it has just one prime-power part
above $U$, and that part must be exactly $q$. Deletions are even
with present odd neighbours, so availability persists.

This leaves a sum on the grid of the lcm through $U$. The initial
construction in [the dilation proof](dilations.md#1-many-alternative-corrections-at-one-level)
provides the remaining corrections through $U$ avoiding all high
neighbours. Its deletions divide the lcm through $U$, so none were
used above. Only $o(M)$ sites have a prime-power part above $U$
by Mertens' theorem and summability over proper powers. The current
sum is $\log 3+o(1)$. The final enlargement by unused even sites
as in [the grid proof](mandatory.md#4-joining-the-levels) covers
deletion weights from $o(1)$ to at least
$\tfrac12\log(3/2)+o(1)$ on that grid. It therefore reaches one.
This descending order avoids needing extra width sites from the
randomly repaired levels.

## 2. A robust supply of sites with large prime divisors

We refine the [varying-dilation construction](dilations.md).
The large prime divisor of $j$ will also let us count paths in
the conflict graph. Write $q=p^f$. For each level we may forbid
up to $3\delta J$ individual sites $qj$ in advance.

Choose distinct ordered protecting primes $u,v$ in
$[J^{0.01},J^{0.0100001}]$, $W=uv$. Choose columns $s$ prime in
$[J^{0.022},J^{0.023}]$. Always exclude $p$ in prime selections.
Group columns by intervals $[S,1.01 S)$ (truncate the last) and
by class modulo $W$, partitioning each group into packets of
100 and discarding the remainder. For a packet of class $s_0$
put $e=2$ if $p$ is odd and $e=1$ otherwise, and $R=0.38J/(eS)$.
Take
$$
j=e x s,\qquad R<x<1.05R,\qquad x=r y,
\qquad J^{0.94}\le r\le J^{0.945}\text{ prime},
$$
where $y$ is odd and
$$
q e r y s_0\equiv1\pmod u,\qquad q e r y s_0\equiv-1\pmod v .
$$
Thus $qj$ is even and in the required band. For each $r$ the
progression for $y$ has step $2W$ and $\asymp R/(rW)$ terms,
at least a constant times $J^{0.0119998}$. Summing over $r$
gives $\asymp R/W$ distinct $x$ by Mertens, since $x$ has only
one prime factor in that range.

Discard $y$ divisible by $p$ or a packet prime. This costs a
fraction at most $1/3+o(1)$ by progression counting. When $p=2$
the parity already suffices. For each column insist that the
designated protecting primes on the two neighbours have exponent
one and are the only primes there from the protecting interval,
one on each side. As in the dilation proof, divisibility by the
square of a designated prime excludes one index class modulo that
prime. Each other prime in the interval excludes at most one class
per column and sign, apart from the opposite designated prime,
which cannot divide that neighbour. The loss is at most a fraction
$$
200\log(0.0100001/0.01)+o(1)<0.01 .
$$
The rounding loss per $r$ is $O(J^{0.0100001})=o(R/(rW))$.
Consequently any high neighbour gives a request. A larger maximal
prime power would either use the protecting prime to exponent at
least two or leave a cofactor smaller than that protecting prime.

Products are distinct within one rectangle since $x$ avoids
all packet primes. The total number of retained $x$, counted
across rectangles, is $\gg J$. Indeed summing $R/W$ gives up to
constant factors
$$
J\sum_{u,v}\frac1{uv}
\sum_{s\ \mathrm{in\ packets}}\frac1s\gg J
$$
by Mertens, since discarded columns cost
$O(W\log J/J^{0.022})=o(1)$ in reciprocal sum. A site occurs
only boundedly often. Its neighbours recover $u,v$, and the
cofactor has a bounded number of possible column primes, each
fixing the packet and $x$. Hence for small enough $\delta$ some
rectangle retains $\gg R/W$ rows after discarding every $x$ with
any forbidden site.

For each nonzero frequency modulo $p$ absorb $e^{-1}$ into the
frequency $h$. Write $a_{xs}$ for the centred residue of $h/(xs)$.
Call $x$ quiet if at least 75 columns have
$|a_{xs}|<p/(4\max s)$. For these columns $s a_{xs}$ is the same
integer $b_x$ by congruence and size. Then $xb_x=h+k_xp$ with
$|k_x|\le2R$. Any two quiet rows share at least 50 such primes,
whose product exceeds $4R$ since $50\cdot0.022>1$. These primes
divide the difference of the two $k_x$, so all quiet rows divide
the same nonzero integer of size at most $(2R+1)M$.

That integer has $O(L/\log J)$ possible prime factors $r$ in
the prescribed range. Each contributes $O(R/(J^{0.94}W))$
progression terms. Thus only $o(R/W)$ rows are quiet since
$J\ge L^{12}$. Uniformly for every nonzero frequency the energy
on the surviving rectangle satisfies
$$
\sum_{x,s}(a_{xs}/p)^2\gg (R/W)J^{-0.046}\gg J^{0.91}.
\tag{1}
$$
This argument adapts the quiet rows of
[Chen, Lemma 7.1](https://hexagonmath.org/pdf/2611.01291v1).
Here the large prime factors replace the factorial estimate.

## 3. Allocating requests across levels

Work separately for each dyadic group. Keep a list of at most
$B_Y$ choices per row, initially empty. For a row that is not
difficult, list a cover of its possible requests. For difficult
rows form the bipartite graph of possible requests in this group.
It is simple by the one-hit calculation in Section 1.

Assign each edge either to its level or to its row, with capacities
$\lfloor\delta Y\rfloor$ at levels and $B_Y$ at rows. Edges assigned
to levels are sacrificed. For each edge assigned to a row list
one choice realizing it. If this allocation fails, Hall's theorem
applied to the edges and copies of their endpoints gives a subgraph
with more edges than the sum of its vertex capacities. Repeatedly
delete vertices of degree at most their capacity. The strict
inequality persists, leaving a nonempty graph with both required
minimum degrees. Section 4 bounds its size.

Assume all allocations succeed. In each level forbid sites with
an impossible or sacrificed request, at most $2\delta J$ sites.
Choose a surviving rectangle as in Section 2. For each high row
independently, choose a dyadic group uniformly among the $g$
groups (including empty ones), and then choose a uniform entry
of its list there, using an arbitrary family member if the list
is empty. Here $g=O_a(\log L)$. Every retained request at this
level succeeds with probability at least $1/(gB_Y)$. Thus each
site is available with probability at least
$\beta=(gB_Y)^{-2}$, since its high neighbours belong to distinct
rows. Within a level, availability events for different sites
are independent by the same one-hit property.

For each frequency the available energy is a sum of independent
variables in $[0,1]$ with expectation at least
$c\beta J^{0.91}\gg_a J^{0.41}/(\log L)^2\gg L^2$.
The probability that it is less than half its expectation is at
most the exponential of minus one eighth of the expectation by
the multiplicative Chernoff bound. There are at most $M^2$
level-frequency pairs. A union bound gives a single assignment
with available energy $\gg L^2$ throughout. This needs no independence
between levels. For independent fair subset bits on the available
sites, each nonconstant Fourier coefficient has magnitude at most
the exponential of minus twice that energy, by
$|\cos(\pi t)|\le e^{-2\|t\|^2}$ with distance to the nearest
integer. Their sum of magnitudes is less than one. Fourier inversion
gives every residue, proving alternative 1.

## 4. Why a conflict graph must be large

Put $X=2Y$. In the graph left by Section 3 an edge satisfies
$$
qj+\epsilon=Qh,\qquad \epsilon=\pm1,\quad
1\le j,h\le X,\quad qj>0.35M ,
$$
where $Q$ is the first power of the high prime above $V$.
Every vertex label is greater than $U$. At a given level each
$j$ occurs at most twice and at a given high row each $h$ occurs
at most twice. For the latter, each neighbour has at most one
representation $qj$ of this kind. Indeed $q>U$ and $p\nmid j$
by the definition of a request, so $q$ is the unique maximal
prime-power part of $qj$ above $U$.

Start from a fixed level and walk
$$
n=\left\lfloor\frac{L}{4.1\log X}\right\rfloor
$$
pairs of steps, each pair going from a level to a high row and
back to a level. At a forward step remember the prime
$r\mid j$ from Section 1. It is unique and $r\ge Y^{0.94}$.
We require the remembered primes to be distinct and never allow
one to divide **any denominator** in the multiplication
of slopes below.

Specifically, a forward step transforms $q$ into
$Q=(jq+\epsilon)/h$, with slope $j/h$.
At a level, discard choices with $j$ divisible by any earlier
remembered prime or by any prime of size at least $Y^{0.94}$
dividing an earlier slope denominator. There are $O(n)$ such primes
since the denominator product is at most $X^{2n}$. Also discard
choices with $h$ divisible by any earlier remembered prime. For each such prime $r$, the latter
condition forces $qj\equiv\pm1\pmod r$. The total cost in degree
is $O(n(X/Y^{0.94}+1))$. The new prime cannot divide $h$ since
$\gcd(j,h)=1$. On a return step the slope is $h'/j'$ and
$q'=(Qh'-\epsilon')/j'$. Discard all choices with $j'$ divisible
by a remembered prime, including the newest one. Again
$Qh'\equiv\pm1\pmod r$ gives the same cost by counting $h'$.
These estimates hold even for primes dividing a vertex label,
when the congruence has no solutions.

Since $L\le Y^{1/12}$, the cost is $o(Y^{1/4})$ at either
kind of vertex. Select uniformly among remaining edges at each
step. In particular at every forward step there are $\gg Y$
choices, even conditionally on the entire history.

Let $P$ be the product of the $2n$ slopes. It is a positive
rational with numerator and denominator at most $X^{2n}$.
At each step the ratio of the actual label change to its slope
is $1+O(1/M)$ because both adjacent sites are $\gg M$.
So the final label divided by the initial one is
$P(1+O(n/M))$. Two paths with equal endpoints have identical
$P$. Otherwise the quotient of their products differs from one
by at least $X^{-4n}\gg n/M$.

Every remembered prime therefore survives in the reduced numerator
of $P$.

Fix a reachable last level. Its slope product has $O(n)$ possible
remembered primes, the prime divisors of its numerator of size
at least $Y^{0.94}$. At any forward step the conditional probability
of choosing one of this fixed set is $O(n/Y^{0.94})$, by counting
multiples among $j\le X$. Thus the probability of this particular
last level is bounded by
$$
(C n/Y^{0.94})^n .
$$
The number of possible last levels has logarithm at least
$$
n(0.94\log Y-\log n-O(1))
\ge \left(\frac{0.94-1/12}{4.1}-o(1)\right)L
>0.20 L .
$$
Here $\log Y=O_a(\log L)$, so rounding $n$ costs $o(L)$.
Each high row has degree at most $2F\le2Y$, while each level
has degree $\gg Y$. The number of high rows therefore also
exceeds $M^{1/5}$ for sufficiently large $M$. This proves
alternative 2.

## 5. What can go wrong with individual repair tests

The [finite checker](../code/repairs.py) uses $m=\lceil M/3\rceil$
and **selected** prime rows. It imposes their modular equations,
the endpoints and the gap clauses, with all other sites present.
These are finite analogues of requesting a neighbouring inclusion.
They do not impose the asymptotic large-prime-divisor filter of
Section 1 or verify the full sum.

* At $M=1340$ the row of 67 has two choices if all even multiples
  must stay included. The two sites 469 and 603, next to
  $47\cdot10$ and $43\cdot14$, are each possible but cannot
  both occur. Allowing any one of 536, 804 or 1072 to be omitted
  repairs the pair.
* At $M=10697$ the row of 563 has seven choices even with both
  parities free apart from the required endpoint. The sites
  3941 and 5067, next to $197\cdot20$ and $181\cdot28$, are
  individually possible and jointly impossible.

The search also finds a conflict where the two neighbouring
inclusions are **required** by the lower modular equations under
the restriction to even deletions. Take $M=339128$, $m=113043$
and rows for the primes 7937, 9277 and 14431. On the first two
rows include every odd multiple. Both have a unique solution, and
the third row has five choices. The only inter-row edges are
$$
9277\cdot14+1=14431\cdot9,\qquad
7937\cdot20+1=14431\cdot11 .
$$
The two left multiples are necessarily absent. The five high
choices include either, or neither, of cofactors 9 and 11, never
both. Deleting any one row or any one edge restores feasibility.
Freeing just $17\cdot7937$ from the odd-site requirement also
restores feasibility. The script prints a witness. Thus the
restriction to even deletions can itself create a joint obstruction.
This example does not give a contradiction for unrestricted #287.

## 6. Remaining gap

The [earlier sieve](dilations.md#3-counting-the-levels-that-may-fail)
bounds the number of levels with a fixed positive fraction of
high contacts by $O_a(M\exp(-c_a L/\log L))$. Its proof counts
all such contacts, regardless of which sites were used to find
them. This upper bound is larger than $M^{1/5}$ for sufficiently
large $M$. It does not exclude alternative 2. It also cannot
exclude a single level with too many individually impossible
requests. The finite examples explain why replacing simultaneous
choices with separate feasibility checks is unsafe. Neither a
solution at the prescribed endpoints nor exclusion of every
maximum in the remaining finite range follows.
