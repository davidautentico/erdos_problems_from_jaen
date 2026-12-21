# Local decisions for reciprocal triples and a series of Boolean tests

David Rosa · Erdős 302

Developed with OpenAI Codex (GPT-6). Preliminary, no human verification claimed.

Let $f(N)$ be the largest size of a subset of $[1,N]$ containing no
distinct solutions of $1/a=1/b+1/c$, and $\alpha=\lim f(N)/N$.
[Khanukov](https://github.com/khanukov/erdos302/tree/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density)
proved existence and a variational formula. Our [component expansion](components.md)
uses independence polynomials on entire components. Here we give a different
expression using only finite Boolean tests on rooted neighborhoods. We
bound the total density of missed losses, even though decisions can depend
on arbitrarily distant vertices. No independence numbers occur in the
coefficients. The tests can still take exponential time.

## 1. Insertion and forcing

Insert the triples
$$
 d e(u,v)=d(uv,u(u+v),v(u+v)),\qquad 1\le u<v,\quad (u,v)=1
$$
in increasing lexicographic order of $(v,u,\nu_3(d),d)$, subject to
$d v(u+v)\le N$. Here $\nu_3$ counts factors of 3. This lists each
triple once by reducing $b/c=u/v$. Write $H$ for all edges before
an insertion. Call a vertex forced if every maximum independent set
contains it. Throughout, independent means containing no whole edge,
including for constraints of size one or two.

Adding a nonempty constraint $E$ costs exactly one vertex iff all
its vertices are forced. Indeed, otherwise an optimum survives, and
in any event deleting a single vertex of $E$ from an optimum suffices.

Here is a recursive test for forcing $x$ in $H$. If $\{x\}$ is an
edge return false. Otherwise remove $x$ and all incident edges, obtaining
$G$. List the remainders of the incident edges after erasing $x$ as
$L_1,\ldots,L_m$, ordered lexicographically by their increasing vertex
lists. Write $G_i=G\cup\{L_1,\ldots,L_{i-1}\}$. Then
$$
 F(H,x)=\bigwedge_{i=1}^m\ \bigvee_{y\in L_i}\neg F(G_i,y).
$$
The empty conjunction is true. In fact excluding $x$ gives the optimum
of $G$, while including it gives one plus the optimum after all link
constraints have been inserted. Thus $x$ is forced iff every link
insertion costs zero. The order handles overlapping neighborhoods
without an independence assumption. Each step removes a vertex. Related
recursive approaches to marginals include the
[hypergraph walk tree of Song, Yin and Zhao](https://drops.dagstuhl.de/storage/00lipics/lipics-vol060-approx-random2016/LIPIcs.APPROX-RANDOM.2016.46/LIPIcs.APPROX-RANDOM.2016.46.pdf).
We use only the elementary optimum comparison above.

At depth zero return unknown unconditionally. At positive depth use the
rule above, decreasing depth by one on each call. Negation preserves
unknown. An AND with a false input is false, an OR with a true input is
true, and otherwise unknown propagates if present. For the proposed edge
take the AND of its three depth-$k$ tests. Count only true as a certified
loss. Decisions persist with increasing depth by induction.

One round reveals all earlier edges incident to the current vertices.
The test uses at most $k$ rounds starting at the three proposed endpoints.
Indeed every new constraint is a subset of a revealed original edge and
the next queried vertex lies in such an edge. On each branch vertices
are distinct. If the component after insertion has size at most $k$,
the decision is exact, since a call on the last vertex needs no child.
The converse need not hold.

## 2. Uniform error for certified losses

Let $T_{R,k}(N)$ count true tests for insertions with $v\le R$.
Put $R=2^r$, $r\ge1$, and $k\ge2$. Then
$$
 0\le 1-f(N)/N-T_{R,k}(N)/N
 \le e^{230} r^{-0.0069}
       + k^{-1/2}+12\log(2R)/\log k.  \tag{1}
$$
The first term covers losses after the cutoff by the
[uniform truncation bound](rate.md). For earlier insertions partition
vertices by their final components at cutoff $R$. Inside each component
all losses telescope from its size to its final independence number.
So even if a large component has very many undecided edge tests, its
missed **losses** total at most its number of vertices. Small components
miss none. This charging step avoids summing errors across cutoffs.

For completeness write each vertex as $st$ where $s$ contains precisely
the prime powers through $2R$. The factor $t$ is constant on a component.
If its size exceeds $k$, then $N/t>k$. Thus $st\le N/\sqrt{k}$ or
$s>\sqrt{k}$. The first set costs at most $N/\sqrt{k}$ vertices.
By counting multiples of prime powers the average of $\log s$ is at
most $\sum_{p\le2R}\log p/(p-1)\le6\log(2R)$ by the elementary
estimate in [rate.md](rate.md). Markov's inequality proves (1).

## 3. Coefficients from local arithmetic only

For each reduced pair $(u,v)$ through $R$, put $c=v(u+v)$.
Build a formal neighborhood starting from the three rational coordinates
$e(u,v)$, in units of $d$. In each of $k$ rounds, from each reached
coordinate $x$ try every earlier or equal primitive type $e'$ and every
entry $b$ of $e'$. The prospective edge is $q e'$ with $q=x/b$.
Retain it as a candidate only if its type is earlier or, for equal
type, $(\nu_3(q),q)<(0,1)$ lexicographically, extending valuations
to rationals by subtraction. This comparison cancels the factor $d$.
Include all its coordinates in the formal exploration, even before
checking feasibility.

For a candidate write $h$ for the reduced denominator of $q$ and
$z=1/(q\max e')$. It is present exactly when $h\mid d$ and
$d/N\le z$. Let $M$ be the lcm of all $h$ (empty lcm 1).
Split $(0,1/c]$ at the internal thresholds $z$ into left-open,
right-closed intervals $I$. For each residue $a$ modulo $M$ and each
$I$, run the depth-$k$ test on the rational coordinates using precisely
the candidates passing these two checks. Define
$$
 B(R,k)=\sum_{(u,v)}\sum_I\frac{|I|}{M}
 \sum_{a\bmod M} 1_{\{\text{test returns true}\}}.
$$
The inner data depend on the pair. Every quantity is rational.
Each residue in $NI$ occurs $N|I|/M+O(1)$ times. The neighborhood
contains every edge queried by the test, because only vertices reached
in fewer than $k$ rounds need their incident edges exposed. Scaling
preserves the link ordering. Consequently $T_{R,k}(N)/N\to B(R,k)$.

In particular put $b_j=B(2^j,2^{j^2})$ for $j\ge1$, $b_0=0$.
An exact positive-term expression for the deficit is
$$
 1-\alpha=\sum_{j\ge1}(b_j-b_{j-1}),\qquad
 0\le1-\alpha-b_j\le e^{230}j^{-0.0069}+2^{-j^2/2}
                  +12(j+1)/j^2.
$$
Monotonicity follows from persistence and the unchanged order of all
earlier insertions. This is a local recipe for the constant, with a
prohibitive precision bound. It gives no useful new decimal evaluation.

## 4. A limitation already at the first primitive type

Consider inserting $d(2,3,6)$ with $3\nmid d$ and put $i=\nu_2(d)$.
Earlier edges have dilations prime to 3. Among such edges the only
possible nontrivial intersection ratios are 2 and its reciprocal,
by comparing the entries 2, 3 and 6. The rooted chain through the new
edge therefore has earlier dilations $d/2,\ldots,d/2^i$, and no others.
Each consecutive pair shares one vertex, nonconsecutive edges are
disjoint, and the two overlaps at an internal edge are distinct.
For a path of $m$ such edges the minimum cover size is $\lceil m/2\rceil$,
by disjoint alternate edges and covering consecutive pairs at their
intersections. Thus insertion costs one precisely for even $i$.
The density of losses from this class alone is
$$
 \frac16\frac23\sum_{j\ge0}2^{-2j-1}=\frac{2}{27}.
$$

For $k$ rounds the chains with $i\ge k$ have identical exposed structure
after scaling by $d$, including the relative order of revealed edges.
This concerns rules seeing only this rooted neighborhood, without
absolute integer labels, divisibility or an oracle for unrevealed degrees.
The two parities of $i\ge k$ have respective densities, up to order,
$2\cdot2^{-k}/27$ and $2^{-k}/27$ per ambient vertex, by the same
geometric series. Any deterministic binary decision using only this
view therefore makes at least $2^{-k}N/27+o(N)$ errors for fixed $k$.
Abstention is allowed in our test. In this class arithmetic labels
alone would of course settle the parity. This example does not exclude
other insertion orders or arithmetic criteria.

For the specified three-valued test, both fresh endpoints are isolated
before insertion. The shared endpoint has one incident predecessor edge,
whose link comprises an isolated leaf and the next endpoint down the
chain. Thus at depth $k\ge1$ a chain with $i\ge k$ is undecided
by induction, while $i<k$ is decided. In particular at least
$2^{-k}/27$ of the full deficit per ambient vertex is missed at fixed
depth even with arbitrary cutoff $R\ge2$.

This proves strict positivity in section 3. For $j=1$ the class $i=0$
alone gives $b_1\ge1/18$. For $j\ge2$ choose $i=2^{(j-1)^2}$.
This is even. The previous depth abstains, while the new depth certifies
all these losses, of density $2^{-i}/18$. Persistence prevents cancellation.

## Checks

The [Python implementation](../code/local.py) compares decisions at
depths 1 through 4 and $N$ against exact finite optima at every insertion
for $6\le N\le48$. It also checks the abstention threshold on paths
and evaluates small rational coefficients. For instance $B(2,1)=1/18$.
Indeed all three endpoints are fresh precisely when $d$ is coprime to
6. An even $d$ has predecessor $d/2$ and a multiple of 3 has predecessor
$d/3$, whereas the remaining dilations start new chains. These checks
are separate from the proof.
