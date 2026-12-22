# How much can interval averaging prove for Erdős 1186?

David Rosa · 22 December 2026

## Result

Write $A(n;k)$ for the minimum number of monochromatic $k$-term
arithmetic progressions in a two-coloring of $[n]$, counting each start
and positive step once. Put $\delta_k=\liminf_{n\to\infty} A(n;k)/n^2$.
For integers $m\ge k\ge3$ let $J=\lfloor(m-1)/(k-1)\rfloor$.

**Theorem 1.** Uniformly as $J\to\infty$,

$$
\delta_k\ \ge\ \left(C e^{-\gamma}-o(1)\right)
\frac{A(m;k)}{2(m-1)(m-k+1)\log J},
$$

where $\gamma$ is Euler's constant and

$$
C=\frac{15}{8}-\frac{\log(3/2)}4-\frac{\log(4/3)}8+
\sum_{i=2}^{\infty}\frac{\log(1+1/i)}{i+1}.
$$

In particular $C\approx2.1796$ and $Ce^{-\gamma}\approx1.2238$.
Take $m=W_2(k)$,
the first length with $A(m;k)>0$, and replace $A(m;k)$ by one.
Here $J\to\infty$ already follows by coloring $[\lfloor 2^{k/3}\rfloor]$
randomly and applying a union bound.

**Theorem 2.** Give arbitrary nonnegative weights to the $m$-term
progressions in $[n]$ (hosts), with total weight at most one through each
$k$-term progression. The limsup as $n\to\infty$ of the maximum total
weight divided by $n^2$ is

$$
\Theta\left(\frac{1}{m^2\log J}\right)
$$

as $J\to\infty$, with absolute constants. Thus Theorem 1 attains the
right order for the multiplier of $A(m;k)$ obtainable by this method.
The theorem allows dependence on the start as well as the step. It
does not limit methods that use more information about the coloring.

We first take $n\to\infty$ for fixed $m,k$. Our analytic inputs are
Mertens' prime sum and product theorems and the elementary prime counting
upper bound $\pi(x)\ll x/\log x$.

## 1. A weighted packing of steps

Let $X=(n-1)/(m-1)$ and $R=\log J$. We work with sufficiently large $J$.
Only use host steps $t\in[X/R,X]$. Let $S(t)$ denote the set of primes
at most $J$ dividing $t$. Retain steps meeting these conditions.

1. Every prime of $S(t)$ occurs to exponent one and exceeds $J^{1/4}R^{10}$.
   None lies in $[J^{1/i}R^{-10},J^{1/i}R^{10}]$ for $i=2,3$.
2. Products of distinct subsets of $S(t)$ differ by a factor greater than
   $R^5$, including comparisons with the empty product.

Use the following weights $w(t)$, assigning zero to discarded steps.

| Class | Least prime in $S(t)$ | Weight |
| --- | --- | --- |
| 0 | Empty set | $1$ |
| 1 | Above $J^{1/2}$ | $1/2$ |
| 2 | Between $J^{1/3}$ and $J^{1/2}$ | $1/4$ |
| 3 | Between $J^{1/4}$ and $J^{1/3}$ | $1/8$ |

**Packing lemma.** For every positive integer $d$,

$$
\sum_{j\le J,\ j\mid d}w(d/j)\le1.
$$

Consider the distinct retained steps in this sum. Each divides their
least common multiple $M$, which itself divides $d$. Thus $M/t\le J$
for each. All steps have the same part supported on primes greater than
$J$ since $d/t\le J$. The remaining part of $M$ is squarefree.
A class 0 step cannot coexist with another step since their ratio
would exceed $R$.

Choose an anchor $t$ of smallest class number present. Let $P$ be the
prime set of $M/t$. It has at most three elements. A competing step is

$$
t'=t\,\frac{\prod_{p\in Y}p}{\prod_{b\in B}b},\qquad
Y\subseteq P,\quad B\subseteq S(t).
$$

For each $Y$ there is at most one step, by separation in the anchor and
$t'/t\in[1/R,R]$. The empty choice gives the anchor. Any nonempty choice
must drop at least one anchor prime. In particular, a singleton gain
from a strictly smaller size range than the anchor minimum is impossible,
by the excluded neighborhoods around the thresholds.

We will use the following observation. A possible singleton gain $p$
must replace just one prime $b$ if the anchor is class 1, or if it is
class 2 and $p<J^{1/2}$. Indeed two dropped primes would have product
too large even allowing the factor $R$. In either case $b/p\in[1/R,R]$.
Any step gaining $p$ must drop $b$, since retaining both violates its
own separation. If several such matched primes are gained together,
their partners must be distinct, since two gains with the same partner
would be within a factor $R^2$. Consequently a gain consisting of one
or two such matched primes and one extra prime from a strictly smaller
range than the anchor minimum is impossible. After canceling the matched
pairs, the extra prime would have to be within a factor $R^3$ of a
product of remaining anchor primes, even allowing the empty product.

* **Anchor in class 3.** At most eight choices, each of weight $1/8$.
* **Anchor in class 2.** For $|P|\le2$ there are at most four choices,
  each of weight at most $1/4$. For $|P|=3$ none exceeds $J^{1/2}$
  and at most two exceed $J^{1/3}$, since their product is at most $J$.
  Call those above $J^{1/3}$ medium and the others small.
  With at most one medium prime there are at most two class 2 steps
  and at most six steps total, since at least two singleton gains are
  impossible. With two medium primes let $b$ count class 2 steps.
  There are at most three class 3 steps, since they must gain the small
  prime together with a nonempty subset of the two medium ones.
  For $b\le2$ this suffices. For $b=3$ at least one medium singleton
  occurs, excluding its combination with the small prime by the
  observation. For $b=4$ both singletons occur and all three combinations
  are excluded. In every case the total weight is at most one.
* **Anchor in class 1.** A nonempty gain must have product above
  $J^{1/2}$ to replace an anchor prime. At most four subsets of $P$
  qualify, since complementary subsets cannot both qualify.
  If a singleton qualifies and occurs, there is at most one other prime
  in $P$ and it is below $J^{1/2}$. The observation excludes gaining
  both, so there are at most two steps. Without an occurring singleton,
  all competitors have class at least 2, and at most one has class 2
  since at most two primes of $P$ exceed $J^{1/3}$ and at most one
  exceeds $J^{1/2}$. There cannot be four competitors. Otherwise all
  three pairs and the triple of $P=\{p,q,r\}$ occur. Each gain drops
  just one prime since two anchor primes have product greater than $JR$.
  The partners of $pq,pr,pqr$ are distinct, since the ratios of these
  products exceed $R^2$ in one direction or the other (for $pq,pr$
  use separation of $q,r$ in the triple step). The step gaining $pr$
  therefore retains the partners of $pq$ and $pqr$. The former times
  $r$ is within a factor $R^2$ of the latter, contradicting separation
  in this step. Thus the total is at most $1/2+1/4+2/8$.

This proves the lemma.

## 2. Density and comparison

Ignoring the restriction on the size of $t$ for the moment, the weights
are periodic since the tests use only divisibility by $p$ and $p^2$
for each prime $p\le J$. For $i=1,2,3,4$ the density of integers free of primes
at most $J^{1/i}$ is $(i e^{-\gamma}+o(1))/\log J$. Thus before imposing
the extra exclusions, each class has density
$(e^{-\gamma}+o(1))/\log J$.

Here are details that the exclusions cost $o(1/\log J)$. Condition on
no prime up to $J^{1/4}$, under natural density. Divisibility by primes
in the remaining range is independent with probabilities $1/p$ by the
Chinese remainder theorem. The sum of their reciprocals is bounded.
The chance of a square factor from this range tends to zero by summing
$1/p^2$. The excluded threshold intervals have reciprocal sum $o(1)$
by Mertens' theorem. The number of selected primes has bounded expectation,
so for any fixed $B$ the chance of more than $B$ is $O(1/B)$.
For at most $B$ primes, cancel common factors from any two offending
products. Fix all except one prime of their symmetric difference.
That prime is restricted to an interval of multiplicative width $R^{10}$
inside $[J^{1/4},J]$, whose reciprocal sum is uniformly $o(1)$, again
by Mertens' theorem. Summing over the other primes costs only a bounded
factor for fixed $B$, by independence and the bounded reciprocal sum.
Let $B$ tend to infinity after $J$. This proves the claimed loss.

This gives mean weight $(15e^{-\gamma}/8+o(1))/\log J$ before
cutting off small steps. We can do better on steps with a single
prime in $S(t)$ below $J^{1/2}$.

**Singleton improvement.** Fix an integer $b\ge3$. Replace all the
rules for steps with a single prime $p$ below $J^{1/2}$ in $S(t)$
(that is, $S(t)=\{p\}$) by the following rule. Retain exponent one
and the same step cutoff. For $2\le i\le b$ give weight $1/(i+1)$ if

$$
J^{1/(i+1)}R^{10}<p<J^{1/i}R^{-10},
$$

and zero otherwise. All other steps keep the earlier rule.

In a packing constraint the part of a step supported on primes at most
$J$ varies by at most a factor $R$ since the remaining part is common.
Hence an improved singleton cannot occur with a class 0 step, a large
singleton, or a step with two or more such prime factors (the latter
has product above $J^{1/2}$). It also cannot occur with another singleton
from a different displayed interval. If there are $s$ distinct steps from
interval $i$, then $M/t$ contains the other $s-1$ distinct primes. Since
$M/t\le J$, we have $s\le i+1$. Thus the packing lemma still holds.

Relative to class 0 density, the density of squarefree-at-$p$ singleton
steps in interval $i$ is exactly $\sum_p1/p$ over that interval, since
$(1/p-1/p^2)/(1-1/p)=1/p$. This tends to $\log(1+1/i)$.
The original rules included only intervals 2 and 3 of these singleton
steps, up to negligible boundary terms, with weights $1/4$ and $1/8$.
The new mean is therefore $(C_b e^{-\gamma}+o(1))/\log J$, with $C_b$
the truncation of $C$ at $b$.

Give each host of step $t$ weight
$w(t)/(m-k+1)$. A fixed $k$-term progression of step $d$ lies in at
most $m-(k-1)j$ hosts of step $d/j$. The packing lemma gives capacity
one. Summing over hosts with their $n-(m-1)t$ possible starts, periodic
averaging multiplies the mean by
$(1-1/R)^2/(2(m-1)(m-k+1))$ after dividing by $n^2$ and taking the limit.
Every host contains at least $A(m;k)$ monochromatic progressions. First take
$J\to\infty$ for each fixed $b$, then let $b\to\infty$. This proves
Theorem 1 and the lower side of Theorem 2.

For comparison, §6 of [our earlier note](bound.md) used only class 0.
A stronger comparison is the unweighted-relative-step case of
[Dano's Theorem 2.7a](https://github.com/DanoTom/erdosexploration1/blob/main/DRAFT_PROOF.md).
That program uses weights $v(u)$ on integers supported on primes up to
$J$, with constraints

$$
\sum_{j\mid s,\ j\le J}(m-(k-1)j)v(s/j)\le1
$$

for every such $s$. Multiply by $1/s$ and sum. Its mean host weight
$\prod_{p\le J}(1-1/p)\sum_u v(u)/u$ is at most

$$
\left(\sum_{j\le J}(m-(k-1)j)/j\right)^{-1}
=\frac{1+o(1)}{m\log J}.
$$

Our coefficient $Ce^{-\gamma}>1.22$ exceeds this ceiling because
the cutoff depends on $n$. This comparison does not address color-sensitive
weights on relative steps. The packing lemma would fail without the cutoff.

## 3. Upper bound for all host weights

For a fixed step $t$ let $T(t)$ be the sum of the weights over starts.
For $d\ge1$, summing the capacity constraints over all short progressions
of step $d$ gives

$$
\sum_{j\mid d,\ j\le J}(m-(k-1)j)T(d/j)\le n.
$$

Put $K=\lfloor J/2\rfloor$ and $f(t)=mT(t)/(2n)$, supported on $t\le X$.
Then $f\ge0$ and

$$
\sum_{j\mid d,\ j\le K} f(d/j)\le 1.
$$

We show that $\limsup_{X\to\infty} X^{-1}\sum_{t\le X}f(t)\ll1/\log K$
uniformly over such weights. In particular $f\le1$. Any set of distinct
integers dividing a common $d$ with quotients at most $K$ has weight
at most one. This includes all products obtained by taking one entry
from each of several lists, multiplying by a common integer $v$, provided
the product of **all entries of all lists** is at most $K$. Use that
product times $v$ for $d$. Duplicate representations count only once.

Write $L=\log K$, $B=L^4$, $Z=K^{1/10}$. Factor $t=u t_0$ where $u$
is its full part supported on primes at most $B$. We may discard
$u>\exp(\sqrt L)$ at cost $o(1/L)$ in normalized weight. Indeed for
$\sigma=1/\log B$, the mean of $u^\sigma$ is at most

$$
\sum_{a\text{ supported on primes }\le B}a^{-1+\sigma}
=\prod_{p\le B}(1-p^{-1+\sigma})^{-1}\le (\log B)^{O(1)}
$$

by summing over divisors and using $p^\sigma\le e$ and Mertens' theorem
(treat the first few primes separately). Apply Markov's inequality.

From $t_0$ extract its first two prime factors at most $Z$, with
multiplicity, or all such factors if fewer. Thus $t$ is one of
$uv,upv,upqv$ with $B<p\le q\le Z$ when present. In the first two
cases $v$ has no prime divisor at most $Z$. In the third it has none
below $q$.

Group $u$ in dyadic intervals $[U,2U)$, and each extracted prime in
$[P,2P)$ or $[Q,2Q)$, using powers of two. For a coordinate with
lower endpoint $Y$, fill successive lists up to capacity, except possibly
the last. The capacity is
$\lfloor L/(3\log(2Y))\rfloor$. For large $K$ these sizes are positive
and the product condition holds for any choice of one list per coordinate.
For $u$ the number of lists is $O(1+U\log(2U)/L)$.
For a prime coordinate it is $O(P/L)$ or $O(Q/L)$ by the prime
counting bound and $P,Q>B/2$. For fixed $v$ each combination of lists
costs at most one by the product argument. Restricting to the desired
factorizations only removes terms.

For each fixed collection of dyadic intervals, count $v$ up to $X$
divided by the product of the lower endpoints. Its roughness restriction
saves a factor $O(1/L)$ in the first two cases and $O(1/\log Q)$ in the
third, by periodicity and Mertens' theorem as $X\to\infty$. There are
only finitely many intervals for fixed $K$. Multiplying by the list
counts and dividing by $X$, the common $U$ factor sums to

$$
\sum_{U\le\exp(\sqrt L)\text{ dyadic}}
\left(1/U+\log(2U)/L\right)=O(1).
$$

The remaining factors in the three cases sum respectively to

$$
O(1/L),\qquad O\left(\sum_P 1/L^2\right),\qquad
O\left(\sum_Q\sum_{P\le Q}1/(L^2\log Q)\right).
$$

All are $O(1/L)$ since there are $O(\log Q)$ choices of $P\le Q$
and $O(L)$ prime intervals altogether. This proves the claimed estimate.
Multiplying back by $2n/m$ and using $X=(n-1)/(m-1)$ proves Theorem 2.

## 4. Scope

This proves an obstruction for a whole family of averaging arguments.
The multiplier still requires a useful finite input $A(m;k)$. Neither
the packing result nor its converse determines the order of $\delta_k$.
