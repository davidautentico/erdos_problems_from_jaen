# Three overlapping windows and a limit on local tests for Erdős #1186

David Rosa · Partial result · 22 December 2026

A test is a five-term arithmetic progression in $[n]$, specified by
start and positive step. A hit is a monochromatic test. Write $A(n;5)$
for the minimum number of hits in a two-coloring, and
$\delta_5=\liminf_{n\to\infty} A(n;5)/n^2$.

**Results.** We prove, by an exhaustive computation and a rational
packing certificate,

$$
\boxed{A(185;5)=6,\qquad \delta_5>3.733\cdot10^{-5}.}
$$

The minimum is still six if only steps up to 44 are counted. The
previous lower bound in this project was $3.065\cdot10^{-5}$.
A separate obstruction in §§3–6 explains why the new finite value
and genuine joint color constraints on small families of tests
still leave a gap. The exact coefficient and the order for growing
progression lengths remain open.

## 1. Three overlapping windows

We use [the earlier finite result](rare.md) that every word of
length 183 has at least five hits of steps at most 44. If a length-185
word has at most five such hits, each of its three 183-term windows
must contain all five. They must lie entirely in positions 3 through
183. No hit may involve any of the four exterior positions. Throughout
the lower-bound search ignore steps greater than 44.

For the matching upper bound join the following lines.

```text
10010000111010001111011110110100010111010010000100101110100011
11011110110100010111010010000100101110100010110111101101000101
1100001000010000111010001111011110110100010111000010011000100
```

The hits, given by start and step, are
$(1,9),(142,9),(71,27),(5,44),(6,44),(8,44)$.
The direct check in `plateau.py` includes steps 45 and 46.

### Enumerating the first parity class

Choose the class with fewer internal hits, choosing the class of
size 92 in a tie. Its count $q$ is at most two. If the class has
size 93 the other class must have at least $q+1$ hits. Reflection
preserves the two classes, so both cases need separate searches.

The first and last points of each class are exterior. Removing them
from the chosen class leaves 90 or 91 points. Generate all length-90
words with at most two hits and highest bit zero by color exchange.
Read the word in descending bit order. Start from every length-14
prefix with leading zero and count its hits directly. At each new
bit of color $c$ after $k$ digits, charge one for every
$1\le h\le\lfloor k/4\rfloor$ with all four previous digits at
distances $h,2h,3h,4h$ of color $c$. Recurse on both colors within
budget. This prices every internal hit at its final digit. All these
steps are at most 22 inside the class.

As in §2 of the earlier proof, `seeds.cpp` uses masks for $h\le16$
and direct shifts thereafter. For each $j=1,2,3,4$ the union of bit
selections sending bit $jh-1$ to bit $h-1$ is checked on every
basis vector. The counts of seeds with zero, one and two hits are
55,944, 522,304 and 3,383,987 respectively. The completion program
recounts their hits by intersecting shifted masks, checks the counts
and verifies uniqueness. The numbers of ways to append a bit without
adding a hit agree with all three first-class counts in the earlier
length-182 search.

For size 93 append an extra bit at the low end to get the whole
91-point interior, still allowing at most two hits. For either
size try both colors at each exterior position of this class,
requiring zero new hits. Keep a word if the smaller of it and its
complement is at most the corresponding minimum for its reversal.
Each orientation was available before this comparison up to color
exchange, since its own first 90 interior digits qualify as a seed.
Thus each feasible word has a representative in the search.

### Completing the other class

A mixed test meets both classes. After fixing the first class,
discard a mixed test if its fixed points have both colors. Otherwise
it incurs a hit exactly when the remaining two or three variables
all take the common fixed color. Internal tests on the free class
can have either color. Give any hit involving an exterior position
cost six, prohibiting it. All others cost one. The total budget
for this recursion is $5-q$. The mixed budget is $5-2q$ if the
first class has size 92 and $4-2q$ if it has size 93. This reserves
the minimum number of hits in the other class. In particular with
$q=2$ and size 92 one mixed hit is still allowed.

Represent each non-exterior condition on two free positions by an
edge labeled with the common color that incurs the hit. Such a pair determines
the original test uniquely. The free members are the second and
fourth terms, so half their distance specifies the step. The search
uses a heuristic order favoring positions with many incident edges
and already ordered neighbors. It checks the resulting permutation.
Charge each condition once, on assignment of its last variable.
For binary edges, count the earlier neighbors having the matching
color. For all other conditions, compare the colors on the earlier
variables directly. Try both colors within both budgets. The unused
mixed budget may be reduced to the unused total budget.

**Look ahead.** For each color maintain a mask of future vertices
having an edge of that color to a vertex already assigned that
color. Assigning a vertex removes it from both masks and inserts its
future neighbors along matching edges in the mask of the assigned
color. Each position in the intersection forces at least one future
mixed hit, whichever color is chosen. These hits are distinct since
each has just one unassigned free member. Prune when the intersection
size exceeds the remaining mixed budget. No such hit is charged in
advance, so there is no double counting.

Here is the output of the search, with visits including the root
and nodes pruned by the look-ahead test. Reaching a complete word
would abort the verification.

| Fixed size | $q$ | Classes after filtering | Visits |
| ---: | ---: | ---: | ---: |
| 93 | 0 | 21,527 | 25,630,317 |
| 93 | 1 | 153,768 | 39,705,337 |
| 93 | 2 | 833,137 | 52,538,497 |
| 92 | 0 | 24,283 | 55,584,290 |
| 92 | 1 | 179,921 | 108,795,227 |
| 92 | 2 | 979,270 | 111,890,000 |

There was no completion. This proves the claimed finite minimum.

### A necessary condition at 186

Count hits of steps at most 44 and let $q$ be the smaller internal
count of the two parity classes. If there are at most seven such
hits and $q\le2$, there are exactly seven and at least one further
hit of step 45. Indeed reflect to put position 1 in a class attaining
$q$. Both classes have size 93. From the same 90-bit seeds append
three low bits within budget two. Do not filter by reversal or
exclude exterior hits. Complete with total budget $7-q$ and mixed
budget $7-2q$. For $q=0,1,2$ respectively there are 43,046, 371,604
and 2,262,558 first classes and 9, 33 and 198 completions. A fresh
scan of each completion checks both assertions.

Consequently any coloring with at most seven hits of steps through
45 has at least three hits in each parity class. In particular six
hits would have to split three and three with no mixed hit.
Prepending zero to our displayed word gives eight unrestricted
hits. Thus $6\le A(186;5)\le8$. We do not assume any 186-term rule
in §§2–6.

## 2. Mixing different window lengths

Use the earlier packing weights in `code/endpoints/packing.txt`.
For a host step $t$ split $[n]$ into residue chains. Within one
chain, arrange successive windows overlapping in four positions.
Any two windows then share at most four points, so they cannot
double count a test. With the first four positions already paid
for, the following costs and guaranteed hit counts are available
from [the earlier minima](rare.md) and §1.

| Additional positions | 174 | 175 | 176 | 177 | 179 | 181 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Hits of relative step at most 44 | 1 | 2 | 3 | 4 | 5 | 6 |

For a chain of length $L$ let $g(L)$ be the largest sum of rewards
from these items with total cost at most $(L-4)_+$. The verifier
uses the elementary recurrence on the remaining capacity, allowing
one position to go unused or taking any fitting item. For example
at 363 positions two length-183 windows fit and give ten hits.

Use the rough and smooth decomposition $t=bu$ of §5. In a row
$x\le n/b<y$ the file gives weights $w_u$ in units of $10^{-7}$
with unlisted weights zero. The verifier checks $\sum_{ju=v,\ j\le44}w_u\le1$
at every index $v$. Since $j$ is smooth, a test of step $bv$ is
therefore counted with total weight at most one. For each length
threshold $k$ the number of step-$t$ chains of length at least $k$
is $nT_{k-1}(t/n)$, with the triangle defined in §6. Thus, by
summing the increments of $g$ and using periodic Riemann sums,

$$
\delta_5\ge P\sum_{\rm rows}\sum_u w_u
 \sum_{k=178}^{y}(g(k)-g(k-1))
 \int_{1/y}^{1/x}T_{k-1}(us)\,ds.
$$

Larger $k$ cannot contribute in the open interval of integration.
The verifier uses the triangle formula of §6 with the rounding
directions reversed for a lower bound. It gives more than
$3.733\cdot10^{-5}$.

## 3. A model using joint colorings

We now ask what lower bound follows even if we allow **every** linear
inequality on at most eleven hit indicators that is valid for genuine
colorings. The eleven tests may intersect arbitrarily. We also retain
the following separate rules for large hosts, meaning arithmetic
progressions in $[n]$. Only tests of relative step at most 44 count
in the host rule. On any one host use any linear inequality valid
on the following allowed Boolean hit patterns.

* At lengths 178 through 184, permit all patterns with at least five
  hits, and precisely the realizable patterns among those of smaller
  weight.
* At length 185, permit all patterns with at least six hits.

Thus all earlier finite minima, the singleton classification and
all exclusions through four hits on these shorter hosts are included.
Give the inequalities nonnegative multipliers. Signed coefficients
on individual tests are allowed. To certify a lower bound on the total
number of hits, require the combined coefficient of each test to be
at most one. A fractional vector in the local convex hull for each
rule bounds the result from above by its coordinate sum. This follows
by evaluating the combination at that vector. Different rules need
only agree on the individual coordinates. We do not require a single
joint distribution realizing them all.

**Ceiling.** The limit superior of any such certified lower bound
divided by $n^2$ is less than $5.707\cdot10^{-5}$. In particular,
the extra information still cannot attain $5.73\cdot10^{-5}$.
This limits the method only. It gives no upper bound on $\delta_5$.

## 4. Colorings on arbitrary families of eleven tests

**Lemma.** In any family of at most eleven distinct tests, any one
specified test can be the only hit within the family. A coloring with
no hit in the family exists too.

The last assertion follows by a union bound, since $11/16<1$.
For the first normalize the specified test to $0,1,2,3,4$ by an
affine change of coordinates, allowing rational points. Color it red.
Any other test sharing four points has step one and forces the extra
point $-1$ or $5$ blue. Indeed if the reduced step is $p/q$, the
common points have index differences divisible by $p$ on the first
test and by $q$ on the other. Thus $3p,3q\le4$. Let $r\le2$ be
the number of such tests. Fix just those forced blues and choose
independent fair colors at every remaining point.

Among the other tests meeting the specified one, ignore those already
containing a forced blue. Let $z$ count those with two free points
and $k$ those with at least three. They must avoid all red. Among
tests disjoint from the specified one, let $a,b,c$ count those
containing two, one or zero forced blues. The first two groups must
avoid all blue. The third must avoid both colors. We have

$$
r+z+k+a+b+c\le10,\quad a=0\text{ if }r<2,\quad b=0\text{ if }r=0.
$$

The $z$ constraints and the $a$ constraints use disjoint sets of
free bits. Indeed a test with three common points has $2p,2q\le4$,
so step $1/2,1$ or $2$. Its free points lie in $[-4,8]$. A disjoint
test containing $-1$ and $5$ must have step 6 since the steps
$6/2,6/3,6/4$ would put at least one of $1,2,3$ on the test.
All its free points are outside $[-4,8]$.

Use the elementary product-measure inequality that events monotone
in the same direction have intersection probability at least the
product. For two events condition on the last bit and induct. The
conditional probabilities vary in the same direction and have
nonnegative covariance. Iterate for more events.

Let $E$ be avoidance of all red for the $z$ constraints, $F$ avoidance
of all blue for the $a$ constraints, and $G$ avoidance of all red
for the $k$ and $c$ constraints. Put $D=(31/32)^c$. Independence
of $E,F$ and positive correlation of $E,G$ imply

$$
\Pr(EFG)\ge\Pr(E)(\Pr(F)+\Pr(G)-1)
\ge (3/4)^z\big((7/8)^a+(7/8)^kD-1\big),
$$

where a negative bracket gives a trivial bound. Avoiding all blue
for the remaining $b,c$ constraints has probability at least
$(15/16)^bD$. Subtracting the failure probability gives the lower
bound

$$
(3/4)^z\big((7/8)^a+(7/8)^kD-1\big)+(15/16)^bD-1\ge1/512.
$$

The last comparison checks the displayed finite ranges directly in
`singleton()` of `code/joint.py`. This proves the lemma.

Consequently any nonnegative vector with entries at most $1/11$
is feasible on every such family. Take a mixture of the empty pattern
and the singleton patterns with the given individual probabilities.
These laws on hit indicators can even agree on all common subfamilies
among the small rules. Restricting the mixture preserves the
singleton probabilities, with the remaining mass on the empty
pattern. This makes no claim of consistency of joint indicator
laws with the large hosts, or of colors on shared vertices.
For the large hosts it suffices to have the indicated sums five and
six respectively, since the cube cut by an integral lower bound on
the coordinate sum has only integral vertices. Two fractional
coordinates could be perturbed oppositely, and a single fractional
coordinate would leave the sum constraint slack.

## 5. A simultaneous fractional assignment

Write any test step $t=bu$ uniquely with $b$ free of primes at most
44 and $u$ composed of these primes. Call these rough and smooth,
respectively. Both conventions include one. Put
$P=\prod_{p\le44\text{ prime}}(1-1/p)$, the periodic density of rough
integers. For each rough part $b$ with $n/b\ge177$ choose a row $x\le n/b<y$ of
`code/joint-cover.txt.gz`. The first two integers are $x,y$ with
$y=0$ denoting infinity. Subsequent pairs give a smooth index $v$
and the price $c_{bv}$ in units of $10^{-7}$. Unlisted prices are zero, including all those for $n/b<177$.
Every price satisfies $0\le c_t\le181/66$.

Set $U=\lfloor(x_{\rm last}-1)/177\rfloor$ and let $a_{bu}=1$
if $u>U$. For $u\le U$ set

$$
a_{bu}=\max\left(0,1-\sum_{j=1}^{44}
\min\left(\frac{185-4j}{181},\frac{6(178-4j)}{5\cdot181}\right)c_{buj}\right).
$$

All these prices use the same rough part. In a step-$t$ residue
chain of length $L$ number the positions from one. Mark tests of
step $t$ by the rank of their first position.

* If $L<178$ mark none. For $178\le L\le184$ mark ranks 116 through 170.
* If $L\ge185$ mark ranks $181r-\ell$ for $r\ge1$ and $0\le\ell<66$
  whenever the test fits.

Give a test of step $t$ the value

$$
\min\{1/11,\ 6c_t/181+(a_t/11)\mathbf1_{\rm marked}\}.
$$

In a length-185 host of step $d$, the 181 consecutive step-$d$
test starts include 66 marks. For any host of length 178 through
184 they include at least 55. Indeed at most seven starts are lost
in a chain of length at least 185. In a shorter chain the 55 specified
marks are common to every such window. If these marked step-$d$
values reach the cap, they alone suffice. Otherwise use their mark
contributions together with the uniform contributions of all tests,
which survive clipping. A length-$m$ host has $m-4j$ tests of step
$jd$. Dividing by the required sum, six or five, gives at least
$a_d$ plus the weighted price sum in its definition, hence at least
one. This also holds when $a_d=1$.

## 6. Certificate cost

Ignore clipping to bound the sum. Write $T_c(s)=\min(s,(1-cs)_+)$.
The number of marks at step $t$ is $nB(t/n)$ where

$$
B=55T_{177}+11T_{184}
 +\sum_{r\ge2}\sum_{\ell=0}^{65}T_{181r+3-\ell}.
$$

Each triangle counts the residue chains with at least $c+1$ positions.
The uniform count is $(n-4t)_+$. Thus the limit of the unclipped cost
divided by $n^2$ is obtained by integrating on each row over
$1/y<s\le1/x$ with $s=b/n$ and multiplying by $P$. The integrand is

$$
\sum_v \frac{6c_{bv}}{181}(1-4vs)_+
 +\sum_{u\le U}\frac{a_{bu}}{11} B(us),
$$

with smooth indices only. In addition the marks for $u>U$ contribute

$$
\left(1-P\sum_{u\le U\text{ smooth}}1/u\right)\frac{1}{11}\int_0^\infty B.
$$

These Riemann sums use only finitely many periodic restrictions,
including the complement of the small smooth parts. The function
$B$ is bounded by $66/174$ by counting marks per chain, and is
continuous away from zero. Indeed in a chain of length at least 185 the final
partial block of $r<181$ starts has $(r-115)_+\le66r/181$ marks.
The verifier uses the bound for the last row and skips $177u\ge y$ for finite $y$ since then $B(us)=0$.

For the other rows integrate each triangle at $us$ from $1/x$ to
infinity. Use an upper estimate starting at $1/y$ and subtract a
lower estimate starting at $1/x$. The remaining segment of the
rising side, when $(c+1)u\le x$, contributes
$1/(2uc(c+1))-u/(2x^2)$ including the descending side. If
$cu<x<(c+1)u$ the contribution is $(x-cu)^2/(2cux^2)$.
Otherwise it is zero. Through $K=10000$ the prefix sums of
$1/(2c(c+1))$ round each term down in units $10^{-24}$ and add
one unit per term for an upper estimate. The omitted area is bounded
by $66/(2\cdot181^2(K-1))$ before scaling, by $c\ge181(r-1)$
and integral comparison. It is zero on a cutoff interval that misses
the omitted triangles. The linear positive parts are integrated
directly. The verifier rounds positive charges up before summing.

The 116 rows and the residual smooth parts give a total below
$5.707\cdot10^{-5}$. Only the resulting rational prices matter
to this proof. No optimality assumption enters the calculation.

## 7. Reproduction

First verify [the input through 183](rare.md#6-reproduction).
Then run the following from the repository root with a C++17
compiler supporting unsigned 128-bit integers and Python 3.10 or
later. Keep both binaries on the same machine because the intermediate
records are native 128-bit words. The worker count is adjustable.

```sh
cd problems/1186/code
c++ -O3 -std=c++17 -pthread seeds.cpp -o /tmp/seeds185
c++ -O3 -std=c++17 -pthread joint.cpp -o /tmp/joint185
/tmp/seeds185 7 > /tmp/185seeds.bin
/tmp/joint185 7 < /tmp/185seeds.bin > /tmp/joint185.txt
diff joint.txt /tmp/joint185.txt
c++ -O3 -std=c++17 -pthread -DNEXT_LENGTH joint.cpp -o /tmp/joint186
/tmp/joint186 7 < /tmp/185seeds.bin > /tmp/joint186.txt
diff joint186.txt /tmp/joint186.txt
python3 -B plateau.py
python3 -B joint_packing.py
python3 -B joint.py
```

The first enumeration can take tens of minutes. The order of its
records may vary, while both diffs must be empty. The Python
checks use only the standard library. The interval proof uses
`hosts.py`, `endpoints/packing.txt` and `joint-cover.txt.gz`.
Decimal outputs are for display. Internal bounds are rational.
