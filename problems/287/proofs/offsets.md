# Correlations of missing residues at reciprocal offsets

David Rosa · Partial result for Erdős #287 · 23 December 2026

## 1. Which correlations locate the required residue?

Suppose distinct denominators with first and last terms $m,M$,
$m>1$, have reciprocal sum one. For each odd prime $p>\sqrt M$
consider the row of sites $jp$ in the interval, with cofactors
$J=[\lceil m/p\rceil,\lfloor M/p\rfloor]\cap\mathbb Z$.
Write $w_j=1/j$ and $v(E)=\sum_{j\in E} w_j$, reducing modulo
$p$ unless specified. The chosen cofactors have sum zero in
$\mathbb F_p$, by multiplying the original sum by $p$.
Consequently the **omitted** cofactors have sum
$$
 U=v(J).
$$
A gap bound of two requires at least one inclusion in every
consecutive pair. Some sites may therefore be pinned to included.

Partition $J$ into pinned sites $P$, contacts $C$ whose inclusion
we may request, and the remaining free sites $F$. All the tests
below are local to this row. We may move contacts to $F$ when
studying only a subset of requests. Define
$$
 S=\{v(E):E\subseteq F\},\quad H=\mathbb F_p\setminus S,
 \quad V=v(F),\quad D=U+v(P)=2U-V-v(C).
$$
With exactly $T\subseteq C$ omitted among the contacts, we
need $U-v(T)\in S$. Thus a request to include $B\subseteq C$
fails precisely when
$$
 U-v(T)\in H\quad\text{for all } T\subseteq C\setminus B. \tag{1}
$$

We obtain three results.

* The parity of a two-point correlation at an offset including
  $D$ recovers each exact contact pattern. A failed request
  also forces many simultaneous lower bounds on those correlations.
* For actual neighboring prime rows, all contact subset sums
  are distinct outside $O_\eta(M/(\log M)^{4-\eta})$ row primes
  in the range of §3. For fixed $N$, the union of the symmetric differences of
  equal-sum contact masks has size below $2N+2$ outside
  $o_N(M/(\log M)^N)$ row primes. We count dependencies of **all** lengths together.
* Two rows with the same prime, same free sites and same live
  unforced contacts can give opposite answers to a joint request,
  even with just one missing residue after releasing the other
  contacts. The missing sets and hence their translation-averaged
  correlations of every order agree. The pinned contributions differ.

The last result limits what can be deduced without the offset
$D$. It is a finite example within the checked range for #287.

## 2. Parity and simultaneous lower bounds

Let
$$
 R(d)=|\{(x,y)\in H^2:x-y=d\}|.
$$
Taking the complement of an omitted subset in $F$ gives
$S=V-S$, so $H=V-H$. For every $t$ we have
$$
 {\bf1}_H(t)= R(2t-V)\pmod 2 . \tag{2}
$$
Indeed, reflecting the second entry turns the difference count
into the count of ordered pairs in $H$ with sum $2t$. All
off-diagonal pairs cancel modulo two. Since $p$ is odd, the
only possible diagonal is $(t,t)$. In particular use the offsets
$$
 2(U-v(T))-V=D+\sum_{j\in C}(1-2{\bf1}_T(j))w_j. \tag{3}
$$
This is an exact test given the correlations. Computing the
original bitset can be cheaper.

Let $\mathcal M=\{T\subseteq C:U-v(T)\in H\}$. Suppose first
that the $2^{|C|}$ subset sums of $C$ are distinct. For each
$\varepsilon\in\{-1,0,1\}^C$ we have
$$
 R\left(D+\sum_{j\in C}\varepsilon_j w_j\right)\ \ge\
 \#\{(T,T')\in\mathcal M^2:
  {\bf1}_T+{\bf1}_{T'}={\bf1}-\varepsilon\}. \tag{4}
$$
Use the ordered pair $U-v(T), V-U+v(T')$. Distinct masks
give distinct entries on each side. In particular if $B$ fails,
put $O=C\setminus B$. For **every** sign vector with
$\varepsilon_j=1$ on $B$ the right hand side is at least
$$
 2^{|\{j\in O:\varepsilon_j=0\}|}. \tag{5}
$$
On a zero coordinate we can choose which mask contains the site.
All other coordinates are forced. With no nonzero relation
$\sum c_jw_j=0$, $|c_j|\le2$ integral, these are $3^{|O|}$
distinct offsets and the lower bounds sum to $4^{|O|}$.
In particular $R(D+v(B))\ge 2^{|O|}$.

If the two sets of positions
$$
 \{U-v(T):T\subseteq C\},\qquad
 \{V-U+v(T):T\subseteq C\} \tag{6}
$$
are disjoint, we also have $|H|\ge 2|\mathcal M|$.
A failed request then forces $|H|\ge2^{|O|+1}$.
More generally, given several failures, take the union of
all families $\{T:T\subseteq C\setminus B\}$ before doubling.
For example, $r$ disjoint failed pairs force
$$
 |H|\ge 2^{|C|+1}\left(1-(3/4)^r\right).
$$
A uniform contact mask meets every pair with probability $(3/4)^r$.

Even when there are collisions, one can retain any subset
$O'\subseteq O$ with distinct subset sums. Restrict both masks
to $O'$, setting $\varepsilon=1$ elsewhere. This gives (5) on
those coordinates and a bound $|H|\ge 2^{|O'|+1}$ under (6).

## 3. Distinct sums on actual contacts

Write $L=\log M$, $u=\log L$, $X=L u^2$. For this section let
$$
 M/X\le p\le 2M/L,\qquad 2\le m\le M/2 .
$$
For each $p$ take **all** distinct indices $j\le M/p$ with
$$
 jp\pm1=i q\in[1,M],\qquad q\ge M/L^2\text{ prime},\quad
 1\le i\le L^2 . \tag{7}
$$
Write $A_p$ for this set, independent of $m$. It covers the
ordinary prime neighbors in the [reduced system](closure.md#7-a-shorter-cutoff-at-the-entropy-scale)
in the indicated range. The extra rows there have $o_N(M/L^N)$
sites for every fixed $N$, so rows touching them can be put
aside at that cost. We allow two extra pins for endpoints.
Contacts here must come from (7).

**Theorem.** For fixed $0<\eta<1$ and sufficiently large $M$:

1. Except for $O_\eta(M/L^{4-\eta})$ primes, the reciprocal
   subset sums of $A_p$ are distinct modulo $p$.
2. Except for $O_\eta(M/L^{3-\eta})$ primes, there is no nonzero
   modular relation on $A_p$ with integer coefficients of
   magnitude at most two.
3. For each fixed positive integer $N$, except for $o_N(M/L^N)$
   primes, fewer than $2N+2$ sites of $A_p$ occur in the union
   of supports of **all** the relations in part 2.
4. Outside $o_N(M/L^N)$ primes, simultaneously for
   $C\subseteq A_p\cap J$ and disjoint pins $P\subseteq J$
   from $A_p$ and up to two further sites, (6) is disjoint.
   In fact, for
   $Z=\{\sum_{j\in C}\varepsilon_jw_j:|\varepsilon_j|\le1,\
   \varepsilon_j\in\mathbb Z\}$, the three sets
   $Z,D+Z,-D+Z$ are pairwise disjoint.

The upper height $X$ contains any fixed multiple of the
[entropy scale](competing.md#2-bounded-blocks-and-a-small-remainder)
for sufficiently large $M$. The claims do not require coverage
at any target. In particular part 3 lets (5) apply on all but
a bounded number of optional contacts, even if part 2 fails.

### Counting tuples with neighboring primes

For $1\le r\le u^5$, fix $r$ distinct indices and signs in (7).
Then the number of possible primes $p$ is
$$
 \ll \frac M L \left(\frac{C_1(r+1)u}{L}\right)^{r+1}. \tag{8}
$$
Use the [arithmetic large sieve](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/LargeSieve1.pdf)
as in [the earlier contact count](competing.md#4-which-sites-can-a-neighbor-request).
For primes $L^3<\ell\le M^{1/(100(r+1))}$ exclude zero for
primality of $p$ and the $r$ roots of $jp\pm1$. These roots
are distinct since all signed indices are distinct modulo
$\ell$. The indicated neighbors avoid $\ell$ by (7). With
sieve limit $M^{1/3}$ the numerator is $O(M/L)$. The denominator
includes the squarefree expansion of
$\prod_\ell(1-(r+1)/\ell)^{-1}$ truncated at $M^{1/3}$.
By Mertens the product is at least
$(L/(C_1(r+1)u))^{r+1}$. The normalized mean log of the
products of selected primes is
$\sum_\ell((r+1)/\ell)\log\ell\le(1/100+o(1))L$ uniformly
in $r$. Truncation thus retains at least half the weight.

We may discard $o_N(M/L^N)$ primes on which $|A_p|>u^5$.
Indeed take $r=\lceil u\rceil$, sum (8) over at most $(2X)^r$
signed ordered tuples and divide by at least $(u^5/2)^r$
tuples per offending prime. This gives the asserted saving
since $X=L u^2$ and $r=O(u)$. On every remaining row a relation
as in part 2 holds rationally. After clearing the product of the
cofactors involved, the absolute integer is at most
$2u^5 X^{u^5}<p$.

### Counting possible supports, including long ones

Every odd prime dividing a cofactor in the support must divide
some other cofactor there. Otherwise clearing the product in
the rational relation and reducing modulo that prime leaves
exactly one nonzero term. This property persists under **unions**
of supports. Thus in the product of all distinct indices in
such a union, every odd prime occurs with exponent at least two.

For $1/2<\theta<1$ the number of ordered $r$-tuples through $X$
with this last product property is bounded by
$$
 X^{\theta r}\exp(O_\theta(r^{1/\theta})). \tag{9}
$$
To see this weight the tuple by the product of its entries to
power $-\theta$, extending to all positive entries. At prime two
the Euler factor is $(1-2^{-\theta})^{-r}$. At an odd prime
$\ell$ it is
$(1-\ell^{-\theta})^{-r}-r\ell^{-\theta}$, by removing total
exponent one. For $\ell\le(2r)^{1/\theta}$ the sum of log factors
is $O_\theta(r\sum_{n\le(2r)^{1/\theta}}n^{-\theta})$.
For larger primes the log factor is $O_\theta(r^2\ell^{-2\theta})$
by the binomial series. Summing even over all larger integers
gives (9).

Consequently for any fixed $r_0\ge2$ the number of row primes
admitting a union of supports of size at least $r_0$ is
$$
 O_{r_0,\eta}(M/L^{2+r_0/2-\eta}). \tag{10}
$$
For bounded $r\ge r_0$ multiply (8) by $2^r$ and (9), with
$\theta$ sufficiently close to $1/2$ in terms of $r_0,\eta$.
This costs $M/L^{2+(1-\theta)r-o(1)}$ per length. For large
$r\le u^5$ use $\theta=9/10$. Now $r^{1/\theta}=o(ru)$
uniformly as $u\to\infty$ since $r^{1/9}\le u^{5/9}$.
The log losses from $u$ and $r$ in (8) and $X^{\theta r}$
are $O(r\log u)=o(ru)$. Thus the tail costs at most
$M/L^{2+r/20}$ per length for sufficiently large $M$.
Starting the tail above $20(r_0+1)$ proves (10).

This gives parts 2 and 3. For part 1 use (10) at $r_0=4$ and
consider relations with coefficients in $\{-1,0,1\}$. Distinct
indices exclude lengths one and two. At length three we have
$1/x+1/y=1/z$ up to sign and permutation. For each $z$ the
factorization $(x-z)(y-z)=z^2$ gives $X^{o(1)}$ choices by
the divisor bound. Using (8) at $r=3$ gives part 1.

### The row sum separates the reflected positions

Failure of part 4 implies a congruence
$$
 t(v(J)+v(P))+\sum_{j\in C}c_j/j=0\pmod p,\qquad
 t\in\{1,2\},\quad |c_j|\le2
$$
with integral coefficients. This covers (6) too by subtracting
the two entries there. Once $|A_p|\le u^5$, the number of
candidate rational expressions over all intervals, pins,
contacts and coefficients is at most $\exp(O(u^6))$. None
vanishes over the rationals. With $h=M/p$ the interval contains
every prime between $0.6h$ and $0.9h$. By the prime number
theorem there is one outside $P\cup C$, and it divides no
other cofactor in $J$. Its coefficient $t$ survives clearing
the lcm and reduction at that prime. The square of that prime exceeds $X$ for large $M$. Hence
clearing the lcm through $\lfloor X\rfloor$ gives a nonzero integer of log absolute
size $O(X)$ and hence only $O(X/L)$ prime factors in the
row range. The union costs $M^{o(1)}$ further primes, proving
part 4.

## 4. How many holes can obstruct the gap clauses?

Consider a system of disjoint prime rows with local pins and
a chosen set of gap clauses between rows. As in the
[orientation test](forbidden.md#2-requests-and-their-boolean-clauses),
each edge points to a site that must be included. Omit clauses
already satisfied by pins. At vertex $v$ take $C_v$ to be the
remaining incident sites, $k_v=|C_v|$, $h_v=|H_v|$, and $t_v$
the number of sites incident to two remaining edges before
orientation. Assume (6) at each
vertex, and that deleting $b_v$ sites of $C_v$ leaves distinct
subset sums. These hypotheses can also be tested directly.

Choose directions independently and uniformly. At a row let $T$
consist of the contacts with no incoming edge. If the row fails
to meet all requests then $T\in\mathcal M_v$ by (1). At most
$2^{b_v}$ masks can give any one position $U-v(T)$ since fixing
the deleted coordinates makes the map injective. By (6) and
reflection there are at most $h_v 2^{b_v}/2$ masks in
$\mathcal M_v$. Inclusion in $T$ has probability $1/2$ at
single-edge sites and $1/4$ at double-edge sites. These choices
are independent across sites at a vertex. The probability of
failure at $v$ is therefore bounded above by
$$
 \alpha_v=\frac{h_v 2^{b_v}}{2^{k_v+1}}(3/2)^{t_v}. \tag{11}
$$
In (11) one can replace $h_v2^{b_v}/2$ by the number of masks
for which $R$ evaluated at (3) is odd. In fact one can sum
the corresponding mask probabilities. Even a missing exact mask
need not cause failure since unrequested sites can be included.

For maximum number $\Delta$ of distinct neighboring rows per
vertex, the system is feasible if
$e(\Delta+1)\alpha_v\le1$ everywhere. To see this, row failures
are independent of any collection of nonneighbor failures at
other vertices. For $\Delta\ge1$ put $x=1/(\Delta+1)$, so that
$\alpha_v\le x(1-x)^\Delta$. The probability of any failure
conditional on avoiding a set of other failures is at most $x$,
by induction on the conditioning set size. First condition on
the nonneighbors alone. Then conditioning also on avoiding the
neighbors costs at most $(1-x)^{-\Delta}$ by exposing these
avoidances one at a time using the induction bound. All avoidance
probabilities are positive by the same multiplication rule.
This is the symmetric local lemma. Isolated vertices are immediate.
A passing orientation gives independent choices of witnesses in
the rows that satisfy all clauses.

In particular, when there are no repeated sites and the contact
sums are distinct, an infeasible component satisfying (6) requires
some row with
$$
 h_v>\frac{2^{k_v+1}}{e(\Delta+1)}.
$$
This criterion concerns a system of row tests. Feasibility alone
would not make the reciprocal sum one.

## 5. Counting the translates in the finite sample

Run `python3 -B problems/287/code/offsets.py` from the repository
root. The data are the [path](../code/propagation.txt) and the
[cofactor classes](competing.md#6-exact-counts-for-cofactor-intervals-on-the-path)
for $m=56878$, $M=157995$. In all the finite experiments use
prime rows $q>M^{11/20}$, without endpoint tests. Pin every
site with a neighbor in such a row that cannot include the
neighbor in any zero solution of its own. This is one round
without pins in the neighbor tests. The remaining sites with
a neighbor in another such row are the live unforced contacts
$C$. We use no assumptions about choices farther away.

For $a,b\in C$, let $O=C\setminus\{a,b\}$. With the notation
of §1, compute
$$
 H_O=\bigcap_{T\subseteq O}(H+v(T)),\qquad
 K=H_O\setminus((H_O+w_a)\cup(H_O+w_b)).
$$
The intersection is obtained by starting with $H$ and replacing
the current set $Y$ by $Y\cap(Y+w_j)$ for each $j\in O$.
The checker compares this to the complement of the subset sums
of $F\cup O$. For a variable omission target $z$, membership
in $K$ is exactly failure of the joint request with both single
requests supported. The actual conflict test is $U\in K$.
The checker compares it to direct inclusion tests and checks
(2) at all four positions for the pair after releasing $O$.

A conflict is separated if every pair of opposing witnesses has
different rational sums, checked by [exact sums](../code/competing.py)
on two halves of the free set.

| Sample | Pairs | Sum of sizes of $H_O$ | Sum of sizes of $K$ | Sum of $\lvert K\rvert/q$ | Conflicts at zero | Separated |
|---|---:|---:|---:|---:|---:|---:|
| 357 primes | 7908 | 29872297 | 1275152 | 293.308801 | 319 | 313 |
| 47 primes with separated conflicts | 2061 | 4281383 | 789004 | 184.957879 | 318 | 313 |

The sum of fractions is truncated to six decimals. It is the
expected count if each row received a uniformly random target.
Linearity uses no independence between pairs. The first sample
uses intervals chosen from a path, and the second explicitly
selects rows with separated conflicts. These comparisons cannot
estimate an asymptotic bias at zero.

## 6. Sharp examples and a change of one pin

The same one-round rules give the following local tests. In
each pair of intervals the live unforced contacts and the free
sites $F$ agree exactly. Only a pinned site enters or leaves the
row. Thus the original private missing set $H$ is identical,
as are all translated intersections for every subset of contacts.
In the table $V'=v(F\cup O)$ after releasing all but $a,b$.

| $M$ | $q$ | $m$ | $(a,b)$ | $H_O$ | $V'$ | $U$ | $2U-V'$ modulo $q$ |
|---:|---:|---:|---|---|---:|---:|---:|
| 5373 | 131 | 1835 | 19, 29 | 70, 95 | 34 | 95 | 25 |
| 5373 | 131 | 1966 | 19, 29 | 70, 95 | 34 | 60 | 86 |
| 22003 | 449 | 8083 | 29, 41 | 161 | 322 | 161 | 0 |
| 22003 | 449 | 7634 | 29, 41 | 161 | 322 | 186 | 50 |

In the first pair cofactor 15 leaves. In the second cofactor
18 enters. In all four cases $H_O$ is disjoint from each of
its translates by $w_a,w_b$, hence $K=H_O$. The first row
of each pair has a separated conflict, and in the second row
all four exact choices of the two bits work. The correlation
of $H_O$ at the last column goes from one to zero in each pair.
In particular a single hole can suffice when the two reflected
positions coincide. The example at 131 has two distinct reflected
holes. Unanchored correlations alone lose the distinction, even
if the entire unshifted missing set is known without the pins.

For a separate equality test take $m=3525,M=33480,q=881$.
After the one-round pins, keep $C=\{35,37,13\}$ as contacts
and treat the other live sites as free. The pair $B=\{35,37\}$
has a separated conflict and
$$
 H=\{32,60,303,670\},\qquad D=408 .
$$
The three sets in part 4 of §3 have 81 distinct entries in total.
For the optional sign $-1,0,1$ at 13, with both signs on $B$
positive, the offsets in (4) are $28,638,367$. The correlations
are $1,2,1$, attaining (5) simultaneously and $|H|=2^{|O|+1}$.
These are finite local identities. No example is proposed as
a feasible global interval for sum one.

## 7. What an estimate for correlations would have to distinguish

There is a sharp limitation if the only information used about
$H$ is its reflection symmetry and estimates for correlations.
Suppose the $3^k$ signed sums in $Z$ are distinct, $k=|C|$,
and $Z,D+Z,-D+Z$ are pairwise disjoint as in §3. Given
**any** family $\mathcal B$ of inclusion-minimal forbidden
sets (an antichain of subsets of $C$), let
$$
 \mathcal M_*=\{T\subseteq C:\exists B\in\mathcal B,\
 T\subseteq C\setminus B\},\quad
 Q=\{U-v(T):T\in\mathcal M_*\}.
$$
The symmetric set $H_*=Q\cup(V-Q)$ gives exactly those
minimal failures under (1). Indeed $U-v(T)$ belongs to it
exactly for $T\in\mathcal M_*$ by disjointness and injectivity.
For a request $B'$ all subsets of $C\setminus B'$ belong to
$\mathcal M_*$ exactly when its largest subset does, or
equivalently when $B'$ contains a member of $\mathcal B$.

Moreover (4) holds with equality at **every** indicated offset.
Within each half of $H_*$ the differences are in $Z$, and
a reflected entry minus an unreflected one lies
in $-D+Z$. Only the ordered pairs counted in (4) can contribute
at $D+Z$, since the sign vector there is unique. This also
gives equality in (5) for a single forbidden set.

Starting instead with any $H=V-H$, one can overwrite
membership just on the two sets in (6) to impose this same
pattern. This changes at most $2^{k+1}$ positions. For any
$r$ prescribed offsets, the fraction of translates realizing
any prescribed binary pattern at those offsets changes by at
most $r2^{k+1}/p$, by a union bound. This holds even for offsets
chosen using $D$. With $k\le u^5$ and $r=M^{o(1)}$ the bound
is $M^{-1+o(1)}$ in the range of §3. The construction concerns
arbitrary symmetric sets. We have no realization theorem for
these modified sets as complements of reciprocal subset sums.
The examples of §6 use actual reciprocal sums.

## 8. Why this does not settle the gap problem

For typical prime rows of height comparable to the entropy scale
in the [reduced system](competing.md#4-which-sites-can-a-neighbor-request),
at most $u^5$ sites are requested, including the pins. At
entropy at least $(1+\eta)L$ the [coverage argument](competing.md#7-the-actual-interval-and-the-missing-joint-residue)
gives the upper bound $p\exp(-u^{10})$ on the number of private holes. Its
logarithm is $(1-o(1))L$. Even the entire collection of
$2^{k+1}$ reflected positions has log size only $O(u^5)$.
The upper bound therefore allows all those positions to be
missing. Bounds on the size of $H$ alone at that precision
do not force (11) to be small or determine the parity of $R$
at (3). The examples explain the extra information needed
about the row sum. No uniform estimate at the offsets containing
$D$ follows here. The interval between the finite checks and
[Peng's eventual exclusion](https://hexagonmath.org/pdf/2612.00039v1)
remains unresolved.
