# Removing vertices when shared products are available in Erdős 302

David Rosa · Developed with OpenAI Codex (GPT-6)

Let $f(N)$ be the largest size of a subset of $[1,N]$ containing no
distinct $a<b<c$ with $1/a=1/b+1/c$. For a family of triples $A$
write $\tau(A)$ for the minimum size of a set hitting every triple.
At height $h<P^2$ take $A$ to consist of the reciprocal triples
through $h$ with all prime factors below $P$. Add the triples $B$
whose largest prime factor is in the consecutive block $[P,Q]$.
We need an upper bound on the **net price**
$\tau(A\cup B)-\tau(A)$ to propagate a lower rank backwards.

## 1. An unconditional example

At height 1680 with primes 41, 43 and 47 the individual new
layers have cover numbers 20, 18 and 13. Together they cost
exactly 48. The net price is **at most 47**.

Here is a finite proof with a [short exhaustive check](../code/removal_small.py).
By the [prime layer decomposition](shared.md#1-an-exact-saving-where-the-previous-ranks-were-tight),
layer $p$ consists of scaled triples on $p[1,\lfloor h/p\rfloor]$
and crossings $\{v(p-v),p(p-v),pv\}$ for $p/2<v\le h/p$.
Only the products can be shared. The repeated products are
330, 390, 420, 442 and 462. Enumerate the 32 subsets of these
products. Pay for the chosen ones, remove crossings hit by them
and reduce every remaining crossing to its pair of multiples.
This is exact after minimization since an unshared product hits
only one crossing and can be replaced by either multiple. For
individual prices every product is unshared within its layer.
Solve each residual family by branching on every possible hit
of one edge, charging one and removing all edges hit. The empty
family costs zero and disjoint edges cost their count.

The minimum sum including the selected products is 48. It is
still 48 when we pay for 390, 420, 442 and the three products
$T=\{180,288,480\}$ and complete with multiples. The residual
costs are 16, 15 and 11. Since $1/180=1/288+1/480$, every
old cover already contains a point of $T$. Union with that
48-cover proves the stated inequality.

## 2. Simultaneous deletions with a choice of replacement

Fix a cover $S$ of $B$ of size $n$. Choose $k$ disjoint old
edges. For each endpoint $y$ of each chosen edge, permit a
separate choice of either keeping $S$ or replacing a multiple
$r$ of a block prime in $S$ by an old vertex $z$. Require that

* the resulting set covers $B$ and every edge of $A$ containing $y$,
* between distinct chosen edges, no two possible displaced points
  coincide or occur together in an edge of $B$.

Then the net price is at most $n-k$. Indeed, take a minimum old
cover $C$. Choose one point of $C$ on each chosen edge and
delete these $k$ distinct points. Apply their corresponding
choices simultaneously to $S$. An old edge affected by deletion
remains covered because no displaced multiple belongs to an old
edge. A new edge loses at most one original hit and the individual
test guarantees coverage after that change. Union with what
remains of $C$ proves the bound, even if some deleted points are
added back. In fact the extension works for every old cover.

The [certificate](../code/removal.tsv) lists a one-based row of
[shared.tsv](../code/shared.tsv), an upper height $H$, a preferred
product $x$, and three endpoint and pivot pairs $(y,r_y)$ in
increasing endpoint order. Zero means no proposed pivot. For
each endpoint try keeping $S$, then introducing $y$, then $x$
by displacing the corresponding pivot. An identity move is
allowed. Use the first successful choice. The price applies from
the largest endpoint through $H$. All new edges through $H$
are covered initially by the quotient check and [shared_check.py](../code/shared_check.py).
At a lower height discard excess points after the changes.
Extending the discount below the old edge would be unjustified.

The [verifier](../code/removal.py) checks all new edges incident
to a displaced multiple using the scaled triples and the unique
possible crossing. For old incidences of $y$ it enumerates all
divisors $d<y$ of $y^2$. If $y$ is smallest, the other entries
are $y+d,y+y^2/d$. Otherwise they are $y-d,y^2/d-y$, by solving
the equation. Filter for strict order, height and prime factors.
For simultaneous moves the verifier excludes conflicts on scaled
triples and complementary pairs. It processes each cover in
decreasing order of $H$, keeping compatible disjoint edges and
intersecting intervals. It also emits each single discount.
The search in [removal.cpp](../code/removal.cpp) uses a heuristic
margin of twelve ranks. No completeness of that search is assumed.

## 3. Application and limitation

Assume the same imported rank inputs, exterior credits and
[accounting as before](shared.md#4-numerical-application). Start
from the shared-product profile. The 10,322 verified rows yield
14,711 distinct interval prices. Insert these after taking suffix
minima of ordinary prices, applying each discount only on its
closed interval. The [reverse pass](../code/removal_anchors.tsv)
raises 5,199 regular samples. Merge the improved anchors with all
earlier anchors by pointwise maximum. Replaying the same forward
rules on the carried trace gives the [integrated corrections](../code/removal_return.tsv).
Their prime-weighted internal floor is 0.171636745872055.
Adding the same four exterior credits gives a conditional upper
ceiling of **0.828123190544019**, an improvement of at least
0.014297653 per million over 0.828123204841715. Running the
reverse calculation again with these prices raised no sample.

How much could better selection of the recorded deletions earn?
For each of the 6,729 original witnesses of size $n$, let $b$
count its rows in removal.tsv. Give that witness the price
$n-\max(4,b)$ at every earlier sample through its original right
endpoint. This grants all its recorded rows simultaneously even
if they conflict or are absent, with a minimum allowance of four
deletions. These are comparison prices only. They dominate in
the optimistic direction every selection of those rows and also
any alternative saving of up to four per witness.

Keep the earlier arcs fixed. Subtracting smaller prices can only
increase the descending maxima. The [running maximum comparison](reproject.md#2-a-bound-before-recomputing-the-forward-closure)
applied to the resulting 9,389 increases gives an
[upper gain](../code/removal_limit.tsv) of 508.811829928 per million.
Subtract this and the interval rounding allowance of
$670\cdot63000000/10^{24}$ from the previous unrounded ceiling.
Rounding down gives **0.827614393011743**. Thus even this relaxation
cannot reach 0.827495987423160 in one reverse and forward pass.
This leaves open other covers, larger discounts and iteration of
the hypothetical rules. The result gives no lower bound on the
true extremal density.

## 4. Reproduction

From the problem directory with assertions enabled run

~~~sh
python3 code/removal_replay.py --table
~~~

This checks the exact example, underlying covers, deletion
certificates and arithmetic on saved tables. To regenerate the
tables follow the [full shared-product instructions](shared.md#5-reproduction)
at this revision, replacing shared_replay.py with removal_replay.py
in the long command and compiling joinpass.cpp afresh. For the
optional search, compile removal.cpp with the same flags and give
it the shared binary rank samples as its sole argument and shared.tsv
on standard input. The output is removal.tsv. Its validator uses
divisors independently of the search's primitive parametrization.

The new stages were run using saved upstream intermediates. We
did not repeat the entire upstream reconstruction or independently
certify its imported hypotheses.
