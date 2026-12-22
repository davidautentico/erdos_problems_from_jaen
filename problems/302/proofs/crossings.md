# Incompatible minimum covers below prime 727 in Erdős 302

David Rosa · Developed with OpenAI Codex (GPT-6)

A cover hits all triples of distinct positive integers $a<b<c$ with
$1/a=1/b+1/c$. Its minimum size on $[1,N]$ is $N-f(N)$.
Write $p_1,p_2,\ldots=3,2,5,7,\ldots$ in that order. Let $G_j(h)$
be the triple hypergraph on integers through $h$ supported on the
first $j$ primes, with cover number $\tau_j(h)$, zero at height zero.
Use $\rho_j=\prod_{k\le j}(1-1/p_k)$ and $\rho_0=1$.

## 1. Paying for a crossing

For $2\le i<j$ partition the vertices according to the last prime
in this order dividing them, retaining the first $i$ stages together.
The induced children are
$$
 G_i(h),\qquad p_k G_k(\lfloor h/p_k\rfloor)\quad(i<k\le j).
$$
Indeed removing one copy of the largest prime gives the stated
bijection and preserves the equation. For a single split put
$$
 d_j(h)=\tau_j(h)-\tau_{j-1}(h)-\tau_j(\lfloor h/p_j\rfloor).
$$
It is nonnegative. Every crossing at that split has two multiples
$y,z$ of $p_j$ and one nonmultiple $x$, since a prime dividing
any one entry must divide another by $a(b+c)=bc$.

**Single split.** Suppose $y,z$ are isolated in their child and $x$
has just one edge $t$ in the other child. Suppose $w\ne x$ in $t$
lies on another child edge $u$ whose other two endpoints have
degree one there. A cover of the parent must hit the crossing.
Forget the crossing constraints. If the cover picked $y$ or $z$,
discard that vertex. Otherwise it picked $x$. If it picked $w$,
discard $x$. Otherwise replace $x$ and one chosen leaf of $u$ by
$w$. This saves one while covering both children. Pairwise disjoint
supports allow all these repairs at once, so $d_j$ is at least the
number of such witnesses.

For example, at prime 311 throughout $170338\le h<203394$ take
$(x,y,z)=(115322,67798,164519)$, $t=(66654,115322,157941)$,
$w=66654$ and $u=(66654,109503,170338)$.
[Eight rows](../code/star.tsv) give $p,l,r,x,y,z,w,t,u$ with
$[l,r)$ the interval and each edge written as three integers.
[The independent check](../code/star.py) tests disjointness and
all required incidence lists at $r-1$, with the required edges
already present at $l$. For a vertex $n$ enumerate $d\mid n^2$
with $1\le d<n$. The other two entries are either $n+d,n+n^2/d$
or $n-d,n^2/d-n$, by solving the equation with $n$ smallest or
with one smaller entry $n-d$. Filter for distinct entries and
the child constraints. These rows alone give a weighted sum
$\sum \rho_{j-1}(1/l-1/r)>0.000000225073786$.
We keep them separate from the next calculation.

**Joint split.** Select crossing edges such that in each child
there is a subgraph with the full child cover number avoiding
all selected endpoints. Let $M_{i,j}(h)$ be the minimum cover
size of the selected edges. Then
$$
 \sum_{k=i+1}^j d_k(h)
 =\tau_j(h)-\tau_i(h)-\sum_{k=i+1}^j\tau_k(\lfloor h/p_k\rfloor)
 \ \ge\ M_{i,j}(h).
$$
The equality telescopes. Every parent cover pays the full ranks
on the disjoint subgraphs and hits the selected edges outside them.
In particular no child minimum can contain a selected endpoint.
The common subgraph requirement makes the bound valid even for
covers larger than the minimum and crossings with shared vertices.

Use isolation in the base child. In each other child divide by its
prime $q=p_k$, giving height $m$. Let $b$ be the earliest height
of an edge touching any of its selected endpoints after division.
If $b\le m$, require $\tau_k(b-1)=\tau_k(m)$ and truncate at $b-1$.
Otherwise retain the whole child. Testing one endpoint at a time
suffices because the earliest contact is attained by one of them.

For instance split from $\{2,3\}$ through 11 at $220\le h<240$.
The crossing $(55,80,176)$ has $80/5=16$ isolated in the 5-child
through height 47. In the 11-child the endpoints are 5 and 16.
The edge $(4,5,20)$ touches 5 but the rank stays two from height
19 through 21. The disjoint edges $(3,4,12),(6,10,15)$ force two,
and $\{4,6\}$ covers all edges through 21. Truncating at 19 works.

## 2. Finite checks

Let $t(m)=m-f(m)$. For $q=p_k\ge5$ and $m<q(q+1)/2$,
$$
 \tau_k(m)=t(m)-\sum_{q<r\le m,\ r\ {\rm prime}}t(\lfloor m/r\rfloor).
$$
Indeed, reducing $b:c=u:v$ with $u<v$ gives the triple
$d(uv,u(u+v),v(u+v))$ with coprime $u,v$ and integral $d$,
since $\gcd(uv,u+v)=1$. A prime $r>q$ in the primitive entries
would give $u+v\ge r$ and $v\ge(r+1)/2$. Thus it can occur only
in $d$. Different such prime blocks are disjoint since $m<q^2$,
and division by $r$ yields an unrestricted copy.

The [rows](../code/bands.tsv) give $a,p,l,r,x,y,z$. Select the
edge for $p_i<a$, $p_j\ge p$ and $l\le h<r$, where $p$ is the
largest prime on the crossing. All intervals end by $63000001$.
[The checker](../code/band_check.cpp) verifies the equation, prime
conditions and absence of edges through $x$ using primes below
$a$ at height $r-1$. This handles every eligible residual base.
For each endpoint with largest prime $q\ge5$ it checks the child
after division using [divisor enumeration](../code/incidence.hpp).
If the last normalized height exceeds the supplied rank range it
shortens the interval to before the first contact in that child.
Otherwise it checks rank equality from just before first contact
to the last height, which suffices by monotonicity. Empty intervals
are dropped. This works independently of search completeness.

At height 45000 the isolation check from stage 2 through 719
leaves 98 edges, with 80 isolated edges and nine pairs sharing
a vertex. They cost 89. Of these edges 24 have $241\le p\le281$,
none with $a=p$. For example $(x,y,z)=(15748,31124,31877)$
has $a=127,p=251$ and interval $[31877,47244)$. The old edge
$(372,381,15748)$ prevents single-split isolation. Grouping primes
lets us put 15748 in the child for 127.

[The solver](../code/band_rank.hpp) sweeps interval endpoints,
processing ends first. Only the component containing the toggled
edge with that edge present can change its contribution. Solve it
with and without that edge by branching on each vertex of the
first remaining edge and deleting every edge it hits. The largest
component in the stage 2 mass runs has nine edges.

## 3. An unconditional difference of densities

Let $\beta_j$ be the limiting minimum cover density when only the
primitive entries must be supported on the first $j$ primes.
For $I(g)=\sum_{h\ge1}g(h)/(h(h+1))$ we have
$\beta_j=\rho_j I(\tau_j)$. Indeed strip all first-$j$ prime
factors from each integer. All entries of a permitted triple
have the same remaining part $s$, and the block is $sG_j(\lfloor N/s\rfloor)$.
For fixed $h$ the number of such parts giving height $h$, divided
by $N$, tends to $\rho_j/(h(h+1))$ by periodicity. The tail of
heights at least $H$ is bounded after normalization by
$\sum_n\min(1/H,1/n)$ over integers supported on these primes,
by counting $s\le\min(N/H,N/n)$. This tends to zero by the finite
Euler product for $\sum_n1/n$ on that set.

For $g(0)=0$, grouping consecutive heights gives
$I(g(\lfloor\cdot/p\rfloor))=I(g)/p$. Hence
$\beta_j-\beta_{j-1}=\rho_{j-1}I(d_j)$.
For $p_J=719$, put $A_j=I(M_{2,j})$, $A_2=0$. Section 1 gives
$\sum_{k=3}^j I(d_k)\ge A_j$. Summation by parts gives
$$
 \beta_J-\beta_2\ \ge\
 \rho_{J-1} A_J+\sum_{j=3}^{J-1}(\rho_{j-1}-\rho_j)A_j
 =\sum_{j=3}^J\rho_{j-1}(A_j-A_{j-1}).
$$
All coefficients of the individual $A_j$ are positive.
[Integration](../code/band_mass.cpp) adds the signed rank change
divided by the event height, rounding down to units of $10^{-24}$.
Adding one unit per nonzero change bounds the other direction.
Both endpoints give the same floors below.

| Child ranks used | Rows | Lower bound on $\beta_J-\beta_2$ |
|---|---:|---:|
| Isolation alone | 20449 | 0.003242973333367 |
| Exhaustive through 64 | 20454 | **0.003541997130131** |
| Imported through 1781 | 20756 | 0.003557638476493 |

The first two bounds are unconditional computer-assisted results.
The second computes $t$ by exhaustive branching on unrestricted
triples. The third assumes the pinned finite table is correct.
The difference of the first two displayed estimates is 299.023796764
per million. These estimates concern the entire change of primitive
cutoff and overlap payments already made in the reconstruction.

## 4. Conditional reconstruction

Assume the [finite rank and exterior packing inputs](sweep.md#3-two-sweeps-with-reverse-updates),
including the terminal lower bounds, Koch tables, intermediate
profiles and two-distinct-prime condition specified there.
We use neither the global iteration 23 coefficient nor the missing
iteration 14 and 17 archives.

Start both runs with the same [combined projections](rotation.md#3-what-survives-projection).
At each prime in order through 5003 and each height through
$X=63000000$ take the maximum of the earlier floor, applicable
projection, preceding height and ordinary split. For $5\le p_j<727$
also include the following candidates at sampled heights, for
every $2\le i<j$.
$$
 V_i(h)+C_j(h)-C_i(h)+M_{i,j}(h),\qquad
 C_j(h)=\sum_{k=3}^j V_k(\lfloor h/p_k\rfloor).
$$
Here $V$ is the resulting lower profile. Each scaled height in
the current stage has already been processed. The joint inequality
therefore proves validity by induction. The code stores $V_i-C_i$
and adds $C_{j-1}$ and the current scaled term. Once all eligible
events for a pair have expired, the ordinary split iterated from
$i$ already implies the candidate with $M=0$. The sample set is
the union of the previous 69214 heights and all left endpoints in
both runs, giving 89820 heights. The control uses only isolation,
the other run permits equal child ranks through 1781.

Beyond $X$ extend each stage by the ordinary split alone. The same
integration as in section 3 applies to $V$ with first stage zero,
since powers of 3 support no distinct triple (the two coprime
entries $u,v$ and their sum cannot all be powers of 3).
[The table](../code/crossings.tsv) gives prime, reference correction
and the two new corrections. Each correction integrates
$V_j(h)-V_{j-1}(h)-V_j(\lfloor h/p_j\rfloor)$ in units of $10^{-24}$,
rounding down on each constant interval. These are differences
of lower profiles. Only the weighted sum is used to lower-bound
the terminal density. Add the same four disjoint exterior credits
as in [the earlier accounting](sweep.md#5-result-and-remaining-obstacle).

| Run | Internal floor | Conditional upper ceiling |
|---|---:|---:|
| Previous combined projection | 0.171591534730453 | 0.828168401685621 |
| Joint isolation | 0.171595912499620 | 0.828164023916454 |
| Joint with equal child ranks | 0.171595914341942 | **0.828164022074132** |

The last run gains about 21.907612 omissions per million through
719 over the previous projection. After all 670 stages its gain
is at least 4.379611446 per million, including at least 0.001842279
per million over joint isolation. These comparisons subtract
$670X/10^{24}$ to allow for interval rounding. Earlier improvements
reduce later corrections. The gap between the last ceiling and
0.827495987423160 is **668.034650972 per million**.

**Limit of the eight repairs.** Hold the anchors, sample grid,
joint costs and exterior fixed. Allow the extra single-split
candidate consisting of the ordinary split plus the number of
active section 1 repair rows at every height. Even allowing the
same increment on each single-split candidate regardless of
compatibility, the additional integrated mass is at most
**1.889742703 per million** before rounding. Indeed start with
$D_2=0$ and $D_j(0)=0$ and use
$$
 D_j(h)=D_{j-1}(h)+D_j(\lfloor h/p_j\rfloor)+B_j(h),
$$
where $B_j(h)$ counts all repair rows born by $h$ at stage $j$,
including expired ones. This recurrence is nondecreasing in
height. It majorizes the increase at an ordinary split and hence
at every joint candidate by telescoping over its stages. It also
handles the unchanged floors and preceding height. Thus it bounds
the increase everywhere by induction. Integration as in section 3
gives exactly $\sum_{\rm rows}\rho_{j-1}/l$ for the majorant at
the terminal stage, checked by star.py. This also follows by
expanding the recurrence into scaled steps with convergent
geometric weights. The paired interval rounding uncertainty is
at most $670X/10^{24}$ in density. New choices of anchors or
new joint witnesses lie outside this comparison.

## 5. Reproduction

From the problem directory with assertions enabled, Python 3.10+
and C++17 with 128-bit integer support, run the following to
verify the two unconditional bounds, the eight witnesses and
the arithmetic of the saved conditional table.

~~~sh
for x in band_check band_mass bands star; do
    c++ -O3 -std=c++17 code/$x.cpp -o /tmp/$x-302
done
python3 code/crossings.py /tmp/band_check-302 /tmp/band_mass-302
/tmp/bands-302 --pairs | /tmp/star-302 > /tmp/stars302
cmp /tmp/stars302 code/star.tsv
~~~

For full replay use the [earlier input instructions](overlap.md#5-replaying-the-reconstruction)
and the binaries above.

~~~sh
for x in prices sweep project joint joinpass exchange release check_release; do
    c++ -O3 -std=c++17 code/$x.cpp -o /tmp/$x-302
done
python3 code/crossings.py /tmp/band_check-302 /tmp/band_mass-302 /tmp/bands-302 /tmp/prices-302 /tmp/sweep-302 /tmp/project-302 /tmp/joint-302 /tmp/joinpass-302 /tmp/frontier302 inputs302 inputs302/koch.zip inputs302/mass.cells.xz /tmp/exchange-302 /tmp/release-302 /tmp/check_release-302
~~~

The full driver regenerates both interval lists, checks the
extended list against the pinned finite table by divisor enumeration
and compares all stage sums. In this experiment we ran the new
stages separately on saved intermediate files. The short check
does not reconstruct the projections or validate imported ranks.
