# How often must a minimum cover meet the crossing products?

David Rosa · Erdős 302 · Developed with OpenAI Codex (GPT-6)

Let $f(N)$ be the largest size of a subset of $[1,N]$ containing
no distinct $a<b<c$ with $1/a=1/b+1/c$. A cover meets every
such triple. Write $T_p(h)$ for the minimum cover size through
height $h$ on integers with no prime factor exceeding $p$.

## 1. An unconditional bound at height 1680

Let $A$ be the triples at prime 37, and $B$ the additional
triples at 41, 43 and 47. As in the
[three-layer example](removal.md#1-an-unconditional-example), the
minimum cover of $B$ alone costs 48. Let $P$ consist of the 44
distinct products $v(p-v)$ for $p$ in those three layers and
$p/2<v\le 1680/p$. Every minimum cover of $A$ contains **at least
eight** elements of $P$. Furthermore,
$$
 T_{47}(1680)-T_{37}(1680)\le 33.
$$

Here is a proof with [integer witnesses](../code/minimum_example.tsv).
The first three lines are covers of $A$, $A\cup B$ and $B$, of sizes
209, 226 and 48 respectively. Call the third cover $S$. Its
intersection $G$ with the vertices incident to $A$ consists of
35 products in $P$.

Take any minimum old cover $C$ and put $t=|C|\le 209$.
For vertex sets $D$ let $b_D$ be a certified lower bound on
the number of hits in $D$. We use 1 for an old triple and 2
if the old triples contained in $D$ form a nonempty family with
empty common intersection. The second test is valid because
a single hit would have to belong to every one of those triples.

For each row of the table the certificate gives positive integer
weights $w_D$. Their total at each vertex $v$ is at most
$10^7+s\mathbf{1}_{v\in F}$. Summing the hit requirements gives
$$
 10^7t+s|C\cap F| \ge  L=\sum_D w_D b_D.
$$
The last column is $L-10^7t_0-sk$. Its strict positivity rules
out $t\le t_0$ and $|C\cap F|\le k$ simultaneously.

| $F$ | $t_0$ | $k$ | $s$ | $L$ | Excess |
|---|---:|---:|---:|---:|---:|
| $P$ |209|7|40665295|2392519672|17862607|
| $G$ |209|5|45025490|2323208168|8080718|
| $G$ |190|12|17319456|2109142254|1308782|
| $G$ |192|14|9952085|2059377533|48343|

The first row proves the eight-product claim. The middle rows
show what single triples alone can certify with these weights.
The last row uses the two-hit sets as well. If $t\le 192$, it
forces $|C\cap S|\ge 15$, so $C\cup S$ costs at most $t+33$. If $t\ge 193$,
the explicit 226-cover costs at most $t+33$. This second case
allows replacement of the old cover. The conclusion concerns
the difference of the minima.

The [checker](../code/minimum_check.py) enumerates 1,767 old
and 95 new triples directly. Each weight block starts with the
row count and surcharge. In the first three blocks each row is
a triple followed by its weight. In the last block the weight
comes first followed by the vertices of the set. All claims in
this section are independent of earlier rank tables.

## 2. Lower bounds from overlaps

Here we assume the [previous rank profile](removal.md#3-application-and-limitation)
$U$ is valid. Write $V$ for the incident vertices at stage $p$
and height $h$. A minimum cover $C$ lies in $V$. If $S$ covers
all triples added from $p$ through a later stage $q$, then
$$
 |C\cap (V\setminus S)|=|C\cup S|-|S|\ge U_q(h)-|S|.
$$
Keeping the set on the left allows us to combine different
choices of $S$ with old triple constraints. Each old triple
requires a hit. Each smaller prime prefix or earlier height
requires its rank lower bound on its incident vertices, hence
also on any superset in $V$. Assign nonnegative integer weights
to these constraints and take the ceiling of the weighted sum of
requirements divided by the largest load on any vertex.

The [41 certificates](../code/minimum.tsv) are at primes 37,
41 and 43 and heights from 1540 through 1680. For example, at
prime 37 and height 1680 the bound rises from 185 to 188. This
is a separate computation from section 1. The certificate headers
give prime, height, rank, row count and load bound. Each row gives
weight, type and arguments. Type t specifies a triple, s a later
prime and extension cover, p a prime prefix and h a height.
The optional d rule uses the scaled copy of a smaller height
divisible by a given prime and has zero occurrences here.
The [79 rank inputs](../code/minimum_inputs.tsv) are extracted
before applying any of the new bounds.

## 3. How much could exact small ranks contribute?

Allow **any** additional valid lower rank bounds at every prime
stage from 37 through 5003 at all heights $1\le h\le 1781$. Keep the
earlier inputs fixed and replay the same forward rules. Let
$T(h)=h-f(h)$ from the pinned finite table. For each stage grant
the optimistic value
$$
 M_p(h)=T(h)-\sum_{\ell >p,\ \ell ^2>h} T(\lfloor h/\ell \rfloor)
$$
where the sum is over primes. Indeed, the unrestricted graph
contains the old graph and the copies scaled by $\ell$. The copies
are mutually disjoint since two such primes have product above
$h$. They are disjoint from the old graph as well. This gives
$T_p(h)\le M_p(h)$. The comparison grants 2,707 strict increases,
918 at prime 37, 832 at 41, 606 at 43 and 351 at 47.

Merge these values with the previous anchors by maximum.
The forward recurrence is monotone in the anchors. Ordinary
splits add two ranks, and the joint transfer expands as a maximum
of earlier ranks plus scaled ranks and fixed crossing credits.
The integrated corrections at individual primes may decrease.
To compare their weighted totals, extend both profiles above
the cutoff $X=63,000,000$ by the ordinary split equality. This
preserves the ordering. With $I(g)=\sum_{h\ge 1}g(h)/(h(h+1))$,
scaling the argument by a prime with downward rounding divides
$I$ by that prime. The integrals are finite by expanding the
finite-support corrections with a geometric series at each prime.
The [prime-stage identity](crossings.md#3-an-unconditional-difference-of-densities)
therefore telescopes the total to the integral of the final
profile times the positive prime product. This proves monotonicity
of the total. Allow $670X/10^{24}$ for downward rounding of the
optimistic table before converting it to a limitation.

With the [optimistic table](../code/minimum_limit.tsv) and the
same [exterior credits](sweep.md#5-result-and-remaining-obstacle),
the resulting method floor is **0.828104221759140**. Thus even
exact rank information throughout this range alone cannot give
0.827495987423160 by this forward calculation. This limitation
does not apply to a new reverse pass, larger heights or new
transfer rules, and implies no lower bound for the true density.

Using only the 41 verified increases and merging by pointwise
maximum with the previous anchors gives the
[actual table](../code/minimum_return.tsv). The internal floor
is 0.171636751468251. The conditional ceiling improves from
0.828123190544019 to **0.828123184947823**, a gain of at least
0.005596153 per million after rounding allowances. Repeating
the reverse pass with the existing prices raised no sample.

## 4. Replay

From the problem directory with assertions enabled run

~~~sh
python3 code/minimum_check.py
python3 code/minimum_replay.py --table
~~~

The first command checks the unconditional example. The second
also verifies every weighted certificate against the stored
rank inputs and integrates the saved tables. To regenerate the
inputs and tables, use the [full shared-product command](shared.md#5-reproduction)
at this revision with minimum_replay.py in place of shared_replay.py.
This also checks the previous deletion stage. The new stages
were executed with saved intermediate files. The full historical
reconstruction was not repeated.

The optional [search script](../code/minimum_search.py) takes the
binary profile after the deletion stage and the arguments
1680 1530 -10 to search the reported range. It uses NumPy and
SciPy. The search solves a fractional cover problem and seeks a
new extension cover of small cost when a point already covered
to extent $x$ costs $1-x$. It adds the resulting constraint and
repeats. Neither solver optimality nor reproducibility of the
choice among alternative optima is needed for verification.
