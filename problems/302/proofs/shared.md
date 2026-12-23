# Shared products break a fixed point in Erdős 302

David Rosa · Developed with OpenAI Codex (GPT-6)

Write $f(N)$ for the maximum size of a subset of $[1,N]$ containing
no distinct $a<b<c$ with $1/a=1/b+1/c$. A cover hits every such
triple. The price of a block of consecutive prime additions is the
minimum cost of covering just its new edges. An upper bound for
this price can be subtracted from the rank after the additions to
give a lower bound before them.

## 1. An exact saving where the previous ranks were tight

For $1312\le h\le1332$ the two prime layers 41 and 43 cost 13
and 11 separately, and **23 together**. These are exact prices
independent of the imported data.

Use the [first crossing interval reduction](reproject.md#where-separate-pair-prices-lose-an-omission).
For clarity, let $P$ be the first added prime and $h<P^2$. The new
edges in layer $p$ are copies multiplied by $p$ of unrestricted
triples through $m_p=\lfloor h/p\rfloor$, together with
$$
 \{v(p-v),\,p(p-v),\,pv\},\qquad p/2<v\le m_p.
$$
Indeed, the primitive description $d(uv,u(u+v),v(u+v))$ with
coprime $u<v$ forces $v<P$. On a crossing $u+v=p$, and $d=1$
since $2pv>p^2$. The two multiples belong only to their own
prime layer, whereas the product can occur in other layers.
All the scaled layers are disjoint, and the product vertices
are outside them since both factors are less than $P$.

Here $m_{41}=32$ and $m_{43}=30$. There are twelve and nine
crossings respectively, with two repeated products,
$$
 390=15\cdot26=13\cdot30,\qquad
 420=20\cdot21=15\cdot28.
$$
Within a layer the crossings are disjoint. The 19 product groups
have disjoint supports. In the 41-layer, the normalized triple
$(2,3,6)$ lies below all pair endpoints. In the 43-layer the three
normalized triples $(2,3,6),(3,4,12),(4,6,12)$ also lie below the
pairs and have empty common intersection. They cost at least two.
This proves individual lower bounds 13 and 11 and a joint bound 22.

Equality at 22 would require just one hit per product group, in
particular selecting 420. Thus neither 20 nor 21 in the normalized
41-layer is selected. Its only selected vertex below the pairs
belongs to $\{2,3,6\}$. This misses $(4,5,20)$, a contradiction.
A cover attaining 23 is
$$
 \{390\}\cup
 41\{6,12,16,18,19,20,24,27,28,30,31,32\}
 \cup43\{3,6,14,15,20,21,24,25,26,27\}.
$$
Counting 390 once in each separate layer attains both individual
bounds. [Direct enumeration](../code/shared_check.py) checks the
prices by exhaustive branching. At the regular sample 1330 the
[previous calculation](reproject.md) has ranks 152, 165, 176 at
37, 41, 43. The new block therefore lifts the rank at 37 to 153.

## 2. A certificate search

Retain the [earlier numerical assumptions](sweep.md#3-two-sweeps-with-reverse-updates),
including the finite ranks, profiles and exterior packing hypotheses.
Let $U$ denote the previous all-source profiles in stage order
$3,2,5,7,\ldots,5003$. At each regular sample test consecutive
blocks $P,\ldots,Q$ of at least two primes between 5 and 719,
with $Q(Q+1)/2\le h<P^2$. Require a shared product.
For each layer the normalized triples through $p-m_p-1$ are
disjoint from the pairs. Thus a price lower bound is the number
of distinct products plus the sum of the unrestricted cover
numbers at these smaller heights. Reject if this already reaches
the difference of the two endpoint profiles.

[The search](../code/shared.cpp) tests 56994 remaining cases. It
represents each unshared product by its pair alone, since a
selected unique product can be replaced by a pair endpoint. It
keeps one common variable for each shared product. Starting from
the empty set, add a vertex of a missed edge, usually maximizing
new hits. When over budget remove a sampled vertex with small
loss. Retain covers strictly cheaper than the previous profile
difference which use at least one shared product. The search is
heuristic. Only the verified witnesses are needed for the gain.

The [6729 rows](../code/shared.tsv) give $P,Q,h$, cover size and
the original integers selected. The [first check](../code/shared_check.py)
uses the reduction of section 1. The [second](../code/shared_audit.cpp)
enumerates the original triples by coprime parameters and scales,
checking 5849101 edge incidences. Each witness works through
$$
 b=\min\{P^2-1,\ \min_{P\le p\le Q,\ p\ {\rm prime}}
                 p(\lfloor h/p\rfloor+1)-1\}
$$
where the final subtraction in the inner expression applies to
the entire multiple. The quotients are unchanged through $b$.
At earlier heights edge lists are nested, so the same price works
even if some chosen integers must be discarded for exceeding
the height. Take suffix minima at the regular samples.

## 3. What even optimal block prices could earn in one pass

For this comparison allow **every** consecutive block between
5 and 719 with $h<P^2$, even singletons, at the same regular
samples. Allow its exact minimum cover price on the new edges.
Retain all earlier reverse arcs. These prices concern new edges
alone. A net bound obtained by removing vertices from an earlier
cover need not be subject to this limitation.

Construct a lower price by going through the active layers in
increasing order. Keep a set of reserved products, initially
empty. Let $t(m)=m-f(m)$ and let $e$ count products in the
current layer which are still unreserved. Charge the larger of
$$
 t(m_p),\qquad t(p-m_p-1)+e .
$$
If the second wins strictly, reserve those products. The first
choice counts only divisible triples. The second counts small
divisible triples and one disjoint crossing per fresh product.
Choices in different layers use disjoint vertices. This proves
the lower price without any assumption of optimal greedy choices.
The pinned finite table suffices for all arguments of $t$.
Trailing layers with $p(p+1)/2>h$ have only divisible triples,
disjoint from the rest of the block. The existing exact singleton
rule accounts for them, leaving an active prefix or the empty
block. This explains the range in [the comparison code](../code/product_relax.hpp).

Subtracting lower prices can only increase the reverse outputs,
since the reverse calculation takes maxima and subtracts costs.
Use these outputs **only for an upper comparison**. Apply the
[running maximum bound](reproject.md#2-a-bound-before-recomputing-the-forward-closure)
to their surplus over $U$. Its proof needs only domination of the
actual anchors. It permits ordinary splits, the earlier joint
crossing transfers and monotonicity in the forward pass.
The [comparison table](../code/shared_limit.tsv) gives a gain
cap of **461.870354031 per million**. Subtract this cap and the
rounding allowance $670\cdot63000000/10^{24}$ from the previous
unrounded ceiling and round down. No such single reverse and
forward pass can give a ceiling below **0.827661353623780**.
This exceeds 0.827495987423160. The comparison does not cover
repeated use of hypothetical optimal prices.

## 4. Numerical application

With the actual [verified prices](../code/shared.tsv), run the
[descending calculation](../code/joinpass.cpp) on $U$ on the same
69214 regular samples. Its [output](../code/shared_anchors.tsv)
contains 8176 strict increases with maximum 22. Of these, 4634
can be improved by paths starting at 5003 alone. The
[running maximum bound](../code/shared_gain.tsv) is 169.114447388
per million. These figures are before integration. Overlap with
payments at other stages prevents adding the raw gains.

Merge the new all-source anchors with the previous all-source
anchors by taking pointwise maxima. Replay from the same carried
trace using [the previous forward rules](reproject.md#4-checking-the-profiles-and-the-forward-gain)
including the original 89820 crossing samples. This is equivalent
to starting from $U$. The new replay dominates the old one by
monotonicity, and the old one already dominates its own inputs.
The [new table](../code/shared_return.tsv) gives prime, carried
correction and updated correction. Each correction is integrated
in units of $10^{-24}$, rounding down per constant interval.
Combine using the prime weights and the four disjoint exterior
credits of [the earlier accounting](sweep.md#5-result-and-remaining-obstacle).

| Prices | Internal floor | Conditional upper ceiling |
|---|---:|---:|
| Previous | 0.171636712438220 | 0.828123223977854 |
| With shared products | 0.171636731574359 | **0.828123204841715** |

Allowing $670X/10^{24}$ for the difference of the downward rounding
errors gives a gain of at least **0.019136097 per million**.
The ceiling still exceeds the target by 627.217418555 per million.
This improves the separate reconstruction only. The conditional
[calculation using the inherited coefficient](frontier.md) still
gives a smaller ceiling.

**New fixed point.** Repeating the reverse pass gives no further
increase. In addition to rechecking the previous 1314 arcs at all
69214 regular samples, we checked the 406 new block intervals at
2451887 applicable samples. For each witness ending at $b$ the
largest rank difference up to $b$ is at most its price. Thus every
specified reverse rule fixes the updated ranks. They also satisfy
the forward rules by construction. Since the rules are monotone,
any interleaving starting from the previous ranks stays below
these updated ranks. One reverse and one forward pass attain them.
This is a limitation for the actual witnesses, grids and rules,
distinct from the single-pass comparison in section 3.

## 5. Reproduction

From the problem directory with assertions enabled, Python 3.10+
and C++17 with 128-bit integer support, run

~~~sh
python3 code/shared_replay.py --table
~~~

This verifies all joint covers and checks arithmetic on the saved tables. Full reconstruction
requires the [earlier inputs and frontier binary](overlap.md#5-replaying-the-reconstruction).

~~~sh
for x in bands band_check trace surplus return slack shared_audit prices sweep project joint joinpass exchange release check_release; do
    c++ -O3 -std=c++17 code/$x.cpp -o /tmp/$x-302
done
python3 code/shared_replay.py /tmp/bands-302 /tmp/band_check-302 /tmp/trace-302 /tmp/surplus-302 /tmp/return-302 /tmp/slack-302 /tmp/shared_audit-302 /tmp/prices-302 /tmp/sweep-302 /tmp/project-302 /tmp/joint-302 /tmp/joinpass-302 /tmp/frontier302 inputs302 inputs302/koch.zip inputs302/mass.cells.xz /tmp/exchange-302 /tmp/release-302 /tmp/check_release-302
~~~

The new stages were executed separately with saved intermediate
files. The original prices reproduced the previous projected
anchors byte for byte. The numerical ceiling still assumes the
earlier imported rank data and exterior hypotheses.

For the optional search compile code/shared.cpp the same way.
Use the previous all-source binary rank samples, the pinned
two-column finite table and a search budget of 1200. The short
check is independent of the random choices. The long replay
checks both sets of anchors and the profile comparison using
the saved witnesses, without requiring the random search.
