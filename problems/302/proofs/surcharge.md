# The cost of choosing a cover of the new triples first

David Rosa · Erdős 302 · Developed with OpenAI Codex (GPT-6)

A reciprocal triple has distinct positive entries $x<y<z$ and
$1/x=1/y+1/z$. A cover meets every edge of the specified family.
Write $\tau$ for its minimum cardinality.

## 1. Two simultaneous minimizations

Let $A$ be the old triples, $B$ the new ones, $C=A\cup B$. For a
cover $S$ of $B$ let $A-S$ consist of the edges disjoint from $S$.
The least size of a cover of $C$ containing $S$ is exactly
$$
 |S|+\tau(A-S).
$$
Indeed, the residual edges avoid $S$, so their cover can be chosen
disjointly. Conversely any extension must cover them outside $S$.
Minimizing this expression over $S$ gives $\tau(C)$, since every
cover of $C$ is an admissible $S$.

For covers $S\subseteq W$ of $B,C$ respectively put
$b=|S|-\tau(B)$ and $w=|W|-\tau(C)$. We ask how small $w$ can be
under a budget on $b$. The two endpoints are
$$
 D=\min_{b=0}w,\qquad K=\min_{w=0} b.
$$
$D$ measures the loss forced by taking a minimum cover of the new
edges first. $K$ measures how many extra vertices must be allowed
in that first choice to attain a combined minimum. They vanish
together. Neither is an extra payment towards a density bound.

## 2. Exact tradeoff in a band of blocks

On $[1,N]$ let $H_p$ include triples whose entries after division
by their common gcd have no prime above $p$. Take $A=H_3$,
$C=H_5$ and $B=C\setminus A$. Partition by the part $d$ of each
integer remaining after stripping 2, 3 and 5. All vertices of an
edge have the same $d$. In each block divide by $d$ to obtain
5-smooth vertices through $h=\lfloor N/d\rfloor$. Keep the
primitive restrictions on edges, including all permitted common
scales. The three minima and the two excesses add across blocks.

**Theorem.** Restrict first to $d>N/384$. Form a list of unit
savings, one list per block, from the following table of prices.

| Heights inclusive | Prices |
|---|---|
|1–53|none|
|54–134|1|
|135–149|1, 1|
|150–159|1, 2|
|160–161|1, 3|
|162–179|4|
|180–191|1|
|192–199|1, 1|
|200–215|1, 2|
|216–239|2|
|240–299|1|
|300–323|1, 2|
|324–383|3|

For any nonnegative integer $L$, merge these lists in increasing
order, taking earlier entries within each block first on ties.
The exact minimum $w$ for $b\le L$ equals the length of the
merged list minus the length of its longest prefix of total price
at most $L$. The same expression is a lower bound for the full
families with no restriction on $d$.

**Proof.** In each block the [finite table](../code/surcharge.tsv)
gives the half-open height range, $\tau(B),\tau(C),D,K$, then the
numbers of minima for $B,C$. It gives $D=0,1,2$. When $D=1$ the
only possible improvement costs exactly $K$. When $D=2$, a saving
of one requires at least one unit of budget. For every such row
the sets in MID in [the checker](../code/surcharge.py) attain that
saving at cost one. A saving of two costs exactly $K$. Thus the
two successive prices are $1,K-1$ with $K\ge2$.
The prices do not decrease within a block. Every prefix is therefore
feasible and no other choice of as many units costs less. This
proves the formula. The omitted blocks contribute nonnegative excess
to both coordinates, proving the last assertion.

For verification, enumerate $x<h/2$, $x<y<2x$ and integral
$z=xy/(y-x)\le h$, then test smoothness and the primitive cutoff.
Only a largest entry can change a family. The 39 rows start at 6,
below which there are no edges. The [size solver](../code/nesting.py)
branches on the vertices of any edge. It can ignore degree-one
choices when a higher-degree vertex of that edge is available,
by substitution. An isolated edge costs one. The separate enumeration
of minima branches on including or excluding a highest-degree
vertex, dropping hit edges in the first branch and deleting the
vertex from edges in the second. It prunes a branch when a disjoint
packing exceeds the remaining budget or an exclusion empties an edge.
For $D$ extend each minimum of $B$ by section 1. For $K$ take each
minimum $W$ of $C$ and solve the family of intersections $e\cap W$
for $e\in B$. No intersection is empty.

The counts of prices $1,2,3,4$ divided by $N$ are respectively
$$
 \frac{661}{162000},\quad\frac{97}{243000},\quad
 \frac{29}{194400},\quad\frac1{6075}
$$
up to $O(1/N)$. A row $[l,r)$ contributes $(4/15)(1/l-1/r)$
per occurrence by counting $d$ coprime to 30 in $(N/r,N/l]$.
In particular for the **full** families
$$
 D\ge\frac{1553}{324000}N-O(1),\qquad
 K\ge\frac{1939}{324000}N-O(1).
$$
The first coefficient is the sum of the four counts and the
second weights each count by its price.

## 3. The unrestricted budget curve

There is also a convergent formula for all heights. Write $F_N(L)$
for the minimum $w$ for $b\le L$ without the band restriction.
Let $g_h(t)$ be the minimum of $w+tb$ on one block of height $h$.
Uniformly in integers $L\ge0$,
$$
 F_N(L)=N\sup_{t\ge0}\left\{
 \frac4{15}\sum_{h\ge1}\frac{g_h(t)}{h(h+1)}
 -t\frac{L}{N}\right\}+O(\log^6(2N)).
$$

To prove this, allow probability mixtures of the finitely many
attainable pairs in each block. Minimize total expected $w$ under
the expected budget. Linear programming duality gives the supremum
of $\sum_d g_{\lfloor N/d\rfloor}(t)-tL$ over $t\ge0$, with
$(d,30)=1$, $d\le N$. Indeed the multiplier for the budget is $t$,
and minimizing over each simplex gives its own minimum. At a vertex
there is at most one mixed block. Two mixed blocks would permit
nonzero two-sided perturbations preserving both simplex sums and
the single budget coordinate. Round the mixed block to a choice
with $b=0$. This stays feasible and loses at most $\Psi(N)$, the
number of 5-smooth integers through $N$.

Uniformly for $t\ge0$, $0\le g_h(t)\le\Psi(h)$ by taking $b=0$.
Here $\Psi(h)=O(\log^3(2h))$ by counting exponent triples.
Group heights up to $N$ into intervals of constancy separated by
5-smooth integers. There are at most $\Psi(N)$ intervals.
For each, replacing the number of roots $d$ by its density estimate
costs $O(1)$ in the count by periodicity. The resulting total error
is $O(\Psi(N)^2)$. The omitted series tail multiplied by $N$ costs
$O(\log^3(2N))$ by dyadic summation. These bounds are uniform in
the multiplier, hence survive taking the supremum. This establishes
the formula, which concerns the two primitive cutoffs only.

## 4. Explicit replacements in the stage graphs

Now use the [stage graphs](exchange.md#2-a-computable-upper-bound-for-a-net-increase)
with the largest prime tested on the full entries. The old graph at
the step adding 5 contains only 3-smooth entries. It excludes the
copies scaled by 5 that were allowed in $H_3$.

| Height | Added prime | Old minimum | New edges alone | Combined minimum | $D$ | $K$ |
|---|---:|---:|---:|---:|---:|---:|
|162|5|7|8|13|1|3|
|175|7|13|10|19|2|2|

At 162 start from $\{6,12,16,36,54,72,96\}$, remove 36 and add
$\{20,30,40,48,90,108,150\}$. The vertex 30 hits nine new triples
missed by the starting cover. At 175 start from
$\{6,12,18,20,30,40,48,54,72,90,96,108,150\}$, remove 96 and add
$\{14,24,28,56,60,63,70\}$. Each addition hits at least three new
triples missed before the exchange. These incidence counts can
overlap. In both cases the net cost is six. At 175 an intermediate
choice of eleven new-cover vertices extends to size twenty.
The checker verifies each set and both endpoints by enumeration.

Run from the problem directory with Python 3.10 or later.

~~~sh
python3 code/surcharge.py
~~~

For the application to larger graphs see [the projection experiment](rotation.md).
