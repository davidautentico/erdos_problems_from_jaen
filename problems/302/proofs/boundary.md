# Boundary compression and sublinear separators for Erdős 302

David Rosa · Research note developed with OpenAI Codex (GPT-6)

Preliminary. No human verification claimed. Unmarked logarithms are natural.

Let $H_N$ have vertices $1,\ldots,N$ and all distinct reciprocal triples
$1/a=1/b+1/c$ as edges. Let $G_N$ join two vertices if they occur
together in **any** such triple. Thus the adjacency survives removal of
the third vertex from the graph. The maximum independent size in $H_N$
is $f(N)$, equal to $N$ minus the minimum number of vertices meeting
all triples. We call such a hitting set a cover.

**Theorem.** For every integer $K\ge2$ there is a polynomial-time
constructible set $S$ of size
$$
 O\big(N(\log K)^{-1/320}\big)
$$
such that every component of $G_N-S$ has at most $K$ vertices.
The constant is absolute. Consequently the full, untruncated $f(N)$
can be computed exactly in polynomial space and time
$$
 2^{O(N/(\log N)^{1/320})}.
$$
The same boundary works for every subset of the constraints, including
all intermediate insertion stages of the [local test](local.md).
In particular no depth limit or unproved correlation decay is needed.
The saving is asymptotic. This does not evaluate the optimal limiting
density numerically.

## 1. Compressing paths and general two-terminal pieces

Use bits 1 for vertices chosen in the cover. Suppose a piece of the
constraint system meets the rest only at two distinct terminals.
For a set $A$ of selected terminals write $g(A)$ for the minimum
internal cost with exactly those terminals selected, excluding their cost.
Allow infinity for infeasibility. Replace $g$ by
$$
 h(A)=\min_{B\supseteq A}\big(g(B)+|B\setminus A|\big).
$$
This preserves the optimum after gluing into any ordinary cover instance.
The relaxed cost is no larger. Conversely purchase the missing terminals
and use the internal witness for $B$. Extra purchases never spoil a
cover. This works even for several pieces sharing terminals, since a
purchase need only be made once. It need not preserve pinned-state values
if a terminal is forbidden. Use $g$ itself for such queries.

For $x\notin A$, $h(A)-h(A\cup\{x\})$ is 0 or 1. Indeed any witness
for $A$ extends by adding $x$ for free internally, while a witness for
the larger set costs at most one extra purchase from $A$. Subtract
$h(11)$ and retain this constant separately. In order $00,10,01,11$
the only possible vectors are
$$
 (0,0,0,0),\ (1,0,0,0),\ (1,1,0,0),\ (1,0,1,0),\
 (1,1,1,0),\ (2,1,1,0).
$$
This is a small instance of the boundary-equivalence approach studied
for graphs by [Jansen and Wulms](https://drops.dagstuhl.de/storage/00lipics/lipics-vol063-ipec2016/LIPIcs.IPEC.2016.17/LIPIcs.IPEC.2016.17.pdf).
For pieces in series with one common vertex, the exact new table is
$g(a,b)=\min_{z=0,1}(g_1(a,z)+z+g_2(z,b))$. The middle bit is
charged once.

For a loose path of $m\ge1$ triples
$\{x_{i-1},y_i,x_i\}$ with all displayed vertex names distinct
apart from the prescribed overlaps and with only $x_0,x_m$ exposed,
$$
 g(a,b)=\max(0,\lceil(m-a-b)/2\rceil).
$$
After the endpoint hits, the remaining consecutive edges can be covered
in adjacent pairs with one extra purchase for a leftover edge. Each
internal vertex hits at most two. Thus replace an odd path by one edge
and an even path by two, adding $\lfloor(m-1)/2\rfloor$ to the cover
cost. This equality holds even with pinned endpoints. Before testing
a new triple one must expose its vertices, splitting a path if necessary.
For an exposed leaf $y_i$, keep its triple explicitly and compress the
two remaining subpaths separately.
The rule handles the entire family of arbitrarily long chains in
section 4 of [local.md](local.md).

Branching remains a problem. We now bound how many bits suffice to
separate **all** remaining interactions.

## 2. A two-vertex estimate for the primitive tail

Write the ordered triples uniquely as
$$
 (a,b,c)=d(uv,u(u+v),v(u+v)),\qquad u<v,\quad (u,v)=1,
$$
by reducing $b/c=u/v$. For integers $r\ge1$, put $R=2^r$.
We claim that $O(N r^{-0.00319})$ vertices suffice to meet every
triple with $v>R$ in **at least two** vertices.

We adapt the one-hit argument of [rate.md](rate.md), following the
primitive truncation framework of
[Khanukov](https://github.com/khanukov/erdos302/tree/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density).
One hit alone would leave a pair constraint when that vertex is kept
outside the cover.

Let $n=\lceil\log_2 N\rceil$, $j=\lfloor\log_2 v\rfloor$,
$k=n-2j\ge1$ and $h=\min(k,j+1)$. Write $\Omega_x$ for the number
of prime factors through $x$ counted with multiplicity. Set
$D=1.081$, $q=0.515$. Mark all vertices $t$ satisfying
$\Omega_{2^{j+1}}(t)>D\log j$ for any $j\ge r$.
For $L=r,2r,4r,\ldots$ group $L\le j<2L$. The moment bound
$$
 N^{-1}\sum_{t\le N}D^{\Omega_{2^{2L}}(t)}
 \le\prod_{p\le2^{2L}}\frac{1-1/p}{1-D/p}
 \ll L^{D-1}
$$
follows by expanding in prime powers and bounding the quadratic and
higher log terms by a convergent series, as in [rate.md](rate.md).
Markov's inequality and summation over $L$ give a marked fraction
$O(r^{-(D\log D-D+1)})$ with exponent greater than $0.00319$.

For any pair of unmarked entries of a triple, their product has the form
$d^2 F^2 F' F''$ where $F,F',F''$ permute $u,v,u+v$. Therefore
$$
 2\Omega_{2^h}(d)+\Omega_{2^{j+1}}(F^2 F' F'')\le 2D\log j.
$$
On the independent boxes $1\le d\le2^k$, $1\le u,v\le2^{j+1}$ we use
$$
 \mathbb E q^{2\Omega_{2^h}(d)}\ll h^{-B},\qquad
 \mathbb E q^{\Omega_{2^{j+1}}(F^2 F' F'')}\ll (j+1)^{-A},
$$
where $B=1-q^2-0.0005$, $A=1-q^2+2(1-q)-0.0005$.

Here are details for the unequal weights. At scale $m=h$ or $j+1$
take $z=2^{m/(1000\log m)}$ for sufficiently large $m$. At each prime
up to $z$ independently activate the test of divisibility of $F$ with
probability $1-q^2$ and those of $F',F''$ with probability $1-q$
each, all tests independent. For the one-variable estimate use just
$d$ with activation probability $1-q^2$. Avoidance bounds the desired
weight from above, since it discards higher powers and primes beyond $z$.
Use one bad event per prime, the union of its activated divisibility
events. In two variables its exact probability in uniform residues is
$((p-1)(3-q^2-2q)+1-q^4)/p^2$, by separating the origin.
In either case the bad probability is $a/p+O(p^{-2})$, where
$a=A+0.0005$ or $B+0.0005$, since any two lines intersect only at zero.

For clarity, the sum of bad probabilities is at most $4\log m$ for
large $m$ by the Euler product bounds in [rate.md](rate.md). The
independent-residue avoidance product is $O((\log z)^{-a})$ by the
same bounds. Compare to the box via the two Bonferroni sums of orders
$H-1,H$ with $H=2\lceil50\log m\rceil$. Their difference in the
independent model is at most $(4e\log m/H)^H\le m^{-100}$.
Each intersection in the actual box differs by at most $2z^H/2^m$
by the Chinese remainder theorem and incomplete periods. There are
at most $2z^H$ terms by unique factorization. The resulting total
error is $O(m^{-100})$. Since $(\log m)^a\ll m^{0.0005}$, the two
displayed estimates follow, enlarging constants for bounded $m$.

Each unmarked pair contributes at least $q^{2D\log j}$ to its
corresponding weighted count. The box volume is at most $8N$.
Summing over the three choices, the number of such pair occurrences
at scale $j$ is
$$
 O(Nj^{-C}h^{-B}),\qquad C=A+2D\log q.
$$
Here $0<B<1$, $C>0$ and $B+C>1.00387$. For $k\ge j$ the sum of
the powers over $j\ge r$ is $O(r^{1-B-C})$. For $k<j$ use $j>n/3$
and sum the distinct positive $k$ to get $O(n^{1-B-C})$, also
$O(r^{1-B-C})$ when nonempty. Add both endpoints of every remaining
unmarked pair to the marked set. Every tail triple now contains at
most one vertex outside this set, proving the claim.

## 3. From pairs to a boundary for arbitrary assignments

For an algorithm one need not test any logarithmic threshold in the
marking proof. Build the ordinary graph consisting of all pairs from
triples with $v>R$. Take both ends of a greedy maximal matching.
They cover every pair, and number at most twice the size of the cover
just proved, since each matched edge needs a separate hit.

Take $2\le K\le N$ (otherwise use the empty boundary for $K>N$).
Put $m=\lfloor\log_2 K\rfloor$ and $r=\lfloor m^{249/250}\rfloor$.
After the matching deletion, remaining adjacencies can only come from
$v\le R$. In such a triple all vertices have the same part $t$ free
of prime factors through $2R$, since all primitive factors are at most
$2R$. Write a vertex as $st$ with $s$ supported on those primes.
Add to the boundary all vertices in groups with $N/t>K$.
Such vertices either are at most $N/\sqrt K$ or satisfy $s>\sqrt K$.
Their fraction is at most
$$
 K^{-1/2}+\frac{2}{\log K}\sum_{p\le2R}\frac{\log p}{p-1}
 \ll K^{-1/2}+\frac{r+1}{\log K}
$$
by averaging $\log s$ as in section 2 of [local.md](local.md).
Together with the matching this proves the size assertion since
$0.00319\cdot249/250>1/320$ and $1/250>1/320$.
One can equivalently add only vertices of remaining components larger
than $K$, since each is inside a group of the indicated kind.

For the implementation we may discard redundant matched endpoints
while still covering all tail pairs, and split oversized components
by successively removing a maximum-degree vertex. The first step
never enlarges the pair cover. The second removes only vertices from
groups with $N/t>K$, so the same bound applies.

All steps take polynomial time in $N$ by enumerating triples and
finding graph components. The integer $r$ can be computed by comparing
250th powers. Fix the cover bits of $S$. A triple wholly inside $S$
is checked directly. Every other triple has all its remaining vertices
in a single component, even when some boundary bits are zero.
Minimize the internal cost in each component and add the boundary
cost once. Minimizing over boundary assignments is exact.
Brute force takes $2^{|S|+K}N^{O(1)}$ time and polynomial space
by retaining just the current assignments and best value. Taking
$K=\lfloor\sqrt N\rfloor$ proves the time bound, handling small $N$
separately. Equivalently, bags consisting of $S$ plus one component
at a time give the same asymptotic upper bound on graph pathwidth.
The six-state reduction is optional and is not required for this bound.

## 4. Consequences and limitation

For fixed $K$, compute an upper bound on $f(N)$ by dropping all
constraints touching $S$ and solving the interior, allowing all of $S$
to be independent. Taking none of $S$ into the independent set gives
a lower bound with the same interior. Their difference is $|S|$.
Thus for any fixed additive density tolerance the construction gives
polynomial time in $N$, with a potentially enormous dependence on
the tolerance. Exact optimization still has to reconcile the common
boundary bits. Their fraction tends to zero as $K$ grows, but the
theorem supplies no practical small bound on their number and no
closed evaluation of the limiting density.
