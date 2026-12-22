# Endpoint counts and three overlapping chains for Erdős #1186

David Rosa · Partial result · 22 December 2026

Write $A(n;k)$ for the minimum number of monochromatic $k$-term
arithmetic progressions over two-colorings of $[n]$, counting each
start and positive step once. Put $\delta_k=\liminf A(n;k)/n^2$.

**Interval bound.** We prove

$$
\boxed{\delta_5>6.50\cdot10^{-6}.}
$$

The main gain comes from using the positions of both ends of a
progression when packing 178-term progressions. The best possible
coefficient from this packing problem, counting one guaranteed hit
per host, is below $1.10\cdot10^{-5}$. This upper limit concerns the
method only. The same choice of starts gives a factor tending to
$\zeta(2)$ in an earlier general lower bound.

**Restricted differences.** For any 147 distinct integers in a set $A$,
every two-coloring of the integers has a monochromatic five-term
progression with step

$$
ij|a-b|,\qquad 1\le i\le3,\quad 1\le j\le5,\quad a,b\in A,\ a\ne b.
$$

This uses the color distributions on three chains of steps $d,2d,3d$.
The earlier two-chain argument required 255 integers. We also give
exact thresholds for two local models and a limitation of a particular
way to sum their inequalities. The exact $\delta_5$ and the asymptotic
order for growing lengths remain open.

All data below are in `problems/1186/code/endpoints/`. To verify both
arguments from the repository root with Python 3.10 or later, run

```sh
python3 -B problems/1186/code/hosts.py
python3 -B problems/1186/code/triple.py
```

The checks use integer and rational arithmetic. Decimal outputs are for
display. The two arguments are independent.

## 1. Optimal use of a single host step

For $m\ge k\ge2$ call an $m$-term progression a host and a $k$-term subprogression a
test. Give hosts nonnegative weights subject to total weight at most
one through each test. Let $P_n(m,k)$ be the maximum total weight.
Counting incidences with monochromatic tests gives

$$
A(n;k)\ge A(m;k)P_n(m,k).
$$

Fix the host step $t$ and put $a=m-k+1$. Partition $[n]$ into chains
of step $t$ by residue. In a chain of length $L$, group the possible
host starts into successive blocks of $a$ positions, with the last
possibly shorter. All hosts starting in one block contain the step-$t$
test starting at the last start in that block. Thus each block has
capacity one. Choosing just the first start in each block attains this
capacity simultaneously for this step, since consecutive chosen hosts
overlap in at most $k-1$ points.

In the original interval the chosen starts for block $r\ge1$ run from
$1+(r-1)at$ to $rat$, clipped at $n-(m-1)t$. Hence the exact maximum
for this step alone is $n B_{m,k}(t/n)$, where

$$
B_{m,k}(s)=\sum_{r\ge1}\min\{s,(1-(ra+k-2)s)_+\},\qquad s>0.
$$

This bounded function is supported in $s\le 1/(m-1)$ and is Riemann
integrable, with any value assigned at zero. Each summand is a triangle,
so

$$
\int B_{m,k}=\sum_{r\ge1}\frac{1}{2(ra+k-2)(ra+k-1)}. \tag{1}
$$

If step weights $w_t\ge0$ satisfy
$\sum_{j\mid v,\ j\le J}w_{v/j}\le1$ for every $v$, where
$J=\lfloor(m-1)/(k-1)\rfloor$, give every chosen host of step $t$
weight $w_t$. A test of step $v$ has relative step $j\le J$ and is
in at most one chosen host per possible $t=v/j$. This proves feasibility.

**General consequence.** Suppose the weights come from a periodic
sequence of positive mean $\mu$, fixed as $n\to\infty$ and restricted to
$[X/R,X]$, with $X=(n-1)/(m-1)$ and $R\to\infty$ as $J\to\infty$.
For fixed $m,k,R$ first let $n\to\infty$. Ordinary Riemann sums in
each residue class give the coefficient
$\mu\int_{1/((m-1)R)}^\infty B_{m,k}$. Since $B_{m,k}\le1/a$
by disjointness of the relative-step-one tests, the cutoff costs
at most $1/(a(m-1)R)$ inside the integral. Multiplying (1) by
$2a(m-1)$ gives a limit of $\zeta(2)$ as $J\to\infty$, by
$k/m\to0$ and domination by a constant times $r^{-2}$.
Thus the multiplier of $A(m;k)$ gains a factor $\zeta(2)+o(1)$
over spreading weight $w_t/a$ uniformly over all starts.
In particular applying this to the packing lemma and singleton
improvement of [the earlier note](windows.md), first with fixed
truncation and then taking its limit, gives

$$
\delta_k\ge (\zeta(2) C e^{-\gamma}-o(1))
\frac{A(m;k)}{2(m-1)(m-k+1)\log J},
$$

where $C=15/8-\log(3/2)/4-\log(4/3)/8+
\sum_{i\ge2}\log(1+1/i)/(i+1)$. The finite proof below does
not use this asymptotic result.

## 2. A packing and a cover at length five

Take $m=178,k=5,a=174,J=44$ and abbreviate $B_{m,k}$ by $B$.
The [known two-color van der Waerden number](https://www.sciencedirect.com/science/article/pii/0012365X79900906)
gives $A(178;5)\ge1$.

Write each step uniquely as $bu$, where $b$ has no prime divisor
at most 44 and $u$ has only prime divisors at most 44. Call such $b$
rough and $u$ smooth, including 1 in both conventions. All divisors
$j\le44$ are smooth, so competing host steps for a test have the
same rough part. The density of rough integers is
$P=\prod_{p\le44\text{ prime}}(1-1/p)$.

Both files below have one row per range $x\le n/b<y$. The initial
two entries are $x,y$, with $y=0$ meaning infinity. Subsequent pairs
give an index and an integer weight in units of $10^{-7}$. Endpoints
of ranges have no effect on limiting coefficients.

**Lower certificate.** In `packing.txt` the index is $u$ and the
weight $w_u$ applies to the chosen hosts of step $bu$ in §1. Unlisted
weights and steps outside these disjoint ranges have weight zero.
For each row the verifier adds $w_u$ at each index $ju$ for
$1\le j\le44$ and checks that no total exceeds one. This includes
all conflicts between multiples of a common step. For example, on
$1735\le n/b<1944$ the row uses $b,2b,3b$ and four larger multiples.

Since $b$ is restricted by a fixed periodic condition, the limiting
total weight divided by $n^2$ is

$$
P\sum_{\rm rows}\sum_u w_u\int_{1/y}^{1/x} B(us)\,ds.
$$

The verifier bounds this from below by more than
$6.50\cdot10^{-6}$, proving the interval assertion.

**Upper certificate.** Allow arbitrary feasible host weights, including
dependence on the start. Fix $b$, put $s=b/n$ and let $f_u$ be
the total weight of step $bu$ divided by $n$. We have two constraints

$$
f_u\le B(us),\qquad
\sum_{j\mid v,\ j\le44}\frac{178-4j}{174}f_{v/j}
\le\frac{(1-4vs)_+}{174}. \tag{2}
$$

The first follows from §1. For the second sum test capacities over all
starts of step $bv$. Each contributing host has $178-4j$ such tests.

In `cover.txt`, negative index $-u$ prices the first constraint and
positive index $v$ prices the second. Denote the nonnegative prices
by $p_{-u},p_v$. The rows cover $177\le n/b<\infty$.
For every smooth $u\le5000$ with $177u<y$ (all when $y=0$)
the check is

$$
174p_{-u}+\sum_{j=1}^{44}(178-4j)p_{ju}\ge174.
$$

This covers every possibly nonzero $f_u$ up to the cutoff. Multiply
the right sides of (2) by the prices and integrate on each row as for
the lower certificate, using $B\le1/174$ for first constraints on
the final unbounded range. For all remaining steps use just the first
constraint. Their density is
$1-P\sum_{u\le5000\text{ smooth}}1/u$, by taking the complement of
finitely many disjoint periodic conditions. Multiply this density by
(1) to bound their contribution. The verifier gives

$$
\limsup_{n\to\infty}P_n(178,5)/n^2<1.10\cdot10^{-5}.
$$

In both checks the integral of $B(us)$ from $1/x$ to infinity has
$h=\max(0,\lfloor(x/u-4)/174\rfloor)$ full triangles before clipping
their left tails. It equals

$$
\frac1u\sum_{r=1}^h \frac{1}{2(174r+3)(174r+4)}
-\frac{hu}{2x^2}+\frac{(x-z)_+^2}{2zx^2},
\qquad z=(174(h+1)+3)u.
$$

Indeed each of the first $h$ triangles loses $u/(2x^2)$ and at most
one further triangle contributes. The code rounds each prefix summand
down in units of $10^{-24}$ and adds one unit per summand for upper
bounds. After 10,000 terms, the tail of (1) is at most
$1/(2\cdot174^2\cdot10000)$ by integral comparison. Price integration
for the second constraint simply stops at $s=1/(4v)$.

## 3. Three overlapping color distributions

Consider three laws on signs $z_0,\ldots,z_{20}$ indexed by
$i=1,2,3$, corresponding to steps $id$. In each law the first and last
20 signs have the same joint distribution. For $i<j$ let
$r=j/\gcd(i,j)$ and $s=i/\gcd(i,j)$. Compare the lists

$$
(z_{rh})_{0\le h\le\lfloor20/r\rfloor}
\text{ in law }i,\qquad
(z_{sh})_{0\le h\le\lfloor20/r\rfloor}
\text{ in law }j.
$$

In model F, match expectations of all products of at most four distinct
coordinates of these lists. In model D, match the entire distributions
of the lists, **pairwise**. No simultaneous coupling is assumed.

Write $M(z)$ for the number of $j=1,\ldots,5$ for which
$z_0=z_j=z_{2j}=z_{3j}=z_{4j}$. Subject to $M=0$ almost surely in
each law, the maximum possible value of
$\min_{i,h}\mathbb E_i z_0z_h$ over $1\le h\le20$ is $-\eta$, where

$$
\begin{aligned}
\eta_F&=101956809549333721835243508871386475675655501206451
/16878900763188339107601876973222231023140258875335990,\\
\eta_D&=947633208684169106474307530888219698031
/137826151969524682526996822900426594700205.
\end{aligned}
$$

Here is a finite proof of both optima. The data prefixes are
`four` for F and `full` for D. In each `-words.txt` file the rows
are a zero-based level, a positive integer weight and a binary period.
Within each law choose a row with probability proportional to weight
times length, choose a uniform cyclic origin and direction, and read
21 signs with bits $0,1$ meaning $+1,-1$. Multiply all signs by one
independent fair sign. This gives stationarity and zero odd moments.
The verifier checks avoidance at every cyclic origin and all five steps,
and the exact minimum pair correlation. For F it sums pair and quartic
products over origins and directions, using translation to fix the
first offset at zero. For D it compares normalized word counts including
both flips. The numbers of periods are $(55,55,30)$ and $(68,60,28)$.
These checks prove attainability.

## 4. A finite chain with its endpoints retained

In each `-scores.txt` file the first row is $(b_1,b_2,b_3)$, followed
by three lists of nonnegative pair coefficients $p_{ih}$ for
$h=1,\ldots,20$. Put $B_0=\sum p_{ih}>0$. The program checks
$-\sum b_i/B_0=\eta$. Start the score $T_i(z)$ at
$\sum_h p_{ih} z_0z_h$. The remaining rows encode canceling products.
Read the first two entries as zero-based levels and add one to get
$i,j$. The last entry is a signed weight $w$. The intervening entries
together with zero form a set $U$ with largest element $H$.
Add $w\prod_{u\in U}z_{ru}$ to $T_i$ and subtract
$w\prod_{u\in U}z_{su}$ from $T_j$, with $r,s$ from §3.
For $|U|>2$ do this also with $H-U$, even if identical.
All sets have even cardinality, at most four for F.

For a finite chain $Z$ sum $T_i-10B_0 M-b_i$ over all endpoints,
reading backward from the endpoint. Include each product or test
only when its entire span fits, and always include the constant.
Call this sum $G_i(Z)$. For every length at least 20 the verifier proves

$$
G_i(Z)\le B_0 E_i,\qquad
\sum_{i=1}^3 i E_i < E,\quad E_F=18,\quad E_D=17. \tag{3}
$$

For details, represent a sign by $(-1)^{\text{bit}}$, with the newest
bit least significant. A state consists of 20 bits identified with
their global complement, using the smaller integer. For a 21-bit word
take bit 20 zero by symmetry. Its integer $w<2^{20}$ describes an edge
from $w\mathbin{\mathrm{div}}2$ to $\min(w,2^{20}-1-w)$.
Assign cost $16(T_i-10B_0M-b_i)$ to the edge. For each state initialize
$Y$ to 16 times the score $G_i$ of its 20 signs.

Both arrays are evaluated by summing coefficients at subset masks and
using the Walsh transform. Each bit pass replaces paired values
$(x,y)$ by $(x+y,x-y)$, evaluating at the two signs.
For a hit on five signs, 16 times its indicator equals the sum of
all even subset products by expanding the two constant-color events.
Every one of these terms retains the span $4j$ of the whole test at
initialization, including the empty subset. A product with span $h$
is included at offsets $0$ through $19-h$ on the initial word.

For each edge from $u$ to $v$ of cost $c$, raise $Y(v)$ to
$Y(u)+c$ when larger. The code checks the final array dominates
the initial array and verifies $Y(v)\ge Y(u)+c$ for all edges.
Induction along paths gives (3) with $E_i=\max Y/(16B_0)$.
Every update is realized by a path, since a representative may be
flipped when adjoining an edge. Thus each individual maximum is exact.

In a stationary law the potential difference has mean zero. Summing
the edge inequalities over the three laws cancels the matched products,
so

$$
10\sum_i\mathbb E_i M\ge
\eta+\sum_{i,h}(p_{ih}/B_0)\mathbb E_i z_0z_h.
$$

This proves the upper bound on the optimum in §3.

## 5. Transfer and limitation

For a coloring $f$ of $[n]$ by signs write $F(u)$ for its number of
monochromatic five-term progressions of step $u$ and $R(u)$ for
$\sum_x f(x)f(x-u)$, with $f=0$ outside the interval. For $n\ge60d$
split into residue chains of step $id$ for each $i$. They all have
at least 20 terms. A product on $U$ at level $i$ and its mate at
level $j$ have exactly the same allowed endpoints because $ir=js$.
Thus summing (3) gives

$$
10\sum_{i=1}^3\sum_{j=1}^5 F(ijd)
\ge n\eta+\sum_{i,h}(p_{ih}/B_0) R(ihd)-Ed. \tag{4}
$$

The endpoint loss in D is below $17d$. Replacing missing cyclic
tests by the bound of one per lost endpoint alone would charge
$10\sum_{i,j}4ijd=3600d$.

For $m$ distinct integers in $A$, average over positive differences
$d=|a-b|$ of ordered distinct pairs and take $n\ge60\operatorname{diam} A$.
For each $q=ih$, the sum of $R(q(a-b))$ over all pairs including
the diagonal is $\sum_x(\sum_a f(x-qa))^2$. For odd $m$ at least
$n-q\operatorname{diam} A$ of the inner sums are odd. Subtracting
the diagonal and dividing by $m(m-1)$ gives an average at least

$$
-\frac n m - \frac{60\operatorname{diam} A}{m(m-1)}.
$$

Consequently some permitted step has at least

$$
\frac{n(\eta-1/m)-(E+60/(m(m-1)))\operatorname{diam} A}{150}
$$

hits. This is positive for sufficiently large $n$ at $m=147$ in D
or $m=167$ in F. For even $m$ the square bound gives $-n/(m-1)$.
The parity-adjusted bounds on normalized pairs in the cyclic version
are $-1/m$ for odd $m$ and $-1/(m-1)$ for even $m$. In that version
choose a uniform cyclic endpoint and a random ordered distinct pair.
The lists agree pointwise. Since $(m-2)\eta<1<m\eta$ at the indicated
odd thresholds, the witnesses show these are the least sizes forcing
a hit from just the pair bounds and the stated local conditions.
Sharpness for actual integer colorings remains open here.

**A second obstruction.** Keep either set of scores fixed, allow
arbitrary nonnegative penalties on the 15 tests in units of $B_0$,
and require (3) separately on each finite chain. Let $L$ be the sum
of penalties and $E'$ the sum of the three endpoint constants weighted
by $i$. Constant words of increasing length force $L\ge1+\eta$ after
adding the three inequalities per unit length. The verifier maximizes
the initial score over all avoiding words of length 20. The penalties
vanish there. The weighted sum of these three maxima divided by $B_0$
is greater than 12.83 in F and 11.28 in D. These lower bounds for
$E'$ suffice for the final comparison.

For the transfer multiplying (4) by $1-d/D$ for $1\le d<D$,
with $D/n\to\lambda$ and $60D\le n$, the weighted pair sums are
at least $-n/2$ by the same sum of squares on $[D]$. The weights sum
to $(D-1)/2$ and their first moment is $(D^2-1)/6$. If multiplicity
is charged at the sum $L$, the resulting coefficient cannot exceed

$$
\max_{\lambda\ge0}\frac{\eta\lambda/2-E'\lambda^2/6}{L}
=\frac{3\eta^2}{8E'L}<1.57\cdot10^{-6}.
$$

This blocks that calculation for both fixed scores, even with optimized
penalties and exact separate endpoint constants. It leaves open joint
endpoint constraints, different scores and estimates of multiplicity.
The stronger interval bound in §2 comes from a different use of the
endpoints.
